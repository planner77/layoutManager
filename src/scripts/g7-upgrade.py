#!/usr/bin/env python3
"""Host-owned local Greenfield maintenance. Never sources an environment file.

Requires Python 3 and Docker Compose v2. Image labels are host-verified release
metadata, not a signature/provenance service. Only trusted, previously pulled
images may be used. Runtime images are never pulled or published by this tool.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys


class Blocked(Exception):
    pass


def run(command, *, allow_failure=False):
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode and not allow_failure:
        raise Blocked("G7_UPGRADE_HOST_COMMAND_FAILED")
    return result


def inspect_pair(app_ref, migrator_ref, source, inspect):
    """Validate actual locally resolved image IDs before any maintenance write."""
    if not re.fullmatch(r"[a-f0-9]{40}", source):
        raise Blocked("G7_UPGRADE_SOURCE_REQUIRED")
    app, migrator = inspect(app_ref), inspect(migrator_ref)
    if repository(app_ref) != repository(migrator_ref) or app["Id"] == migrator["Id"]:
        raise Blocked("G7_UPGRADE_PAIR_MISMATCH")
    version = None
    for role, image in (("app", app), ("migrator", migrator)):
        labels = image.get("Config", {}).get("Labels") or {}
        release = labels.get("org.opencontainers.image.version", "")
        if (image.get("Os") != "linux" or image.get("Architecture") != "amd64"
                or not re.fullmatch(r"sha256:[a-f0-9]{64}", image.get("Id", ""))
                or not re.fullmatch(r"0\.\d+\.\d+", release)
                or labels.get("org.opencontainers.image.revision") != source
                or labels.get("org.opencontainers.image.source") != "https://github.com/planner77/layoutManager"
                or labels.get("com.planner77.g7.image-role") != role
                or (version is not None and version != release)):
            raise Blocked("G7_UPGRADE_PAIR_MISMATCH")
        version = release
        ref = app_ref if role == "app" else migrator_ref
        name, separator, digest = ref.partition("@")
        if separator and not re.fullmatch(r"sha256:[a-f0-9]{64}", digest):
            raise Blocked("G7_UPGRADE_PAIR_MISMATCH")
        tag = name.rsplit("/", 1)[-1]
        if ":" in tag:
            expected = release + ("-migrate" if role == "migrator" else "")
            if tag.rsplit(":", 1)[-1].removeprefix("v") != expected:
                raise Blocked("G7_UPGRADE_PAIR_MISMATCH")
        elif not separator:
            raise Blocked("G7_UPGRADE_PAIR_MISMATCH")
    return app["Id"], migrator["Id"]



# #287. Keep the read-only guard in this standalone helper. The frontend loads
# this file and passes the digest of its observation back across the process boundary.
PROFILE = "scene-cpu-worker"
WORKER = "cpu-worker"
ROLES = {"app": "app", "migrate": "migrator", WORKER: WORKER}
FLAGS = ("SCENE_AUTO_BUILD_ENABLED", "SCENE_CPU_WORKER_ENABLED")
IDENTITY = ("G7_DEPLOY_APP_IMAGE", "G7_DEPLOY_MIGRATOR_IMAGE", "G7_RELEASE_SOURCE_COMMIT",
            "G7_GREENFIELD_MODE", "G7_GREENFIELD_AUTOMATED", "DATABASE_URL",
            "CAD_STORAGE_BACKEND", "CAD_STORAGE_PATH")
SHA = r"sha256:[a-f0-9]{64}"
VERSION = r"0\.\d+\.\d+"


def require(condition, code):
    if not condition:
        raise Blocked("G7_DEPLOY_" + code)


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def repository(ref):
    name = ref.split("@")[0]
    return name.rsplit(":", 1)[0] if ":" in name.split("/")[-1] else name


def isolation(service):
    require(service.get("profiles") == [PROFILE] and service.get("network_mode") == "none"
            and service.get("read_only") is True and service.get("init") is True
            and service.get("cap_drop") == ["ALL"] and not service.get("cap_add")
            and not service.get("privileged") and not service.get("ports")
            and "no-new-privileges:true" in service.get("security_opt", [])
            and service.get("restart") == "on-failure:3"
            and 0 < int(service["mem_limit"]) <= 768 * 1024 ** 2
            and 0 < int(service["pids_limit"]) <= 64 and 0 < float(service["cpus"]) <= 1,
            "WORKER_ISOLATION")


def configuration(compose, config, runner):
    declared = json.loads(runner(compose + ["--profile", PROFILE, "config", "--format", "json"]).stdout)
    services = declared["services"]
    active = WORKER in config["services"]
    expected = dict(services)
    if not active:
        expected.pop(WORKER)
    require(set(services) == set(ROLES) and config == {**declared, "services": expected},
            "PROFILE_DRIFT")
    app, migrate, worker = (services[s] for s in ROLES)
    isolation(worker)
    require(set(app.get("depends_on", {})) == {"migrate"} and not migrate.get("depends_on")
            and app["depends_on"]["migrate"]["condition"] == "service_completed_successfully"
            and migrate.get("entrypoint") == ["node", "--import", "tsx", "scripts/g7-greenfield.ts"]
            and migrate.get("command") == ["auto"]
            and not any(s.get(k) for s in (app, worker) for k in ("command", "entrypoint", "user")),
            "ROLE_COMMAND_MISMATCH")
    env = migrate["environment"]
    source = migrate["volumes"][0]["source"]
    for svc in services.values():
        mounts = svc["volumes"]
        require(len(mounts) == 1 and mounts[0]["type"] == "volume" and mounts[0]["target"] == "/data"
                and mounts[0]["source"] == source and not mounts[0].get("read_only")
                and not svc.get("volumes_from"), "VOLUME_MISMATCH")
        require(svc.get("scale", 1) == svc.get("deploy", {}).get("replicas", 1) == 1,
                "REPLICA_CONFLICT")
        require(all(svc["environment"][k] == env[k] for k in IDENTITY), "CONFIG_MISMATCH")
    require(env["DATABASE_URL"] == "file:/data/db/cad.sqlite" and env["CAD_STORAGE_PATH"] == "/data/cad"
            and declared["volumes"][source].get("driver", "local") == "local"
            and not declared["volumes"][source].get("driver_opts"), "VOLUME_MISMATCH")
    values = {svc["environment"].get(k) for svc in (app, worker) for k in FLAGS}
    enabled = values == {"true"}
    mismatch = (values not in ({"true"}, {"false"}) or enabled != active or
                any(not app["environment"].get(k) or app["environment"][k] != worker["environment"].get(k)
                    for k in ("G7_RUNTIME_ORIGIN", "G7_RUNTIME_ALLOW_HTTP")))
    return declared, active, enabled, mismatch


def installations(volume, image, runner, *, allow_empty_dirs=False):
    # G7 private files only. Do not emit their contents or follow symlinks.
    # Only a direct read-only engine plan can inspect pre-created empty db/cad
    # directories. The engine also checks real paths, uid and mode. Never adopt them.
    script = "const allowEmptyDirs=" + json.dumps(allow_empty_dirs) + """;
const fs=require('node:fs');
const entries=fs.readdirSync('/data');
if(!entries.length || (allowEmptyDirs && entries.length===2 && ['cad','db'].every(name=>{
 const dir='/data/'+name;
 return entries.includes(name) && fs.lstatSync(dir).isDirectory() && !fs.readdirSync(dir).length;
})))process.stdout.write('{}');
else {
 const root='/data/db/';
 if(!fs.lstatSync(root.slice(0,-1)).isDirectory())throw Error();
 function read(file){
  const s=fs.lstatSync(root+file);
  if(!s.isFile()||s.nlink!==1||s.uid!==process.getuid()||(s.mode&63)||s.size>1048576)throw Error();
  return JSON.parse(fs.readFileSync(root+file));
 }
 const current=read('g7-install.json');
 const history=fs.existsSync(root+'g7-upgrade-history.json')?read('g7-upgrade-history.json'):[];
 if(!Array.isArray(history)||history.length>32)throw Error();
 const interrupted=(fs.existsSync(root+'g7-runtime-hold.json')||fs.existsSync(root+'g7-upgrade.lock'))
   &&fs.existsSync(root+'g7-upgrade-journal.json')?read('g7-upgrade-journal.json'):null;
 process.stdout.write(JSON.stringify({current,last:history.at(-1),interrupted}));
}"""
    result = runner(["docker", "run", "--rm", "--pull", "never", "--network", "none", "--read-only",
                     "--mount", "type=volume,source=" + volume + ",target=/data,readonly,volume-nocopy",
                     "--entrypoint", "node", image, "-e", script])
    data = json.loads(result.stdout)
    current, last = data.get("current"), data.get("last")
    if data.get("interrupted"):
        # After the manifest commit the last COMPLETE entry can still be
        # older. Only the same installation's in-flight journal can bridge it.
        journal = data["interrupted"]
        if {**journal["target"], "installId": journal["installId"]} == current:
            last = journal
    if last:
        require((last is data.get("interrupted") or last["phase"] == "COMPLETE") and last["installId"] == current["installId"]
                == last["source"]["installId"] and {**last["target"], "installId": last["installId"]} == current
                and last["source"]["version"] != current["version"], "HISTORY_MISMATCH")
    return current, last and last["source"]


def image_reader(runner):
    cache = {}

    def inspect(ref):
        require(isinstance(ref, str) and re.fullmatch(r"[a-z0-9][a-z0-9./:_@-]+", ref), "IMAGE_UNAVAILABLE")
        if ref not in cache:
            result = json.loads(runner(["docker", "image", "inspect", ref]).stdout)
            require(len(result) == 1, "IMAGE_UNAVAILABLE")
            cache[ref] = result[0]
        return cache[ref]
    return inspect


def pinned(ref, pin, repo, inspect):
    # A digest in an approved reference is a manifest, never the config ID.
    require(repository(ref) == repo and repository(pin) == repo and
            re.fullmatch(r"[^@]+@" + SHA, pin), "DIGEST_REQUIRED")
    canonical = repo + "@" + pin.split("@")[1]
    image = inspect(ref)
    require(canonical in (image.get("RepoDigests") or []) and inspect(canonical)["Id"] == image["Id"]
            and ("@" not in ref or ref.split("@")[1] == pin.split("@")[1]), "DIGEST_MISMATCH")
    return image["Id"]


def offline_mode():
    return "LM_OFFLINE_STATE" in os.environ or "LM_OFFLINE_PINS" in os.environ


def check_offline_host():
    if offline_mode():
        try:
            from offline_bundle import daemon
            daemon()
        except Exception:
            raise Blocked("G7_DEPLOY_OFFLINE_HOST") from None


def release(identity, worker_ref, repo, pins, inspect, *, current=False):
    app, migrate = identity["appImage"], identity["migratorImage"]
    source = identity["sourceCommit"]
    if not source and re.fullmatch(r"0\.(5[6-9]|60)\.\d+", identity["version"]):
        source = inspect(app)["Config"]["Labels"]["org.opencontainers.image.revision"]
    inspect_pair(app, migrate, source, inspect)
    version = inspect(app)["Config"]["Labels"]["org.opencontainers.image.version"]
    require(version == identity.get("version", version), "INSTALL_MISMATCH")
    if offline_mode():
        try:
            from offline_bundle import g7, actual
            proof = g7(version, current)
        except Exception:
            raise Blocked("G7_DEPLOY_OFFLINE_PROOF") from None
        if proof:
            approval, stamp = proof
            roles = approval["roles"]
            require(source == approval["sourceCommit"] and app == roles["app"]["ref"]
                    and migrate == roles["migrator"]["ref"] and
                    (not worker_ref or worker_ref == roles[WORKER]["ref"]), "OFFLINE_IDENTITY")
            ids = {}
            for service, role in ROLES.items():
                row = roles[role]
                require(not pins.get(service) or pins[service] == repo + "@" + row["topDigest"],
                        "OFFLINE_PIN")
                try:
                    actual(row, inspect(row["ref"]))
                except Exception:
                    raise Blocked("G7_DEPLOY_OFFLINE_IMAGE") from None
                ids[service] = row["imageId"]
            require(len(set(ids.values())) == 3, "IMAGE_MISMATCH")
            return dict(version=version, source=source, ids=ids, app=app, migrate=migrate,
                        worker=roles[WORKER]["ref"], offline=stamp,
                        chains=approval["compatibility"]["registryChain"])
    ids = {s: pinned(ref, ref if "@" in ref else pins.get(s, ""), repo, inspect)
           for s, ref in (("app", app), ("migrate", migrate))}
    if worker_ref:
        image = inspect(worker_ref)
        labels = image["Config"]["Labels"]
        require(image["Os"] == "linux" and image["Architecture"] == "amd64"
                and re.fullmatch(SHA, image["Id"]) and labels["com.planner77.g7.image-role"] == WORKER
                and labels["org.opencontainers.image.source"] == "https://github.com/planner77/layoutManager"
                and labels["org.opencontainers.image.revision"] == source
                and labels["org.opencontainers.image.version"] == version
                and re.fullmatch(re.escape(repo) + r"(:v?" + re.escape(version) + "-cpu-worker)?@" + SHA,
                                 worker_ref), "WORKER_IMAGE_MISMATCH")
        ids[WORKER] = pinned(worker_ref, worker_ref, repo, inspect)
    require(len(set(ids.values())) == len(ids), "IMAGE_MISMATCH")
    return dict(version=version, source=source, ids=ids, app=app, migrate=migrate, worker=worker_ref)


def container_list(compose, declared, volume, runner):
    project = declared["name"]
    require(re.fullmatch(r"[a-z0-9][a-z0-9_-]*", project), "PROJECT_CONFLICT")

    def ids(argv):
        rows = runner(argv).stdout.splitlines()
        require(all(re.fullmatch(r"[0-9a-f]{12,64}", row) for row in rows), "CONTAINER_INVALID")
        return set(rows)

    ps = ["docker", "ps", "--all", "--quiet", "--no-trunc", "--filter"]
    attached = ids(ps + ["volume=" + volume])
    members = ids(ps + ["label=com.docker.compose.project=" + project])
    require(attached == members, "VOLUME_FOREIGN")
    found = {}
    for service in ROLES:
        matches = ids(compose + ["--profile", PROFILE, "ps", "--all", "--quiet", service])
        require(len(matches) <= 1, "REPLICA_CONFLICT")
        name = declared["services"][service].get("container_name") or f"{project}-{service}-1"
        if name:
            require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", name), "CONTAINER_NAME_CONFLICT")
            require(ids(ps + ["name=^/" + re.escape(name) + "$"]) == matches, "CONTAINER_NAME_CONFLICT")
        if matches:
            cid = matches.pop()
            require(cid in attached and cid not in found, "VOLUME_MISMATCH")
            found[cid] = service
    require(set(found) == attached, "VOLUME_FOREIGN")
    result = {}
    for cid, service in sorted(found.items()):
        rows = json.loads(runner(["docker", "container", "inspect", cid]).stdout)
        require(len(rows) == 1 and rows[0]["Id"] == cid, "CONTAINER_CHANGED")
        c = rows[0]
        labels = c["Config"]["Labels"]
        name = declared["services"][service].get("container_name") or f"{project}-{service}-1"
        require(labels["com.docker.compose.project"] == project and labels["com.docker.compose.service"] == service
                and labels.get("com.docker.compose.oneoff", "").lower() == "false"
                and labels.get("com.docker.compose.container-number") == "1"
                and (not name or c["Name"] == "/" + name), "VOLUME_FOREIGN")
        mounts = c["Mounts"]
        require(len(mounts) == 1 and mounts[0]["Destination"] == "/data" and mounts[0]["Type"] == "volume"
                and mounts[0]["Name"] == volume and mounts[0]["RW"] is True, "VOLUME_MISMATCH")
        state = c["State"]
        require(state["Status"] in ("running", "created", "exited")
                and state["Running"] is (state["Status"] == "running")
                and all(state[k] is False for k in ("Dead", "Restarting", "Paused"))
                and type(c["RestartCount"]) is int and state["StartedAt"] and state["FinishedAt"],
                "CONTAINER_STATE_UNKNOWN")
        if service == WORKER:
            host = c["HostConfig"]
            require(host["NetworkMode"] == "none" and host["ReadonlyRootfs"] is True
                    and host["Init"] is True and host["CapDrop"] == ["ALL"] and not host["CapAdd"]
                    and not host["Privileged"] and "no-new-privileges:true" in host["SecurityOpt"]
                    and c["Config"]["User"] in ("cad", "10001", "10001:10001")
                    and 0 < host["PidsLimit"] <= 64 and 0 < host["Memory"] <= 768 * 1024 ** 2
                    and 0 < host["NanoCpus"] <= 10**9
                    and host["RestartPolicy"] == {"Name": "on-failure", "MaximumRetryCount": 3},
                    "WORKER_ISOLATION")
        result[service] = c
    require(attached == ids(ps + ["volume=" + volume]) and members == ids(ps + [
        "label=com.docker.compose.project=" + project]), "CONTAINER_CHANGED")
    return result


def observe(compose, config, volume, runner, *, allow_empty_dirs=False):
    declared, active, enabled, mismatch = configuration(compose, config, runner)
    services = declared["services"]
    pins = declared.get("x-g7-approved", {})
    env = services["migrate"]["environment"]
    repo = repository(services["app"]["image"])
    inspect = image_reader(runner)
    target = release(dict(appImage=services["app"]["image"], migratorImage=services["migrate"]["image"],
                          sourceCommit=env["G7_RELEASE_SOURCE_COMMIT"]),
                     services[WORKER]["image"] if offline_mode() or (enabled and active) else None, repo,
                     pins.get("target", {}), inspect, current=True)
    name = declared["volumes"][services["migrate"]["volumes"][0]["source"]]["name"]
    if volume is not None:
        require(volume["Name"] == name and volume["Driver"] == "local" and not volume.get("Options"),
                "VOLUME_MISMATCH")
    containers = container_list(compose, declared, name, runner)
    installed, previous = installations(name, target["ids"]["migrate"], runner,
                                         allow_empty_dirs=allow_empty_dirs) if volume else (None, None)
    require(installed or not containers, "VOLUME_OCCUPIED")
    releases = {target["version"]: target}
    worker = containers.get(WORKER)
    old_pins = pins.get("previous", {})
    worker_version = None
    if worker:
        worker_version = inspect(worker["Image"])["Config"]["Labels"]["org.opencontainers.image.version"]
        if worker_version == target["version"] and not target["worker"]:
            target = releases[worker_version] = release(
                dict(appImage=target["app"], migratorImage=target["migrate"], sourceCommit=target["source"]),
                services[WORKER]["image"], repo, pins.get("target", {}), inspect, current=True)
    if installed:
        if installed["version"] == target["version"]:
            require(installed["appImage"] == target["app"] and installed["migratorImage"] == target["migrate"]
                    and installed["sourceCommit"] == target["source"], "INSTALL_MISMATCH")
        else:
            releases[installed["version"]] = release(installed, old_pins.get(WORKER) if
                worker_version == installed["version"] else None, repo, old_pins, inspect)

    inventory = {}
    for service, c in containers.items():
        image = inspect(c["Image"])
        version = image["Config"]["Labels"]["org.opencontainers.image.version"]
        running = c["State"]["Running"]
        if version not in releases and previous and version == previous["version"] and not running:
            # Crossing another edge would leave a container two releases behind.
            # Refuse before stop/DDL, while its release is still identifiable.
            require(installed["version"] == target["version"], "STALE_ATTACHMENT")
            releases[version] = release(previous, old_pins.get(WORKER) if worker_version == version else None,
                                        repo, old_pins, inspect)
        identity = releases.get(version)
        require(identity and identity["ids"].get(service) == image["Id"] == c["Image"], "IMAGE_MISMATCH")
        if running and service == "app":
            require(version == installed["version"], "APP_IMAGE_MISMATCH")
        runtime = dict(pair.split("=", 1) for pair in c["Config"]["Env"])
        expected = {**env, "G7_DEPLOY_APP_IMAGE": identity["app"],
                    "G7_DEPLOY_MIGRATOR_IMAGE": identity["migrate"], "G7_RELEASE_SOURCE_COMMIT": identity["source"]}
        require(all(runtime.get(k) == expected[k] for k in IDENTITY), "CONTAINER_IDENTITY")
        if service != "migrate" and running:
            mismatch |= any(runtime.get(k) != services[service]["environment"].get(k)
                            for k in (*FLAGS, "G7_RUNTIME_ORIGIN", "G7_RUNTIME_ALLOW_HTTP"))
        if service in ("app", WORKER):
            require(all(c["Config"].get(k) == image["Config"].get(k) for k in ("Cmd", "Entrypoint", "User")),
                    "ROLE_COMMAND_MISMATCH")
        else:
            require(c["Config"]["Entrypoint"] == services[service]["entrypoint"]
                    and c["Config"]["Cmd"] == services[service]["command"]
                    and c["Config"]["User"] == image["Config"]["User"], "ROLE_COMMAND_MISMATCH")
        state = c["State"]
        inventory[service] = dict(id=c["Id"], name=c["Name"], image=c["Image"], version=version,
            mounts=c["Mounts"], config=fingerprint(c["Config"]), status=state["Status"], running=running,
            restarts=c["RestartCount"], started=state["StartedAt"], finished=state["FinishedAt"])
    app = inventory.get("app", {})
    health = containers.get("app", {}).get("State", {}).get("Health", {}).get("Status", "UNKNOWN")
    require(health in ("healthy", "unhealthy", "starting", "UNKNOWN", "none"), "CONTAINER_STATE_UNKNOWN")
    busy = inventory.get(WORKER, {}).get("running", False)
    migrating = inventory.get("migrate", {}).get("running", False)
    noop = app.get("running") and installed["version"] == target["version"] == worker_version
    mismatch |= busy and not enabled
    blocked = "CONFIG_MISMATCH" if mismatch else "WRITER_RUNNING" if migrating or (busy and not noop) else None
    state = ("CONFIG_MISMATCH" if mismatch else "WRITER_RUNNING" if busy and not noop else
             "RUNNING" if busy else "STALE_STOPPED" if worker and previous and worker_version == previous["version"]
             else "DISABLED" if not enabled else "STOPPED" if worker else "MISSING")
    view = dict(desiredWorkerEnabled=enabled, workerProfileActive=active, workerState=state,
                workerContainerId=worker["Id"] if worker else None, workerImageId=worker["Image"] if worker else None,
                runningWorkerVersion=worker_version if busy else None, workerVersion=worker_version,
                targetWorkerImageId=target["ids"].get(WORKER), workerReplicaCount=int(bool(worker)),
                workerIdentityStatus="VERIFIED" if worker else "ABSENT", workerHealth="NOT_VERIFIED",
                writerState="WRITER_RUNNING" if busy or migrating else "APP_ONLY" if app.get("running") else "STOPPED")
    stamp = dict(config=fingerprint(declared), targetVersion=target["version"], active=active,
                 releases=releases, inventory=inventory,
                 installed=installed, previous=previous, volume=volume,
                 env=hashlib.sha256(Path(compose[3]).read_bytes()).hexdigest())
    return dict(target=target, stamp=stamp, view=view, blocked=blocked,
                app=dict(containerId=app.get("id"), imageId=app.get("image"), version=app.get("version"),
                         state=app.get("status", "absent"), health=health))


ENGINE_CODES = {
    "G7_UPGRADE_UNSUPPORTED_PATH",
    "G7_UPGRADE_UNSUPPORTED_MODE",
    "G7_UPGRADE_SCHEMA_INCOMPATIBLE",
    "G7_UPGRADE_PAIR_MISMATCH",
    "G7_UPGRADE_STORAGE_UNSAFE",
    "G7_UPGRADE_DATA_INTEGRITY",
    "G7_UPGRADE_DATA_CHANGED",
    "G7_UPGRADE_BACKUP_REQUIRED",
    "G7_UPGRADE_RESTORE_REQUIRED",
    "G7_UPGRADE_APPROVAL_REQUIRED",
    "G7_UPGRADE_MAINTENANCE_REQUIRED",
    "G7_UPGRADE_INSTALL_UNKNOWN",
    "G7_UPGRADE_MIGRATION_FAILED",
    "G7_UPGRADE_RESTORE_TARGET_INVALID",
    "G7_UPGRADE_BACKUP_INVALID",
    "G7_UPGRADE_SETUP_INCOMPLETE",
    "G7_AUTO_CONFIGURATION",
    "G7_AUTO_RELEASE_INVALID",
    "G7_AUTO_IMAGE_PAIR_INVALID",
    "G7_AUTO_STORAGE_INVALID",
    "G7_AUTO_STORAGE_UNSAFE",
    "G7_AUTO_FILE_UNSAFE",
    "G7_AUTO_INSTALL_INVALID",
    "G7_AUTO_RELEASE_MISMATCH",
    "G7_AUTO_NONEMPTY_VOLUME_USE_NEW_EMPTY_VOLUME",
    "G7_AUTO_SETUP_ALREADY_COMPLETE",
    "G7_AUTO_SETUP_EXPIRED",
    "G7_AUTO_SETUP_INCOMPLETE",
    "G7_GREENFIELD_SETUP_BLOCKED",
}


def safe_diagnostic(value):
    """Only explicit scalar fields and bounded, verified registry edge kinds cross stdout.

    The plan array must never be silently dropped: the host deployment frontend
    requires it to show the operator the actual registered upgrade chain.
    """
    if not isinstance(value, dict) or ("state" not in value and "code" not in value):
        return None
    safe_keys = {"state", "code", "stage", "retryable", "nextAction", "mode",
                 "backupId", "sourceVersion", "planId", "from", "to", "requiresApproval", "phase"}
    safe = {key: item for key, item in value.items() if key in safe_keys}
    if "steps" in value:
        steps = value["steps"]
        if (not isinstance(steps, list) or len(steps) > 64
                or any(type(step) is not str or step not in ("COMPATIBLE", "MIGRATION")
                       for step in steps)):
            raise Blocked("G7_UPGRADE_HOST_OUTPUT_INVALID")
        safe["steps"] = steps.copy()
    patterns = {"planId": r"[0-9a-f]{64}", "planHash": r"[0-9a-f]{64}", "backupId": r"[0-9a-f-]{36}",
                "from": VERSION, "to": VERSION, "sourceVersion": VERSION, "targetVersion": VERSION}
    patterns.update(state=r"G7_GREENFIELD_READY|BLOCKED|FRESH_INSTALL|RESTART_SAME_RELEASE|UPGRADE_COMPATIBLE|UPGRADE_MIGRATION_REQUIRED|RESTORE_REQUIRED|RESTORED_ISOLATED",
                    code=r"G7_[A-Z0-9_]{1,80}", stage=r"auto|plan|status|apply|restore|preflight|arguments",
                    mode=r"RESTART|UPGRADE|NEW_INSTALL",
                    phase=r"LOCKED|BACKED_UP|MIGRATED|POSTCHECKED|COMPLETE|RESTORE_REQUIRED|FAILED_PREWRITE",
                    nextAction=r"VERIFY_RECOVERY_SET_AND_RESTORE_ISOLATED|CHECK_BACKUP_PREREQUISITES|REVIEW_PLAN_AND_APPROVE|STOP_APP_AND_VERIFY_IMAGE_PAIR|RUN_PREFLIGHT")
    for key, item in safe.items():
        if key == "steps" or key == "backupId" and item is None:
            continue
        if key in ("retryable", "requiresApproval"):
            valid = type(item) is bool
        elif key == "code":
            valid = isinstance(item, str) and item in ENGINE_CODES
        elif key in ("from", "planId") and value.get("state") == "FRESH_INSTALL":
            valid = item == ""
        else:
            valid = isinstance(item, str) and re.fullmatch(patterns[key], item)
        if not valid:
            raise Blocked("G7_UPGRADE_HOST_OUTPUT_INVALID")
    return safe


def check_offline_plan(plan, before):
    require(plan and plan.get("to") == before["targetVersion"], "OFFLINE_CHAIN")
    if before["installed"] is None:
        require(plan.get("state") == "FRESH_INSTALL" and plan.get("from") == ""
                and plan.get("planId") == "" and plan.get("steps") == []
                and plan.get("requiresApproval") is False, "OFFLINE_CHAIN")
        return
    target = before["releases"][before["targetVersion"]]
    source = before["installed"]["version"]
    require(plan.get("from") == source and source in target["chains"]
            and plan.get("steps") == target["chains"][source]
            and re.fullmatch(r"[a-f0-9]{64}", plan.get("planId", "")), "OFFLINE_CHAIN")


def main(args=None, effects=None):
    if effects is None:
        effects = {}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("env_file", type=Path)
    parser.add_argument("action", choices=("preflight", "plan", "auto", "apply", "status", "restore"))
    parser.add_argument("--approve-plan")
    parser.add_argument("--expected-inventory")
    parser.add_argument("--expected-engine")
    parser.add_argument("--backup")
    parser.add_argument("--restore-volume")
    parser.add_argument("--project-name")
    options = parser.parse_args(args)
    if options.project_name and not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", options.project_name):
        raise Blocked("G7_UPGRADE_PROJECT_INVALID")
    if options.action == "apply" and not re.fullmatch(r"[a-f0-9]{64}", options.approve_plan or ""):
        raise Blocked("G7_UPGRADE_APPROVAL_REQUIRED")
    if options.action == "restore" and (not re.fullmatch(r"[a-f0-9-]{36}", options.backup or "")
            or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}", options.restore_volume or "")):
        raise Blocked("G7_UPGRADE_RESTORE_TARGET_REQUIRED")
    check_offline_host()
    project = Path(__file__).resolve().parents[2]
    compose = ["docker", "compose", "--env-file", str(options.env_file.resolve()),
               "-f", str(project / "src/docker-compose.yml")]
    if options.project_name:
        compose += ["--project-name", options.project_name]
    # config may contain private operational settings; retain it in memory only.
    config = json.loads(run(compose + ["config", "--format", "json"]).stdout)
    services = config["services"]
    migrate = services["migrate"]
    env = migrate["environment"]
    if (env.get("CAD_STORAGE_BACKEND") != "local"
            or env.get("G7_GREENFIELD_AUTOMATED") != "true"
            or env.get("G7_GREENFIELD_MODE") != "true"):
        raise Blocked("G7_UPGRADE_UNSUPPORTED_PATH")
    app_ref, migrator_ref = services["app"]["image"], migrate["image"]
    if env.get("G7_DEPLOY_APP_IMAGE") != app_ref or env.get("G7_DEPLOY_MIGRATOR_IMAGE") != migrator_ref:
        raise Blocked("G7_UPGRADE_PAIR_MISMATCH")
    def inspect(ref):
        return json.loads(run(["docker", "image", "inspect", ref]).stdout)[0]
    app_id, migrator_id = inspect_pair(app_ref, migrator_ref, env.get("G7_RELEASE_SOURCE_COMMIT", ""), inspect)
    mounts = migrate.get("volumes", [])
    if len(mounts) != 1 or mounts[0].get("type") != "volume" or mounts[0].get("target") != "/data":
        raise Blocked("G7_UPGRADE_VOLUME_MISMATCH")
    source_volume = config["volumes"][mounts[0]["source"]]["name"]
    # Existing installs only. Never implicitly create a misspelled source volume.
    def snapshot():
        actual = json.loads(run(compose + ["config", "--format", "json"]).stdout)
        require(actual == config, "STALE_PLAN")
        volume = json.loads(run(["docker", "volume", "inspect", source_volume]).stdout)[0]
        if offline_mode() and options.action == "plan":
            observation = observe(compose, actual, volume, run, allow_empty_dirs=True)
        else:
            observation = observe(compose, actual, volume, run)
        require(observation["target"]["ids"]["app"] == app_id and
                observation["target"]["ids"]["migrate"] == migrator_id, "IMAGE_CHANGED")
        if mutating and observation["view"]["writerState"] == "WRITER_RUNNING":
            raise Blocked("G7_DEPLOY_WRITER_RUNNING")
        require(not mutating or not observation["blocked"], "CONFIG_MISMATCH")
        return observation["stamp"]

    # Always verify the source before a Docker mount. Never create it on a typo.
    mutating = options.action in ("auto", "apply", "restore")
    if mutating:
        if options.action == "restore":
            existing = run(["docker", "volume", "ls", "--format", "{{.Name}}", "--filter",
                            "name=" + options.restore_volume]).stdout.splitlines()
            if options.restore_volume == source_volume or options.restore_volume in existing:
                raise Blocked("G7_UPGRADE_RESTORE_TARGET_NOT_EMPTY")
        before = snapshot()
        require(before["installed"], "VOLUME_OCCUPIED")
        if offline_mode() and options.action != "restore":
            require(options.expected_inventory and options.expected_engine, "OFFLINE_PLAN_REQUIRED")
        if options.expected_inventory:
            require(fingerprint(before) == options.expected_inventory, "STALE_PLAN")
    elif offline_mode():
        before = snapshot()
    else:
        run(["docker", "volume", "inspect", source_volume])
    command = ["docker", "run", "--rm", "--network", "none", "--pull", "never",
               "--mount", "type=volume,source=" + source_volume + ",target=/data"
               + (",readonly,volume-nocopy" if options.action in ("restore", "preflight", "plan", "status") else "")]
    allowed_env = {"G7_GREENFIELD_MODE", "G7_GREENFIELD_AUTOMATED", "DATABASE_URL", "CAD_STORAGE_PATH",
                   "CAD_STORAGE_BACKEND", "G7_DEPLOY_APP_IMAGE", "G7_DEPLOY_MIGRATOR_IMAGE",
                   "G7_RELEASE_SOURCE_COMMIT", "G7_AUTH_ENABLED", "G7_CAD_WRITE_CUTOVER_ENABLED"}
    for key, value in env.items():
        if key in allowed_env:
            command += ["--env", key + "=" + str(value)]
    command += ["--env", "G7_UPGRADE_PAIR_VERIFIED=true"]
    if mutating:
        if options.action != "restore":
            readonly = command.copy()
            readonly[readonly.index("--mount")+1] += ",readonly,volume-nocopy"
            readonly += ["--entrypoint", "node", migrator_id, "--import", "tsx", "scripts/g7-greenfield.ts", "plan"]
            plan = safe_diagnostic(json.loads(run(readonly).stdout))
            require(plan and plan["from"] == before["installed"]["version"]
                    and plan["to"] == before["targetVersion"]
                    and re.fullmatch(r"[a-f0-9]{64}", plan["planId"]), "UPGRADE_CHAIN_INVALID")
            if offline_mode():
                require(plan["steps"] == before["releases"][plan["to"]]["chains"].get(plan["from"]),
                        "OFFLINE_CHAIN")
            if options.expected_engine:
                require(options.expected_engine == plan["planId"], "STALE_PLAN")
            if (options.action == "apply" and options.approve_plan != plan["planId"] or
                    options.action == "auto" and plan["state"] == "UPGRADE_MIGRATION_REQUIRED"):
                raise Blocked("G7_UPGRADE_APPROVAL_REQUIRED")
        require(before == snapshot(), "STALE_PLAN")
        effects["appStop"] = "REQUESTED_UNCONFIRMED"
        run(compose + ["stop", "app"])
        running = run(["docker", "ps", "--quiet", "--filter", "volume=" + source_volume]).stdout.strip()
        if running:
            raise Blocked("G7_UPGRADE_WRITER_NOT_STOPPED")
        after = snapshot()
        require(not after["inventory"].get("app", {}).get("running"), "WRITER_RUNNING")
        effects["appStop"] = "OBSERVED_STOPPED_OR_ABSENT"
        app = before["inventory"].get("app")
        if app and app["running"]:
            stopped = after["inventory"].get("app")
            require(stopped and stopped["status"] == "exited", "STALE_PLAN")
            app.update(running=False, status="exited", finished=stopped["finished"])
        require(before == after, "STALE_PLAN")
        if options.action != "restore":
            # A final App transaction during shutdown invalidates even a
            # COMPATIBLE approval. Re-read the engine's logical DB/CAD digest.
            require(safe_diagnostic(json.loads(run(readonly).stdout)) == plan, "STALE_PLAN")
        command += ["--env", "G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER"]
    # An immutable local IMAGE ID prevents tag retargeting after inspection.
    cli = [options.action]
    if options.action == "apply":
        cli += ["--approve-plan", options.approve_plan]
    if options.action == "restore":
        target_volume = options.restore_volume
        existing = run(["docker", "volume", "ls", "--format", "{{.Name}}", "--filter", "name=" + target_volume]).stdout.splitlines()
        if target_volume == source_volume or target_volume in existing:
            raise Blocked("G7_UPGRADE_RESTORE_TARGET_NOT_EMPTY")
        nonce = secrets.token_hex(16)
        label = "com.planner77.g7.restore-owner"
        effects["restoreVolume"] = "CREATE_REQUESTED"
        run(["docker", "volume", "create", "--label", label + "=" + nonce, target_volume])
        created = json.loads(run(["docker", "volume", "inspect", target_volume]).stdout)[0]
        if (created.get("Labels") or {}).get(label) != nonce:
            raise Blocked("G7_UPGRADE_RESTORE_TARGET_NOT_EMPTY")
        effects["restoreVolume"] = "CREATED_OWNER_VERIFIED"
        run(["docker", "run", "--rm", "--network", "none", "--pull", "never", "--user", "0",
             "--mount", "type=volume,source=" + target_volume + ",target=/restore",
             "--entrypoint", "sh", migrator_id, "-c",
             "test -z \"$(ls -A /restore)\" && mkdir /restore/db /restore/cad && chown 10001:10001 /restore /restore/db /restore/cad && chmod 700 /restore /restore/db /restore/cad"])
        command += ["--mount", "type=volume,source=" + target_volume + ",target=/restore"]
        cli += ["--backup", options.backup, "--target-db-dir", "/restore/db",
                "--target-cad-dir", "/restore/cad", "--ack-empty-target"]
    command += ["--entrypoint", "node", migrator_id, "--import", "tsx", "scripts/g7-greenfield.ts"] + cli
    if mutating:
        # Restore preparation can take time. Recheck writer zero immediately
        # before launching the immutable migrator, including non-Compose writers.
        if run(["docker", "ps", "--quiet", "--filter", "volume=" + source_volume]).stdout.strip():
            raise Blocked("G7_UPGRADE_WRITER_NOT_STOPPED")
        if offline_mode():
            require(snapshot() == after, "STALE_PLAN")
        effects["maintenance"] = "REQUESTED_RECHECK_REQUIRED"
    result = run(command, allow_failure=True)
    if options.action == "plan" and offline_mode() and result.returncode == 0:
        plan = safe_diagnostic(json.loads(result.stdout))
        check_offline_plan(plan, before)
    if mutating and result.returncode == 0:
        final = snapshot()
        require(all(final[k] == after[k] for k in ("inventory", "config", "env", "volume", "targetVersion")),
                "POSTCHECK_FAILED")
        if options.action == "restore":
            require(final == after, "POSTCHECK_FAILED")
        else:
            require(final["installed"]["version"] == after["targetVersion"], "POSTCHECK_FAILED")
        if run(["docker", "ps", "--quiet", "--filter", "volume=" + source_volume]).stdout.strip():
            raise Blocked("G7_UPGRADE_WRITER_NOT_STOPPED")
    # The CLI contract emits only safe structured diagnostics. Do not forward a
    # Docker/native stack trace if the process fails before reaching that CLI.
    for stream, destination in ((result.stdout, sys.stdout), (result.stderr, sys.stderr)):
        for line in stream.splitlines():
            try:
                value = json.loads(line)
                safe = safe_diagnostic(value)
                if safe is not None:
                    destination.write(json.dumps(safe, separators=(",", ":")) + "\n")
            except ValueError:
                pass
    if result.returncode:
        raise Blocked("G7_UPGRADE_MIGRATOR_FAILED_APP_STOPPED")
    if mutating:
        print(json.dumps({"state": "G7_UPGRADE_HOST_COMPLETE_APP_STOPPED", "verifiedAppImageId": app_id,
                          "nextAction": "Keep writers stopped. Verify recovery or obtain a separate start plan and approval."}))
    return 0


if __name__ == "__main__":
    effects = {}
    try:
        sys.exit(main(effects=effects))
    except (Blocked, OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as error:
        code = str(error) if isinstance(error, Blocked) else "G7_UPGRADE_HOST_BLOCKED"
        print(json.dumps({"code": code, "stage": "HOST", "retryable": False, "observedEffects": effects,
                          "nextAction": "Keep App stopped; inspect the documented preflight/restore procedure."}), file=sys.stderr)
        sys.exit(1)

"""#287 real Compose rehearsal, with only nonce-owned resources and loopback pins."""
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import uuid

import smoke_greenfield_runtime as smoke
from smoke_greenfield_upgrade import wait_health
from verify_local_docker import ROOT

REGISTRY = "registry@sha256:a3d8aaa63ed8681a604f1dea0aa03f100d5895b6a58ace528858a7b332415373"
BASES = ("347ff0acfa572de8daba9939b0543a34b6aacd80", "0261044a444bc1cf51e85f3e0be1be190fee33ae")
ROLES = {"runtime": "app", "migrator": "migrator", "cpu-worker": "cpu-worker"}
LABEL = "com.planner77.verify287"


def check(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def call(*argv, fail=False, cwd=ROOT):
    p = subprocess.run(argv, cwd=cwd, text=True, capture_output=True, timeout=900)
    check((p.returncode != 0) == fail, "unexpected exit " + Path(argv[0]).name + " " + Path(argv[1]).name)
    return p.stdout.strip()


def inspect(kind, name):
    return json.loads(call("docker", kind, "inspect", name))[0]


def owned(kind, name, nonce):
    data = inspect(kind, name)
    check(data.get("Config", data)["Labels"].get(LABEL) == nonce, "ownership mismatch")
    return data


@contextmanager
def registry(nonce):
    # No GHCR or release credentials. The registry is temporary, private to
    # loopback and discarded with its anonymous storage on exit.
    cid = call("docker", "run", "-d", "--label", LABEL+"="+nonce, "--publish", "127.0.0.1::5000", REGISTRY)
    try:
        owned("container", cid, nonce)
        addr = call("docker", "port", cid, "5000")
        check(re.fullmatch(r"127\.0\.0\.1:\d+", addr), "registry not on loopback")
        yield addr + "/" + nonce
    finally:
        owned("container", cid, nonce)
        call("docker", "rm", "-fv", cid)


def images(tmp, run_id, nonce, repo, aliases):
    from release_local import extract_source
    builds = []
    for source in BASES:
        dest = tmp / source
        archive = tmp / (source + ".tar")
        call("git", "archive", "--format=tar", "-o", str(archive), source)
        extract_source(archive, dest)
        version = json.loads((dest / "src/package.json").read_text())["version"]
        for stage, role in ROLES.items():
            if source == BASES[1] and stage == "cpu-worker":
                continue
            tag = nonce + ":" + source[:7] + "-" + role
            call("docker", "build", "--platform", "linux/amd64", "--target", stage,
                 "--label", "org.opencontainers.image.source=https://github.com/planner77/layoutManager",
                 "--label", "org.opencontainers.image.revision=" + source,
                 "--label", "org.opencontainers.image.version=" + version,
                 "-f", "src/Dockerfile", "-t", tag, ".", cwd=dest)
            aliases[tag] = inspect("image", tag)["Id"]
            builds.append((source, role, aliases[tag]))
    head = call("git", "rev-parse", "HEAD")
    for role in ROLES.values():
        tag = "cad-layout-viewer:vl-" + run_id.lower() + "-" + ("worker" if role == "cpu-worker" else role)
        image = inspect("image", tag)
        labels = image["Config"]["Labels"]
        check(labels["org.opencontainers.image.revision"] == head and labels["com.planner77.g7.image-role"] == role
              and labels["com.planner77.local.source-fingerprint"] == os.environ["VERIFY_LOCAL_SOURCE_FINGERPRINT"],
              "current run image drift")
        builds.append((head, role, image["Id"]))

    def pin(item):
        source, role, image_id = item
        alias = repo + ":" + source[:7] + "-" + role
        call("docker", "tag", image_id, alias)
        aliases[alias] = image_id
        call("docker", "push", alias)
        refs = [d for d in inspect("image", alias)["RepoDigests"] if d.startswith(repo + "@")]
        check(len(refs) == 1 and inspect("image", refs[0])["Id"] == image_id, "local registry mapping")
        return source, role, refs[0]
    result = {}
    with ThreadPoolExecutor(max_workers=4) as pool:
        for source, role, ref in pool.map(pin, builds):
            result.setdefault(source, {"source": source})[role] = ref
    return result


def rehearse(tmp, old, new, migration):
    nonce = "g7qa" + uuid.uuid4().hex[:16]
    app, worker, volume = nonce + "-app", nonce + "-cpu-worker-1", nonce + "-data"
    networks = [nonce+"-network", nonce+"_default"]
    for kind, names in (("container", [app, worker, nonce+"-migrate-1"]), ("network", networks), ("volume", [volume])):
        for name in names:
            check(not call("docker", kind, "ls", "-aq" if kind == "container" else "-q",
                           "--filter", "name=^/?" + name + "$"), "existing fixture resource")
    scripts = tmp / nonce / "src/scripts"
    scripts.mkdir(parents=True)
    for filename in ("g7-deploy.py", "g7-upgrade.py"):
        original = ROOT / "src/scripts" / filename
        copy = scripts / filename
        shutil.copyfile(original, copy)
        check(hashlib.sha256(original.read_bytes()).digest() == hashlib.sha256(copy.read_bytes()).digest(),
              "copied helper drift")
    compose = scripts.parent / "docker-compose.yml"
    text = (ROOT / "src/docker-compose.yml").read_text().replace("cad-layout-viewer", nonce)
    label = '    labels: {"' + LABEL + '": "' + nonce + '"}\n'
    for service in ("app", "migrate", "cpu-worker"):
        text = text.replace("\n  " + service + ":\n", "\n  " + service + ":\n" + label)
    text = text.replace("\nnetworks:\n", "\nnetworks:\n  default:\n"+label).replace("    driver: bridge", label+"    driver: bridge")
    text = text.replace("    # Deliberately", label+"    # Deliberately").replace("0.0.0.0", "127.0.0.1")
    compose.write_text(text)
    env = scripts.parent / "synthetic.env"
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    origin = "http://127.0.0.1:" + str(port)
    cli = [sys.executable, str(scripts/"g7-deploy.py"), str(env)]
    helper = [sys.executable, str(scripts/"g7-upgrade.py"), str(env)]
    dc = ["docker", "compose", "--env-file", str(env), "-f", str(compose)]

    def configure(refs, enabled, profile):
        values = dict(CAD_DATA_VOLUME_NAME=volume, GHCR_IMAGE=refs["app"], GHCR_MIGRATION_IMAGE=refs["migrator"],
                      GHCR_CPU_WORKER_IMAGE=refs.get("cpu-worker", ""), G7_RELEASE_SOURCE_COMMIT=refs["source"],
                      G7_PREVIOUS_WORKER_PIN=old.get("cpu-worker", ""), G7_RUNTIME_ORIGIN=origin, CAD_HOST_PORT=port,
                      COMPOSE_PROFILES="scene-cpu-worker" if profile else "",
                      SCENE_AUTO_BUILD_ENABLED=str(enabled).lower(), SCENE_CPU_WORKER_ENABLED=str(enabled).lower())
        env.write_text("".join(f"{k}={v}\n" for k, v in values.items()))
        config = json.loads(call(*dc, "--profile", "scene-cpu-worker", "config", "--format", "json"))
        check(config["name"] == nonce and config["services"]["app"]["container_name"] == app
              and {n["name"] for n in config["networks"].values()} == set(networks)
              and [v["name"] for v in config["volumes"].values()] == [volume]
              and config["services"]["app"]["ports"][0]["host_ip"] == "127.0.0.1", "namespace drift")

    def deploy(action, expected, *args, fail=False):
        cmd = [*cli, action, "--json", *args]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        value = json.loads(result.stdout)
        check((result.returncode != 0) == fail and value.get("code", value["state"]) == expected,
              action + " expected " + expected + " got " + str(value.get("code", value["state"])))
        return value

    def app_identity():
        row = owned("container", app, nonce)
        return row["Id"], row["State"]["Running"], row["State"]["StartedAt"]

    def blocked_helpers(code):
        dest = nonce+"-never-create"
        for args in (["auto"], ["apply", "--approve-plan", "a"*64],
                     ["restore", "--backup", str(uuid.uuid4()), "--restore-volume", dest]):
            result = subprocess.run([*helper, *args], text=True, capture_output=True, timeout=120)
            diagnostic = json.loads(result.stderr.splitlines()[-1])
            check(result.returncode == 1 and diagnostic["code"] == code and not diagnostic["observedEffects"],
                  "wrong direct helper block")
        check(not call("docker", "volume", "ls", "-q", "--filter", "name=^"+dest+"$"), "unexpected restore")

    def data(source=volume):
        script = """const fs=require('fs'),hash=require('crypto').createHash('sha256');
const db=new (require('better-sqlite3'))('/data/db/cad.sqlite',{readonly:true,fileMustExist:true});
if(db.pragma('integrity_check',{simple:true})!=='ok'||db.pragma('foreign_key_check').length)throw Error();
for(const t of ['CadFileVersion','SceneBuildJob','SceneAsset','CurrentScene','UserRoleGrant','UserSiteGrant']){
 const rows=db.prepare('SELECT * FROM "' + t + '"').all().map(row=>JSON.stringify(row)).sort();
 hash.update(t).update(JSON.stringify(rows));}
hash.update(JSON.parse(fs.readFileSync('/data/db/g7-install.json')).installId);
function walk(p){for(const n of fs.readdirSync(p).sort()){const f=p+'/'+n;
if(fs.lstatSync(f).isDirectory())walk(f);else hash.update(f).update(fs.readFileSync(f));}}
walk('/data/cad');console.log(hash.digest('hex'));"""
        return call("docker", "run", "--rm", "--network", "none", "--pull", "never", "--mount",
                    "type=volume,source="+source+",target=/data,readonly,volume-nocopy", "--entrypoint",
                    "node", new["migrator"], "-e", script)

    try:
        enabled = not migration
        configure(old, enabled, enabled)
        plan = deploy("plan", "FRESH_INSTALL")
        check(plan["workerState"] == ("MISSING" if enabled else "DISABLED") and plan["volumeState"] == "ABSENT",
              "initial profile")
        deploy("execute", "FRESH_INSTALLED", "--approve-plan", plan["planId"])
        owned("volume", volume, nonce)
        for name in networks:
            owned("network", name, nonce)
        app_identity()
        wait_health(origin)
        os.environ["G7_CI_FIRST_SETUP_CODE"] = call("docker", "exec", app, "cat", "/data/db/first-admin.code")
        try:
            # Same approved millimetre LINE as the real Worker OCI proof.
            smoke.DXF = b"0\nSECTION\n2\nHEADER\n9\n$INSUNITS\n70\n4\n0\nENDSEC\n0\nSECTION\n2\nENTITIES\n" \
                        b"0\nLINE\n5\nA1\n8\n0\n10\n0\n20\n0\n11\n10\n21\n20\n0\nENDSEC\n0\nEOF\n"
            smoke.create(origin, scripts/"synthetic.json")
        finally:
            del os.environ["G7_CI_FIRST_SETUP_CODE"]
        baseline = data()
        call(*dc, "stop", "app")
        same = "RESTART_SAME_RELEASE"
        plan = deploy("plan", same, "--operation", "start")
        deploy("start", "STARTED_VERIFIED_IMAGE", "--approve-plan", plan["planId"])
        wait_health(origin)
        initial = app_identity()
        if enabled:
            configure(old, True, False)
            deploy("status", "G7_DEPLOY_CONFIG_MISMATCH", fail=True)
            configure(old, True, True)
            check(deploy("status", same)["workerState"] == "MISSING", "implicit worker creation")
            call(*dc, "up", "-d", "--no-deps", "--pull", "never", "--no-build", "cpu-worker")
            owned("container", worker, nonce)
            probe = """const db=new (require('better-sqlite3'))('/data/db/cad.sqlite',{readonly:true,fileMustExist:true});
console.log(db.prepare(`SELECT count(*) n FROM SceneBuildJob j JOIN CurrentScene c ON j.version_id=c.version_id
 JOIN SceneAsset a ON a.id=c.asset_id JOIN CadFileVersion v ON v.id=j.version_id
 WHERE j.status='READY' AND j.attempt=1 AND c.revision=0 AND a.source_sha256=v.sha256
 AND j.source_sha256=v.sha256`).get().n);"""
            for _ in range(60):
                if call("docker", "exec", app, "node", "-e", probe) == "1":
                    break
                time.sleep(1)
            else:
                raise RuntimeError("Worker did not publish READY")
            baseline = data()
            print("TC-287 real approved DXF READY attempt 1 revision 0", flush=True)
            plan = deploy("plan", same)
            check(plan["workerState"] == "RUNNING", "active worker")
            deploy("execute", "NOOP_ALREADY_RUNNING", "--approve-plan", plan["planId"])
            call(*dc, "restart", "cpu-worker")
            deploy("execute", "G7_DEPLOY_STALE_PLAN", "--approve-plan", plan["planId"], fail=True)
            configure(new, True, True)
            deploy("plan", "G7_DEPLOY_WRITER_RUNNING", fail=True)
            blocked_helpers("G7_DEPLOY_WRITER_RUNNING")
            check(app_identity() == initial, "stopped App before worker")
            call(*dc, "stop", "cpu-worker")
        configure(new, enabled, enabled)
        decision = "UPGRADE_MIGRATION_REQUIRED" if migration else "UPGRADE_COMPATIBLE"
        plan = deploy("plan", decision)
        check(plan["workerState"] == ("DISABLED" if migration else "STOPPED")
              and ("MIGRATION" in plan["registryChain"]) == migration, "worker or chain")
        if migration:
            call(*helper, "apply", "--approve-plan", "0"*64, fail=True)
        else:
            configure(old, enabled, enabled)
            deploy("execute", "G7_DEPLOY_STALE_PLAN", "--approve-plan", plan["planId"], fail=True)
            configure(new, enabled, enabled)
        unknown = call("docker", "run", "-d", "--network", "none", "--label", LABEL+"="+nonce,
                       "--mount", "type=volume,source="+volume+",target=/data,volume-nocopy",
                       "--entrypoint", "sleep", old["app"], "180")
        try:
            deploy("plan", "G7_DEPLOY_VOLUME_FOREIGN", fail=True)
            blocked_helpers("G7_DEPLOY_VOLUME_FOREIGN")
            check(initial == app_identity(), "unknown writer stopped app")
        finally:
            owned("container", unknown, nonce)
            call("docker", "rm", "-f", unknown)
        check(data() == baseline, "negative path changed data")
        deploy("execute", "UPGRADED_APP_STOPPED", "--approve-plan", plan["planId"])
        check(not app_identity()[1] and data() == baseline, "stop or data preservation")
        start = deploy("plan", same, "--operation", "start")
        check(start["workerState"] == ("DISABLED" if migration else "STALE_STOPPED"), "post upgrade worker")
        deploy("start", "STARTED_VERIFIED_IMAGE", "--approve-plan", start["planId"])
        wait_health(origin)
        check(data() == baseline and app_identity()[1], "separate start")
        call(*dc, "stop", "app")
        call("docker", "run", "--rm", "--network", "none", "--mount", "type=volume,source="+volume+",target=/data",
             "--entrypoint", "node", new["migrator"], "-e",
             "require('fs').writeFileSync('/data/db/g7-upgrade.lock','synthetic',{flag:'wx',mode:384})")
        deploy("status", "RESTORE_REQUIRED")
        deploy("plan", "G7_DEPLOY_RESTORE_REQUIRED", fail=True)
        backup = call("docker", "run", "--rm", "--network", "none", "--mount",
                      "type=volume,source="+volume+",target=/data,readonly,volume-nocopy", "--entrypoint",
                      "node", new["migrator"], "-p", "require('/data/db/g7-upgrade-journal.json').backupId")
        restored = nonce+"-restore"
        check(not call("docker", "volume", "ls", "-q", "--filter", "name=^"+restored+"$"), "restore collision")
        receipt = call(*helper, "restore", "--backup", backup, "--restore-volume", restored)
        check(json.loads(receipt.splitlines()[0])["state"] == "RESTORED_ISOLATED", "restore result")
        owner = inspect("volume", restored)["Labels"]["com.planner77.g7.restore-owner"]
        check(re.fullmatch(r"[0-9a-f]{32}", owner), "restore ownership")
        try:
            check(data(restored) == data() == baseline and not app_identity()[1], "isolated backup mismatch")
        finally:
            check(inspect("volume", restored)["Labels"]["com.planner77.g7.restore-owner"] == owner,
                  "restore ownership drift")
            call("docker", "volume", "rm", restored)
        print("TC-287 Compose", decision, plan["installedVersion"], plan["targetVersion"],
              plan["registryChain"], start["workerState"], "integrity/FK/CAD, HOLD and RESTORED_ISOLATED PASS", flush=True)
    finally:
        for cid in call("docker", "ps", "-aq", "--filter", "label="+LABEL+"="+nonce).splitlines():
            owned("container", cid, nonce)
            call("docker", "rm", "-f", cid)
        for kind in ("network", "volume"):
            for name in call("docker", kind, "ls", "-q", "--filter", "label="+LABEL+"="+nonce).splitlines():
                owned(kind, name, nonce)
                call("docker", kind, "rm", name)


def main():
    run_id = os.environ["VERIFY_LOCAL_RUN_ID"]
    check(re.fullmatch(r"issue-[0-9]+-[a-zA-Z0-9-]+", run_id) and __debug__, "verify run required")
    for key in list(os.environ):
        if key.startswith(("COMPOSE_", "GHCR_", "CAD_", "G7_", "SCENE_")):
            del os.environ[key]
    nonce = "qa287" + uuid.uuid4().hex
    aliases = {}
    with tempfile.TemporaryDirectory() as tmp:
        try:
            with registry(nonce) as repo:
                refs = images(Path(tmp), run_id, nonce, repo, aliases)
            candidate = refs[call("git", "rev-parse", "HEAD")]
            with ProcessPoolExecutor(max_workers=2) as pool:
                jobs = [pool.submit(rehearse, Path(tmp), refs[source], candidate, source == BASES[1])
                        for source in BASES]
                for job in jobs:
                    job.result()
        finally:
            for tag, image in aliases.items():
                check(inspect("image", tag)["Id"] == image, "local alias drift")
                call("docker", "image", "rm", tag)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        # Never forward raw Docker errors, setup data or fixture diagnostics.
        import traceback
        print("G7 rehearsal blocked", type(exc).__name__,
              str(exc) if type(exc) is RuntimeError else "",
              [entry.lineno for entry in traceback.extract_tb(exc.__traceback__)], file=sys.stderr)
        raise SystemExit(1)

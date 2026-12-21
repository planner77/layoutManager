"""Disposable receiver. No host socket, host mounts, repository, registry or uplink."""

import io
import json
import os
import re
import shutil
import subprocess
import tarfile
import tempfile
import time
import uuid
from contextlib import contextmanager
from pathlib import Path


def call(*args, **kw):
    return subprocess.check_output(["docker", *args], timeout=900, **kw).decode().strip()


def receiver_image(tmp, nonce):
    # Copy installed system binaries only. No host /etc, credentials or home.
    paths = set(
        "/usr/bin/" + n
        for n in "docker dockerd containerd containerd-shim-runc-v2 runc docker-proxy python3.12 dash mount umount unpigz".split()
    )
    paths.add("/usr/libexec/docker/docker-init")
    paths.add("/usr/libexec/docker/cli-plugins/docker-compose")
    libs = subprocess.run(
        ["ldd", *sorted(paths), *Path("/usr/lib/python3.12/lib-dynload").glob("*.so")],
        capture_output=True,
        text=True,
        timeout=30,
    ).stdout
    paths.update(re.findall(r"\s(/\S+) \(0x", libs))
    paths.add("/usr/lib/python3.12")
    archive = tmp / "receiver.tar"
    with tarfile.open(archive, "w", dereference=True) as tar:
        for p in sorted(paths):
            tar.add(p, p[1:])
        for src, dst in (("dash", "bin/sh"), ("python3.12", "usr/bin/python3")):
            tar.add("/usr/bin/" + src, dst)
        for directory in ("tmp", "var/lib/docker", "etc", "root", "run", "var/run"):
            h = tarfile.TarInfo(directory)
            h.type, h.mode = tarfile.DIRTYPE, 0o755
            tar.addfile(h)
        for name, data in (
            ("group", b"root:x:0:\ndocker:x:999:\n"),
            ("passwd", b"root:x:0:0::/root:/bin/sh\n"),
        ):
            h = tarfile.TarInfo("etc/" + name)
            h.size = len(data)
            tar.addfile(h, io.BytesIO(data))
    return call("import", "--change", "LABEL verify288=" + nonce, str(archive))


@contextmanager
def receiver(tmp):
    nonce = uuid.uuid4().hex
    image = receiver_image(tmp, nonce)
    cid = None
    try:
        cid = call(
            "run",
            "-d",
            "--network",
            "none",
            "--privileged",
            "--pull=never",
            "--label",
            "verify288=" + nonce,
            "-v",
            "/var/lib/docker",
            image,
            "dockerd",
            "--iptables=false",
            "--ip6tables=false",
            "--feature",
            "containerd-snapshotter=false",
            "--storage-driver=overlay2",
            "--debug",
        )

        def run(*args, **kw):
            return call("exec", cid, *args, **kw)

        for _ in range(60):
            if (
                subprocess.run(
                    ["docker", "exec", cid, "docker", "info"], capture_output=True, timeout=10
                ).returncode
                == 0
            ):
                break
            time.sleep(0.5)
        else:
            raise RuntimeError("receiver daemon unavailable")
        yield cid, run
    finally:
        if cid and call("inspect", "-f", "{{.Config.Labels.verify288}}", cid) == nonce:
            call("rm", "-fv", cid)
        if call("image", "inspect", "-f", "{{.Config.Labels.verify288}}", image) == nonce:
            call("image", "rm", image)


def check(value, reason):
    if not value:
        raise RuntimeError(reason)


def send(tmp):
    from offline_bundle import ROOT
    from offline_fixture import package, sender

    run_id = os.environ["VERIFY_LOCAL_RUN_ID"]
    check(re.fullmatch(r"issue-[0-9]+-[a-zA-Z0-9-]+", run_id) and __debug__, "verification run required")

    def export(path, role, source, version):
        ref = "cad-layout-viewer:vl-" + run_id.lower() + "-" + ("worker" if role == "cpu-worker" else role)
        data = json.loads(call("image", "inspect", ref))[0]
        check(
            data["Config"]["Labels"]["com.planner77.local.source-fingerprint"]
            == os.environ["VERIFY_LOCAL_SOURCE_FINGERPRINT"],
            "wrong run",
        )
        call("save", "-o", str(path), ref)
        return data["Id"]

    head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    version = json.loads((ROOT / "src/package.json").read_bytes())["version"]
    previous = tmp / "previous"
    previous.mkdir()
    baseline = "dd65290640ac73a964ea1f8b26fbfe40fb7ce201"
    # Exact local #286 config IDs. If absent, rebuild from the pinned Git archive.
    ids = {
        "app": "sha256:e400797ea72932050c7a89e20806e3da96ccc59c46feeb67d93ea152d583c488",
        "migrator": "sha256:7482a91af41ee4ec2b7a4fddbf5e6973039a499550789d5eb3dd5a4770e8ad13",
        "cpu-worker": "sha256:f3ec4088ea8db4a1de64648131b0cbbcf306335cb40370507c72844181f50183",
    }

    def old_export(path, role, source, version):
        iid = ids[role]
        if subprocess.run(["docker", "image", "inspect", iid], capture_output=True, timeout=30).returncode:
            from release_local import extract_source

            dest = previous / "source"
            if not dest.exists():
                archive = previous / "base.tar"
                subprocess.run(["git", "archive", "-o", str(archive), source], check=True, timeout=90)
                extract_source(archive, dest)
            iid = call(
                "build",
                "--quiet",
                "--platform",
                "linux/amd64",
                "--target",
                "runtime" if role == "app" else role,
                "--label",
                "org.opencontainers.image.source=https://github.com/planner77/layoutManager",
                "--label",
                "org.opencontainers.image.revision=" + source,
                "--label",
                "org.opencontainers.image.version=" + version,
                "-f",
                "src/Dockerfile",
                ".",
                cwd=dest,
            )
        call("save", "-o", str(path), iid)
        return iid

    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(2) as pool:
        old = pool.submit(sender, previous, baseline, "0.64.4", old_export)
        new = sender(tmp, head, version, export)
    return new.tools, package(old.result()), package(new)


def exercise(tmp, tools, bundle, newer=None):
    from offline_bundle import HOST, TOOLS
    from offline_oci import decode

    data = decode(bundle.approval.read_bytes())
    with receiver(tmp) as (cid, run):
        check(call("inspect", "-f", "{{.HostConfig.NetworkMode}}", cid) == "none", "uplink")
        run(
            "python3",
            "-c",
            """
import socket,os
assert not os.path.exists('/.git') and not os.path.exists('/usr/bin/git')
assert all(row.split()[1]!='00000000' for row in open('/proc/net/route').readlines()[1:])
for host,port in [('192.0.2.1',80),('192.0.2.1',53)]:
    with socket.socket() as sock:
        sock.settimeout(1)
        assert sock.connect_ex((host,port)) != 0
os.mkdir('/state',0o700)
""",
        )
        dest = tmp / "host"
        for k in TOOLS:
            (dest / k).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tools / k, dest / k)
        call("cp", str(dest), cid + ":/host")
        call("cp", str(bundle.bundle), cid + ":/bundle")
        call("cp", str(bundle.approval), cid + ":/approval")
        run("python3", "-c", "import os;os.chown('/approval',0,0);os.chmod('/approval',0o600)")
        opts = ["-e", "DOCKER_HOST=" + HOST]
        cli = [*opts, "python3", "/host/src/scripts/offline_bundle.py"]
        args = ["--approval", "/approval", "--bundle", "/bundle", "--pin", bundle.pin, "--state", "/state"]

        def invoke(cmd, fail=False):
            prefix = cmd.index("python3")
            p = subprocess.run(
                ["docker", "exec", *cmd[:prefix], cid, *cmd[prefix:]],
                timeout=900,
                capture_output=True,
                text=True,
            )
            try:
                result = json.loads(p.stdout)
            except ValueError:
                raise RuntimeError("receiver response " + str(p.returncode)) from None
            check((p.returncode != 0) == fail, "receiver " + str(result.get("code", "exit")))
            return result

        def snapshot():
            return (
                sorted(
                    run(
                        "docker", "image", "ls", "--format", "{{.Repository}}:{{.Tag}} {{.ID}}", "--no-trunc"
                    ).splitlines()
                ),
                run("docker", "ps", "-aq"),
                run("docker", "volume", "ls", "-q"),
            )

        check(snapshot() == ([], "", ""), "receiver occupied")
        for action in ("pack", "check", "verify", "import", "reconcile"):
            check("--help" in run(*cli[2:], action, "--help"), "CLI help")
            denied = subprocess.run(
                ["docker", "exec", cid, *cli[2:], action, "MARKER-288-PRIVATE"],
                capture_output=True,
                timeout=10,
            )
            check(
                denied.returncode == 2
                and not denied.stdout
                and json.loads(denied.stderr) == dict(code="ARGUMENTS", action="CHECK_HELP"),
                "argument handling",
            )
        check(invoke([*cli[2:], "verify", *args], True)["code"] == "LOCAL_SOCKET", "missing host")
        print("TC12 help, sanitized exit 2 and missing local socket configuration PASS", flush=True)
        plan = invoke([*cli, "verify", *args])
        check(snapshot() == ([], "", "") and plan["state"] == "READY", "verify mutated")
        print("TC06 empty receiver, route=none DNS/HTTP unreachable, read-only plan PASS", flush=True)
        # Inject process death AFTER the real daemon ACK, outside the shipped CLI.
        crash = """import os,sys
sys.path.insert(0,'/host/src/scripts')
import offline_bundle as b
docker=b.docker
def call(*args,**kw):
    value=docker(*args,**kw)
    if args[0]=='tag': os._exit(79)
    return value
b.docker=call
sys.exit(b.main())"""
        write = ["import", *args, "--exclusive", "--plan", plan["planId"]]
        p = subprocess.run(
            ["docker", "exec", *opts, cid, "python3", "-c", crash, *write], capture_output=True, timeout=900
        )
        check(p.returncode == 79, "crash injection " + (json.loads(p.stdout)["code"] if p.stdout else ""))
        current = snapshot()
        partial = invoke([*cli, "reconcile", *args])
        check(
            partial["state"] == "PARTIAL"
            and list(partial["observed"].values()).count("TAGGED") == 1
            and snapshot() == current,
            "partial",
        )
        check(invoke([*cli, *write], True)["code"] == "STALE_PLAN" and snapshot() == current, "replay")
        print("TC08 real first tag ACK loss, partial observation and replay rejection PASS", flush=True)
        write[-1] = partial["planId"]
        complete = invoke([*cli, *write])
        current = snapshot()
        check(
            complete["state"] == "COMPLETE"
            and not any(current[1:])
            and len(current[0]) == 3
            and invoke([*cli, "reconcile", *args]) == complete
            and snapshot() == current,
            "completion",
        )
        events = run(
            "docker",
            "events",
            "--since",
            "1970-01-01T00:00:01Z",
            "--until",
            str(int(time.time()) + 1),
            "--format",
            "{{.Type}} {{.Action}}",
        )
        check(
            events.count("image tag") == 3 and events.count("image load") == 3 and "image pull" not in events,
            "receiver events",
        )
        print("Import events", len(events.splitlines()), "load 3 tag 3 pull 0", flush=True)
        # Same ID with no matching history is a conflict, never a repair operation.
        run("python3", "-c", "import os;os.mkdir('/foreign',0o700)")
        check(
            invoke([*cli, "verify", *args[:-1], "/foreign"], True)["code"] == "EXISTING_REF"
            and snapshot() == current,
            "foreign refs",
        )
        roles = data["roles"]
        opts += [
            "-e",
            "LM_OFFLINE_PINS=" + json.dumps({data["version"]: bundle.pin}),
            "-e",
            "LM_OFFLINE_STATE=/state",
        ]

        def configure(enabled, volume="isolated288"):
            values = dict(
                GHCR_IMAGE=roles["app"]["ref"],
                GHCR_MIGRATION_IMAGE=roles["migrator"]["ref"],
                GHCR_CPU_WORKER_IMAGE=roles["cpu-worker"]["ref"],
                G7_RELEASE_SOURCE_COMMIT=data["sourceCommit"],
                CAD_DATA_VOLUME_NAME=volume,
                CAD_HOST_PORT="3000",
                G7_RUNTIME_ORIGIN="http://127.0.0.1:3000",
                COMPOSE_PROFILES="scene-cpu-worker" if enabled else "",
                SCENE_AUTO_BUILD_ENABLED=str(enabled).lower(),
                SCENE_CPU_WORKER_ENABLED=str(enabled).lower(),
            )
            run(
                "python3",
                "-c",
                "import sys;open('/config','w').write(sys.argv[1])",
                "".join(k + "=" + v + "\n" for k, v in values.items()),
            )

        deploy = ["python3", "/host/src/scripts/g7-deploy.py", "/config"]
        for enabled in (True, False):
            configure(enabled)
            for action in ("status", "plan"):
                result = invoke([*opts, *deploy, action, "--json"])
                check(
                    result["decision"] == "FRESH_INSTALL"
                    and result["workerState"] == ("MISSING" if enabled else "DISABLED"),
                    "profile",
                )
            check(
                invoke([*deploy, "plan", "--json"], True)["code"] == "G7_DEPLOY_DIGEST_REQUIRED",
                "online accepted",
            )
        check(snapshot() == current, "plan changed resources")
        print("TC06/07/12 three verified IDs, G7 status/plan both profiles, online denial PASS", flush=True)
        # Independent #209 plan requires existing empty directories. Use a separate
        # synthetic volume and never offer it to the deployment path for adoption.
        blank = "empty288"
        configure(False, blank)
        run("docker", "volume", "create", blank)
        run(
            "docker",
            "run",
            "--rm",
            "--network",
            "none",
            "--pull",
            "never",
            "--user",
            "0",
            "--mount",
            "type=volume,source=" + blank + ",target=/data,volume-nocopy",
            "--entrypoint",
            "sh",
            roles["migrator"]["imageId"],
            "-c",
            "mkdir /data/db /data/cad && chown 10001:10001 /data/db /data/cad && chmod 700 /data/db /data/cad",
        )
        state = snapshot()
        fresh = invoke([*opts, "python3", "/host/src/scripts/g7-upgrade.py", "/config", "plan"])
        check(
            fresh["state"] == "FRESH_INSTALL"
            and fresh["steps"] == []
            and fresh["to"] == data["version"]
            and snapshot() == state,
            "independent fresh plan",
        )
        configure(False)
        result = invoke([*opts, *deploy, "plan", "--json"])
        print("TC09 independent read-only FRESH_INSTALL plan on empty db/cad PASS", flush=True)
        check(
            invoke([*opts, *deploy, "execute", "--json", "--approve-plan", result["planId"]])["state"]
            == "FRESH_INSTALLED",
            "install",
        )
        check(
            invoke([*opts, *deploy, "plan", "--json", "--operation", "start"])["decision"]
            == "RESTART_SAME_RELEASE",
            "restart",
        )
        if newer:
            # The only HTTP is loopback against our disposable G7 App.
            import smoke_greenfield_runtime

            call("cp", smoke_greenfield_runtime.__file__, cid + ":/smoke.py")
            run(
                "python3",
                "-c",
                """
import time,subprocess,os,sys,urllib.request
sys.path.insert(0,'/')
import smoke
from pathlib import Path
for _ in range(60):
    try:
        urllib.request.urlopen('http://127.0.0.1:3000/api/health',timeout=2)
        break
    except OSError: time.sleep(1)
else: raise RuntimeError('health')
os.environ['G7_CI_FIRST_SETUP_CODE']=subprocess.check_output(['docker','exec','cad-layout-viewer-app','cat','/data/db/first-admin.code'],text=True).strip()
try: smoke.create("http://127.0.0.1:3000",Path("/synthetic.json"))
except Exception as exc:
    import traceback
    print(type(exc).__name__,[f.lineno for f in traceback.extract_tb(exc.__traceback__)],file=sys.stderr)
    sys.exit(1)
""",
            )
            call("cp", str(newer.bundle), cid + ":/next")
            call("cp", str(newer.approval), cid + ":/next-approval")
            run("python3", "-c", "import os;os.chown('/next-approval',0,0);os.chmod('/next-approval',0o600)")

            def node(source, mode, js, *, writable=False):
                mount = "type=volume,source=" + source + ",target=/data,volume-nocopy"
                return run(
                    "docker",
                    "run",
                    "--rm",
                    "--network",
                    "none",
                    "--pull",
                    "never",
                    "--mount",
                    mount if writable else mount + ",readonly",
                    "--entrypoint",
                    "node",
                    roles["migrator"]["imageId"],
                    mode,
                    js,
                )

            def fingerprint(source="isolated288"):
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
                return node(source, "-e", script)

            def config_hash():
                return run(
                    "python3",
                    "-c",
                    "import hashlib;print(hashlib.sha256(open('/config','rb').read()).hexdigest())",
                )

            baseline = fingerprint()
            config_before = config_hash()
            old_data = data
            data = decode(newer.approval.read_bytes())
            roles = data["roles"]
            before = snapshot()
            args = [
                "--approval",
                "/next-approval",
                "--bundle",
                "/next",
                "--pin",
                newer.pin,
                "--state",
                "/state",
            ]
            plan = invoke([*cli, "verify", *args])
            check(snapshot() == before, "preflight mutation")
            invoke([*cli, "import", *args, "--exclusive", "--plan", plan["planId"]])
            check(snapshot()[1:] == before[1:], "service or volume drift")
            check(config_hash() == config_before and fingerprint() == baseline, "data or config drift")
            for row in old_data["roles"].values():
                check(
                    run("docker", "image", "inspect", "--format", "{{.Id}}", row["ref"]) == row["imageId"],
                    "old ref",
                )
            opts[3] = "LM_OFFLINE_PINS=" + json.dumps(
                {old_data["version"]: bundle.pin, data["version"]: newer.pin}
            )
            configure(False)
            plan = invoke([*opts, *deploy, "plan", "--json"])
            check(plan["registryChain"] == ["COMPATIBLE"] and len(plan["enginePlanId"]) == 64, "registry")
            result = invoke([*opts, *deploy, "execute", "--approve-plan", plan["planId"], "--json"])
            check(result["state"] == "UPGRADED_APP_STOPPED", "upgrade")
            check(fingerprint() == baseline, "upgrade data")
            start = invoke([*opts, *deploy, "plan", "--operation", "start", "--json"])
            result = invoke([*opts, *deploy, "start", "--approve-plan", start["planId"], "--json"])
            check(result["state"] == "STARTED_VERIFIED_IMAGE", "separate start")
            print(
                "TC09 offline 0.64.4 -> 0.64.5 registryChain COMPATIBLE, old refs preserved, separate start PASS",
                flush=True,
            )
            run(
                "python3",
                "-c",
                """
import urllib.request,time
for _ in range(60):
    try:
        urllib.request.urlopen('http://127.0.0.1:3000/api/health',timeout=2)
        break
    except OSError: time.sleep(1)
else: raise RuntimeError('health')
""",
            )
            check(fingerprint() == baseline, "restart data")
            run("docker", "stop", "cad-layout-viewer-app")
            node(
                "isolated288",
                "-e",
                "require('fs').writeFileSync('/data/db/g7-upgrade.lock','synthetic',{flag:'wx',mode:384})",
                writable=True,
            )
            check(invoke([*opts, *deploy, "status", "--json"])["decision"] == "RESTORE_REQUIRED", "hold")
            backup = node("isolated288", "-p", "require('/data/db/g7-upgrade-journal.json').backupId")
            restored = "isolated288-restored"
            receipt = call(
                "exec",
                *opts,
                cid,
                "python3",
                "/host/src/scripts/g7-upgrade.py",
                "/config",
                "restore",
                "--backup",
                backup,
                "--restore-volume",
                restored,
            )
            check(json.loads(receipt.splitlines()[0])["state"] == "RESTORED_ISOLATED", "restore")
            check(
                fingerprint(restored) == fingerprint() == baseline and not run("docker", "ps", "-q"),
                "restore data",
            )
            print("TC10 offline integrity/FK, install, CAD, Scene, HOLD, RESTORED_ISOLATED PASS", flush=True)
        logs = call("logs", cid, stderr=subprocess.STDOUT)
        requests = [line for line in logs.splitlines() if "module=api request-url=" in line]
        check(
            any("/images/load" in line for line in requests)
            and not any("/images/create" in line or "/build?" in line for line in requests),
            "pull or build",
        )
        print("Daemon requests", len(requests), "pull/build 0", flush=True)
        print("TC09 G7 isolated install and subsequent start plan PASS", flush=True)


if __name__ == "__main__":
    import traceback

    try:
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            exercise(workspace, *send(workspace))
        print("TC288 RECEIVER PASS")
    except Exception as exc:
        print(
            "receiver failed",
            type(exc).__name__,
            str(exc) if type(exc) is RuntimeError else "",
            [f.lineno for f in traceback.extract_tb(exc.__traceback__)],
        )
        raise SystemExit(1)

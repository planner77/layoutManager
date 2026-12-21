"""#288 offline transfer. Only import mutates Docker. Trust pins arrive separately."""

import argparse
import ctypes
import fcntl
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
from contextlib import ExitStack, contextmanager
from pathlib import Path

from offline_oci import (
    HEX,
    MIB,
    OBJECT,
    REPO,
    ROLES,
    TOTAL,
    Stop,
    decode,
    graphs,
    measure,
    need,
    raw,
    regular,
    sha,
    small,
    stream,
    tagless,
)

ROOT = Path(__file__).resolve().parents[2]
TOOLS = (
    "src/scripts/offline_oci.py",
    "src/scripts/offline_bundle.py",
    "src/scripts/g7-deploy.py",
    "src/scripts/g7-upgrade.py",
    "src/docker-compose.yml",
    "out/Issue288Operator.md",
)
HOST = "unix:///var/run/docker.sock"
VERSIONS = "0.56.0 0.57.0 0.58.0 0.58.1 0.59.0 0.60.0 0.61.0 0.61.1 0.62.0 0.63.0 0.63.1 0.64.0 0.64.1 0.64.2 0.64.3 0.64.4 0.64.5".split()
DEPENDENCIES = b"Linux amd64; CPython 3.12; Docker CLI/Engine 29.8.0 classic overlay2; Compose 5.5.1\n"
EXAMPLE = b"GHCR_IMAGE=\nGHCR_MIGRATION_IMAGE=\nGHCR_CPU_WORKER_IMAGE=\nG7_RELEASE_SOURCE_COMMIT=\nCAD_DATA_VOLUME_NAME=\nCAD_HOST_PORT=\nG7_RUNTIME_ORIGIN=\nSCENE_AUTO_BUILD_ENABLED=\nSCENE_CPU_WORKER_ENABLED=\nCOMPOSE_PROFILES=\n"
EXTRAS = {"dependencies.txt": DEPENDENCIES, "settings.example": EXAMPLE}
LIMIT = 1024
ARCHIVE = TOTAL + 2 * MIB


def private(path, directory=False):
    st = path.lstat()
    need(
        path.resolve() == path.absolute()
        and st.st_uid == os.getuid()
        and (stat.S_ISDIR(st.st_mode) if directory else stat.S_ISREG(st.st_mode) and st.st_nlink == 1)
        and stat.S_IMODE(st.st_mode) == (0o700 if directory else 0o600),
        "PRIVATE_PATH",
    )


def sync(path):
    fd = os.open(path, os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def create(path, data):
    private(path.parent, True)
    # Linux renameat2(RENAME_NOREPLACE): incomplete writes are never journal rows.
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".pending-", delete=False) as f:
        pending = Path(f.name)
        try:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
            libc = ctypes.CDLL(None, use_errno=True)
            if libc.renameat2(-100, os.fsencode(pending), -100, os.fsencode(path), 1):
                raise OSError(ctypes.get_errno(), "atomic publish")
            sync(path.parent)
        finally:
            pending.unlink(missing_ok=True)
    private(path)


def routes(version):
    end = VERSIONS.index(version)
    return {
        v: [
            "MIGRATION" if t in ("0.60.0", "0.61.0", "0.63.0") else "COMPATIBLE"
            for t in VERSIONS[i + 1 : end + 1]
        ]
        for i, v in enumerate(VERSIONS[: end + 1])
    }


def manifest(kind, version, source, tree, roles, files, tools, evidence):
    need(
        kind in ("TEST", "RELEASE")
        and version in VERSIONS
        and all(re.fullmatch("[0-9a-f]{40}", v) for v in (source, tree, tools)),
        "SOURCE",
    )
    need(
        (kind == "TEST" and evidence == {})
        or (
            kind == "RELEASE"
            and set(evidence) == {"plan", "final", "owner"}
            and all(re.fullmatch(HEX, v) for v in evidence.values())
        ),
        "EVIDENCE",
    )
    entries = {k: measure(p) for k, p in files.items()}
    need(len(entries) + 1 <= LIMIT and sum(x["size"] for x in entries.values()) <= TOTAL, "TOTAL")
    return dict(
        format="LM288-1",
        kind=kind,
        version=version,
        sourceCommit=source,
        sourceTree=tree,
        roles=roles,
        platform="linux/amd64",
        files=entries,
        tools=dict(source=tools, version=1, hashes={k: entries[k]["sha256"] for k in TOOLS}),
        compatibility=dict(
            migrate="migrator", registryChain=routes(version), host=DEPENDENCIES.decode().strip()
        ),
        releaseEvidence=evidence,
    )


def binding(m, digest):
    return dict(
        purpose="LM288-IMPORT-1",
        bundle=digest,
        manifest=sha(raw(m)),
        **{
            k: m[k]
            for k in (
                "kind",
                "version",
                "sourceCommit",
                "sourceTree",
                "tools",
                "roles",
                "releaseEvidence",
                "platform",
                "compatibility",
            )
        },
    )


def header(name, size):
    h = tarfile.TarInfo(name)
    h.size, h.mode = size, 0o600
    return h.tobuf(tarfile.USTAR_FORMAT)


def assemble(directory, m, files):
    private(directory, True)
    path = directory / "bundle.tar"
    create(path, b"")
    with path.open("r+b") as out:
        data = raw(m)
        out.write(header("manifest.json", len(data)) + data + bytes(-len(data) % 512))
        for name in sorted(files):
            size = m["files"][name]["size"]
            out.write(header(name, size))
            with files[name].open("rb") as f:
                need(stream(f, size, out) == m["files"][name], "SOURCE_CHANGED")
            out.write(bytes(-size % 512))
        out.write(bytes(1024))
        out.flush()
        os.fsync(out.fileno())
    draft = raw(binding(m, measure(path, ARCHIVE)["sha256"]))
    create(directory / "review.json", draft)
    return dict(state="REVIEW_REQUIRED", kind=m["kind"], version=m["version"], reviewSha256=sha(draft))


def pack(args, tmp):
    build = args.build.resolve(strict=True)
    d = decode(small(build / "build.json"))
    need(d["format"] == "RELEASE282-BUILD-V1" and set(d["roles"]) == set(ROLES), "BUILD_RECORD")
    version, source = d["version"], d["sourceCommit"]
    roles, files = graphs(build, version, source)
    for r, v in roles.items():
        entry = d["roles"][r]
        if not (
            all(entry[k] == v[k] for k in ("topDigest", "manifestDigest", "configDigest", "imageId"))
            and entry["layerCount"] == len(v["layers"])
        ):
            raise Stop("BUILD_ROLE", r)
    evidence = {}
    if args.kind == "RELEASE":
        from offline_evidence import release

        need(args.records and args.plan_sha256, "RELEASE_INPUT")
        evidence = release(build, args.records.resolve(strict=True), d, roles, args.plan_sha256)
    else:
        need(not args.records and not args.plan_sha256, "TEST_INPUT")

    def git(*cmd):
        return subprocess.check_output(["git", *cmd], cwd=ROOT, stderr=subprocess.DEVNULL, timeout=30)

    head = git("rev-parse", "HEAD").decode().strip()
    for name in TOOLS:
        p = tmp / Path(name).name
        data = git("show", head + ":" + name)
        need(data == small(ROOT / name), "TOOL_SOURCE")
        p.write_bytes(data)
        files[name] = p
    for name, value in EXTRAS.items():
        p = tmp / name
        p.write_bytes(value)
        files[name] = p
    m = manifest(args.kind, version, source, d["sourceTree"], roles, files, head, evidence)
    return assemble(args.output, m, files)


def unpack(f, tmp):
    # Canonical USTAR subset: no extended headers, aliases, links or postamble.
    names, total = [], 0
    while True:
        block = f.read(512)
        if block == bytes(512):
            need(f.read(513) == bytes(512), "TAR_END")
            break
        name = block[:100].split(b"\0")[0].decode("ascii")
        size = int(block[124:135], 8)
        need(
            re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", name)
            and not set(name.split("/")) & {".", ".."}
            and name not in names
            and len(names) < LIMIT
            and (names or name == "manifest.json"),
            "TAR_PATH",
        )
        total += size
        need(0 < size <= OBJECT and total <= TOTAL + MIB and block == header(name, size), "TAR_HEADER")
        names.append(name)
        path = tmp / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as dest:
            left = size
            while left:
                chunk = f.read(min(left, MIB))
                need(chunk, "TAR_TRUNCATED")
                dest.write(chunk)
                left -= len(chunk)
        need(f.read(-size % 512) == bytes(-size % 512), "TAR_PADDING")
    return names


def verify(args, tmp):
    private(args.approval)
    approval = small(args.approval, MIB)
    need(sha(approval) == args.pin, "APPROVAL_PIN")
    a = decode(approval)
    regular(args.bundle, ARCHIVE)
    with args.bundle.open("rb") as src, tempfile.TemporaryFile(dir=tmp) as copy:
        digest = stream(src, ARCHIVE, copy)["sha256"]
        need(digest == a["bundle"], "BUNDLE_HASH")
        copy.seek(0)
        names = unpack(copy, tmp)
    data = small(tmp / "manifest.json", MIB)
    need(sha(data) == a["manifest"], "MANIFEST_HASH")
    m = decode(data)
    roles, files = graphs(tmp, m["version"], m["sourceCommit"])
    for name in TOOLS:
        files[name] = tmp / name
        need(small(files[name]) == small(ROOT / name), "TOOL_DRIFT")
    for name, value in EXTRAS.items():
        files[name] = tmp / name
        need(small(files[name]) == value, "EXTRA")
    expected = manifest(
        m["kind"],
        m["version"],
        m["sourceCommit"],
        m["sourceTree"],
        roles,
        files,
        m["tools"]["source"],
        m["releaseEvidence"],
    )
    need(
        names == ["manifest.json", *sorted(files)]
        and data == raw(expected)
        and approval == raw(binding(expected, digest)),
        "BINDING",
    )
    need(m["kind"] == "RELEASE" or args.action == "check", "TEST_ONLY")
    return a


def docker(*argv, optional=False):
    proc = subprocess.run(["docker", "--host", HOST, *argv], timeout=900, capture_output=True, text=True)
    if optional and proc.returncode and proc.stderr.strip().endswith("No such image: " + argv[-1]):
        return None
    need(proc.returncode == 0, "DOCKER")
    return proc.stdout.strip()


def daemon():
    need(
        os.environ.get("DOCKER_HOST") == HOST
        and not any(
            os.environ.get(k)
            for k in ("DOCKER_CONTEXT", "DOCKER_TLS_VERIFY", "DOCKER_CERT_PATH", "DOCKER_API_VERSION")
        )
        and stat.S_ISSOCK(os.stat("/var/run/docker.sock").st_mode),
        "LOCAL_SOCKET",
    )
    info = json.loads(docker("info", "--format", "{{json .}}"))
    need(
        info["OSType"] == "linux"
        and info["Architecture"] == "x86_64"
        and info["Driver"] == "overlay2"
        and info["ID"]
        and info["ServerVersion"] == "29.8.0"
        and docker("version", "--format", "{{.Client.Version}}") == "29.8.0"
        and docker("compose", "version", "--short").lstrip("v") == "5.5.1"
        and sys.version_info[:2] == (3, 12),
        "ENGINE",
    )
    return {k: info[k] for k in ("ID", "OSType", "Architecture", "Driver", "ServerVersion", "DockerRootDir")}


def image(ref):
    result = docker("image", "inspect", ref, optional=True)
    if result is None:
        return None
    (item,) = json.loads(result)
    return item


def actual(row, obj):
    if (
        obj["Id"] != row["imageId"]
        or obj["Os"] != "linux"
        or obj["Architecture"] != "amd64"
        or obj["Config"]["User"] != row["user"]
        or obj["RootFS"]["Layers"] != row["diffIds"]
        or any(value != REPO + "@" + row["topDigest"] for value in (obj.get("RepoDigests") or []))
    ):
        raise Stop("ID_CONFLICT", row["role"])


def observe(a):
    result = {}
    for r in ROLES:
        row = a["roles"][r]
        ref, iid = row["ref"], row["imageId"]
        tagged, loaded = image(ref), image(iid)
        if tagged:
            actual(row, tagged)
        if loaded:
            actual(row, loaded)
        need(not tagged or loaded, "OBSERVATION")
        result[r] = "TAGGED" if tagged else "LOADED" if loaded else "ABSENT"
    return result


def history(folder, pin, a, host):
    if not folder.exists():
        need(not folder.is_symlink(), "PRIVATE_PATH")
        return []
    private(folder, True)
    rows = []
    for path in sorted(folder.iterdir()):
        private(path)
        if path.name.startswith(".pending-"):
            continue
        i = len(rows)
        data = small(path, MIB)
        row = decode(data)
        need(
            i < 4096
            and path.name == f"{i:06}.json"
            and row["pin"] == pin
            and row["daemon"] == host
            and data == raw(row),
            "JOURNAL",
        )
        if not i:
            need(row == dict(event="BEGIN", daemon=host, pin=pin, approval=a), "JOURNAL")
        else:
            last = rows[-1]
            need(last["event"] != "COMPLETE" and row["previous"] == sha(raw(last)), "JOURNAL")
            event = row["event"]
            need(event in ("LOAD", "TAG", "OBSERVED", "UNKNOWN", "COMPLETE"), "JOURNAL")
            if event != "COMPLETE":
                need(row["role"] in ROLES, "JOURNAL")
            if event in ("LOAD", "TAG", "COMPLETE"):
                need(re.fullmatch(HEX, row["plan"]), "JOURNAL")
            else:
                need(last["event"] in ("LOAD", "TAG") and row["role"] == last["role"], "JOURNAL")
        rows.append(row)
    need(rows, "JOURNAL")
    return rows


def target(state, pin, a, *, reconcile=False):
    private(state, True)
    host = daemon()
    folder = state / pin
    observed = observe(a)
    try:
        rows = history(folder, pin, a, host)
    except (ValueError, OSError, KeyError, TypeError):
        if not reconcile:
            raise
        return dict(state="UNKNOWN", daemon=host, observed=observed, blocker="JOURNAL"), []
    need(daemon() == host, "DAEMON_CHANGED")
    for r, value in observed.items():
        if value == "TAGGED" and not any(x["event"] == "TAG" and x["role"] == r for x in rows):
            raise Stop("EXISTING_REF", r)
    blocker = None
    complete = bool(rows and rows[-1]["event"] == "COMPLETE")
    if complete:
        need(rows[-1]["observed"] == observed and set(observed.values()) == {"TAGGED"}, "COMPLETION")
    else:
        required = sum(a["roles"][r]["expanded"] for r in ROLES if observed[r] == "ABSENT")
        if shutil.disk_usage(host["DockerRootDir"]).free < 2 * required + 256 * MIB:
            need(reconcile, "SPACE")
            blocker = "SPACE"
    return dict(
        state="COMPLETE" if complete else "PARTIAL" if rows else "READY",
        daemon=host,
        observed=observed,
        pin=pin,
        journal=sha(raw(rows)),
        blocker=blocker,
    ), rows


def transfer(args, tmp, a, view, rows):
    if view["state"] == "COMPLETE":
        need(args.exclusive and rows[-1]["plan"] == args.plan, "STALE_PLAN")
        return
    need(not view.get("blocker") and args.exclusive and sha(raw(view)) == args.plan, "STALE_PLAN")
    folder, host = args.state / args.pin, view["daemon"]

    def record(event, **fields):
        entry = dict(event=event, daemon=host, pin=args.pin, **fields)
        if rows:
            entry["previous"] = sha(raw(rows[-1]))
        create(folder / f"{len(rows):06}.json", raw(entry))
        rows.append(entry)

    if not rows:
        folder.mkdir(mode=0o700)
        sync(args.state)
        record("BEGIN", approval=a)
    expected = dict(view["observed"])
    for event, before, after in (("LOAD", "ABSENT", "LOADED"), ("TAG", "LOADED", "TAGGED")):
        for r in ROLES:
            if expected[r] != before:
                continue
            row = a["roles"][r]
            if event == "LOAD":
                path = tmp / (r + ".tar")
                tagless(tmp / ("oci-" + r), row, path)
                cmd = ["load", "--input", str(path)]
            else:
                cmd = ["tag", row["imageId"], row["ref"]]
            need(daemon() == host and observe(a) == expected, "DRIFT")
            record(event, role=r, plan=args.plan, observed=expected.copy())
            try:
                docker(*cmd)
                expected[r] = after
                need(daemon() == host and observe(a) == expected, "UNCONFIRMED")
                record("OBSERVED", role=r, observed=expected.copy())
            except Exception:
                record("UNKNOWN", role=r)
                raise Stop("UNKNOWN", r) from None
    need(daemon() == host and set(observe(a).values()) == {"TAGGED"}, "POSTCHECK")
    record("COMPLETE", observed=expected, plan=args.plan)


def g7(version, current):
    """Read-only. Pins are supplied independently, never discovered from journal."""
    root = Path(os.environ["LM_OFFLINE_STATE"])
    private(root, True)
    pins = decode(os.environ["LM_OFFLINE_PINS"].encode())
    if not current and version not in pins:
        return None
    pin = pins[version]
    need(re.fullmatch(HEX, pin), "PIN")
    path = root / pin / "000000.json"
    private(path)
    a = decode(small(path))["approval"]
    need(
        sha(raw(a)) == pin
        and a["kind"] == "RELEASE"
        and a["purpose"] == "LM288-IMPORT-1"
        and a["version"] == version
        and a["compatibility"]["registryChain"] == routes(version)
        and set(a["roles"]) == set(ROLES)
        and a["releaseEvidence"],
        "APPROVAL",
    )
    if current:
        need(a["tools"]["hashes"] == {k: sha(small(ROOT / k)) for k in TOOLS}, "TOOLS")
    for r in ROLES:
        row = a["roles"][r]
        need(
            row["ref"] == REPO + ":" + version + ROLES[r]
            and row["role"] == r
            and row["revision"] == a["sourceCommit"]
            and row["imageId"] == row["configDigest"]
            and all(
                re.fullmatch("sha256:" + HEX, row[k]) for k in ("topDigest", "manifestDigest", "configDigest")
            ),
            "IDENTITY",
        )
    view, _ = target(root, pin, a)
    need(view["state"] == "COMPLETE", "INCOMPLETE")
    return a, sha(raw(view))


@contextmanager
def exclusive(state):
    private(state, True)
    # Local clients share both the daemon socket directory and the private journal.
    locks = []
    try:
        for path in (Path("/var/run/docker.sock").resolve().parent, state):
            fd = os.open(path, os.O_DIRECTORY | os.O_NOFOLLOW)
            locks.append(fd)
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        for fd in locks:
            os.close(fd)


class Parser(argparse.ArgumentParser):
    def error(self, message):
        # argparse otherwise echoes untrusted arguments.
        self.exit(2, '{"code":"ARGUMENTS","action":"CHECK_HELP"}\n')


def main():
    parser = Parser(description=__doc__, allow_abbrev=False)
    subs = parser.add_subparsers(dest="action", required=True)
    packer = subs.add_parser("pack", help="sender only, generates a review draft", allow_abbrev=False)
    packer.add_argument("--kind", choices=["TEST", "RELEASE"], required=True)
    packer.add_argument("--build", type=Path, required=True)
    packer.add_argument("--records", type=Path)
    packer.add_argument("--plan-sha256")
    packer.add_argument("--output", type=Path, required=True)
    for name in ("check", "verify", "import", "reconcile"):
        sub = subs.add_parser(
            name,
            help={
                "check": "files only",
                "verify": "read-only target plan",
                "import": "exclusive approved image changes",
                "reconcile": "read-only observation",
            }[name],
            allow_abbrev=False,
        )
        sub.add_argument("--bundle", type=Path, required=True)
        sub.add_argument("--approval", type=Path, required=True)
        sub.add_argument("--pin", required=True, help="independently approved review SHA256")
        if name != "check":
            sub.add_argument("--state", type=Path, required=True)
        if name == "import":
            sub.add_argument("--plan", required=True)
            sub.add_argument(
                "--exclusive", action="store_true", required=True, help="confirm exclusive daemon window"
            )
    args = parser.parse_args()
    os.umask(0o077)
    try:
        with tempfile.TemporaryDirectory() as directory, ExitStack() as stack:
            tmp = Path(directory)
            if args.action == "pack":
                result = pack(args, tmp)
            else:
                if args.action == "import":
                    stack.enter_context(exclusive(args.state))
                a = verify(args, tmp)
                result = dict(
                    state="FILES_OK",
                    kind=a["kind"],
                    version=a["version"],
                    roles={
                        k: {f: v[f] for f in ("ref", "imageId", "topDigest", "manifestDigest")}
                        for k, v in a["roles"].items()
                    },
                    sourceCommit=a["sourceCommit"],
                )
                if args.action != "check":
                    view, rows = target(args.state, args.pin, a, reconcile=args.action == "reconcile")
                    if args.action == "import":
                        transfer(args, tmp, a, view, rows)
                        view, _ = target(args.state, args.pin, a)
                    result.update(state=view["state"], observed=view["observed"], daemon=view["daemon"]["ID"])
                    if view.get("blocker"):
                        print(raw(dict(result, code=view["blocker"], action="STOP")).decode())
                        return 1
                    if args.action in ("verify", "reconcile") and view["state"] != "COMPLETE":
                        result["planId"] = sha(raw(view))
            print(raw(result).decode())
            return 0
    except Exception as exc:
        failure = exc if isinstance(exc, Stop) else Stop("INPUT_OR_HOST")
        print(
            json.dumps(
                dict(
                    stage=args.action,
                    code=failure.code,
                    role=failure.role,
                    action="RECONCILE" if args.action == "import" else "STOP",
                    changes="UNKNOWN" if args.action == "import" else "NO_DOCKER_WRITE",
                )
            )
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())

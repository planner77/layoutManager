"""#288 synthetic evidence and deterministic failure injection. No Docker writes."""

import fcntl
import io
import gzip
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import offline_bundle as b
from offline_fixture import package, sender
from offline_oci import ROLES, Stop, decode, graphs, raw, sha, small, stream, tagless


class Contract(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.tmp = Path(work.name)
        self.src = sender(self.tmp)
        for name in (".env", "backup.db", "drawing.dwg", "auth.key", "server.log"):
            (self.src.build / name).write_bytes(b"MARKER-288-PRIVATE")
        self.args = package(self.src)
        self.args.state = self.tmp / "state"
        self.args.state.mkdir(mode=0o700)
        self.a = decode(small(self.args.approval))
        self.host = {"DockerRootDir": str(self.tmp), "ID": "fixture"}
        self.work = self.tmp / "verified"
        self.work.mkdir(mode=0o700)

    def test_01_auth_boundary(self):
        for status in ("AUTH_BOUNDARY", "FAILED"):
            source = sender(self.tmp / status, app_read=status)
            if status == "AUTH_BOUNDARY":
                args = package(source)
                self.assertEqual(b.verify(args, self.work)["kind"], "RELEASE")
            else:
                with self.assertRaisesRegex(Stop, "PREFLIGHT"):
                    package(source)

    def test_01_evidence(self):
        for p in [
            *self.src.records.iterdir(),
            self.src.build / "build.json",
            self.src.build / "app.docker.tar",
        ]:
            data = p.read_bytes()
            for replacement in (
                None,
                b"{}",
                data.replace(b"COMPLETE", b"CANDIDATE_VERIFIED") if b"COMPLETE" in data else data + b"x",
            ):
                with self.subTest(record=p.name):
                    if replacement is None:
                        p.unlink()
                    else:
                        p.write_bytes(replacement)
                    with self.assertRaises((OSError, ValueError, KeyError)):
                        b.pack(self.src, self.work)
                    p.write_bytes(data)
                    p.chmod(0o600)
        self.src.kind, self.src.records, self.src.plan_sha256 = "TEST", None, None
        self.src.output = self.tmp / "test"
        args = package(self.src)
        with tempfile.TemporaryDirectory() as scratch, self.assertRaisesRegex(Stop, "TEST_ONLY"):
            b.verify(args, Path(scratch))
        args.action = "check"
        with tempfile.TemporaryDirectory() as scratch:
            self.assertEqual(b.verify(args, Path(scratch))["kind"], "TEST")

    def test_01_required_records(self):
        path = self.src.records / "preflight.json"
        plan = decode(small(path))
        for key in ("recoveryProofSha256", "verifyRunSha256", "compatibility", "toolSha256"):
            changed = {k: v for k, v in plan.items() if k not in (key, "planSha256")}
            self.src.plan_sha256 = changed["planSha256"] = sha(raw(changed))
            path.write_bytes(raw(changed))
            with self.assertRaises(KeyError) as error:
                b.pack(self.src, self.work)
            self.assertEqual(error.exception.args[0], key)
        path.write_bytes(raw(plan))
        self.src.plan_sha256 = plan["planSha256"]
        path = self.src.records / "final.journal.jsonl"
        rows = [decode(line) for line in path.read_bytes().splitlines()]
        prev = "0" * 64
        shortened = b""
        for i, row in enumerate([r for r in rows if r["event"] != "REMOTE_INTENT"], 1):
            row.pop("sha256")
            row.update(seq=i, previous=prev)
            prev = row["sha256"] = sha(raw(row))
            shortened += raw(row) + b"\n"
        path.write_bytes(shortened)
        with self.assertRaisesRegex(Stop, "READBACK"):
            b.pack(self.src, self.work)

    def test_02_graph(self):
        root = self.src.build

        def read():
            return graphs(root, self.a["version"], self.a["sourceCommit"])

        for role, row in self.a["roles"].items():
            layout = root / ("oci-" + role)
            for p in [layout / "index.json", *(layout / "blobs/sha256").iterdir()]:
                data = p.read_bytes()
                p.write_bytes(data[:-1] + bytes([data[-1] ^ 1]))
                with self.assertRaises(Stop) as caught:
                    read()
                self.assertEqual(caught.exception.role, role)
                p.write_bytes(data)
            path = self.work / (role + ".tar")
            tagless(layout, row, path)
            with tarfile.open(path) as tar:
                self.assertEqual(json.load(tar.extractfile("manifest.json"))[0]["RepoTags"], [])
                self.assertNotIn(b"evil:hidden", path.read_bytes())
        for version, source in (("0.64.4", "a" * 40), ("0.64.5", "b" * 40)):
            with self.assertRaises(Stop):
                graphs(root, version, source)

    def test_02_rehashed_graph(self):
        # Mutations are propagated to the index to reach the inner checks.
        import shutil

        from offline_oci import CONFIG, MANIFEST, PLATFORM, descriptor, graph

        base = self.src.build / "oci-app"
        for change in ("platform", "user", "revision", "role", "version", "diff", "order", "size"):
            layout = self.work / change
            shutil.copytree(base, layout)
            blobs = layout / "blobs/sha256"
            top = decode(small(layout / "index.json"))
            child = top["manifests"][0]
            m = decode(small(blobs / child["digest"][7:]))
            config = decode(small(blobs / m["config"]["digest"][7:]))
            labels = config["config"]["Labels"]
            if change == "platform":
                config["architecture"] = "arm64"
            elif change == "user":
                config["config"]["User"] = "0"
            elif change == "revision":
                labels["org.opencontainers.image.revision"] = "c" * 40
            elif change == "role":
                labels["com.planner77.g7.image-role"] = "migrator"
            elif change == "version":
                labels["org.opencontainers.image.version"] = "0.64.4"
            elif change == "diff":
                config["rootfs"]["diff_ids"][0] = "sha256:" + "f" * 64
            elif change == "order":
                m["layers"].reverse()
            else:
                m["layers"][0]["size"] += 1

            def save(value, media):
                p = blobs / sha(raw(value))
                p.write_bytes(raw(value))
                return descriptor(p, media)

            m["config"] = save(config, CONFIG)
            top["manifests"] = [dict(save(m, MANIFEST), platform=PLATFORM)]
            (layout / "index.json").write_bytes(raw(top))
            with self.subTest(change=change), self.assertRaises(Stop):
                graph(layout, "app", self.a["version"], self.a["sourceCommit"])

    def test_05_forged_tool_and_manifest(self):
        marker = self.tmp / "executed"
        with tarfile.open(self.args.bundle) as tar:
            contents = {p.name: tar.extractfile(p).read() for p in tar}
        name = "src/scripts/g7-deploy.py"
        payload = f"open({str(marker)!r},'w')".encode()
        m = decode(contents["manifest.json"])
        m["files"][name] = {"size": len(payload), "sha256": sha(payload)}
        m["tools"]["hashes"][name] = sha(payload)
        contents.update({name: payload, "manifest.json": raw(m)})
        with self.args.bundle.open("wb") as f:
            for n, body in contents.items():
                f.write(b.header(n, len(body)) + body + bytes(-len(body) % 512))
            f.write(bytes(1024))
        fake = raw(b.binding(m, sha(self.args.bundle.read_bytes())))
        self.args.approval.write_bytes(fake)
        with self.assertRaisesRegex(Stop, "APPROVAL_PIN"):
            b.verify(self.args, self.work)
        self.args.pin = sha(fake)
        with self.assertRaisesRegex(Stop, "TOOL_DRIFT"):
            b.verify(self.args, self.work)
        self.assertFalse(marker.exists())

    def test_09_online_install_to_offline(self):
        from test_g7_upgrade import InventoryTests, upgrade

        case = InventoryTests()
        case.setUp()
        services = case.config["services"]
        case.config["x-g7-approved"] = {"previous": {"cpu-worker": services["cpu-worker"]["image"]}}
        roles = self.a["roles"]
        for service, role in upgrade.ROLES.items():
            row = roles[role]
            image = deepcopy(case.images[services[service]["image"]])
            image.update(Id=row["imageId"], RepoDigests=[], RootFS={"Layers": row["diffIds"]})
            image["Config"]["User"] = row["user"]
            image["Config"]["Labels"]["org.opencontainers.image.version"] = self.a["version"]
            image["Config"]["Labels"]["org.opencontainers.image.revision"] = self.a["sourceCommit"]
            services[service]["image"] = row["ref"]
            case.images[row["ref"]] = image
            for svc in services.values():
                svc["environment"].update(
                    G7_RELEASE_SOURCE_COMMIT=self.a["sourceCommit"],
                    G7_DEPLOY_APP_IMAGE=roles["app"]["ref"],
                    G7_DEPLOY_MIGRATOR_IMAGE=roles["migrator"]["ref"],
                )

        def proof(version, current):
            if current:
                self.assertEqual(version, self.a["version"])
                return self.a, "proof"
            self.assertEqual(version, case.install["version"])
            return None

        with patch.dict(os.environ, LM_OFFLINE_STATE="/state"), patch.object(b, "g7", side_effect=proof):
            result = case.observe()
            self.assertEqual(set(result["stamp"]["releases"]), {self.a["version"], case.install["version"]})
            case.images[case.install["appImage"]]["RepoDigests"] = []
            with self.assertRaisesRegex(upgrade.Blocked, "DIGEST_MISMATCH"):
                case.observe()

    def test_09_empty_plan(self):
        from test_g7_upgrade import upgrade

        fresh = dict(state="FRESH_INSTALL", to="0.64.5", planId="", steps=[], requiresApproval=False)
        fresh["from"] = ""
        stamp = dict(installed=None, targetVersion="0.64.5")
        upgrade.check_offline_plan(fresh, stamp)
        for patch_plan in (
            {"from": "0.64.4"},
            {"to": "0.64.4"},
            {"steps": ["COMPATIBLE"]},
            {"state": "RESTART_SAME_RELEASE"},
            {"planId": "0" * 64},
            {"requiresApproval": True},
        ):
            with self.assertRaisesRegex(upgrade.Blocked, "OFFLINE_CHAIN"):
                upgrade.check_offline_plan({**fresh, **patch_plan}, stamp)

    def test_09_registry(self):
        import re

        registry = (b.ROOT / "src/server/g7-operational/greenfield-upgrade-registry.ts").read_text()
        edges = re.findall(r"from:'([0-9.]+)',to:'([0-9.]+)',kind:'([A-Z]+)'", registry)
        self.assertEqual(len(edges), len(b.VERSIONS) - 1)
        for i, (start, end, kind) in enumerate(edges):
            self.assertEqual((start, end), tuple(b.VERSIONS[i : i + 2]))
            self.assertEqual(b.routes(end)[start], [kind])
            self.assertNotIn(end, b.routes(start))
        self.assertEqual(b.routes("0.64.5")["0.64.3"], ["COMPATIBLE"] * 2)

    def test_03_external_binding(self):
        data = self.args.bundle.read_bytes()
        for changed in (
            data[:-1],
            data + b"X",
            data.replace(b"0.64.5", b"0.64.4"),
            data.replace(b"linux/amd64", b"linux/arm64"),
        ):
            self.args.bundle.write_bytes(changed)
            with self.assertRaisesRegex(Stop, "BUNDLE_HASH"):
                b.verify(self.args, self.work)
        self.args.approval.write_bytes(raw(dict(self.a, bundle=sha(changed))))
        with self.assertRaisesRegex(Stop, "APPROVAL_PIN"):
            b.verify(self.args, self.work)
        with self.assertRaisesRegex(Stop, "JSON_DUPLICATE"):
            decode(b'{"x":1,"x":2}')

    def test_04_canonical_archive(self):
        original = self.args.bundle.read_bytes()

        def entry(name, kind=tarfile.REGTYPE):
            h = tarfile.TarInfo(name)
            h.type, h.mode, h.size = kind, 0o600, 1
            return h.tobuf() + b"x" + bytes(511)

        head = entry("manifest.json")
        for bad in [
            entry(p) for p in ("/tmp/bad", "../x", "a/../x", "C:/x", "a\\b", "é", "manifest.json", "x//z")
        ] + [entry("a", k) for k in (tarfile.SYMTYPE, tarfile.LNKTYPE, tarfile.CHRTYPE, tarfile.FIFOTYPE)]:
            with tempfile.TemporaryDirectory() as t, self.assertRaises(ValueError):
                b.unpack(io.BytesIO(head + bad + bytes(1024)), Path(t))
        for bad in (original[:-1], original + b"x", original[:-1] + b"x", head[:-1] + b"x" + bytes(1024)):
            with tempfile.TemporaryDirectory() as t, self.assertRaises(ValueError):
                b.unpack(io.BytesIO(bad), Path(t))
        for n in (2, 3, 4):
            with (
                patch.object(b, "LIMIT", 3),
                patch.object(b, "OBJECT", 1),
                tempfile.TemporaryDirectory() as t,
            ):
                f = io.BytesIO(head + b"".join(entry(str(i)) for i in range(n - 1)) + bytes(1024))
                if n > 3:
                    with self.assertRaises(Stop):
                        b.unpack(f, Path(t))
                else:
                    self.assertEqual(len(b.unpack(f, Path(t))), n)
            if n > 3:
                with self.assertRaises(Stop):
                    stream(io.BytesIO(bytes(n)), 3)
            else:
                self.assertEqual(stream(io.BytesIO(bytes(n)), 3)["size"], n)
        for n in (2, 3, 4):
            payload = b.header("manifest.json", n) + bytes(512) + bytes(1024)
            for obj, total in ((3, 9), (9, 3)):
                with (
                    patch.object(b, "OBJECT", obj),
                    patch.object(b, "TOTAL", total - b.MIB),
                    tempfile.TemporaryDirectory() as t,
                ):
                    if n > 3:
                        with self.assertRaisesRegex(Stop, "TAR_HEADER"):
                            b.unpack(io.BytesIO(payload), Path(t))
                    else:
                        self.assertEqual(b.unpack(io.BytesIO(payload), Path(t)), ["manifest.json"])
            with gzip.GzipFile(fileobj=io.BytesIO(gzip.compress(bytes(n)))) as expanded:
                if n > 3:
                    with self.assertRaisesRegex(Stop, "BYTE_LIMIT"):
                        stream(expanded, 3)
                else:
                    self.assertEqual(stream(expanded, 3)["size"], n)
        link = self.tmp / "link"
        link.symlink_to(self.args.state)
        with self.assertRaises(Stop):
            b.private(link, True)
        self.args.approval.chmod(0o644)
        with self.assertRaisesRegex(Stop, "PRIVATE_PATH"):
            b.verify(self.args, self.work)

    def test_05_secrets_and_replacement(self):
        a = b.verify(self.args, self.work)
        self.assertEqual(a, self.a)
        self.assertNotIn(b"MARKER-288-PRIVATE", self.args.bundle.read_bytes())
        self.args.bundle.write_bytes(b"MARKER-288-PRIVATE")
        self.assertEqual(graphs(self.work, a["version"], a["sourceCommit"])[0], a["roles"])
        self.assertIn(b"import", (self.work / "src/scripts/g7-upgrade.py").read_bytes())
        cli = [
            sys.executable,
            str(Path(b.__file__)),
            "verify",
            "--bundle",
            str(self.args.bundle),
            "--approval",
            str(self.args.approval),
            "--pin",
            "MARKER-288-PRIVATE",
            "--state",
            str(self.args.state),
        ]
        result = subprocess.run(cli, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertNotIn(b"MARKER-288-PRIVATE", result.stdout + result.stderr)

    def test_07_conflict(self):
        row = self.a["roles"]["app"]
        image = dict(
            Id=row["imageId"],
            Os="linux",
            Architecture="amd64",
            Config=dict(User=row["user"]),
            RootFS=dict(Layers=row["diffIds"]),
        )
        b.actual(row, image)
        for digests in ([], [b.REPO + "@" + row["topDigest"]]):
            b.actual(row, dict(image, RepoDigests=digests))
        for change in (
            dict(RepoDigests=[b.REPO + "@" + row["configDigest"]]),
            dict(Id="other"),
            dict(Architecture="arm64"),
            dict(RootFS=dict(Layers=row["diffIds"][::-1])),
        ):
            with self.assertRaises(Stop):
                b.actual(row, {**image, **change})
        with (
            patch.object(b, "daemon", return_value=self.host),
            patch.object(b, "observe", return_value={"app": "TAGGED"}),
        ):
            with self.assertRaisesRegex(Stop, "EXISTING_REF"):
                b.target(self.args.state, self.args.pin, self.a)
        with patch.dict(os.environ, DOCKER_HOST="tcp://synthetic"):
            with self.assertRaisesRegex(Stop, "LOCAL_SOCKET"):
                b.daemon()

    def test_08_partial(self):
        b.verify(self.args, self.work)
        for fail in range(1, 7):
            for lost in (False, True):
                args = deepcopy(self.args)
                args.state = self.tmp / f"state-{fail}-{lost}"
                args.state.mkdir(mode=0o700)
                actual, changes = dict.fromkeys(ROLES, "ABSENT"), []

                def write(*cmd):
                    changes.append(cmd[0])
                    if lost or len(changes) != fail:
                        key = next(
                            r for r in ROLES if actual[r] == ("ABSENT" if cmd[0] == "load" else "LOADED")
                        )
                        actual[key] = "LOADED" if cmd[0] == "load" else "TAGGED"
                    if len(changes) == fail:
                        raise OSError()

                with (
                    patch.object(b, "daemon", return_value=self.host),
                    patch.object(b, "observe", side_effect=lambda _: actual.copy()),
                    patch.object(b, "docker", side_effect=write),
                    patch.object(b, "tagless"),
                ):
                    view, rows = b.target(args.state, args.pin, self.a)
                    args.plan = sha(raw(view))
                    with self.assertRaisesRegex(Stop, "UNKNOWN"):
                        b.transfer(args, self.work, self.a, view, rows)
                    partial, rows = b.target(args.state, args.pin, self.a)
                    self.assertEqual(partial["state"], "PARTIAL")
                    with patch.object(b.shutil, "disk_usage", return_value=SimpleNamespace(free=0)):
                        check, _ = b.target(args.state, args.pin, self.a, reconcile=True)
                        self.assertEqual((check["blocker"], check["observed"]), ("SPACE", actual))
                    with self.assertRaisesRegex(Stop, "STALE_PLAN"):
                        b.transfer(args, self.work, self.a, partial, rows)
                    self.assertEqual(len(changes), fail)
                    args.plan = sha(raw(partial))
                    b.transfer(args, self.work, self.a, partial, rows)
                    complete, rows = b.target(args.state, args.pin, self.a)
                    b.transfer(args, self.work, self.a, complete, rows)
                    self.assertEqual(complete["state"], "COMPLETE")
                    self.assertEqual(len(changes), 6 + int(not lost))
                    with (
                        patch.object(b, "daemon", return_value=dict(self.host, ID="other")),
                        self.assertRaises(Stop),
                    ):
                        b.target(args.state, args.pin, self.a)
                    for p in (args.state / args.pin).iterdir():
                        b.private(p)
                        self.assertNotIn(b"MARKER-288-PRIVATE", p.read_bytes())

    def test_08_torn_journal(self):
        state, pin = self.args.state, self.args.pin
        folder = state / pin
        folder.mkdir(mode=0o700)
        record = folder / "000000.json"
        with patch.object(os, "fsync", side_effect=OSError()), self.assertRaises(OSError):
            b.create(record, b"partial")
        self.assertFalse(record.exists())
        b.create(record, b"{")
        observed = dict.fromkeys(ROLES, "ABSENT")
        with (
            patch.object(b, "daemon", return_value=self.host),
            patch.object(b, "observe", return_value=observed),
        ):
            view, rows = b.target(state, pin, self.a, reconcile=True)
            self.assertEqual(
                (view["blocker"], view["state"], view["observed"], rows), ("JOURNAL", "UNKNOWN", observed, [])
            )
            with self.assertRaises(ValueError):
                b.target(state, pin, self.a)

    def test_08_space_and_lock(self):
        with (
            patch.object(b, "daemon", return_value=self.host),
            patch.object(b, "observe", return_value=dict.fromkeys(ROLES, "ABSENT")),
            patch.object(b.shutil, "disk_usage", return_value=SimpleNamespace(free=0)),
            self.assertRaisesRegex(Stop, "SPACE"),
        ):
            b.target(self.args.state, self.args.pin, self.a)
        fd = os.open(self.args.state, os.O_DIRECTORY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            cmd = [
                sys.executable,
                b.__file__,
                "import",
                "--state",
                str(self.args.state),
                "--exclusive",
                "--plan",
                "0" * 64,
                "--approval",
                str(self.args.approval),
                "--pin",
                self.args.pin,
                "--bundle",
                str(self.args.bundle),
            ]
            result = subprocess.run(cmd, capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"INPUT_OR_HOST", result.stdout)
        finally:
            os.close(fd)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Contract)
    if not suite.countTestCases() or not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        sys.exit(1)

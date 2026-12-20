"""Disposable host-tool regressions. No daemon, real volume or credentials used."""
import contextlib
import copy
import importlib.util
import io
import json
import re
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("g7_upgrade", Path(__file__).with_name("g7-upgrade.py"))
upgrade = importlib.util.module_from_spec(spec)
spec.loader.exec_module(upgrade)
SOURCE = "a" * 40
APP = "ghcr.io/planner77/layoutmanager:0.58.1"
MIGRATOR = APP + "-migrate"


def image(role):
    return {"Id": "sha256:" + ("b" if role == "app" else "c") * 64,
            "Os": "linux", "Architecture": "amd64", "Config": {"Labels": {
                "org.opencontainers.image.version": "0.58.1",
                "org.opencontainers.image.source": "https://github.com/planner77/layoutManager",
                "org.opencontainers.image.revision": SOURCE,
                "com.planner77.g7.image-role": role}}}


def config():
    return {"services": {"app": {"image": APP}, "migrate": {
        "image": MIGRATOR, "environment": {"G7_GREENFIELD_AUTOMATED": "true",
            "G7_GREENFIELD_MODE": "true", "CAD_STORAGE_BACKEND": "local",
            "G7_DEPLOY_APP_IMAGE": APP, "G7_DEPLOY_MIGRATOR_IMAGE": MIGRATOR,
            "G7_RELEASE_SOURCE_COMMIT": SOURCE},
        "volumes": [{"type": "volume", "source": "data", "target": "/data"}]}},
        "volumes": {"data": {"name": "synthetic-209"}}}


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.repo = APP.split(":")[0]
        self.config = config()
        self.config["name"] = "fixture"
        services = self.config["services"]
        env = services["migrate"]["environment"]
        env.update(DATABASE_URL="file:/data/db/cad.sqlite", CAD_STORAGE_PATH="/data/cad")
        self.images, self.rows = {}, {}
        self.ids = {}
        for n, (service, role) in enumerate(upgrade.ROLES.items()):
            ref = self.repo + "@sha256:" + str(n)*64
            if n < 2:
                env[upgrade.IDENTITY[n]] = ref
            im = image(role)
            im["Id"] = "sha256:" + str(n+3)*64
            im["RepoDigests"] = [ref]
            im["Config"].update(User="cad", Cmd=[], Entrypoint=["node"])
            self.images[ref] = self.images[im["Id"]] = im
            self.ids[service] = str(n+6)*64
            services[service] = dict(image=ref, volumes=copy.deepcopy(services["migrate"]["volumes"]))
        env.update(SCENE_AUTO_BUILD_ENABLED="true", SCENE_CPU_WORKER_ENABLED="true",
                   G7_RUNTIME_ORIGIN="http://localhost", G7_RUNTIME_ALLOW_HTTP="true")
        for s, svc in services.items():
            svc["environment"] = env.copy()
            cid = self.ids[s]
            labels = {"com.docker.compose."+k: v for k,v in
                      (("project", "fixture"), ("service", s), ("container-number", "1"), ("oneoff", "False"))}
            self.rows[cid] = dict(Id=cid, Image=self.images[svc["image"]]["Id"], Name="/fixture-"+s+"-1", RestartCount=0,
                State=dict(Running=False, Status="exited", StartedAt="one", FinishedAt="two",
                           Paused=False, Restarting=False, Dead=False),
                Mounts=[dict(Type="volume", Name="synthetic-209", RW=True, Destination="/data")],
                Config=dict(Labels=labels, Env=[k+"="+v for k,v in env.items()], User="cad", Cmd=[], Entrypoint=["node"]))
        services["app"]["depends_on"] = {"migrate": {"condition": "service_completed_successfully"}}
        services["migrate"].update(entrypoint=["node", "--import", "tsx", "scripts/g7-greenfield.ts"], command=["auto"])
        self.rows[self.ids["migrate"]]["Config"].update(Entrypoint=services["migrate"]["entrypoint"], Cmd=["auto"])
        self.worker = self.rows[self.ids["cpu-worker"]]
        self.worker["HostConfig"] = dict(NetworkMode="none", ReadonlyRootfs=True, Init=True, CapDrop=["ALL"],
            CapAdd=None, Privileged=False, SecurityOpt=["no-new-privileges:true"], Memory=1024,
            PidsLimit=64, NanoCpus=10**9, RestartPolicy=dict(Name="on-failure", MaximumRetryCount=3))
        self.service = services["cpu-worker"]
        self.service.update(profiles=["scene-cpu-worker"], network_mode="none", read_only=True, init=True,
            cap_drop=["ALL"], security_opt=["no-new-privileges:true"], restart="on-failure:3",
            mem_limit="1024", pids_limit=64, cpus=1)
        self.install = dict(version="0.58.1", appImage=services["app"]["image"],
                            migratorImage=services["migrate"]["image"], sourceCommit=SOURCE)
        self.active = True
        self.reverse = False
        self.duplicate = False
        self.absent = self.collision = False

    def observe(self):
        def runner(cmd):
            self.assertFalse(set(cmd) & {"stop", "create", "up", "pull", "start"})
            if "config" in cmd:
                self.assertIn("--profile", cmd)
                result = self.config
            elif cmd[1:3] == ["image", "inspect"]:
                result = [self.images[cmd[-1]]]
            elif cmd[1:3] == ["container", "inspect"]:
                result = [] if self.absent else [self.rows[cmd[-1]]]
            elif cmd[1] == "ps":
                if cmd[-1].startswith("name="):
                    names = [cid for cid, row in self.rows.items() if re.fullmatch(cmd[-1][5:], row["Name"])]
                    if self.collision and "worker" in cmd[-1]:
                        names = ["a"*64]
                    return subprocess.CompletedProcess(cmd, 0, "\n".join(names))
                ids = list(self.rows)
                return subprocess.CompletedProcess(cmd, 0, "\n".join(ids[::-1] if self.reverse else ids))
            elif "ps" in cmd:
                cid = self.ids[cmd[-1]]
                result = cid if cid in self.rows else ""
                if self.duplicate and cmd[-1] == "cpu-worker":
                    result += "\n"+"a"*64
                return subprocess.CompletedProcess(cmd, 0, result)
            else:
                self.assertIn("volume-nocopy", " ".join(cmd))
                result = {"current": self.install}
            return subprocess.CompletedProcess(cmd, 0, json.dumps(result))
        active = copy.deepcopy(self.config)
        if not self.active:
            del active["services"]["cpu-worker"]
        with patch.object(Path, "read_bytes", return_value=b"private"):
            return upgrade.observe(["docker", "compose", "--env-file", "synthetic"], active,
                                   dict(Name="synthetic-209", Driver="local"), runner)

    def test_disabled_missing_mismatch_and_non_worker_writer(self):
        del self.rows[self.ids["cpu-worker"]]
        self.assertEqual(self.observe()["view"]["workerState"], "MISSING")
        self.active = False
        self.assertEqual(self.observe()["blocked"], "CONFIG_MISMATCH")
        for service in self.config["services"].values():
            for flag in upgrade.FLAGS:
                service["environment"][flag] = "false"
        del self.images[self.service["image"]]
        self.assertEqual(self.observe()["view"]["workerState"], "DISABLED")
        for bad in ("true", "TRUE", None, "1"):
            self.service["environment"][upgrade.FLAGS[0]] = bad
            self.assertEqual(self.observe()["blocked"], "CONFIG_MISMATCH")
        self.service["environment"][upgrade.FLAGS[0]] = "false"
        self.rows[self.ids["migrate"]]["State"].update(Running=True, Status="running")
        self.assertEqual(self.observe()["blocked"], "WRITER_RUNNING")

    def test_stopped_worker_stable_order_and_generation(self):
        observed = self.observe()
        self.assertEqual(observed["view"]["workerState"], "STOPPED")
        self.reverse = True
        stamp = upgrade.fingerprint(observed["stamp"])
        self.assertEqual(stamp, upgrade.fingerprint(self.observe()["stamp"]))
        for row, key, value in ((self.worker, "RestartCount", 1), (self.worker["State"], "StartedAt", "new"),
                                (self.worker["State"], "FinishedAt", "later")):
            with patch.dict(row, {key: value}):
                self.assertNotEqual(stamp, upgrade.fingerprint(self.observe()["stamp"]))
        self.worker["State"].update(Running=True, Status="running")
        self.assertEqual(self.observe()["blocked"], "WRITER_RUNNING")
        self.rows[self.ids["app"]]["State"].update(Running=True, Status="running")
        self.assertEqual(self.observe()["view"]["workerState"], "RUNNING")
        self.assertIsNone(self.observe()["blocked"])
        self.assertNotEqual(stamp, upgrade.fingerprint(self.observe()["stamp"]))

    def test_fail_closed_wrong_role_state_mount_digest_and_disappearance(self):
        worker = self.worker
        im = self.images[worker["Image"]]
        for row, key, value in (
                (im, "Architecture", "arm64"), (im, "RepoDigests", []),
                (im["Config"]["Labels"], "com.planner77.g7.image-role", "app"),
                (im["Config"]["Labels"], "org.opencontainers.image.revision", "f"*40),
                (im["Config"]["Labels"], "org.opencontainers.image.version", "0.56.0"),
                (worker["Config"]["Labels"], "com.docker.compose.project", "other"),
                (worker["Config"]["Labels"], "com.docker.compose.service", "app"),
                (worker["State"], "Paused", True), (worker["State"], "Restarting", True),
                (worker["State"], "Dead", True), (worker["State"], "Running", True),
                (worker["HostConfig"], "NetworkMode", "bridge"), (worker["Config"], "User", "0"),
                (worker["Mounts"][0], "RW", False), (worker["Mounts"][0], "Name", "other"),
                (worker, "Mounts", worker["Mounts"]*2), (worker, "Image", self.rows[self.ids["app"]]["Image"])):
            with self.subTest(key=key), patch.dict(row, {key: value}), self.assertRaises(upgrade.Blocked):
                self.observe()
        for key in ("absent", "duplicate", "collision"):
            with patch.object(self, key, True), self.assertRaises(upgrade.Blocked):
                self.observe()

    def test_second_upgrade_cannot_strand_a_previous_container_after_commit(self):
        # A verified A attachment is valid immediately after A -> B. Moving
        # B -> C must not commit while the now two-releases-old role remains.
        current = dict(self.install, version="0.58.0")
        for service in upgrade.ROLES:
            rows = {self.ids[service]: self.rows[self.ids[service]]}
            old_image = copy.deepcopy(self.images[rows[self.ids[service]]["Image"]])
            old_image["Config"]["Labels"]["org.opencontainers.image.version"] = "0.57.0"
            old_image["Id"] = "sha256:" + "e"*64
            rows[self.ids[service]] = dict(rows[self.ids[service]], Image=old_image["Id"])
            releases = [dict(version="0.58.1", ids={"migrate": "id"}, worker="pinned"),
                        dict(version="0.58.0", ids={})]
            with self.subTest(service=service), patch.object(upgrade, "container_list", return_value=rows), \
                    patch.object(upgrade, "release", side_effect=releases), \
                    patch.object(upgrade, "installations", return_value=(current, {"version": "0.57.0"})), \
                    patch.dict(self.images, {old_image["Id"]: old_image}), self.assertRaisesRegex(
                        upgrade.Blocked, "STALE_ATTACHMENT"):
                self.observe()

    def test_pin_is_not_config_id_or_an_unrelated_repository(self):
        tag, pin = APP, self.install["appImage"]
        self.images[tag] = self.images[pin]
        self.assertEqual(upgrade.pinned(tag, pin, self.repo, self.images.__getitem__), self.images[pin]["Id"])
        ref = self.service["image"]
        for pin in (ref.split("@")[0], ref.replace(self.repo, "other/repo"), self.repo+"@"+self.worker["Image"]):
            with self.assertRaises(upgrade.Blocked):
                upgrade.pinned(ref, pin, self.repo, self.images.__getitem__)
        with self.assertRaises(upgrade.Blocked):
            upgrade.safe_diagnostic({"state": "BLOCKED", "nextAction": "secret=/private/path"})


class PairTests(unittest.TestCase):
    def test_tagged_and_digest_references_bind_distinct_actual_ids(self):
        for refs in ((APP, MIGRATOR), (APP + "@sha256:" + "d" * 64, MIGRATOR + "@sha256:" + "e" * 64),
                    (APP.split(":")[0] + "@sha256:" + "d" * 64,
                                      APP.split(":")[0] + "@sha256:" + "e" * 64)):
            pair = upgrade.inspect_pair(*refs, SOURCE,
                                        lambda ref: image("app" if ref == refs[0] else "migrator"))
            self.assertNotEqual(pair[0], pair[1])

    def test_drifted_role_source_architecture_version_are_rejected(self):
        for field, value in (("Architecture", "arm64"), ("Os", "windows"),
                             ("org.opencontainers.image.version", "0.57.0"),
                             ("org.opencontainers.image.revision", "d" * 40),
                             ("com.planner77.g7.image-role", "app")):
            with self.subTest(field=field):
                bad = image("migrator")
                if field in ("Architecture", "Os"):
                    bad[field] = value
                else:
                    bad["Config"]["Labels"][field] = value
                with self.assertRaisesRegex(upgrade.Blocked, "PAIR_MISMATCH"):
                    upgrade.inspect_pair(APP, MIGRATOR, SOURCE, lambda ref: image("app") if ref == APP else bad)

    def test_unbound_source_cross_repository_and_same_image_fail(self):
        with self.assertRaisesRegex(upgrade.Blocked, "SOURCE_REQUIRED"):
            upgrade.inspect_pair(APP, MIGRATOR, "", lambda _: image("app"))
        for ref in ("other.example/app:0.58.1-migrate", MIGRATOR):
            with self.assertRaisesRegex(upgrade.Blocked, "PAIR_MISMATCH"):
                upgrade.inspect_pair(APP, ref, SOURCE, lambda _: image("app"))

    def test_mistagged_and_malformed_digest_refs_fail_before_maintenance(self):
        for refs in ((APP.replace("0.58.1", "0.57.0"), MIGRATOR),
                     (APP + "@sha256:bad", MIGRATOR),
                     (APP.rsplit(":", 1)[0], MIGRATOR)):
            with self.subTest(refs=refs), self.assertRaisesRegex(upgrade.Blocked, "PAIR_MISMATCH"):
                upgrade.inspect_pair(*refs, SOURCE, lambda ref: image("app" if ref == refs[0] else "migrator"))


def observation():
    return dict(target={"ids": {"app": image("app")["Id"], "migrate": image("migrator")["Id"]}},
                view={"writerState": "STOPPED"}, blocked=None,
                stamp={"config": "cfg", "env": "env", "volume": {}, "inventory": {}, "installed": {"version": "0.58.1"}, "targetVersion": "0.58.1"})


class HostTests(unittest.TestCase):
    def invoke(self, action, *, writer=False, source_exists=True, cli_output=None, foreign_app=False, busy=False, lost=False, drift=False, closing_write=False, post_writer=False):
        calls = []
        def fake(command, **kwargs):
            calls.append(command)
            output, status = "", 0
            if "config" in command:
                output = json.dumps(config())
            elif command[:3] == ["docker", "image", "inspect"]:
                output = json.dumps([image("app" if command[-1] == APP else "migrator")])
            elif command[:3] == ["docker", "volume", "inspect"] and not source_exists:
                raise upgrade.Blocked("G7_UPGRADE_HOST_COMMAND_FAILED")
            elif command[:3] == ["docker", "volume", "inspect"]:
                output = "[{}]"
            elif command[-2:] == ["stop", "app"] and lost:
                raise upgrade.Blocked("G7_UPGRADE_HOST_COMMAND_FAILED")
            elif command[:2] == ["docker", "ps"]:
                output = "active-writer" if writer else ""
            elif command[-4:] == ["ps", "--all", "--quiet", "app"] and foreign_app:
                output = "foreign-app-id"
            elif command[:2] == ["docker", "inspect"]:
                output = json.dumps([{"Mounts": [{"Destination": "/data", "Type": "volume", "Name": "other-installation"}]}])
            elif command[:2] == ["docker", "run"]:
                if command[-1] == "plan" and action != "plan":
                    changed = closing_write and any("stop" in call for call in calls)
                    output = json.dumps(dict(state="RESTART_SAME_RELEASE", planId=("b" if changed else "a")*64,
                                             **{"from": "0.58.1", "to": "0.58.1", "steps": []}))
                else:
                    output = cli_output or '{"state":"G7_GREENFIELD_READY"}\n'
            return subprocess.CompletedProcess(command, status, output, "")
        output = io.StringIO()
        def observe(*args):
            if foreign_app:
                raise upgrade.Blocked("G7_DEPLOY_VOLUME_FOREIGN")
            state = observation()
            if busy or post_writer and any("G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER" in c for c in calls):
                state["view"]["writerState"] = "WRITER_RUNNING"
            if drift and any(x[:2] == ["docker", "run"] for x in calls):
                state["stamp"]["inventory"]["cpu-worker"] = {}
            return state
        with patch.object(upgrade, "observe", side_effect=observe), patch.object(upgrade, "run", side_effect=fake), contextlib.redirect_stdout(output):
            try:
                args = ["--approve-plan", "a"*64] if action == "apply" else (
                    ["--backup", "a"*36, "--restore-volume", "isolated"] if action == "restore" else [])
                result = upgrade.main([".env.example", action, *args])
            except upgrade.Blocked as error:
                return calls, str(error), output.getvalue()
        return calls, result, output.getvalue()

    def test_auto_stops_then_checks_all_writers_and_runs_immutable_migrator_id(self):
        calls, result, _ = self.invoke("auto")
        self.assertEqual(result, 0)
        stop = next(i for i, call in enumerate(calls) if call[-2:] == ["stop", "app"])
        check = next(i for i, call in enumerate(calls) if call[:2] == ["docker", "ps"])
        execute = next(i for i, call in enumerate(calls) if call[:2] == ["docker", "run"] and call[-1] == "auto")
        self.assertLess(stop, check)
        self.assertLess(check, execute)
        self.assertIn(image("migrator")["Id"], calls[execute])
        self.assertIn("G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER", calls[execute])

    def test_second_project_writer_blocks_before_migrator(self):
        calls, result, _ = self.invoke("auto", writer=True)
        self.assertEqual(result, "G7_UPGRADE_WRITER_NOT_STOPPED")
        self.assertFalse(any("G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER" in call for call in calls))

    def test_mistyped_env_volume_never_stops_another_installation(self):
        calls, result, _ = self.invoke("auto", foreign_app=True)
        self.assertEqual(result, "G7_DEPLOY_VOLUME_FOREIGN")
        self.assertFalse(any(call[-2:] == ["stop", "app"] for call in calls))
        self.assertFalse(any("G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER" in call for call in calls))

    def test_plan_is_read_only_and_missing_source_volume_cannot_create_fresh_install(self):
        calls, result, _ = self.invoke("plan")
        self.assertEqual(result, 0)
        self.assertFalse(any(call[-2:] == ["stop", "app"] for call in calls))
        self.assertFalse(any("G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER" in call for call in calls))
        calls, result, _ = self.invoke("auto", source_exists=False)
        self.assertEqual(result, "G7_UPGRADE_HOST_COMMAND_FAILED")
        self.assertFalse(any("G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER" in call for call in calls))

    def test_real_cli_plan_fields_survive_filter_and_private_fields_do_not(self):
        plan = {"state": "UPGRADE_COMPATIBLE", "planId": "d" * 64, "from": "0.56.0",
                "to": "0.58.1", "steps": ["COMPATIBLE", "COMPATIBLE", "COMPATIBLE"],
                "requiresApproval": False, "privatePath": "/private/canary",
                "secret": "never-forward-this"}
        _, result, output = self.invoke("plan", cli_output=json.dumps(plan))
        self.assertEqual(result, 0)
        forwarded = json.loads(output)
        self.assertEqual(forwarded["planId"], plan["planId"])
        self.assertEqual(forwarded["from"], "0.56.0")
        self.assertFalse(forwarded["requiresApproval"])
        self.assertEqual(forwarded["steps"], ["COMPATIBLE", "COMPATIBLE", "COMPATIBLE"])
        self.assertNotIn("private", output)
        self.assertNotIn("never-forward", output)

    def test_invalid_chain_payload_never_reaches_operator(self):
        base = {"state": "UPGRADE_COMPATIBLE", "planId": "d" * 64,
                "from": "0.56.0", "to": "0.58.1"}
        for bad in ("COMPATIBLE", ["COMPATIBLE", "/private/leak"],
                    ["COMPATIBLE", {"raw_sql": "SELECT secret"}],
                    ["COMPATIBLE"] * 65):
            with self.subTest(bad=repr(bad)[:60]):
                calls, result, output = self.invoke(
                    "plan", cli_output=json.dumps({**base, "steps": bad}))
                self.assertEqual(result, "G7_UPGRADE_HOST_OUTPUT_INVALID")
                self.assertEqual(output, "")
                self.assertTrue(any(call[:2] == ["docker", "run"] for call in calls))

    def test_all_direct_entrypoints_block_before_stop(self):
        for action in ("auto", "apply", "restore"):
            for case in ("busy", "foreign_app"):
                calls, result, _ = self.invoke(action, **{case: True})
                self.assertIn(result, ("G7_DEPLOY_WRITER_RUNNING", "G7_DEPLOY_VOLUME_FOREIGN"))
                self.assertFalse(any("stop" in cmd or "create" in cmd for cmd in calls))
        for case in ("lost", "drift"):
            calls, result, _ = self.invoke("auto", **{case: True})
            self.assertNotEqual(result, 0)
            self.assertEqual(any("stop" in cmd for cmd in calls), case == "lost")
            self.assertFalse(any("G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER" in cmd for cmd in calls))

    def test_recheck_engine_after_stop_and_no_success_on_postflight_writer(self):
        for action in ("auto", "apply"):
            calls, result, _ = self.invoke(action, closing_write=True)
            self.assertEqual(result, "G7_DEPLOY_STALE_PLAN")
            self.assertTrue(any("stop" in c for c in calls))
            self.assertFalse(any("G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER" in c for c in calls))
            _, result, output = self.invoke(action, post_writer=True)
            self.assertEqual(result, "G7_DEPLOY_WRITER_RUNNING")
            self.assertNotIn("HOST_COMPLETE", output)

    def test_forbidden_scalar_diagnostics(self):
        for key in ("action", "decision", "step", "recovery", "planHash"):
            self.assertEqual(upgrade.safe_diagnostic({"state":"BLOCKED", key:"PRIVATE_CANARY_SECRET"}),
                             {"state":"BLOCKED"})
        for key, invalid in (("code","G7_PRIVATE_CANARY_SECRET"), ("phase", 123), ("retryable", 123),
                             ("from", 123), ("requiresApproval", "true"), ("stage", "PRIVATE_CANARY")):
            with self.assertRaises(upgrade.Blocked):
                upgrade.safe_diagnostic({"state":"BLOCKED", key:invalid})

    def test_restore_racing_existing_volume_never_mkdir_or_chown(self):
        calls = []
        def fake(command, **kwargs):
            calls.append(command)
            output = ""
            if "config" in command:
                output = json.dumps(config())
            elif command[:3] == ["docker", "image", "inspect"]:
                output = json.dumps([image("app" if command[-1] == APP else "migrator")])
            elif command[:3] == ["docker", "volume", "inspect"] and command[-1] == "new-recovery":
                # Another actor created this name after our ls check. Docker
                # create is idempotent; it MUST NOT authorize touching its data.
                output = json.dumps([{"Labels": {"owner": "someone-else"}}])
            elif command[:3] == ["docker", "volume", "inspect"]:
                output = "[{}]"
            return subprocess.CompletedProcess(command, 0, output, "")
        with patch.object(upgrade, "observe", side_effect=lambda *args: observation()), patch.object(upgrade, "run", side_effect=fake), self.assertRaisesRegex(upgrade.Blocked, "RESTORE_TARGET_NOT_EMPTY"):
            upgrade.main([".env.example", "restore", "--backup", "a" * 36, "--restore-volume", "new-recovery"])
        self.assertFalse(any("G7_UPGRADE_MAINTENANCE_ACK=APP_STOPPED_BY_HOST_HELPER" in call for call in calls))


if __name__ == "__main__":
    unittest.main()

"""#284 contracts for the project guide, context, routing and usage collector."""
from contextlib import redirect_stderr, redirect_stdout
import copy
from io import StringIO
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import tomllib
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import workflow_context as context
import workflow_route as routing
import workflow_usage as usage

ROOT = Path(__file__).resolve().parents[2]
THREADS = [f"00000000-0000-0000-0000-00000000000{i}" for i in range(1, 5)]


class WorkflowDocs(unittest.TestCase):
    def test_instruction_budget_and_references(self):
        root_text = (ROOT / "AGENTS.md").read_text()
        self.assertTrue(8192 <= len(root_text.encode()) <= 16384)
        paths = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z",
                                        "--cached", "--others", "--exclude-standard"]).decode().split("\0")
        instructions = {ROOT / p for p in paths if Path(p).name in {"AGENTS.md", "AGENTS.override.md"}}
        for path in instructions:
            total = sum((parent / name).stat().st_size
                        for parent in (path.parent, *path.parents[1:])
                        if parent.is_relative_to(ROOT)
                        for name in ("AGENTS.md", "AGENTS.override.md")
                        if parent / name in instructions and (parent / name).is_file())
            self.assertLessEqual(total, 32768)
        self.assertNotRegex(root_text, r"(?m)^#+ .*\d{4}-\d{2}-\d{2}")
        for term in ("독립 QA", "NOT RUN", "PR 0", "GitHub Actions 0", "Owner GO",
                     "비강제", "#283", "remote_repo_token", "Current", "S3", "ADR-004"):
            self.assertIn(term, root_text)
        docs = ["AGENTS.md", "README.md", "out/CodexWorkflow.md", "out/WorkflowReferences.md", "out/Issue284.md"]
        for name in docs:
            source = ROOT / name
            for target in re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", source.read_text()):
                if "://" in target or target.startswith("mailto:"):
                    continue
                path, sep, anchor = target.partition("#")
                checked = (source.parent / path).resolve() if path else source
                self.assertTrue(checked.is_relative_to(ROOT) and checked.is_file(), (name, target))
                if sep:
                    headings = re.findall(r"(?m)^#+ (.+)$", checked.read_text())
                    slugs = {re.sub(r"[^\w -]", "", line.lower()).replace(" ", "-") for line in headings}
                    self.assertIn(anchor, slugs)

    def test_project_config_and_custom_roles(self):
        config = tomllib.loads((ROOT / ".codex/config.toml").read_text())
        self.assertEqual(config, {"model": "gpt-6.3-astra", "model_reasoning_effort": "medium",
                                  "agents": {"enabled": True, "max_depth": 1, "max_concurrent_threads_per_session": 2}})
        expected = {"reviewer": ("gpt-6.2-sol", "high"), "architect": ("gpt-6.3-astra", "high"),
                    "explorer": ("gpt-6-luna", "medium"), "developer": ("gpt-6.2-sol", "medium"),
                    "visual-qa": ("gpt-6.1-terra", "medium")}
        for name, model in expected.items():
            config = tomllib.loads((ROOT / f".codex/agents/{name}.toml").read_text())
            self.assertEqual(config["name"], name)
            self.assertEqual((config["model"], config["model_reasoning_effort"]), model)
            self.assertEqual(config["features"], {"apps": False, "plugins": False})
            self.assertIn("Leave spawning", config["developer_instructions"])
            self.assertIn("remote writes", config["developer_instructions"])


class ContextAndRouting(unittest.TestCase):
    def test_286_route_and_independent_review(self):
        for path, risk in ((".codex/config.toml", "R3"),
                           ("src/tests/test_verify_local.py", "R3"), ("src/vitest.config.ts", "R3"),
                           ("src/tests/test_release_local.py", "R3"),
                           ("src/features/cad-viewer/viewer.tsx", "R2"),
                           ("src/features/cad-list/scene-build-status.tsx", "R2"),
                           ("src/domain/scene-payload.ts", "R2"),
                           ("src/scripts/offline_bundle.py", "R3"), ("src/scripts/offline_oci.py", "R3"),
                           ("src/scripts/offline_fixture.py", "R3"), ("src/scripts/offline_evidence.py", "R3"),
                           ("src/scripts/test_offline_bundle.py", "R3"), ("src/scripts/verify_local_offline.py", "R3"),
                           ("src/scripts/g7-deploy.py", "R3"), ("src/scripts/g7-upgrade.py", "R3"),
                           ("src/viewers/core/source.ts", "R2"), ("src/server/scene/x.ts", "R2"),
                           ("src/features/master/display.tsx", "R1"), ("out/scene-note.md", "R0")):
            with self.subTest(path=path):
                options = dict(paths=[path], declared="R0", approved_pilot=True, already_open=0, already_created=0)
                auto = routing.route(**options, mode="auto", independent_available=True)
                self.assertEqual(auto["risk"], risk)
                self.assertEqual(auto["rootModel"], "gpt-6.3-astra")
                required = risk in ("R2", "R3")
                self.assertEqual(auto["rolePlan"], ["reviewer"] if required else [])
                for mode, available in (("single", True), ("auto", False)):
                    result = routing.route(**options, mode=mode, independent_available=available)
                    self.assertEqual(result["status"], "BLOCKED" if required else "PLAN")

    def test_cli_defaults_to_approved_auto_and_supports_per_run_rollback(self):
        def invoke(paths, *options):
            argv = ["workflow_route.py", "--base", "a" * 40, "--risk", "R0", *options]
            with (mock.patch.object(sys, "argv", argv),
                  mock.patch.object(routing.verify, "source_state", return_value={"paths": paths}),
                  redirect_stdout(StringIO()) as output):
                status = routing.main()
            return status, json.loads(output.getvalue())

        for path, risk in (("out/Guide.md", "R0"), ("src/domain/query.ts", "R1")):
            with self.subTest(path=path):
                status, default = invoke([path])
                self.assertEqual((status, default["mode"], default["risk"]), (0, "auto", risk))
                self.assertFalse(default["useLegacySequence"])
                self.assertEqual(default["rolePlan"], [])
                self.assertEqual(invoke([path], "--pilot-owner-approved"), (status, default))
                status, legacy = invoke([path], "--legacy-sequence")
                self.assertEqual(status, 0)
                self.assertTrue(legacy["useLegacySequence"])
                self.assertEqual(legacy["executionBoundary"], "separate-hard-off-cli")
                self.assertEqual(legacy["rolePlan"], ["reviewer"])

        for path, risk in (("src/server/auth.ts", "R2"), ("src/AGENTS.override.md", "R3")):
            with self.subTest(path=path):
                status, automatic = invoke([path])
                self.assertEqual((status, automatic["risk"]), (0, risk))
                self.assertFalse(automatic["useLegacySequence"])
                self.assertTrue(automatic["reviewRequired"])
                self.assertEqual(automatic["rolePlan"], ["reviewer"])
                self.assertEqual(automatic["executionBoundary"], "builtin")
                status, blocked = invoke([path], "--review-unavailable")
                self.assertEqual((status, blocked["status"]), (1, "BLOCKED"))

        with redirect_stderr(StringIO()) as error, self.assertRaises(SystemExit) as rejected:
            invoke(["out/Guide.md"], "--legacy-sequence", "--pilot-owner-approved")
        self.assertEqual(rejected.exception.code, 2)
        self.assertIn("not allowed with argument", error.getvalue())

    def test_context_cannot_inherit_unassigned_cases_or_stale_evidence(self):
        plan = {
            "issue": 284, "issue_url": "https://github.com/planner77/layoutManager/issues/284",
            "issue_body_sha256": "a" * 64, "design": "out/Issue284.md", "risk": "R3",
            "risk_reason": "gate changes", "requirements": ["R1"], "non_goals": [], "changed_paths": [],
            "verification": {"profile": "high-risk", "reason": "gate changes"}, "open_items": [],
            "cases": [
                {"ac": "AC01", "tc": "TC01", "criteria": "valid root policy", "paths": ["AGENTS.md"],
                 "symbols": [], "references": ["out/IssueEvidence/284.md"], "regressions": []},
                {"ac": "AC02", "tc": "TC02", "criteria": "unrelated", "paths": ["README.md"],
                 "symbols": [], "references": ["out/Issue284.md"], "regressions": []},
            ],
            "handoffs": {"reviewer": {"ac_ids": ["AC01"], "write_paths": [], "deliverable": "review summary"}},
        }
        state = {"base": "a" * 40, "head": "a" * 40, "tree": "b" * 40, "fingerprint": "c" * 64, "paths": []}
        with tempfile.TemporaryDirectory() as directory, mock.patch.object(context.verify, "source_state", return_value=state):
            fixture = Path(directory)
            with mock.patch.object(context.verify, "ROOT", fixture):
                for rel in ("AGENTS.md", "README.md", "out/IssueEvidence/284.md", "out/Issue284.md"):
                    path = fixture / rel
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text("fixture")
                for path, level in (("src/domain/scene-payload.ts", "R2"), ("src/scripts/offline_bundle.py", "R3"), ("src/scripts/offline_oci.py", "R3"),
                           ("src/scripts/offline_fixture.py", "R3"), ("src/scripts/offline_evidence.py", "R3"),
                           ("src/scripts/test_offline_bundle.py", "R3"), ("src/scripts/verify_local_offline.py", "R3"),
                           ("src/scripts/g7-deploy.py", "R3")):
                    state["paths"] = [path]
                    with self.assertRaisesRegex(ValueError, "below source classification"):
                        context.seal({**plan, "risk": "R1"}, state["base"])
                    with self.assertRaisesRegex(ValueError, "high-risk"):
                        context.seal({**plan, "risk": level, "verification": {"profile": "standard", "reason": "test"}},
                                     state["base"])
                    context.seal({**plan, "risk": level}, state["base"])
                state["paths"] = []
                packet = context.seal(plan, state["base"])
                slice_ = context.view(packet, "reviewer", "a" * 64)
                self.assertEqual([case["tc"] for case in slice_["cases"]], ["TC01"])
                self.assertEqual(list(slice_["reference_sha256"]), ["out/IssueEvidence/284.md"])
                with self.assertRaisesRegex(ValueError, "stale"):
                    context.view(packet, "reviewer", "b" * 64)
                (fixture / "out/IssueEvidence/284.md").write_text("updated evidence")
                with self.assertRaisesRegex(ValueError, "stale"):
                    context.view(packet, "reviewer", "a" * 64)
                (fixture / "out/IssueEvidence/284.md").write_text("fixture")
                state["fingerprint"] = "d" * 64
                with self.assertRaisesRegex(ValueError, "stale"):
                    context.view(packet, "reviewer", "a" * 64)
                plan["handoffs"]["reviewer"]["write_paths"] = ["AGENTS.md"]
                with self.assertRaisesRegex(ValueError, "writes outside"):
                    context.seal(plan, state["base"])

    def test_routes_default_fail_closed_and_bound_delegation(self):
        defaults = dict(paths=["out/Issue215.md"], declared="R0", mode="auto", approved_pilot=True,
                        independent_available=True, already_open=0, already_created=0)

        def decide(**changes):
            return routing.route(**(defaults | changes))

        self.assertEqual(decide()["rolePlan"], [])
        self.assertEqual(decide(declared="R1")["rolePlan"], [])
        self.assertEqual(decide(approved_pilot=False)["rolePlan"], ["reviewer"])
        self.assertEqual(decide(paths=["src/server/auth.ts", "out/Issue215.md"])["risk"], "R2")
        self.assertEqual(decide(paths=["src/unidentified.fixture"])["risk"], "R2")
        self.assertEqual(decide(paths=["src/scripts/release_local.py"])["risk"], "R3")
        self.assertEqual(decide(declared="R3", mode="single")["status"], "BLOCKED")
        self.assertEqual(decide(declared="R2", independent_available=False)["status"], "BLOCKED")
        worker = dict(declared="R1", role="developer", reason="independent", distinct_work=True)
        blocked = decide(**(worker | {"declared": "R3"}), independent_available=False)
        self.assertEqual((blocked["status"], blocked["rolePlan"], blocked["executionBoundary"]),
                         ("BLOCKED", [], "no-spawn"))
        self.assertEqual(decide(**worker)["rolePlan"], ["developer"])
        self.assertEqual(decide(**worker)["executionBoundary"], "builtin")
        self.assertEqual(decide()["executionBoundary"], "no-spawn")
        self.assertEqual(decide(**worker, shared_state=True)["rolePlan"], [])
        self.assertEqual(decide(**worker, mode="single")["rolePlan"], [])
        self.assertEqual(decide(**worker, mode="multi", already_created=2)["rolePlan"], [])
        self.assertEqual(decide(**worker, already_open=2, already_created=2, approved_extra=True)["rolePlan"], [])
        self.assertEqual(decide(**worker, already_created=2, approved_extra=True)["rolePlan"], ["developer"])
        self.assertEqual(decide(declared="R2", already_open=1, already_created=1)["rolePlan"], ["reviewer"])
        diagnosis = dict(declared="R1", reason="diagnosis", role="architect")
        self.assertEqual(decide(**diagnosis, failures=1)["rolePlan"], [])
        self.assertEqual(decide(**diagnosis, failures=2)["rolePlan"], ["architect"])

    def test_agent_instructions_cannot_bypass_independent_review_in_pilot_single_mode(self):
        options = dict(declared="R0", mode="single", approved_pilot=True,
                       independent_available=False, already_open=0, already_created=0)
        for path in ("AGENTS.md", "AGENTS.override.md", "src/features/AGENTS.md",
                     "src/features/AGENTS.override.md"):
            with self.subTest(path=path):
                decision = routing.route(paths=[path], **options)
                self.assertEqual((decision["risk"], decision["status"]), ("R3", "BLOCKED"))
                self.assertTrue(decision["reviewRequired"])
        ordinary = routing.route(paths=["docs/AGENTS-guide.md", "src/features/README.md"], **options)
        self.assertEqual((ordinary["risk"], ordinary["status"]), ("R0", "PLAN"))
        self.assertFalse(ordinary["reviewRequired"])

    def test_source_exclusions_preserve_visible_agent_instructions_for_routing(self):
        options = dict(declared="R0", mode="single", approved_pilot=True,
                       independent_available=False, already_open=0, already_created=0)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            readme = root / "README.md"
            readme.write_text("baseline\n")
            (root / ".gitignore").write_text("/data/\n")
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                            "commit", "-qm", "baseline"], cwd=root, check=True)
            base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            with mock.patch.object(routing.verify, "ROOT", root):
                baseline = routing.verify.source_state(base)
                for rel in ("out/IssueEvidence/284.md", "data/AGENTS.override.md"):
                    path = root / rel
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text("ignored for source identity\n")
                self.assertEqual(routing.verify.source_state(base), baseline)

                instruction = "out/IssueEvidence/AGENTS.override.md"
                (root / instruction).write_text("visible agent instruction\n")
                state = routing.verify.source_state(base)
                self.assertEqual(state["paths"], [instruction])
                self.assertTrue(state["dirty"])
                self.assertNotEqual(state["fingerprint"], baseline["fingerprint"])
                readme.write_text("updated\n")
                state = routing.verify.source_state(base)
                self.assertEqual(state["paths"], ["README.md", instruction])
                decision = routing.route(paths=state["paths"], **options)
                self.assertEqual((decision["risk"], decision["status"]), ("R3", "BLOCKED"))


class CodexUsage(unittest.TestCase):
    def test_forked_history_is_accounted_only_in_its_own_rollout(self):
        threads = THREADS[:3]
        turns = [f"00000000-0000-0000-0000-00000000001{i}" for i in range(3)]

        def record(kind, **payload):
            return {"type": kind, "payload": payload}

        def task(kind, number):
            turn = turns[number]
            return record("event_msg", type=kind, turn_id=turn, root_turn_id=turns[0], turn_attribution={
                "turn_id": turn, "root_turn_id": turns[0],
                "parent_turn_id": turns[number - 1] if number else None,
            })

        def meta(number, history=None):
            if history is None:
                return record("session_meta", id=threads[number], source="exec")
            parent = threads[number - 1]
            agent = "/root/child/grandchild" if number == 2 else "/root/child"
            return record("session_meta", id=threads[number], forked_from_id=parent, parent_thread_id=parent,
                          subagent_history_start_ordinal=history,
                          source={"subagent": {"thread_spawn": {"parent_thread_id": parent, "agent_path": agent}}})

        def counts(i, c, o, r):
            return dict(zip(usage.TOKEN_FIELDS, (i, c, o, r)))

        def owned(number, model, counts, spawn=None):
            rows = [task("task_started", number), record("turn_context", model=model, effort="medium"),
                    record("event_msg", type="token_count", info={"total_token_usage": counts})]
            if spawn:
                rows += [record("response_item", type="function_call", name="spawn_agent", call_id=spawn)]
            return rows

        def close(number, spawn, agent):
            return [record("response_item", type="function_call_output", call_id=spawn,
                           output=json.dumps({"task_name": agent})), task("task_complete", number)]

        root_counts = counts(100, 60, 10, 4)
        root_prefix = [meta(0), *owned(0, "root-model", root_counts, "spawn1")]
        child_meta = meta(1, len(root_prefix))
        child_owned = owned(1, "child-model", counts(40, 10, 8, 1), "spawn2")
        child_prefix = [child_meta, *root_prefix[1:], *child_owned]
        logs = [
            [*root_prefix, *close(0, "spawn1", "/root/child")],
            [child_meta, *root_prefix, *child_owned, *close(1, "spawn2", "/root/child/grandchild")],
            [meta(2, len(child_prefix)), *child_prefix,
             *owned(2, "grandchild-model", counts(15, 5, 4, 0)), task("task_complete", 2)],
        ]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            def write(name, rows):
                path = root / name
                path.write_text("\n".join(json.dumps(row) if row is not None else "" for row in rows))
                return str(path)
            events = write("cli", [{"type": "thread.started", "thread_id": threads[0]},
                                  {"type": "turn.started"}, {"type": "turn.completed", "usage": root_counts}])
            paths = [write(f"rollout-{i}", rows) for i, rows in enumerate(logs)]
            attempt = {"events": events, "rollouts": paths, "phase": "verify",
                       "model": "root-model", "effort": "medium", "spawn_reason": "qa", "wall_seconds": 1}
            spec = {"issue": "284", "run": "forked", "workflow": "candidate", "attempts": [attempt]}
            result = usage.measure(spec)
            self.assertEqual(result["usage"], counts(155, 75, 22, 5))
            self.assertEqual(result["totalTokens"], 177)
            first = result["attempts"][0]
            self.assertEqual(first["usageCoverage"], "COMPLETE_OBSERVED_TREE")
            self.assertEqual(first["maxDepthObserved"], 2)
            self.assertEqual(first["spawnCountObserved"], 2)
            self.assertEqual([agent["closedTurns"] for agent in first["agents"]], [1, 1, 1])
            self.assertEqual([[model["model"] for model in agent["modelEffort"]] for agent in first["agents"]],
                             [["root-model"], ["child-model"], ["grandchild-model"]])
            self.assertEqual([agent["spawnPaths"] for agent in first["agents"]],
                             [["/root/child"], ["/root/child/grandchild"], []])
            changed = copy.deepcopy(spec)
            changed["attempts"][0]["rollouts"].pop()
            self.assertIsNone(usage.measure(changed)["totalTokens"])

            mutations = [
                ("missing ordinal", lambda rows: rows[0]["payload"].pop("subagent_history_start_ordinal"), "duplicate"),
                ("boolean ordinal", lambda rows: rows[0]["payload"].update(subagent_history_start_ordinal=True), "metadata"),
                ("unbounded ordinal", lambda rows: rows[0]["payload"].update(subagent_history_start_ordinal=1_000_001), "metadata"),
                ("inconsistent fork", lambda rows: rows[0]["payload"].update(forked_from_id=threads[0]), "metadata"),
                ("inconsistent top parent", lambda rows: rows[0]["payload"].update(parent_thread_id=threads[0]), "metadata"),
                ("inconsistent inherited parent", lambda rows: rows[1]["payload"].update(id=THREADS[3]), "parent identity"),
                ("inconsistent inherited metadata", lambda rows: rows[1]["payload"].update(
                    subagent_history_start_ordinal=len(root_prefix) + 1), "measured parent"),
                ("extra metadata", lambda rows: rows.insert(2, meta(0)), "duplicate"),
                ("truncated history", lambda rows: rows.__delitem__(slice(3, None)), "truncated"),
                ("blank physical record", lambda rows: rows.insert(3, None), "physical record"),
                ("ordinary event at boundary", lambda rows: rows[0]["payload"].update(subagent_history_start_ordinal=3), "boundary"),
            ]
            for name, mutate, message in mutations:
                with self.subTest(name=name):
                    rows = copy.deepcopy(logs[2])
                    mutate(rows)
                    write("rollout-2", rows)
                    with self.assertRaisesRegex(ValueError, message):
                        usage.measure(spec)

            rows = copy.deepcopy(logs[2])
            inherited_start = 1 + len(root_prefix)
            rows[0]["payload"]["subagent_history_start_ordinal"] = inherited_start - 1
            write("rollout-2", rows[:inherited_start + 1])
            with self.assertRaisesRegex(ValueError, "measured parent"):
                usage.measure(spec)

            original = Path(write("rollout-2", logs[2]))
            original.write_text(original.read_text().replace('"subagent_history_start_ordinal":',
                               '"subagent_history_start_ordinal": 2, "subagent_history_start_ordinal":', 1))
            with self.assertRaisesRegex(ValueError, "duplicate event field"):
                usage.measure(spec)

            later_turn = THREADS[3]
            later_start = record("event_msg", type="task_started", turn_id=later_turn, root_turn_id=turns[0],
                                 turn_attribution={"turn_id": later_turn, "root_turn_id": turns[0],
                                                   "parent_turn_id": turns[1]})
            later_complete = record("event_msg", type="task_complete", turn_id=later_turn, root_turn_id=turns[0])
            snapshot = record("event_msg", type="token_count", info={"total_token_usage": counts(99, 50, 10, 1)})
            write("rollout-2", [*logs[2], later_start, later_complete])
            partial = usage.measure(spec)
            self.assertIsNone(partial["totalTokens"])
            self.assertEqual(partial["attempts"][0]["agents"][2]["closedTurns"], 2)
            self.assertEqual(partial["attempts"][0]["observedUsage"], counts(155, 75, 22, 5))
            write("rollout-2", [*logs[2], later_start, snapshot, later_complete])
            self.assertEqual(usage.measure(spec)["attempts"][0]["usageCoverage"], "COMPLETE_OBSERVED_TREE")
            for parent, root_turn in ((threads[0], threads[0]), (turns[0], turns[0]), (turns[1], threads[0])):
                with self.subTest(parent=parent, root=root_turn):
                    false_start = copy.deepcopy(later_start)
                    false_start["payload"]["root_turn_id"] = root_turn
                    false_start["payload"]["turn_attribution"].update(parent_turn_id=parent, root_turn_id=root_turn)
                    false_complete = copy.deepcopy(later_complete)
                    false_complete["payload"]["root_turn_id"] = root_turn
                    write("rollout-2", [*logs[2], false_start, snapshot, false_complete])
                    with self.assertRaisesRegex(ValueError, "measured parent"):
                        usage.measure(spec)
            write("rollout-2", [*logs[2], later_start])
            self.assertIsNone(usage.measure(spec)["totalTokens"])
            no_attribution = copy.deepcopy(later_start)
            del no_attribution["payload"]["turn_attribution"]
            write("rollout-2", [*logs[2], no_attribution, later_complete])
            with self.assertRaisesRegex(ValueError, "turn attribution"):
                usage.measure(spec)
            for root_turn in (None, turns[1]):
                with self.subTest(terminal_root=root_turn):
                    malformed = copy.deepcopy(later_complete)
                    if root_turn is None:
                        del malformed["payload"]["root_turn_id"]
                    else:
                        malformed["payload"]["root_turn_id"] = root_turn
                    write("rollout-2", [*logs[2], later_start, malformed])
                    with self.assertRaisesRegex(ValueError, "completion does not match an owned start"):
                        usage.measure(spec)
            write("rollout-2", [*logs[2], later_complete, later_start])
            with self.assertRaisesRegex(ValueError, "completion does not match an owned start"):
                usage.measure(spec)
            write("rollout-2", [*logs[2][:-1], later_start, logs[2][-1], later_complete])
            with self.assertRaisesRegex(ValueError, "overlapping or repeated forked rollout start"):
                usage.measure(spec)
            write("rollout-2", [*logs[2], snapshot])
            with self.assertRaisesRegex(ValueError, "token snapshot outside an owned turn"):
                usage.measure(spec)

    def test_threads_attempts_subsets_and_unknown(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            def write(name, rows):
                target = root / name
                target.write_text("\n".join(json.dumps(row) for row in rows))
                return str(target)

            def counts(i, c, o, r):
                return dict(zip(usage.TOKEN_FIELDS, (i, c, o, r)))

            def log(i, count, extra=()):
                source = {"subagent": {"thread_spawn": {"parent_thread_id": THREADS[0], "agent_path": "/root/check",
                                                        "agent_role": "reviewer"}}} if i == 1 else "exec"
                return write(f"rollout-{i}", [
                    {"type": "session_meta", "payload": {"id": THREADS[i], "source": source, "base_instructions": "sk-synthetic-token"}},
                    {"type": "event_msg", "payload": {"type": "task_started", "turn_id": THREADS[i]}},
                    {"type": "turn_context", "payload": {"model": "gpt-6.2-sol", "effort": "medium"}},
                    {"type": "event_msg", "payload": {"type": "token_count", "info": {"total_token_usage": counts(1, 0, 1, 0)}}},
                    *({"type": "response_item", "payload": payload} for payload in extra),
                    {"type": "event_msg", "payload": {"type": "token_count", "info": {"total_token_usage": count}}},
                    {"type": "event_msg", "payload": {"type": "task_complete", "turn_id": THREADS[i]}},
                ])

            def event(i, count):
                return write(f"events-{i}", [{"type": "thread.started", "thread_id": THREADS[i]}, {"type": "turn.started"},
                    {"type": "item.completed", "item": {"type": "agent_message", "text": "sk-synthetic-token"}},
                    {"type": "turn.completed", "usage": count}])

            def attempt(events, rollouts):
                return {"events": events, "rollouts": rollouts, "model": "gpt-6.2-sol",
                        "effort": "medium", "phase": "verify", "spawn_reason": "qa", "wall_seconds": 2.3}

            a, b, c = counts(100, 60, 10, 4), counts(40, 10, 8, 1), counts(20, 5, 4, None)
            first = attempt(event(0, a), [log(0, a, [
                {"type": "function_call", "name": "spawn_agent", "call_id": "x", "arguments": "sk-synthetic-token"},
                {"type": "function_call_output", "call_id": "x", "output": '{"task_name":"/root/check"}'},
            ]), log(1, b)])
            retry = attempt(event(2, c), [log(2, c)])
            spec = {"issue": "284", "run": "fixture", "workflow": "candidate", "attempts": [first, retry]}
            result = usage.measure(spec)
            self.assertEqual(result["totalTokens"], 182)
            self.assertEqual(result["uncachedInputTokens"], 85)
            self.assertIsNone(result["usage"]["reasoning_output_tokens"])
            self.assertEqual(result["attempts"][0]["spawnCountObserved"], 1)
            self.assertEqual(result["attempts"][0]["maxDepthObserved"], 1)
            self.assertNotIn("sk-synthetic-token", json.dumps(result))
            changed = copy.deepcopy(spec)
            changed["attempts"][0]["rollouts"].pop()
            self.assertIsNone(usage.measure(changed)["totalTokens"])
            changed["attempts"].append(retry)
            with self.assertRaisesRegex(ValueError, "duplicate thread"):
                usage.measure(changed)
            for item in (first["events"], first["rollouts"][1]):
                path = Path(item)
                content = path.read_text()
                path.write_text("\n".join(content.splitlines()[:-1]))
                self.assertIsNone(usage.measure(spec)["totalTokens"])
                path.write_text(content)
            resumed = copy.deepcopy(spec)
            second_event = write("resume", [
                {"type": "thread.started", "thread_id": THREADS[0]}, {"type": "turn.started"},
                {"type": "turn.completed", "usage": counts(5, 1, 6, 0)},
            ])
            resumed["attempts"][0]["events"] = [first["events"], second_event]
            self.assertIsNone(usage.measure(resumed)["totalTokens"])
            with Path(first["rollouts"][0]).open("a") as history:
                for payload in ({"type": "task_started", "turn_id": THREADS[3]},
                                {"type": "token_count", "info": {"total_token_usage": counts(105, 61, 16, 4)}},
                                {"type": "task_complete", "turn_id": THREADS[3]}):
                    history.write("\n" + json.dumps({"type": "event_msg", "payload": payload}))
            self.assertEqual(usage.measure(resumed)["totalTokens"], 193)


if __name__ == "__main__":
    unittest.main()

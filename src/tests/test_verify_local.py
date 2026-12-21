"""Contract tests for the local verifier; no application test duplication."""
import contextlib
import io
import json
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[2]
CLI = ROOT / "src/scripts/verify_local.py"
SPEC = importlib.util.spec_from_file_location("verify_local", CLI)
VERIFY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VERIFY)
DOCKER_SPEC = importlib.util.spec_from_file_location("verify_local_docker", ROOT / "src/scripts/verify_local_docker.py")
DOCKER_VERIFY = importlib.util.module_from_spec(DOCKER_SPEC)
DOCKER_SPEC.loader.exec_module(DOCKER_VERIFY)


class VerifyLocalContract(unittest.TestCase):
    def fixture_root(self) -> tuple[Path, str]:
        directory = tempfile.TemporaryDirectory(prefix="verify-local-284-")
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        (root / "src/scripts").mkdir(parents=True)
        (root / "out/IssueEvidence").mkdir(parents=True)
        (root / "src/package.json").write_text('{"name":"fixture","version":"0.0.0"}')
        (root / "src/package-lock.json").write_text('{"name":"fixture","version":"0.0.0"}')
        (root / ".gitignore").write_text("/data/\n")
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "add", "."], cwd=root, check=True)
        subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                        "commit", "-qm", "baseline"], cwd=root, check=True)
        base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
        return root, base

    def invoke(self, root: Path, *args: str, env=None):
        return subprocess.run([sys.executable, str(CLI), *args, "--root", str(root)],
                              cwd=root, capture_output=True, text=True, env=env)

    def test_288_empty_suite(self):
        with tempfile.TemporaryDirectory() as td, patch.object(VERIFY, "ROOT", Path(td)), patch.object(VERIFY, "LOGS", Path(td)):
            (Path(td) / "src").mkdir()
            for case in ("offline-bundle-contract", "offline-bundle-docker"):
                item = VERIFY.command([sys.executable, "-c", "print('Ran 0 tests in 0.001s')"])
                item.update(id=case)
                self.assertEqual(VERIFY.run_case(item,case,[],"a"*64)["status"], "FAIL")

    def test_288_selection(self):
        for name in ("offline_bundle", "offline_oci", "offline_fixture", "offline_evidence", "test_offline_bundle", "verify_local_offline",
                     "g7-deploy", "g7-upgrade"):
            path = f"src/scripts/{name}.py"
            with self.subTest(path=path):
                risks, _ = VERIFY.infer_risks([path], [], "high-risk")
                self.assertTrue({"deploy", "oci", "worker", "recovery"} <= set(risks))
                for profile in ("docs", "standard"):
                    with self.assertRaises(ValueError):
                        VERIFY.infer_risks([path], [], profile)
                ids = [x["id"] for x in VERIFY.manifest("high-risk", risks, [path]) if x["required"]]
                self.assertTrue({"offline-bundle-contract", "offline-bundle-docker", "cli-contract",
                                 "workflow-contract", "release-local-contract", "worker-release-contract",
                                 "recovery-docker", "g7-compose"} <= set(ids))
                self.assertLess(ids.index("docker-roles"), ids.index("offline-bundle-docker"))

    def test_286_single_path_required_manifest(self):
        base = {"preflight", "prisma-generate", "typecheck", "lint", "build", "app-smoke"}
        common = {"g7-policy", "g7-upgrade-policy", "oci-negative", "docker-roles"}
        scene = {"affected-integration", "scene-browser", "scene-worker-integration",
                 "scene-worker-oci", "scene-http-oci-viewer"}
        for path, risk, ui in (
            ("src/features/cad-viewer/viewer.tsx", "scene", True),
            ("src/features/cad-list/scene-build-status.tsx", "scene", True),
            ("src/domain/scene-payload.ts", "scene", False),
            ("src/viewers/core/source.ts", "scene", False),
            ("src/server/scene/scene-repository.ts", "scene", False),
            ("src/scripts/g7-deploy.py", "deploy", False),
            ("src/scripts/g7-upgrade.py", "deploy", False),
            ("src/scripts/verify_local.py", "deploy", False),
            ("src/tests/test_verify_local.py", "deploy", False),
            ("src/vitest.config.ts", "deploy", False),
        ):
            with self.subTest(path=path):
                risks, _ = VERIFY.infer_risks([path], [], "high-risk")
                self.assertEqual(risks, ["deploy", "oci", "recovery", "worker"] if path.endswith(("g7-deploy.py", "g7-upgrade.py")) else [risk])
                for profile in ("standard", "docs"):
                    with self.assertRaises(ValueError):
                        VERIFY.infer_risks([path], [], profile)
                unit = ["tests/unit/viewer-source.test.ts"] if ui else []
                browser = ["tests/e2e/viewer.spec.ts"] if ui else []
                plan = VERIFY.manifest("high-risk", risks, [path], selected_unit=unit, selected_e2e=browser)
                cases = {c["id"]: c for c in plan if c["required"]}
                expected = base | common | (scene if risk == "scene" else {"affected-browser"})
                if path.endswith(("g7-deploy.py", "g7-upgrade.py")):
                    expected.update({"g7-compose", "offline-bundle-contract", "offline-bundle-docker",
                                     "cli-contract", "workflow-contract", "release-local-contract",
                                     "worker-release-contract", "recovery-contract", "recovery-docker",
                                     "scene-browser", "scene-worker-integration", "scene-worker-oci",
                                     "scene-http-oci-viewer"})
                if ui:
                    expected.add("selected-browser")
                if path.endswith("vitest.config.ts"):
                    expected.add("affected-integration")
                if path.endswith(("verify_local.py", "vitest.config.ts")):
                    expected.update({"cli-contract", "workflow-contract"})
                self.assertEqual(set(cases), expected)
                self.assertEqual(len(cases), len(plan))
                if risk == "scene":
                    self.assertEqual(cases["affected-integration"]["argv"],
                                     ["npx", "vitest", "run", "tests/integration/scene-persistence.test.ts", *unit])
                if ui:
                    self.assertEqual(cases["selected-browser"]["argv"], ["npx", "playwright", "test", *browser, "--reporter=line"])

    def test_286_ui_selection_is_independent_of_risk(self):
        for path in ("src/features/master/page.tsx", "src/features/master/unknown.ts",
                     "src/features/master/theme.css", "src/features/cad-viewer/viewer.tsx",
                     "src/features/cad-list/scene-build-status.tsx", "src/components/auth.tsx",
                     "src/app/scene-preview/page.tsx"):
            for unit, browser, missing in ((False, False, "--unit, --e2e"), (True, False, "--e2e"),
                                           (False, True, "--unit"), (True, True, None)):
                with self.subTest(path=path, missing=missing):
                    risks, _ = VERIFY.infer_risks([path], [], "high-risk")
                    profile = "high-risk" if risks else "standard"
                    selections = dict(selected_unit=["tests/unit/master-tree.test.ts"] if unit else [],
                                      selected_e2e=["tests/e2e/master.spec.ts"] if browser else [])
                    plan = VERIFY.manifest(profile, risks, [path], **selections)
                    cases = {c["id"]: c for c in plan if c["required"]}
                    self.assertEqual(cases.get("affected-review", {}).get("missing"), missing)
                    if not risks:
                        self.assertFalse({"docker-roles", "scene-browser", "affected-browser"} & cases.keys())
        paths = ["src/features/master/master-tree.ts"]
        plan = VERIFY.manifest("standard", [], paths)
        self.assertEqual([c["missing"] for c in plan if c["id"] == "affected-review"], ["--unit"])
        self.assertNotIn("affected-review", [c["id"] for c in VERIFY.manifest(
            "standard", [], paths, selected_unit=["tests/unit/master-tree.test.ts"])])

    def test_286_union_and_boundary(self):
        self.assertEqual(VERIFY.infer_risks(["src/domain/scenery.ts", "src/scripts/g7-upgrade-old.py",
                                            "out/scene-plan.md"], [], "standard")[0], [])
        paths = ["src/features/cad-viewer/viewer.tsx", "src/scripts/g7-upgrade.py"]
        risks, _ = VERIFY.infer_risks(paths, ["worker", "auth", "auth"], "high-risk")
        self.assertEqual(risks, ["auth", "deploy", "oci", "recovery", "scene", "worker"])
        plan = VERIFY.manifest("high-risk", risks, paths)
        ids = [c["id"] for c in plan]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(next(c["missing"] for c in plan if c["id"] == "affected-review"), "--unit, --e2e")
        for gate in ("g7-compose", "scene-worker-oci", "scene-http-oci-viewer"):
            self.assertLess(ids.index("docker-roles"), ids.index(gate))
        self.assertTrue({"worker-release-contract", "g7-browser", "affected-browser"} <= set(ids))

    def test_286_git_union_preserves_both_rename_ends(self):
        root, _ = self.fixture_root()

        def git(*args):
            return subprocess.check_output(["git", "-c", "user.name=Fixture", "-c",
                                            "user.email=fixture@example.invalid", *args], cwd=root, text=True).strip()

        def write(rel):
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(rel)

        outgoing, incoming = "src/scripts/offline_bundle.py", "src/scripts/offline_oci.py"
        old, new = "src/scripts/plain.py", "src/scripts/plain-renamed.py"
        deleted, edited = "src/scripts/verify_local_offline.py", "src/features/master/view.tsx"
        scene_out, scene_deleted = "src/domain/scene-old.ts", "src/viewers/core/source.ts"
        scene_dest = "src/domain/plain.ts"
        for path in (outgoing, old, deleted, edited, scene_out, scene_deleted):
            write(path)
        git("add", ".")
        git("commit", "-qm", "known paths")
        base = git("rev-parse", "HEAD")
        write("out/Guide.md")
        git("add", "out/Guide.md")
        git("commit", "-qm", "committed change")
        git("mv", scene_out, scene_dest)
        (root / scene_deleted).unlink()
        git("mv", outgoing, new)
        git("mv", old, incoming)
        (root / deleted).unlink()
        (root / edited).write_text("unstaged")
        for path in ("src/server/auth.ts", "src/generated/client.ts", "src/generated/AGENTS.md",
                     "out/FailureLedger.md", "out/IssueEvidence/286.md", "src/test-results/trace.zip"):
            write(path)
        with patch.object(VERIFY, "ROOT", root):
            paths = VERIFY.source_state(base)["paths"]
            with self.assertRaises(ValueError):
                VERIFY.source_state("not-a-sha")
        self.assertEqual(set(paths), {outgoing, incoming, old, new, deleted, edited, "out/Guide.md",
                                     scene_out, scene_dest, scene_deleted,
                                     "src/server/auth.ts", "src/generated/AGENTS.md"})
        self.assertEqual(VERIFY.infer_risks(paths, [], "high-risk")[0], ["auth", "deploy", "oci", "recovery", "scene", "worker"])

    def test_286_vitest_config_requires_real_runner_without_explicit_selection(self):
        plan = VERIFY.manifest("high-risk", ["deploy"], ["src/vitest.config.ts"])
        self.assertIn(["npx", "vitest", "run", "tests/unit/master-tree.test.ts"],
                      [c["argv"] for c in plan if c["required"]])

    def test_286_docs_cannot_record_unexecuted_selections(self):
        for options in ({"selected_unit": ["tests/unit/master-tree.test.ts"]},
                        {"selected_e2e": ["tests/e2e/master.spec.ts"]}):
            with self.subTest(options=options), self.assertRaisesRegex(ValueError, "docs"):
                VERIFY.manifest("docs", [], ["README.md"], **options)

    def test_286_zero_exit_does_not_cover_skipped_or_unreported_files(self):
        root, _ = self.fixture_root()
        for runner, flag, first, second, report in (
            ("vitest", "VERIFY_LOCAL_VITEST_REPORT", "tests/unit/a.test.ts", "tests/unit/b.test.ts",
             {"testResults": [{"name": str(root / "src/tests/unit" / (name + ".test.ts")),
                               "assertionResults": [{"status": status}]}
                              for name, status in (("a", "passed"), ("b", "pending"))]}),
            ("playwright", "PLAYWRIGHT_JSON_OUTPUT_FILE", "tests/e2e/a.spec.ts", "tests/e2e/b.spec.ts",
             {"suites": [{"suites": [{"specs": [{"file": name + ".spec.ts",
                         "tests": [{"results": [{"status": status}]}]}
                         for name, status in (("a", "passed"), ("b", "skipped"))]}]}]}),
        ):
            def fake_process(*args, env, **kwargs):
                if flag in env:
                    Path(env[flag]).write_text(json.dumps(report))
                return Mock(returncode=0, communicate=Mock(return_value=("", "")))

            with (patch.object(VERIFY, "ROOT", root), patch.object(VERIFY, "SRC", root / "src"),
                  patch.object(VERIFY, "LOGS", root / "data"),
                  patch.object(VERIFY.subprocess, "Popen", side_effect=fake_process)):
                for suffix, paths, expected in (("ok", [first], "PASS"), ("skip", [first, second], "FAIL"),
                                                ("missing", [first, second.replace("/b.", "/c.")], "FAIL")):
                    with self.subTest(runner=runner, suffix=suffix):
                        item = VERIFY.command(["npx", runner, "run" if runner == "vitest" else "test", *paths])
                        item["id"] = runner
                        result = VERIFY.run_case(item, suffix, [], "a" * 64)
                        self.assertEqual(result["status"], expected)

    def test_286_index_change_can_expand_scope_without_changing_worktree_bytes(self):
        root, _ = self.fixture_root()
        script = root / "src/scripts/verify_local_docs.py"
        script.write_text(
            "import subprocess\nfrom pathlib import Path\n"
            "p = Path('scripts/g7-upgrade.py')\n"
            "p.write_text('staged change')\n"
            "subprocess.run(['git', 'add', str(p)], check=True)\n"
            "p.write_text('original')\n")
        (script.parent / "g7-upgrade.py").write_text("original")
        shutil.copy(CLI.with_name("verify_local_docs_review.py"), script.parent)
        subprocess.run(["git", "add", "src"], cwd=root, check=True)
        subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                        "commit", "-qm", "tracked verifier and deployment script"], cwd=root, check=True)
        base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
        (root / "README.md").write_text("docs only")
        result = self.invoke(root, "run", "--issue", "286", "--base", base, "--profile", "docs",
                             "--docs-review", "Fixture QA reviewed docs")
        receipt = json.loads(result.stdout)
        run = json.loads((root / "data/verify-local" / (receipt["run"] + ".json")).read_text())
        self.assertEqual(run["start"]["source"]["paths"], ["README.md"])
        self.assertIn("src/scripts/g7-upgrade.py", run["end"]["source"]["paths"])
        self.assertTrue(all(c["status"] == "PASS" for c in run["cases"] if c["required"]))
        self.assertEqual((result.returncode, run["status"], run["stale"]), (1, "FAIL", True))

    def test_286_plan_run_selection_and_order(self):
        root, base = self.fixture_root()
        unit, e2e = "tests/unit/view.test.ts", "tests/e2e/view.spec.ts"
        for name in (unit, e2e, "features/cad-viewer/viewer.tsx"):
            path = root / "src" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("fixture")
        args = ["--issue", "286", "--base", base, "--profile", "high-risk", "--risk", "deploy",
                "--unit", unit, "--e2e", e2e]
        # Exercise CLI planning and dispatch, substituting only the expensive gate bodies.
        def execute(case, *_):
            return {**case, "status": "PASS", "exit_code": 0}
        with (patch.object(VERIFY, "ROOT", root), patch.object(VERIFY, "SRC", root / "src"),
              patch.object(VERIFY, "run_case", side_effect=execute) as dispatch,
              patch.object(VERIFY, "append_evidence") as append, patch.object(VERIFY, "probe", return_value="fixture")):
            for mode in ("plan", "run"):
                with patch.object(sys, "argv", [str(CLI), mode, *args]), contextlib.redirect_stdout(io.StringIO()) as output:
                    self.assertEqual(VERIFY.main(), 0)
                    if mode == "plan":
                        plan = json.loads(output.getvalue())
        actual = append.call_args.args[1]
        self.assertEqual(plan["selection_reason"], actual.get("selection_reason"))
        self.assertEqual(plan["selected_tests"], {"unit": [unit], "e2e": [e2e]})
        for side in ("start", "end"):
            self.assertEqual(plan["environment"], actual[side]["environment"])
            self.assertEqual(plan["selected_tests"], actual[side]["selected_tests"])
            self.assertEqual(actual[side]["risks"], ["deploy", "scene"])
        self.assertEqual([call.args[0]["id"] for call in dispatch.call_args_list], [c["id"] for c in plan["cases"]])
        for key in ("id", "argv", "cwd", "required", "why"):
            self.assertEqual([c[key] for c in plan["cases"]], [c[key] for c in actual["cases"]])

    def test_286_nonpass_and_source_drift_block_run(self):
        root, base = self.fixture_root()
        with patch.object(VERIFY, "SRC", root / "src"):
            plan = VERIFY.manifest("standard", [], [], selected_e2e=["tests/e2e/view.spec.ts"])
            browser = next(c for c in plan if c["id"] == "selected-browser")
            self.assertIn("missing", browser)
        with patch.object(VERIFY.shutil, "which", return_value=None):
            unavailable = VERIFY.manifest("standard", [], [])[0]
        for kind, item, status in (
            ("missing", unavailable, "NOT RUN"),
            ("runner", browser, "NOT RUN"),
            ("failure", VERIFY.command([sys.executable, "-c", "raise SystemExit(7)"]), "FAIL"),
            ("timeout", VERIFY.command([sys.executable, "-c", "import time; time.sleep(30)"], timeout=0.1), "NOT RUN"),
            ("skip", {**VERIFY.command([]), "skip": "fixture"}, "SKIP"),
            ("stale", VERIFY.command([sys.executable, "-c", "open('drift.ts','w').close()"]), "PASS"),
        ):
            with (self.subTest(kind=kind), patch.object(VERIFY, "ROOT", root),
                  patch.object(VERIFY, "SRC", root / "src"), patch.object(VERIFY, "LOGS", root / "data"),
                  patch.object(VERIFY, "probe", return_value="fixture"),
                  patch.object(VERIFY, "manifest", return_value=[{**item, "id": kind}]),
                  patch.object(VERIFY, "append_evidence") as append,
                  patch.object(sys, "argv", [str(CLI), "run", "--issue", "286", "--base", base]),
                  contextlib.redirect_stdout(io.StringIO())):
                self.assertEqual(VERIFY.main(), 1)
                run = append.call_args.args[1]
                self.assertEqual(run["cases"][0]["status"], status)
                self.assertEqual(run["stale"], kind == "stale")
                self.assertEqual(run["status"], "FAIL")

    def test_failure_index_falls_back_on_source_drift_and_cache_tampering(self):
        root, _ = self.fixture_root()
        ledger = root / "out/FailureLedger.md"
        evidence = root / "out/IssueEvidence/284.md"
        ledger.write_text("## #284 — migration regression\n\n"
                          "- Routine migration fixture note\n"
                          "- Ordinary note for issue #284\n"
                          "- Additional note for issue #284\n"
                          "- Unrelated #2840\n")
        evidence.write_text("## issue-284-20261127T120000-abcdef123456 — FAIL\n"
                            "| migration-check | True | FAIL | 1 | SQL_GUARD_FAILED | "
                            "data/verify-local/issue-284-20261127T120000-abcdef123456/migration-check.log |\n"
                            "- Authentication data integrity regression: token=synthetic-canary\n")
        saved = [path.read_bytes() for path in (ledger, evidence)]
        args = ("lookup", "--query", "284", "--limit", "1", "--risk", "recovery", "--format", "json")

        def lookup():
            result = self.invoke(root, *args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotIn("synthetic-canary", result.stdout)
            return json.loads(result.stdout)

        first = lookup()
        self.assertEqual(first["index"], "missing-fallback")
        self.assertGreater(first["forcedTotal"], 1)
        self.assertEqual(first["forcedOmitted"], 0)
        self.assertGreater(first["omitted"], 0)
        self.assertIn("recovery-docker", first["requiredRegressions"]["recovery"])
        row = next(row for row in first["results"] if row["module"] == "migration-check")
        self.assertEqual(row["issue"], "284")
        self.assertEqual(row["errorCodes"], ["SQL_GUARD_FAILED"])
        self.assertEqual(row["status"], "FAIL")
        self.assertEqual(row["source"]["sectionLine"], 1)
        self.assertEqual(row["source"]["line"], 2)
        self.assertEqual(row["source"]["sha256"], VERIFY.sha(saved[1]))
        self.assertTrue(row["log"].endswith("/migration-check.log"))
        self.assertNotIn("Unrelated #2840", str(first["results"]))
        result = self.invoke(root, "index")
        self.assertEqual(result.returncode, 0, result.stderr)
        cache = root / json.loads(result.stdout)["index"]
        self.assertEqual(cache.stat().st_mode & 0o777, 0o600)
        self.assertNotIn("synthetic-canary", cache.read_text())
        self.assertEqual(lookup(), {**first, "index": "current"})

        invalid = json.loads(cache.read_text())
        invalid["index"]["headings"]["out/FailureLedger.md"] = []
        payload = json.dumps(invalid["index"], ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode()
        invalid["sha256"] = VERIFY.sha(payload)
        cache.write_text(json.dumps(invalid))
        self.assertEqual(lookup(), {**first, "index": "invalid-fallback"})
        self.assertEqual(self.invoke(root, "index").returncode, 0)
        ledger.write_bytes(saved[0].replace(b"Routine", b"Updated"))
        self.assertEqual(lookup()["index"], "stale-fallback")
        self.assertEqual(self.invoke(root, "index").returncode, 0)
        other = root / "out/IssueEvidence/285.md"
        other.write_text("## #285\n- Issue #284 required FAIL\n")
        stale = lookup()
        self.assertEqual(stale["index"], "stale-fallback")
        self.assertTrue(any(row["source"]["path"].endswith("285.md") for row in stale["results"]))
        self.assertEqual(evidence.read_bytes(), saved[1])
        self.assertEqual(ledger.read_bytes(), saved[0].replace(b"Routine", b"Updated"))

    def test_lookup_reports_overflow_without_hiding_required_gate_priorities(self):
        root, _ = self.fixture_root()
        ledger = root / "out/FailureLedger.md"
        ledger.write_text("## Migration fixture\n" +
                          "".join(f"- Migration integrity detail {number}\n" for number in range(105)) +
                          "- Migration mandatory regression rerun\n")
        result = self.invoke(root, "lookup", "--query", "migration", "--limit", "1", "--format", "json")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(json.loads(result.stdout)["status"], "REFINE_QUERY")
        proof = json.loads(result.stdout)
        self.assertEqual(proof["forcedOmitted"], 7)
        self.assertEqual(proof["omitted"], 7)
        self.assertIn("required-gate", proof["results"][0]["forced"])
        self.assertIn("master-migration-browser", proof["requiredRegressions"]["db"])

    def test_dev_check_has_fixed_selectors_and_no_acceptance_receipt(self):
        root, base = self.fixture_root()
        (root / "out/Guide.md").write_text("broken guide\n")
        (root / "src/scripts/verify_local_docs.py").write_text(
            "import sys\nprint('token=synthetic-log-canary')\nraise SystemExit(3)\n"
        )
        args = ("dev-check", "--base", base, "--issue", "282", "--check", "docs-links")
        failed = self.invoke(root, *args, "--failure-summary")
        self.assertEqual(failed.returncode, 1, failed.stderr)
        proof = json.loads(failed.stdout)
        self.assertEqual(proof["kind"], "dev-check")
        self.assertIs(proof["acceptance"], False)
        self.assertEqual(proof["status"], "FAIL")
        self.assertNotIn("evidence", proof)
        failure = proof["failureSummary"]["cases"][0]
        log = root / failure["log"]
        self.assertEqual(failure["exit_code"], 3)
        self.assertIn("/dev-check/", failure["log"])
        self.assertEqual(failure["logSha256"], VERIFY.sha(log.read_bytes()))
        self.assertNotIn("synthetic-log-canary", log.read_text())
        self.assertNotIn("synthetic-log-canary", failed.stdout)
        self.assertEqual(list((root / "out/IssueEvidence").iterdir()), [])
        self.assertFalse((root / "out/FailureLedger.md").exists())
        self.assertEqual(list((root / "data").rglob("*.json")), [])
        self.assertEqual(self.invoke(root, *args, "--profile", "release").returncode, 2)
        self.assertEqual(self.invoke(root, *args, "--private-run-dir", str(root / "data")).returncode, 2)
        self.assertEqual(self.invoke(root, *args, "--check", "docker-roles").returncode, 2)
        self.assertEqual(self.invoke(root, *args, "--check", "docs-links").returncode, 2)
        self.assertEqual(self.invoke(root, *args, "--check", "selected-browser").returncode, 2)
        self.assertEqual(self.invoke(root, *args, "--fixture-check", "fixture").returncode, 2)
        (root / "src/scripts/verify_local_docs.py").write_text("print('ok')\n")
        passed = self.invoke(root, *args)
        self.assertEqual(passed.returncode, 0, passed.stderr)
        self.assertNotIn("failureSummary", json.loads(passed.stdout))

    def test_final_environment_drift_fails_without_marking_source_stale(self):
        initial = {"source": {}, "profile": "standard", "risks": [], "environment": {"node": "v22.14.0"}}
        changed = {**initial, "environment": {"node": "v22.15.0"}}
        identity = {"paths": [], "head": "head", "tree": "tree", "fingerprint": "fingerprint"}
        item = {"id": "fixed", "required": True}
        output = io.StringIO()
        with (patch.object(sys, "argv", [str(CLI), "run", "--issue", "284", "--base", "aaaaaaa", "--failure-summary"]),
              patch.object(VERIFY, "source_state", return_value=identity),
              patch.object(VERIFY, "metadata", side_effect=[initial, changed]),
              patch.object(VERIFY, "manifest", return_value=[item]),
              patch.object(VERIFY, "run_case", return_value={**item, "status": "PASS"}),
              patch.object(VERIFY, "append_evidence") as append, contextlib.redirect_stdout(output)):
            self.assertEqual(VERIFY.main(), 1)
        result = json.loads(output.getvalue())
        self.assertFalse(result["stale"])
        self.assertEqual(result["failureSummary"]["cases"][0]["id"], "environment-end-identity")
        self.assertEqual(append.call_args.args[1]["cases"][-1]["status"], "FAIL")

    def test_summary_caps_results_and_prioritizes_failed_mandatory_gates(self):
        cases = [{"id": f"not-run-{i}", "status": "NOT RUN", "reason": "blocked", "required": True}
                 for i in range(10)]
        cases.append({"id": "failed-last", "status": "FAIL", "reason": "secret=canary123", "required": True})
        summary = VERIFY.failure_summary(cases, False, [])
        self.assertEqual(summary["total"], 11)
        self.assertEqual(summary["omitted"], 3)
        self.assertEqual(summary["cases"][0]["id"], "failed-last")
        self.assertNotIn("canary123", str(summary))

    def test_workflow_changes_select_the_new_contract_without_replacing_cli_contract(self):
        config = ".codex/agents/developer.toml"
        self.assertEqual(VERIFY.infer_risks([config], [], "high-risk")[0], ["deploy"])
        with self.assertRaises(ValueError):
            VERIFY.infer_risks([config], [], "standard")
        self.assertEqual(VERIFY.infer_risks([".codex/unknown.yml"], [], "standard")[0], ["unknown"])
        self.assertEqual(VERIFY.infer_risks(["src/scripts/verify_local_recovery.py"], [], "high-risk")[0],
                         ["deploy", "recovery"])
        with self.assertRaises(ValueError):
            VERIFY.infer_risks([config], [], "docs")
        plan = {case["id"]: case for case in VERIFY.manifest(
            "high-risk", ["deploy"], [config, "src/scripts/verify_local.py"])}
        self.assertEqual(plan["cli-contract"]["argv"], ["python3", "-m", "unittest", "tests/test_verify_local.py"])
        self.assertEqual(plan["workflow-contract"]["argv"], ["python3", "-m", "unittest", "tests/test_workflow_284.py"])
        self.assertNotIn("affected-review", plan)

    def test_docs_manifest_requires_workflow_contract_for_all_agent_directives(self):
        for path in ("AGENTS.md", "AGENTS.override.md", "src/features/AGENTS.md",
                     "src/features/AGENTS.override.md"):
            with self.subTest(path=path):
                risks, _ = VERIFY.infer_risks([path], [], "docs")
                gates = {case["id"]: case for case in VERIFY.manifest("docs", risks, [path])}
                self.assertTrue(gates["workflow-contract"]["required"])
        docs_plan = VERIFY.manifest("docs", [], ["out/AGENTS-guide.md", "src/docs/README.md"])
        self.assertNotIn("workflow-contract", {case["id"] for case in docs_plan})

    def test_synthetic_auth_clock_is_explicit_and_only_changes_g7_browser_argv(self):
        paths = ["src/server/auth/session.ts"]
        native = VERIFY.manifest("release", ["auth"], paths)
        controlled = VERIFY.manifest("release", ["auth"], paths,
                                     synthetic_auth_clock="monotonic")
        native_by_id = {case["id"]: case for case in native}
        controlled_by_id = {case["id"]: case for case in controlled}
        self.assertEqual(native_by_id.keys(), controlled_by_id.keys())
        self.assertEqual(controlled_by_id["g7-browser"]["argv"],
                         ["env", "G7_RUNTIME_E2E_MONOTONIC_CLOCK=true",
                          *native_by_id["g7-browser"]["argv"]])
        for case_id in native_by_id.keys() - {"g7-browser"}:
            self.assertEqual(native_by_id[case_id]["argv"], controlled_by_id[case_id]["argv"])
        with self.assertRaisesRegex(ValueError, "invalid synthetic auth clock mode"):
            VERIFY.manifest("release", ["auth"], paths, synthetic_auth_clock="arbitrary")

    def test_recovery_paths_are_high_risk_and_have_fixed_node_and_docker_gates(self):
        for path in ("src/scripts/recovery-local.mjs", "src/server/backup.ts", "src/tests/oci/restore-proof.mjs", "src/server/snapshot.ts"):
            with self.assertRaisesRegex(ValueError, "high-risk"):
                VERIFY.infer_risks([path], [], "standard")
            risks, _ = VERIFY.infer_risks([path], [], "high-risk")
            self.assertIn("recovery", risks)
            ids = {row["id"] for row in VERIFY.manifest("high-risk", risks, [path])}
            self.assertIn("recovery-contract", ids)
            self.assertIn("recovery-docker", ids)
            self.assertIn("docker-roles", ids)

    def test_current_run_docker_roles_precede_recovery_once_in_every_profile(self):
        cases = (("high-risk", ["recovery"]),
                 ("high-risk", ["recovery", "auth", "scene", "worker"]),
                 ("release", ["recovery", "auth"]))
        for profile, risks in cases:
            with self.subTest(profile=profile, risks=risks):
                plan = VERIFY.manifest(profile, risks, ["src/scripts/recovery-local.mjs"])
                ids = [item["id"] for item in plan]
                self.assertEqual(ids.count("docker-roles"), 1)
                self.assertEqual(ids.count("recovery-docker"), 1)
                self.assertLess(ids.index("docker-roles"), ids.index("recovery-docker"))
                self.assertIn("g7-policy", ids)
                self.assertIn("g7-upgrade-policy", ids)
                self.assertIn("oci-negative", ids)
                self.assertEqual(plan[ids.index("docker-roles")]["argv"][-1],
                                 "release" if profile == "release" else "worktree")

    def test_docs_actual_fail_fix_pass_and_immutable_evidence(self):
        with tempfile.TemporaryDirectory(prefix="verify-local-fixture-") as temp:
            root = Path(temp)
            (root / "src/scripts").mkdir(parents=True)
            (root / "out").mkdir()
            (root / "data").mkdir()
            shutil.copy(ROOT / "src/scripts/verify_local_docs.py", root / "src/scripts/verify_local_docs.py")
            shutil.copy(ROOT / "src/scripts/verify_local_docs_review.py", root / "src/scripts/verify_local_docs_review.py")
            (root / "src/package.json").write_text('{"name":"fixture","version":"0.0.0"}')
            (root / "src/package-lock.json").write_text('{"name":"fixture","version":"0.0.0"}')
            (root / ".gitignore").write_text("data/\nout/IssueEvidence/\n")
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=root, text=True).strip()
            git("init", "-q")
            git("add", ".")
            subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                            "commit", "-qm", "baseline"], cwd=root, check=True)
            base = git("rev-parse", "HEAD")
            (root / "out/Guide.md").write_text("[missing](target.md)\n")
            def verify():
                env = {**os.environ, "QA_ACCESS_KEY": "private-fixture-secret-123456"}
                return subprocess.run([sys.executable, str(CLI), "run", "--root", str(root),
                                       "--issue", "281", "--profile", "docs", "--base", base,
                                       "--docs-review", "Fixture QA: reviewed private-fixture-secret-123456"],
                                      cwd=root, text=True, capture_output=True, env=env)
            failed = verify()
            self.assertEqual(failed.returncode, 1, failed.stderr)
            evidence = root / "out/IssueEvidence/281.md"
            failed_md = evidence.read_text()
            self.assertIn("FAIL", failed_md)
            first = json.loads(failed.stdout)["run"]
            first_json = root / "data/verify-local" / (first + ".json")
            raw = first_json.read_bytes()
            self.assertNotIn(b"private-fixture-secret-123456", raw)
            self.assertNotIn("private-fixture-secret-123456", failed_md)
            self.assertEqual(json.loads(raw)["cases"][0]["status"], "FAIL")
            (root / "out/target.md").write_text("# Fixed\n")
            passed = verify()
            self.assertEqual(passed.returncode, 0, passed.stderr)
            second = json.loads(passed.stdout)["run"]
            self.assertIn(failed_md, evidence.read_text())
            self.assertEqual(first_json.read_bytes(), raw)
            self.assertIn("PASS", evidence.read_text())
            self.assertIn(first, (root / "out/FailureLedger.md").read_text())
            note = subprocess.run([sys.executable, str(CLI), "annotate", "--root", str(root),
                                   "--issue", "281", "--run-id", first,
                                   "--cause", "broken fixture link", "--fix", "pending + fixture fingerprint",
                                   "--regression", "docs-links", "--retest", second],
                                  cwd=root, text=True, capture_output=True)
            self.assertEqual(note.returncode, 0, note.stderr)
            self.assertIn(second, evidence.read_text())
            (root / "data/verify-local/issue-281-orphan.json").write_text("{}")
            preserved = evidence.read_bytes()
            partial = verify()
            self.assertEqual(partial.returncode, 2)
            self.assertEqual(evidence.read_bytes(), preserved)

    def test_plan_rejects_downgrade_and_bad_base(self):
        with tempfile.TemporaryDirectory(prefix="verify-local-plan-") as temp:
            root = Path(temp)
            (root / "src").mkdir()
            (root / "src/package.json").write_text('{"name":"fixture","version":"0.0.0"}')
            (root / "src/package-lock.json").write_text('{"name":"fixture","version":"0.0.0"}')
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                            "commit", "-qm", "baseline"], cwd=root, check=True)
            base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            (root / "src/server").mkdir()
            (root / "src/server/auth.ts").write_text("change\n")
            args = [sys.executable, str(CLI), "plan", "--root", str(root), "--issue", "281", "--profile", "docs", "--base"]
            self.assertEqual(subprocess.run(args + [base], cwd=root, capture_output=True).returncode, 2)
            self.assertEqual(subprocess.run(args + ["deadbeef"], cwd=root, capture_output=True).returncode, 2)

    def test_redaction_and_mandatory_not_run(self):
        value = VERIFY.redact("Authorization: Bearer ghp_12345678901234567890 https://user:password@example.org", [])
        self.assertNotIn("ghp_", value)
        self.assertNotIn("user:password", value)
        self.assertIn("[REDACTED]", value)
        opaque = VERIFY.redact('Authorization: Bearer opaqueCredential123456\nAuthorization: Basic dXNlcjpwYXNz\n{"token":"jsonToken987654","password":"jsonPassword654321"}', [])
        for canary in ("opaqueCredential123456", "dXNlcjpwYXNz", "jsonToken987654", "jsonPassword654321"):
            self.assertNotIn(canary, opaque)
        self.assertIn('"token":"[REDACTED]"', opaque)
        self.assertNotIn("private-token", json.dumps(VERIFY.redact_object({"argv": ["private-token"]}, ["private-token"])))
        item = {"id": "missing-gate", "argv": [], "cwd": ".", "required": True,
                "why": "prerequisite", "missing": "docker"}
        result = VERIFY.run_case(item, "fixture", [], "a" * 64)
        self.assertEqual(result["status"], "NOT RUN")
        self.assertNotEqual(result["status"], "PASS")

    def test_mixed_tooling_application_scope_requires_explicit_mapping(self):
        paths = ["src/scripts/verify_local.py", "src/app/new-feature/page.tsx"]
        plan = VERIFY.manifest("standard", [], paths)
        self.assertIn("cli-contract", [row["id"] for row in plan])
        self.assertIn("affected-review", [row["id"] for row in plan])
        selected = VERIFY.manifest("standard", [], paths, selected_unit=["tests/unit/example.test.ts"])
        self.assertIn("affected-review", [row["id"] for row in selected])
        both = VERIFY.manifest("standard", [], paths, selected_unit=["tests/unit/example.test.ts"],
                               selected_e2e=["tests/e2e/example.spec.ts"])
        self.assertNotIn("affected-review", [row["id"] for row in both])

    def test_unrelated_auth_risk_cannot_mask_generic_ui_selection(self):
        paths = ["src/scripts/verify_local.py", "src/app/page.tsx", "src/server/auth.ts"]
        baseline = VERIFY.manifest("high-risk", ["auth"], paths)
        self.assertIn("affected-review", [row["id"] for row in baseline])
        unit_only = VERIFY.manifest("high-risk", ["auth"], paths, selected_unit=["tests/unit/page.test.ts"])
        self.assertIn("--e2e", next(row["missing"] for row in unit_only if row["id"] == "affected-review"))
        e2e_only = VERIFY.manifest("high-risk", ["auth"], paths, selected_e2e=["tests/e2e/page.spec.ts"])
        self.assertIn("--unit", next(row["missing"] for row in e2e_only if row["id"] == "affected-review"))
        both = VERIFY.manifest("high-risk", ["auth"], paths,
                               selected_unit=["tests/unit/page.test.ts"], selected_e2e=["tests/e2e/page.spec.ts"])
        self.assertNotIn("affected-review", [row["id"] for row in both])

    def test_worker_real_integration_runs_once_per_plan(self):
        plan = VERIFY.manifest("high-risk", ["worker"], ["src/server/worker.ts"])
        worker_file = "tests/integration/scene-cpu-worker-real-g7.test.ts"
        owners = [row["id"] for row in plan if worker_file in row["argv"]]
        self.assertEqual(owners, ["scene-worker-integration"])

    def test_scene_worker_profiles_require_separate_http_oci_viewer_after_three_role_build(self):
        for profile, risks in (("high-risk", ["scene"]), ("high-risk", ["worker"]),
                               ("release", [])):
            with self.subTest(profile=profile, risks=risks):
                plan = VERIFY.manifest(profile, risks, ["src/tests/oci/scene-p1d-journey.sh"])
                ids = [row["id"] for row in plan]
                self.assertEqual(ids.count("scene-http-oci-viewer"), 1)
                self.assertLess(ids.index("docker-roles"), ids.index("scene-http-oci-viewer"))
                gate = plan[ids.index("scene-http-oci-viewer")]
                self.assertTrue(gate["required"])
                self.assertEqual(gate["argv"],
                                 ["bash", "src/tests/oci/scene-p1d-journey.sh", "--local"])
                self.assertEqual(gate["cwd"], ".")

    def test_standalone_start_parser_rejects_hostname_flag(self):
        script = ("import {standalonePort} from './scripts/standalone.mjs'; "
                  "if (standalonePort([], '3100') !== '3100') process.exit(2); "
                  "try { standalonePort(['--hostname', '127.0.0.1', '--port', '3100']); process.exit(3) } "
                  "catch (error) { if (!String(error).includes('Usage:')) process.exit(4) }")
        result = subprocess.run(["node", "--input-type=module", "-e", script],
                                cwd=ROOT / "src", capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_child_receives_owned_storage_and_no_inherited_credentials(self):
        with tempfile.TemporaryDirectory(prefix="verify-local-child-") as temp:
            root = Path(temp)
            (root / "src").mkdir()
            before = VERIFY.ROOT, VERIFY.LOGS
            try:
                VERIFY.ROOT, VERIFY.LOGS = root, root / "data/verify-local"
                inherited = {"DATABASE_URL": "file:/production/db.sqlite",
                             "CAD_STORAGE_PATH": "/production/cad", "CAD_STORAGE_BACKEND": "s3",
                             "GH_TOKEN": "ghp_private-canary-123456", "GIT_ASKPASS": "/production/credential",
                             "remote_repo_token": "remote-private-canary",
                             "AWS_ACCESS_KEY_ID": "aws-private-canary",
                             "AWS_PROFILE": "production", "G7_DEPLOY_APP_IMAGE": "production-image"}
                probe = ("import json,os; print(json.dumps({"
                         "'db':os.getenv('DATABASE_URL'),'cad':os.getenv('CAD_STORAGE_PATH'),"
                         "'backend':os.getenv('CAD_STORAGE_BACKEND'),"
                         "'forbidden':sorted(k for k in os.environ if k.startswith(('GH_','GIT_','AWS_','G7_','remote_repo')))}))")
                item = {"id": "env-sandbox", "argv": [sys.executable, "-c", probe],
                        "cwd": "src", "required": True, "why": "isolation", "timeout_seconds": 10}
                with patch.dict(os.environ, inherited):
                    result = VERIFY.run_case(item, "issue-281-env-fixture", list(inherited.values()), "a" * 64)
                self.assertEqual(result["status"], "PASS")
                line = (root / result["log"]).read_text().splitlines()[0]
                observed = json.loads(line)
                self.assertEqual(observed["db"], "file:" + str(VERIFY.LOGS / "issue-281-env-fixture/runtime/verify.sqlite"))
                self.assertEqual(observed["cad"], str(VERIFY.LOGS / "issue-281-env-fixture/runtime/cad"))
                self.assertEqual(observed["backend"], "local")
                self.assertEqual(observed["forbidden"], [])
            finally:
                VERIFY.ROOT, VERIFY.LOGS = before

    def test_docker_volume_is_removed_after_failed_owned_check(self):
        if shutil.which("docker") is None or subprocess.run(["docker", "info"],
                capture_output=True, timeout=5).returncode:
            self.skipTest("local Docker daemon unavailable")
        name = None
        with self.assertRaisesRegex(RuntimeError, "disposable fixture failure"):
            with DOCKER_VERIFY.owned_volume("issue-281-volume-fixture", "failure") as name:
                info = json.loads(subprocess.check_output(["docker", "volume", "inspect", name]))[0]
                self.assertEqual(info["Labels"]["com.planner77.run-id"], "issue-281-volume-fixture")
                raise RuntimeError("disposable fixture failure")
        self.assertIsNotNone(name)
        self.assertNotEqual(subprocess.run(["docker", "volume", "inspect", name],
                                          capture_output=True, timeout=5).returncode, 0)

    def test_symlink_evidence_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            external = root / "external"
            external.mkdir()
            (root / "out").mkdir()
            (root / "out/IssueEvidence").symlink_to(external, target_is_directory=True)
            before = VERIFY.EVIDENCE, VERIFY.LOGS, VERIFY.ROOT
            try:
                VERIFY.ROOT = root
                VERIFY.EVIDENCE = root / "out/IssueEvidence"
                VERIFY.LOGS = root / "data/verify-local"
                with self.assertRaisesRegex(ValueError, "symlink"):
                    VERIFY.append_evidence("281", {"id": "fixture"}, {})
                self.assertFalse((root / "data").exists())
            finally:
                VERIFY.EVIDENCE, VERIFY.LOGS, VERIFY.ROOT = before


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Issue #281: local, fail-closed verification with immutable run evidence.

Only fixed argv manifests are executed. No shell, remote, publisher, or deployment
entrypoint is reachable from this module.
"""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
import signal
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
EVIDENCE = ROOT / "out" / "IssueEvidence"
LOGS = ROOT / "data" / "verify-local"
RISK_PATHS = {
    "db": re.compile(r"(^|/)(prisma|migrations|db|database)(/|\.|-|$)", re.I),
    "auth": re.compile(r"auth|csrf|rbac|permission|g7-operational|g7-runtime", re.I),
    "scene": re.compile(r"(^|/)(?:scene(?:/|\.|-|$)|viewers(?:/|\.|$))", re.I),
    "worker": re.compile(r"worker", re.I),
    "storage": re.compile(r"storage|s3|upload", re.I),
    "deploy": re.compile(r"(^|/)(deploy|docker|compose|oci|workflows)(/|\.|-)|Dockerfile", re.I),
    "recovery": re.compile(r"backup|restore|recovery|snapshot", re.I),
}
SECRET_KEYS = re.compile(r"(?i)(token|secret|password|credential|(?:api|access)[_-]?key|authorization)")
FORBIDDEN_ENV = re.compile(r"(?i)^(?:GH_|GIT_|GITHUB_|remote_repo)")
SECRET_LINE = re.compile(r"(?im)(\b(?:authorization|x-api-key|token|secret|password|credential)\s*[:=]\s*)([^\s,;]+)")
AUTH_HEADER = re.compile(r"(?im)(\bAuthorization\s*[:=]\s*)(?:Bearer|Basic)\s+[^\s,;]+")
QUOTED_SECRET = re.compile(r'(?i)("(?:authorization|x-api-key|token|secret|password|credential)"\s*:\s*")[^"\\]*(?:\\.[^"\\]*)*"')
URL_CREDENTIAL = re.compile(r"(?i)(https?://)[^/@\s]+@")
TOKEN_PATTERN = re.compile(r"(?i)(\b(?:gh[pousr]_|github_pat_|sk-|Bearer\s+))[A-Za-z0-9_./+=-]{12,}")
EXCLUDED = ("out/IssueEvidence/", "out/FailureLedger.md", "data/", "src/.next/", "src/node_modules/", "src/generated/", "src/test-results/", "src/playwright-report/")
DEV_CHECKS = (
    "docs-links", "preflight", "prisma-generate", "typecheck", "lint", "cli-contract",
    "affected-integration", "selected-browser", "build",
)
WORKFLOW_CODE = re.compile(
    r"src/(?:scripts/(?:workflow_[a-z0-9_]+|release_local(?:_[a-z0-9_]+)?)"
    r"|tests/test_(?:workflow_284|release_local(?:_oci)?))\.py"
)
WORKFLOW_CONFIG = re.compile(r"\.codex/(?:config\.toml|agents/[A-Za-z0-9_-]+\.toml)")


def is_verifier(path: str) -> bool:
    return path in {"src/tests/test_verify_local.py", "src/vitest.config.ts"} or (
        path.startswith("src/scripts/verify_local") and path.endswith(".py"))


def is_agent_instruction(path: str) -> bool:
    return Path(path).name in {"AGENTS.md", "AGENTS.override.md"}


def is_excluded_source(path: str) -> bool:
    return path.startswith(EXCLUDED) and not is_agent_instruction(path)


def utc() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> bytes:
    p = subprocess.run(["git", *args], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
    if p.returncode:
        raise ValueError("git " + args[0] + " failed: " + p.stderr.decode(errors="replace")[:300])
    return p.stdout


def source_state(base: str) -> dict:
    if not re.fullmatch(r"[0-9a-fA-F]{7,40}", base):
        raise ValueError("--base must be a commit SHA")
    commit = git("rev-parse", "--verify", base + "^{commit}").decode().strip()
    head = git("rev-parse", "HEAD").decode().strip()
    tree = git("rev-parse", "HEAD^{tree}").decode().strip()
    changed = set(git("diff", "--no-renames", "--name-only", "-z", "--diff-filter=ACDMRTUXB", commit, "HEAD").decode().split("\0"))
    changed.update(git("diff", "--no-renames", "--name-only", "-z", "--diff-filter=ACDMRTUXB", "HEAD").decode().split("\0"))
    status = git("status", "--porcelain=v1", "-z", "--untracked-files=all")
    entries = status.decode(errors="surrogateescape").split("\0")
    dirty_paths: set[str] = set()
    i = 0
    while i < len(entries) and entries[i]:
        row = entries[i]
        changed.add(row[3:])
        dirty_paths.add(row[3:])
        if row[:2].strip() in ("R", "C") or "R" in row[:2] or "C" in row[:2]:
            i += 1
            if i < len(entries):
                changed.add(entries[i])
                dirty_paths.add(entries[i])
        i += 1
    paths = sorted(p for p in changed if p and not is_excluded_source(p))
    tracked = set(git("ls-files", "-z").decode().split("\0"))
    untracked = set(git("ls-files", "--others", "--exclude-standard", "-z").decode().split("\0"))
    all_paths = sorted(p for p in tracked | untracked if p and not is_excluded_source(p) and not p.endswith(".tsbuildinfo"))
    digest = hashlib.sha256()
    for rel in all_paths:
        path = ROOT / rel
        digest.update(rel.encode(errors="surrogateescape") + b"\0")
        if path.is_symlink():
            digest.update(b"SYMLINK:" + os.readlink(path).encode())
        elif path.is_file():
            digest.update(path.read_bytes())
        else:
            digest.update(b"MISSING")
        digest.update(b"\0")
    return {"base": commit, "head": head, "tree": tree, "dirty": any(not is_excluded_source(p) for p in dirty_paths),
            "paths": paths, "fingerprint": digest.hexdigest()}


HIGH_RISKS = set(RISK_PATHS) | {"oci"}
EXACT_RISKS = {
    "src/features/cad-viewer/viewer.tsx": "scene",
    "src/scripts/g7-deploy.py": "deploy",
    "src/scripts/g7-upgrade.py": "deploy",
    "src/scripts/test_g7_upgrade.py": "deploy",
    "src/scripts/test_g7_deploy.py": "deploy",
}
# Reviewed data transformation only. Unknown feature modules can contain hooks or UI effects.
PURE_FEATURES = {"src/features/master/master-tree.ts"}


class Impact(NamedTuple):
    risks: frozenset[str]
    application: bool
    ui: bool
    unit: bool


def offline_path(path: str) -> bool:
    return bool(re.fullmatch(r"src/scripts/(?:(?:test_)?offline_[a-z0-9_]+|verify_local_offline|g7-(?:upgrade|deploy))\.py", path))


def classify_path(path: str) -> Impact:
    if path.endswith(".md"):
        return Impact(frozenset(), False, False, False)
    risks = set()
    if is_verifier(path) or WORKFLOW_CONFIG.fullmatch(path) or WORKFLOW_CODE.fullmatch(path):
        risks.add("deploy")
    if offline_path(path):
        risks.update(("deploy", "oci", "worker", "recovery"))
    if path in EXACT_RISKS:
        risks.add(EXACT_RISKS[path])
    if path.startswith(("src/", ".github/")) or path in (".dockerignore", ".gitignore"):
        risks.update(name for name, pattern in RISK_PATHS.items() if pattern.search(path))
        if not risks and not path.endswith((".ts", ".tsx", ".js", ".mjs", ".py", ".json", ".sh", ".css", ".prisma", ".dockerignore")):
            risks.add("unknown")
    elif not risks:
        risks.add("unknown")

    feature = path.startswith("src/features/")
    ui = (feature and path not in PURE_FEATURES or path.startswith("src/components/")
          or path.startswith("src/app/") and not path.startswith("src/app/api/"))
    application = feature or path.startswith(("src/app/", "src/components/", "src/server/", "src/domain/", "src/viewers/"))
    unit = feature or ui or (application and not risks.intersection(HIGH_RISKS))
    return Impact(frozenset(risks), application, ui, unit)


def infer_risks(paths: list[str], user_risk: list[str], profile: str) -> tuple[list[str], str]:
    risks = set(user_risk)
    reasons = []
    for path in paths:
        impact = classify_path(path)
        risks.update(impact.risks)
        if impact.risks:
            reasons.append(f"{path} -> {', '.join(sorted(impact.risks))}")
    if user_risk:
        reasons.append("explicit --risk: " + ", ".join(sorted(set(user_risk))))
    if profile == "docs" and any(not path.endswith(".md") for path in paths):
        raise ValueError("docs profile cannot cover source/config changes")
    if risks & HIGH_RISKS and profile in ("docs", "standard"):
        raise ValueError("high-risk changes require high-risk or release profile")
    return sorted(risks), "; ".join(reasons) or "no technical risk inferred or declared"


def command(argv: list[str], cwd: str = "src", required: bool = True, why: str = "", timeout: int = 900) -> dict:
    return {"id": "", "argv": argv, "cwd": cwd, "required": required, "why": why, "timeout_seconds": timeout}


def manifest(profile: str, risks: list[str], paths: list[str], fixture: str | None = None,
             selected_unit: list[str] | None = None, selected_e2e: list[str] | None = None,
             docs_review: str | None = None, recovery_input: str | None = None,
             synthetic_auth_clock: str = "native") -> list[dict]:
    if synthetic_auth_clock not in ("native", "monotonic"):
        raise ValueError("invalid synthetic auth clock mode")
    items: list[dict] = []
    def add(id: str, argv: list[str], why: str, cwd: str = "src", timeout: int = 900):
        item = command(argv, cwd, True, why, timeout)
        item["id"] = id
        items.append(item)
    offline = any(map(offline_path, paths))
    cli_changed = offline or any(map(is_verifier, paths))
    workflow_changed = cli_changed or any(
        is_agent_instruction(path) or path.startswith((".codex/", "src/scripts/workflow_"))
        or path == "src/tests/test_workflow_284.py" for path in paths)
    if profile == "docs":
        if selected_unit or selected_e2e:
            raise ValueError("docs cannot run --unit or --e2e; use standard or higher")
        add("docs-links", ["python3", "scripts/verify_local_docs.py", *["../" + p for p in paths if p.endswith(".md")]], "changed Markdown local links", timeout=60)
        if docs_review:
            add("docs-policy-review", ["python3", "scripts/verify_local_docs_review.py", docs_review], "named reviewer policy/content review record", timeout=30)
        else:
            item = command([], required=True, why="named policy/content review required")
            item.update(id="docs-policy-review", missing="--docs-review")
            items.append(item)
        if workflow_changed:
            add("workflow-contract", ["python3", "-m", "unittest", "tests/test_workflow_284.py"],
                "workflow routing, context and evidence contract", timeout=300)
    else:
        add("preflight", ["python3", "scripts/verify_local_preflight.py"], "Node/lockfile and local dependencies", timeout=60)
        add("prisma-generate", ["npm", "run", "db:generate"], "generated client", timeout=180)
        add("typecheck", ["npm", "run", "typecheck"], "source type safety")
        add("lint", ["npm", "run", "lint"], "source lint")
        tests: list[str] = []
        patterns = [("auth", "g7-runtime-auth.test.ts"), ("db", "g7-runtime-auth.test.ts"),
                    ("db", "g7-runtime-migration.test.ts"), ("auth", "g7-runtime-migration.test.ts"),
                    ("db", "g7-greenfield-upgrade.test.ts"), ("db", "g7-greenfield-upgrade-qa.test.ts"),
                    ("scene", "scene-persistence.test.ts"), ("storage", "storage.s3.ts")]
        for risk, name in patterns:
            if risk in risks:
                tests.append("tests/integration/" + name)
        if "storage" in risks:
            tests = [p for p in tests if not p.endswith("storage.s3.ts")]
            tests.extend(["tests/integration/scene-storage-s3.test.ts", "tests/integration/storage-cleanup.test.ts"])
        impacts = [classify_path(path) for path in paths]
        sources = (["risk-mapped integration"] if tests else []) + (["explicit --unit"] if selected_unit else [])
        if "src/vitest.config.ts" in paths and not selected_unit:
            tests.append("tests/unit/master-tree.test.ts")
            sources.append("Vitest configuration and per-file result smoke")
        tests.extend(selected_unit or [])
        tests = sorted(set(tests))
        if tests:
            add("affected-integration", ["npx", "vitest", "run", *tests], " + ".join(sources), timeout=1200)
        if "worker" in risks:
            add("worker-release-contract", ["npx", "vitest", "run", "tests/unit/scene-cpu-release-contract.test.ts"], "existing worker packaging and security contract", timeout=300)
        if cli_changed:
            add("cli-contract", ["python3", "-m", "unittest", "tests/test_verify_local.py"], "CLI risk, evidence and failure contract", timeout=300)
        if workflow_changed:
            add("workflow-contract", ["python3", "-m", "unittest", "tests/test_workflow_284.py"],
                "workflow routing, context and evidence contract", timeout=300)
        if offline or profile == "release" or any("release_local" in p for p in paths):
            add("release-local-contract", ["npm", "run", "test:release-local"],
                "local three-role release and registry journal contract", timeout=300)
        if "recovery" in risks or profile == "release":
            add("recovery-contract", ["npm", "run", "test:recovery-local"], "authenticated archive and local recovery contract", timeout=300)
        if offline:
            add("offline-bundle-contract", ["python3", "scripts/test_offline_bundle.py"],
                "offline graph, approval, archive and partial effects", timeout=300)
        add("build", ["npm", "run", "build"], "production build", timeout=1800)
        if "auth" in risks or "db" in risks:
            argv = ["npx", "playwright", "test", "--config", "playwright.g7-runtime.config.ts", "--reporter=line"]
            if synthetic_auth_clock == "monotonic":
                argv = ["env", "G7_RUNTIME_E2E_MONOTONIC_CLOCK=true", *argv]
            add("g7-browser", argv, "G7 browser flow", timeout=1200)
        if "db" in risks:
            add("master-migration-browser", ["npm", "run", "test:master-migration", "--", "--reporter=line"], "isolated migration browser", timeout=1200)
        if "scene" in risks or "worker" in risks:
            add("scene-browser", ["npx", "playwright", "test", "tests/e2e/scene-poc.spec.ts", "--reporter=line"], "affected Scene browser flow", timeout=900)
        if "storage" in risks or "deploy" in risks or "oci" in risks:
            add("affected-browser", ["npx", "playwright", "test", "tests/e2e/upload.spec.ts", "--reporter=line"], "bounded upload/browser smoke", timeout=900)
        if selected_e2e:
            add("selected-browser", ["npx", "playwright", "test", *selected_e2e, "--reporter=line"], "explicit affected browser selection", timeout=900)
        needs_unit = any(impact.unit for impact in impacts) and not selected_unit
        needs_e2e = any(impact.ui for impact in impacts) and not selected_e2e
        unmapped = ("unknown" in risks or any(i.application for i in impacts)) and not (
            tests or selected_e2e or set(risks) & HIGH_RISKS)
        if needs_unit or needs_e2e or unmapped:
            why = ("UI changes require explicit affected unit and browser tests even with mapped risks"
                   if any(i.ui for i in impacts) else "unmapped logic requires explicit affected tests")
            item = command([], required=True, why=why)
            missing = ", ".join(flag for needed, flag in ((needs_unit, "--unit"), (needs_e2e, "--e2e")) if needed)
            item.update(id="affected-review", missing=missing or "affected test selection")
            items.append(item)
        add("app-smoke", ["python3", "scripts/verify_local_smoke.py"], "local built app health", timeout=120)
        if set(risks) & HIGH_RISKS or profile == "release":
            add("g7-policy", ["python3", "scripts/test_g7_deploy.py"], "existing G7 deployment negative regression", cwd="src", timeout=300)
            add("g7-upgrade-policy", ["python3", "scripts/test_g7_upgrade.py"], "existing G7 upgrade regression", timeout=300)
            add("oci-negative", ["python3", "tests/oci/test_verified_negative.py"], "existing OCI negative regression", timeout=300)
            add("docker-roles", ["python3", "scripts/verify_local_docker.py", "--mode", "release" if profile == "release" else "worktree"], "actual disposable three-role build, runtime and migration", timeout=3600)
        if offline:
            add("offline-bundle-docker", ["python3", "scripts/verify_local_offline.py"],
                "isolated disconnected daemon, import and G7 plan after docker-roles", timeout=3600)
        if offline or any(p in {"src/docker-compose.yml",
                     "src/scripts/test_g7_deploy.py", "src/scripts/test_g7_upgrade.py",
                     "src/scripts/verify_local_g7.py"} for p in paths):
            add("g7-compose", ["python3", "scripts/verify_local_g7.py"],
                "isolated real G7 role pins, worker drift, migration, stop and HOLD after docker-roles", timeout=3600)
        if "recovery" in risks or profile == "release":
            add("recovery-docker", ["npm", "run", "test:recovery-local:docker"], "disposable G7 volume capture and isolated restore", timeout=600)
        if "worker" in risks or "scene" in risks or profile == "release":
            add("scene-worker-integration", ["npx", "vitest", "run", "tests/integration/g7-scene-worker-upgrade-recovery.test.ts", "tests/integration/scene-cpu-worker-real-g7.test.ts"], "real worker persistence/recovery integration", timeout=1200)
            add("scene-worker-oci", ["bash", "src/tests/oci/scene-cpu-worker-proof.sh", "--local"], "disposable actual OCI worker proof", cwd=".", timeout=1800)
            add("scene-http-oci-viewer", ["bash", "src/tests/oci/scene-p1d-journey.sh", "--local"],
                "signed HTTP upload through pinned OCI worker to fresh authenticated Viewer", cwd=".", timeout=900)
        if profile == "release":
            if recovery_input:
                add("external-baseline-upgrade", ["python3", "scripts/verify_local_recovery.py", "--input", recovery_input],
                    "independent sealed previous-release restore and baseline clone probe; candidate upgrade is release-local gate", timeout=1200)
            else:
                item = command([], required=True, why="sealed prior-version baseline restore required")
                item.update(id="external-baseline-upgrade", missing="--recovery-input")
                items.append(item)
    if fixture:
        add("fixture-check", ["python3", "scripts/verify_local_fixture.py", fixture], "disposable FAIL/fix/PASS proof", timeout=30)
    if profile in ("docs", "standard"):
        item = command([], required=False, why="unrelated broad regression outside selected change scope")
        item.update(id="full-e2e", skip="entire browser suite is unrelated to selected change")
        items.append(item)
    for item in items:
        if item.get("missing") or item.get("skip"):
            continue
        argv = item["argv"]
        executable = argv[0]
        if executable == "env" and argv[2:3] == ["npx"]:
            argv = argv[2:]
        if not shutil.which(executable):
            item["missing"] = executable
        elif argv[0] == "npx" and (not shutil.which("npx") or not shutil.which(argv[1], path=str(SRC / "node_modules/.bin"))):
            item["missing"] = "npx and installed local " + argv[1]
        elif (item["argv"][1:2] == ["scripts/verify_local_docker.py"] or
              item["id"] in ("offline-bundle-docker", "g7-compose", "scene-worker-oci", "scene-http-oci-viewer")) and not shutil.which("docker"):
            item["missing"] = "docker"
        elif item["id"] in ("docker-roles", "offline-bundle-docker", "g7-compose", "scene-worker-oci", "scene-http-oci-viewer"):
            try:
                daemon = subprocess.run(["docker", "info", "--format", "{{.ServerVersion}}"],
                                        cwd=ROOT, capture_output=True, timeout=5)
                if daemon.returncode:
                    item["missing"] = "Docker daemon unavailable"
            except (OSError, subprocess.TimeoutExpired):
                item["missing"] = "Docker daemon unavailable"
        if item["id"] == "preflight" and not shutil.which("node"):
            item["missing"] = "Node unavailable"
    return items


def redact(value: str, secrets: list[str]) -> str:
    for secret in secrets:
        if len(secret) >= 4:
            value = value.replace(secret, "[REDACTED]")
    value = URL_CREDENTIAL.sub(r"\1[REDACTED]@", value)
    value = AUTH_HEADER.sub(r"\1[REDACTED]", value)
    value = QUOTED_SECRET.sub(r'\1[REDACTED]"', value)
    value = SECRET_LINE.sub(r"\1[REDACTED]", value)
    return TOKEN_PATTERN.sub("[REDACTED]", value)


def redact_object(value, secrets: list[str]):
    if isinstance(value, str):
        return redact(value, secrets)
    if isinstance(value, list):
        return [redact_object(item, secrets) for item in value]
    if isinstance(value, dict):
        return {key: redact_object(item, secrets) for key, item in value.items()}
    return value


def secret_values() -> list[str]:
    # Environment names only; never render the values before redaction.
    return [v for k, v in os.environ.items() if SECRET_KEYS.search(k) and len(v) >= 4]


def probe(argv: list[str]) -> str:
    try:
        p = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=8, text=True)
        return (p.stdout or p.stderr).strip()[:240] if p.returncode == 0 else "unavailable (exit " + str(p.returncode) + ")"
    except (OSError, subprocess.TimeoutExpired):
        return "unavailable"


def validate_selected_tests(value: dict) -> dict:
    """The same bounded selectors are checked at execution and release readback."""
    if type(value) is not dict or set(value) != {"unit", "e2e"}:
        raise ValueError("selected tests require unit and e2e arrays")
    result = {}
    for kind, prefixes, suffix in (("unit", ("tests/unit/", "tests/integration/"), ".test.ts"),
                                   ("e2e", ("tests/e2e/",), ".spec.ts")):
        choices = value[kind]
        if type(choices) is not list or len(choices) > 128:
            raise ValueError("selected tests must be bounded arrays")
        seen = set()
        for rel in choices:
            if (type(rel) is not str or len(rel) > 512 or not rel.startswith(prefixes)
                    or not rel.endswith(suffix) or not re.fullmatch(r"[A-Za-z0-9_./-]+", rel)
                    or ".." in Path(rel).parts or Path(rel).as_posix() != rel or rel in seen):
                raise ValueError("selected test must be a unique bounded in-repo test")
            if kind == "e2e" and Path(rel).name == "master-migration.spec.ts":
                raise ValueError("default Playwright ignores master migration; use --risk db and select an affected UI spec")
            target = SRC
            for part in Path(rel).parts:
                target /= part
                if target.is_symlink():
                    raise ValueError("selected test cannot use symlinks")
            if not target.is_file() or not target.resolve().is_relative_to(SRC.resolve()):
                raise ValueError("selected test must exist inside source")
            seen.add(rel)
        result[kind] = list(choices)
    return result


def metadata(state: dict, profile: str, risks: list[str], synthetic_auth_clock: str = "native",
             selected_tests: dict | None = None) -> dict:
    return {"utc": utc(), "source": state, "profile": profile, "risks": risks,
            "synthetic_auth_clock": synthetic_auth_clock,
            "selected_tests": selected_tests if selected_tests is not None else {"unit": [], "e2e": []},
            "environment": {"node": probe(["node", "--version"]), "npm": probe(["npm", "--version"]),
                            "python": platform.python_version(), "os": platform.platform(),
                            "docker_client": probe(["docker", "--version"]),
                            "docker_server": probe(["docker", "info", "--format", "{{.ServerVersion}}"]),
                            "compose": probe(["docker", "compose", "version"]),
                            "package_sha256": sha((SRC / "package.json").read_bytes()),
                            "lock_sha256": sha((SRC / "package-lock.json").read_bytes())}}


def safe_target(path: Path) -> None:
    if path.is_symlink() or any(parent.is_symlink() for parent in path.parents if parent != Path("/")):
        raise ValueError("symlink evidence/log path rejected")


def append_private_release(directory: str, run: dict) -> str:
    target = Path(directory)
    safe_target(target)
    if not target.is_absolute() or not target.resolve().is_relative_to((ROOT / "data").resolve()):
        raise ValueError("private release proof must be below ignored data/")
    target.mkdir(parents=True, mode=0o700, exist_ok=True)
    info = target.stat()
    if info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError("private release proof directory unsafe")
    result = target / (run["id"] + ".json")
    safe_target(result)
    raw = json.dumps(run, ensure_ascii=False, sort_keys=True, indent=2).encode()
    # Bind the whole private receipt to the original log directory. Rebuilding a
    # manifest from edited selectors alone cannot prove which files actually ran.
    if run["status"] == "PASS":
        digest = LOGS / run["id"] / "receipt.sha256"
        safe_target(digest)
        with digest.open("xb") as stream:
            stream.write(sha(raw).encode("ascii"))
            stream.flush()
            os.fsync(stream.fileno())
    fd = os.open(result, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    directory_fd = os.open(target, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory_fd)
    finally:
        os.close(directory_fd)
    return str(result)


def append_evidence(issue: str, run: dict, logs: dict[str, str]) -> None:
    for target in (EVIDENCE, LOGS):
        safe_target(target)
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    md = EVIDENCE / (issue + ".md")
    ledger = ROOT / "out" / "FailureLedger.md"
    lock = LOGS / (issue + ".lock")
    json_path = LOGS / (run["id"] + ".json")
    global_lock = LOGS / "failure-ledger.lock"
    for target in (md, ledger, lock, global_lock, json_path):
        safe_target(target)
    with global_lock.open("a+") as ledger_handle, lock.open("a+") as handle:
        fcntl.flock(ledger_handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        raw = json.dumps(run, ensure_ascii=False, indent=2, sort_keys=True).encode()
        digest = sha(raw)
        existing_md = md.read_text() if md.exists() else ""
        existing_ledger = ledger.read_text() if ledger.exists() else ""
        for prior in LOGS.glob("issue-" + issue + "-*.json"):
            safe_target(prior)
            if "<!-- run:" + prior.stem + " -->" not in existing_md:
                raise ValueError("partial prior run evidence requires repair: " + prior.stem)
            prior_record = json.loads(prior.read_text())
            if prior_record.get("status") == "FAIL" and prior.stem not in existing_ledger:
                raise ValueError("partial prior failure ledger requires repair: " + prior.stem)
        if json_path.exists() or ("<!-- run:" + run["id"] + " -->") in existing_md:
            raise ValueError("duplicate or partial run evidence")
        # Exclusive create makes the export immutable. An incomplete append leaves a
        # detectable run ID in JSON and never turns an execution into PASS.
        with json_path.open("xb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        failures = [c for c in run["cases"] if c["required"] and c["status"] in ("FAIL", "NOT RUN")]
        lines = [f"\n<!-- run:{run['id']} -->\n", f"## {run['id']} — {run['status']}\n",
                 f"UTC {run['started']} → {run['ended']} · JSON `{json_path.relative_to(ROOT)}` SHA256 `{digest}`\n",
                 f"Source `{run['start']['source'].get('fingerprint', 'UNAVAILABLE')}` → `{run['end']['source'].get('fingerprint', 'UNAVAILABLE')}`; HEAD `{run['start']['source'].get('head', 'UNAVAILABLE')}`; dirty `{run['start']['source'].get('dirty', 'UNAVAILABLE')}`.\n",
                 f"Profile `{run['start']['profile']}`; risks `{', '.join(run['start']['risks'])}`.\n\n",
                 "<details><summary>Reproduction inputs and environment</summary>\n\n```json\n",
                 json.dumps({"base": run['start']['source'].get('base'), "tree": run['start']['source'].get('tree'),
                             "paths": run['start']['source'].get('paths'), "environment": run['start'].get('environment'),
                             "selection_reason": run.get("selection_reason"), "selected_tests": run["start"].get("selected_tests"),
                             "commands": [{"id": c['id'], "argv": c.get('argv'), "cwd": c.get('cwd'), "why": c.get('why')} for c in run['cases']]},
                            ensure_ascii=False, indent=2), "\n```\n\n</details>\n\n",
                 "| ID | Required | Result | Exit | Reason | Log |\n|---|---|---|---:|---|---|\n"]
        for case in run["cases"]:
            reason = str(case['reason']).replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {case['id']} | {case['required']} | {case['status']} | {case.get('exit_code')} | {reason} | {case.get('log','')} |\n")
        if failures or run["stale"]:
            lines.append("\nFailure cause: UNKNOWN when unresolved. Fix commit: pending + end fingerprint. Additional regression: pending. Linked retest: pending.\n")
        with md.open("a", encoding="utf-8") as stream:
            stream.write("".join(lines))
            stream.flush()
            os.fsync(stream.fileno())
        if failures or run["stale"]:
            with ledger.open("a", encoding="utf-8") as stream:
                for case in failures:
                    stream.write(f"\n- Issue #{issue} · [evidence](IssueEvidence/{issue}.md) · run `{run['id']}` · `{case['id']}` · `{case['status']}` · code `{case.get('exit_code')}` · module `{case['id']}` · cause UNKNOWN · fix pending fingerprint `{run['end']['source']['fingerprint']}` · retest pending.\n")
                if run["stale"]:
                    stream.write(f"\n- Issue #{issue} · [evidence](IssueEvidence/{issue}.md) · run `{run['id']}` · `SOURCE_DRIFT` · FAIL · cause source identity or change scope changed during verification · fix pending · retest required.\n")
                stream.flush()
                os.fsync(stream.fileno())


def append_failure_interpretation(issue: str, run_id: str, cause: str, fix: str,
                                  regression: str, retest: str, secrets: list[str]) -> None:
    if not re.fullmatch(r"issue-" + re.escape(issue) + r"-[A-Za-z0-9-]+", run_id):
        raise ValueError("run ID does not match issue")
    source = LOGS / (run_id + ".json")
    md = EVIDENCE / (issue + ".md")
    ledger = ROOT / "out" / "FailureLedger.md"
    lock = LOGS / (issue + ".lock")
    global_lock = LOGS / "failure-ledger.lock"
    for path in (source, md, ledger, lock, global_lock):
        safe_target(path)
    if not source.is_file() or not md.is_file():
        raise ValueError("run evidence missing")
    record = json.loads(source.read_text())
    if record.get("status") != "FAIL" or record.get("issue") != issue:
        raise ValueError("interpretation requires a failed run for this issue")
    fields = [cause, fix, regression, retest]
    if any(not field or len(field) > 500 or "\n" in field for field in fields):
        raise ValueError("cause/fix/regression/retest each require one bounded line")
    fields = [redact(field, secrets).replace("|", "\\|") for field in fields]
    if retest != "pending":
        candidate = LOGS / (retest + ".json")
        safe_target(candidate)
        if not candidate.is_file() or json.loads(candidate.read_text()).get("status") != "PASS":
            raise ValueError("linked retest must be an existing PASS run")
    with global_lock.open("a+") as shared, lock.open("a+") as owned:
        fcntl.flock(shared, fcntl.LOCK_EX | fcntl.LOCK_NB)
        fcntl.flock(owned, fcntl.LOCK_EX | fcntl.LOCK_NB)
        line = f"- {utc()} interpretation of `{run_id}`: cause {fields[0]}; fix {fields[1]}; regression {fields[2]}; retest {fields[3]}.\n"
        with md.open("a", encoding="utf-8") as stream:
            stream.write("\n" + line)
            stream.flush(); os.fsync(stream.fileno())
        with ledger.open("a", encoding="utf-8") as stream:
            stream.write("\n- Issue #" + issue + " · " + line)
            stream.flush(); os.fsync(stream.fileno())


def passed_files(report: Path, runner: str) -> set[Path]:
    """Only an executed, passing test counts toward coverage of a named file."""
    data = json.loads(report.read_text())
    if runner == "vitest":
        return {Path(suite["name"]) for suite in data["testResults"]
                if any(test["status"] == "passed" for test in suite["assertionResults"])}

    def specs(suite):
        yield from suite.get("specs", [])
        for child in suite.get("suites", []):
            yield from specs(child)

    return {SRC / "tests/e2e" / spec["file"] for spec in specs(data)
            if any(result["status"] == "passed" for test in spec["tests"] for result in test["results"])}


def run_case(item: dict, run_id: str, secrets: list[str], fingerprint: str) -> dict:
    result = {k: item[k] for k in ("id", "argv", "cwd", "required", "why")}
    result["started"] = utc()
    result["exit_code"] = None
    result["status"] = "NOT RUN"
    result["reason"] = "not started"
    if item.get("skip"):
        result["status"] = "SKIP"
        result["reason"] = item["skip"]
    elif item.get("missing"):
        result["reason"] = "missing prerequisite: " + item["missing"]
    else:
        report = None
        try:
            child_env = {k: v for k, v in os.environ.items()
                         if not SECRET_KEYS.search(k) and not FORBIDDEN_ENV.search(k)
                         and not k.upper().startswith(("AWS_", "G7_", "CAD_"))
                         and k not in {"VERIFY_LOCAL_VITEST_REPORT", "PW_TEST_REPORTER", "PLAYWRIGHT_JSON_OUTPUT_FILE"}}
            runtime = LOGS / run_id / "runtime"
            safe_target(runtime)
            runtime.mkdir(parents=True, exist_ok=True)
            child_env.update({"DATABASE_URL": "file:" + str(runtime / "verify.sqlite"),
                              "CAD_STORAGE_PATH": str(runtime / "cad"), "CAD_STORAGE_BACKEND": "local",
                              "CAD_S3_ENDPOINT": "", "CAD_S3_BUCKET": "", "CAD_S3_REGION": "",
                              "CAD_S3_ACCESS_KEY_ID": "", "CAD_S3_SECRET_ACCESS_KEY": "",
                              "CAD_S3_SESSION_TOKEN": "", "CAD_S3_FORCE_PATH_STYLE": "",
                              "CAD_S3_TIMEOUT_MS": ""})
            child_env["VERIFY_LOCAL_SOURCE_FINGERPRINT"] = fingerprint
            child_env["VERIFY_LOCAL_RUN_ID"] = run_id
            argv = item["argv"]
            named = {SRC / arg for arg in argv if arg.startswith("tests/") and arg.endswith((".test.ts", ".spec.ts"))}
            if named and argv[:2] in (["npx", "vitest"], ["npx", "playwright"]):
                target = runtime / (item["id"] + ".json")
                safe_target(target)
                if target.exists():
                    raise ValueError("refusing to reuse test report")
                report = target
                if argv[1] == "vitest":
                    child_env["VERIFY_LOCAL_VITEST_REPORT"] = str(report)
                else:
                    child_env.update(PW_TEST_REPORTER="json", PLAYWRIGHT_JSON_OUTPUT_FILE=str(report))
            p = subprocess.Popen(argv, cwd=ROOT / item["cwd"], stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, text=True, errors="replace", start_new_session=True,
                                 env=child_env)
            try:
                stdout, stderr = p.communicate(timeout=item["timeout_seconds"])
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, signal.SIGTERM)
                try:
                    stdout, stderr = p.communicate(timeout=10)
                except subprocess.TimeoutExpired:
                    os.killpg(p.pid, signal.SIGKILL)
                    stdout, stderr = p.communicate()
                raise subprocess.TimeoutExpired(item["argv"], item["timeout_seconds"], stdout, stderr)
            except KeyboardInterrupt:
                os.killpg(p.pid, signal.SIGTERM)
                try:
                    p.communicate(timeout=10)
                except subprocess.TimeoutExpired:
                    os.killpg(p.pid, signal.SIGKILL)
                    p.communicate()
                result["reason"] = "interrupted; child process group terminated"
                output = "interrupted"
                raise
            result["exit_code"] = p.returncode
            result["status"] = "PASS" if p.returncode == 0 else "FAIL"
            result["reason"] = "exit 0" if p.returncode == 0 else "exit " + str(p.returncode)
            output = stdout + "\n[stderr]\n" + stderr
            if item["id"] in {"offline-bundle-contract", "workflow-contract", "cli-contract",
                              "g7-policy", "g7-upgrade-policy", "release-local-contract"} and p.returncode == 0:
                if not re.search(r"(?m)^Ran [1-9][0-9]* tests? in ", output) or re.search(r"skipped=[1-9]", output):
                    result.update(status="FAIL", reason="missing or skipped unittest execution")
            if item["id"] == "offline-bundle-docker" and p.returncode == 0 and "TC288 RECEIVER PASS" not in stdout:
                result.update(status="FAIL", reason="missing receiver completion")
            if report and p.returncode == 0:
                try:
                    safe_target(report)
                    missing = named - passed_files(report, argv[1])
                except (OSError, ValueError, KeyError, TypeError, AttributeError):
                    missing = named
                if missing:
                    result["status"] = "FAIL"
                    result["reason"] = "no passing test reported for " + ", ".join(
                        sorted(str(path.relative_to(SRC)) for path in missing))
                    output += "\n" + result["reason"]
        except subprocess.TimeoutExpired as exc:
            result["reason"] = "timeout after " + str(item["timeout_seconds"]) + "s"
            output = str(exc.stdout or b"") + "\n" + str(exc.stderr or b"")
        except OSError as exc:
            result["reason"] = "spawn error: " + exc.__class__.__name__
            output = str(exc)
        finally:
            if report is not None:
                report.unlink(missing_ok=True)
        log_dir = LOGS / run_id
        safe_target(log_dir)
        log_dir.mkdir(parents=True, exist_ok=False) if not log_dir.exists() else None
        log = log_dir / (item["id"] + ".log")
        safe_target(log)
        with log.open("x", encoding="utf-8") as stream:
            stream.write(redact(output, secrets))
        result["log"] = str(log.relative_to(ROOT))
        result["logSha256"] = sha(log.read_bytes())
    result["ended"] = utc()
    return result


def failure_summary(cases: list[dict], stale: bool, secrets: list[str]) -> dict:
    failures = [case for case in cases if case["status"] in ("FAIL", "NOT RUN")]
    failures.sort(key=lambda case: (not case["required"], case["status"] != "FAIL",
                                    not case.get("started")))
    rows = [{
        "id": case["id"], "status": case["status"], "required": case["required"],
        "exit_code": case.get("exit_code"), "reason": redact(str(case["reason"]), secrets)[:240],
        "log": redact(case["log"], secrets) if case.get("log") else None,
        "logSha256": case.get("logSha256"),
    } for case in failures[:8]]
    return {"stale": stale, "total": len(failures), "omitted": len(failures) - len(rows), "cases": rows}


def dev_check(args, run_id: str, secrets: list[str]) -> int:
    checks = args.check
    if not checks or len(set(checks)) != len(checks):
        raise ValueError("dev-check requires unique --check IDs")
    selected = validate_selected_tests({"unit": args.unit, "e2e": args.e2e})
    for check_id, kind in (("affected-integration", "unit"), ("selected-browser", "e2e")):
        if (check_id in checks) != bool(selected[kind]):
            raise ValueError(f"{check_id} and explicit --{kind} paths must be supplied together")
    start = source_state(args.base)
    items = {}
    if set(checks) - {"docs-links"}:
        items = {item["id"]: item for item in manifest(
            "standard", [], ["src/scripts/verify_local.py"],
            selected_unit=selected["unit"], selected_e2e=selected["e2e"],
        )}
    if "docs-links" in checks:
        docs = [path for path in start["paths"] if path.endswith(".md")]
        if not docs:
            raise ValueError("docs-links requires changed Markdown")
        items.update({item["id"]: item for item in manifest("docs", [], docs)})
    log_id = "dev-check/" + run_id
    target = LOGS / log_id
    safe_target(target)
    target.mkdir(parents=True, mode=0o700, exist_ok=False)
    cases = [run_case(items[check_id], log_id, secrets, start["fingerprint"]) for check_id in checks]
    try:
        end = source_state(args.base)
        stale = start != end
    except (ValueError, OSError, subprocess.TimeoutExpired):
        stale = True
    status = "PASS" if not stale and all(case["status"] == "PASS" for case in cases) else "FAIL"
    output = {"kind": "dev-check", "acceptance": False, "run": run_id,
              "status": status, "stale": stale,
              "checks": [{"id": case["id"], "status": case["status"]} for case in cases]}
    if args.failure_summary:
        output["failureSummary"] = failure_summary(cases, stale, secrets)
    print(json.dumps(output))
    return 0 if status == "PASS" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Local-only verification and append-only evidence; never publishes")
    parser.add_argument("mode", nargs="?", choices=("plan", "run", "lookup", "index", "annotate", "dev-check"), default="run")
    parser.add_argument("--issue", type=str)
    parser.add_argument("--profile", choices=("docs", "standard", "high-risk", "release"), default="standard")
    parser.add_argument("--base")
    parser.add_argument("--risk", action="append", choices=(*RISK_PATHS, "oci", "unknown"), default=[])
    parser.add_argument("--fixture-check", help="test-only disposable file whose exact contents must be PASS\\n")
    parser.add_argument("--unit", action="append", default=[], help="explicit affected existing tests/integration or tests/unit .test.ts")
    parser.add_argument("--e2e", action="append", default=[], help="explicit affected existing tests/e2e/*.spec.ts")
    parser.add_argument("--docs-review", help="named reviewer plus short policy/content review conclusion")
    parser.add_argument("--recovery-input", help="private #283 locator for independent sealed baseline restore")
    parser.add_argument("--synthetic-auth-clock", choices=("native", "monotonic"), default="native",
                        help="G7 browser only: explicit disposable monotonic clock fixture")
    parser.add_argument("--private-run-dir", help="release-only ignored private evidence directory; no tracked Markdown write")
    parser.add_argument("--query", help="lookup Issue number, module, or error code")
    parser.add_argument("--limit", type=int, help="lookup ordinary result limit (1–30, default 10)")
    parser.add_argument("--format", choices=("text", "json"), help="lookup output format")
    parser.add_argument("--check", action="append", choices=DEV_CHECKS, default=[], help="dev-check fixed check ID")
    parser.add_argument("--failure-summary", action="store_true", help="run/dev-check: include bounded failure details and log locators")
    parser.add_argument("--run-id", help="failed run ID for append-only interpretation")
    parser.add_argument("--cause")
    parser.add_argument("--fix")
    parser.add_argument("--regression")
    parser.add_argument("--retest", default="pending")
    parser.add_argument("--root", help="isolated test fixture repository root")
    args = parser.parse_args()
    if args.private_run_dir and (args.profile != "release" or args.mode != "run"):
        parser.error("--private-run-dir requires release run")
    if args.check and args.mode != "dev-check":
        parser.error("--check requires dev-check")
    if args.failure_summary and args.mode not in ("run", "dev-check"):
        parser.error("--failure-summary requires run or dev-check")
    if args.mode != "lookup" and (args.query is not None or args.limit is not None or args.format is not None):
        parser.error("--query, --limit and --format require lookup")
    if args.root:
        global ROOT, SRC, EVIDENCE, LOGS
        ROOT = Path(args.root).resolve(strict=True)
        SRC = ROOT / "src"
        EVIDENCE = ROOT / "out" / "IssueEvidence"
        LOGS = ROOT / "data" / "verify-local"
        if not (SRC / "package.json").is_file() or not (SRC / "package-lock.json").is_file():
            parser.error("--root requires a local fixture with src/package.json and lockfile")
    if args.mode in ("lookup", "index"):
        if args.mode == "lookup" and (not args.query or not re.fullmatch(r"[A-Za-z0-9_./:-]{1,80}", args.query)):
            parser.error("lookup requires safe --query")
        limit = 10 if args.limit is None else args.limit
        if not 1 <= limit <= 30:
            parser.error("lookup --limit must be between 1 and 30")
        from verify_local_failure_index import failure_index
        secrets = secret_values()
        try:
            return failure_index(ROOT, EVIDENCE, LOGS, args, limit, safe_target,
                                 lambda value: redact(value, secrets))
        except (ValueError, OSError) as exc:
            print("verify:local " + args.mode + ": " + redact(str(exc), secrets), file=sys.stderr)
            return 2
    if args.mode == "annotate":
        if not args.issue or not re.fullmatch(r"[1-9][0-9]{0,7}", args.issue):
            parser.error("annotate requires --issue N")
        try:
            append_failure_interpretation(args.issue, args.run_id or "", args.cause or "",
                                          args.fix or "", args.regression or "", args.retest, secret_values())
            print("append-only interpretation recorded")
            return 0
        except (ValueError, OSError, json.JSONDecodeError) as exc:
            print("verify:local annotate: " + redact(str(exc), secret_values()), file=sys.stderr)
            return 2
    if not args.issue or not re.fullmatch(r"[1-9][0-9]{0,7}", args.issue) or not args.base:
        parser.error("plan/run/dev-check require --issue N --base COMMIT_SHA")
    if args.mode == "dev-check":
        if (args.profile != "standard" or args.risk or args.fixture_check is not None
                or args.docs_review is not None or args.recovery_input is not None
                or args.synthetic_auth_clock != "native"):
            parser.error("dev-check accepts fixed --check IDs and their selectors")
        dev_id = "dev-" + args.issue + "-" + uuid.uuid4().hex
        secrets = secret_values()
        try:
            return dev_check(args, dev_id, secrets)
        except (ValueError, OSError, subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
            print("verify:local dev-check: " + redact(str(exc) or exc.__class__.__name__, secrets), file=sys.stderr)
            return 2
    run_id = "issue-" + args.issue + "-" + dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:12]
    started = utc()
    start_state = None
    start = None
    risks = []
    items = []
    cases = []
    secrets = secret_values()
    try:
        start_state = source_state(args.base)
        risks, reason = infer_risks(start_state["paths"], args.risk, args.profile)
        selected_tests = validate_selected_tests({"unit": args.unit, "e2e": args.e2e})
        items = manifest(args.profile, risks, start_state["paths"], args.fixture_check, args.unit, args.e2e,
                         args.docs_review, args.recovery_input, args.synthetic_auth_clock)
        if not items:
            raise ValueError("no required gates selected")
        if args.mode == "plan":
            environment = metadata(start_state, args.profile, risks)["environment"]
            print(json.dumps({"source": start_state, "environment": environment, "profile": args.profile, "risks": risks,
                              "synthetic_auth_clock": args.synthetic_auth_clock,
                              "selected_tests": selected_tests,
                              "selection_reason": reason, "cases": items}, indent=2))
            return 0
        start = metadata(start_state, args.profile, risks, args.synthetic_auth_clock, selected_tests)
        stopped = False
        for item in items:
            if stopped:
                cases.append({**{k: item[k] for k in ("id", "argv", "cwd", "required", "why")},
                              "started": None, "ended": None, "exit_code": None,
                              "status": "NOT RUN", "reason": "blocked by prior mandatory gate"})
                continue
            case = run_case(item, run_id, secrets, start_state["fingerprint"])
            cases.append(case)
            if case["required"] and case["status"] != "PASS":
                stopped = True
        try:
            end_state = source_state(args.base)
            end = metadata(end_state, args.profile, risks, args.synthetic_auth_clock, selected_tests)
            # A staged edit can expand the required manifest even with unchanged worktree bytes.
            stale = start_state != end_state
            if start["environment"] != end["environment"]:
                cases.append({"id": "environment-end-identity", "argv": [], "cwd": ".", "required": True,
                              "why": "same observed toolchain and lockfile at verification start and end",
                              "started": None, "ended": utc(), "exit_code": None,
                              "status": "FAIL", "reason": "observed verification environment changed"})
        except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
            end = {"source": {"fingerprint": "UNAVAILABLE", "head": "UNAVAILABLE", "tree": "UNAVAILABLE"},
                   "environment": {}, "error": redact(str(exc), secrets)}
            stale = True
            cases.append({"id": "source-end-identity", "argv": [], "cwd": ".", "required": True,
                          "why": "exact post-run source identity", "started": None, "ended": utc(),
                          "exit_code": None, "status": "NOT RUN", "reason": "post-run source read failed"})
        status = "PASS" if not stale and any(c["required"] and c["status"] == "PASS" for c in cases) and all(c["status"] == "PASS" for c in cases if c["required"]) else "FAIL"
        run = {"id": run_id, "issue": args.issue, "started": started, "ended": utc(), "start": start,
               "end": end, "selection_reason": reason, "stale": stale, "status": status, "cases": cases}
        if args.private_run_dir:
            evidence = append_private_release(args.private_run_dir, redact_object(run, secrets))
        else:
            append_evidence(args.issue, redact_object(run, secrets), {})
            evidence = f"out/IssueEvidence/{args.issue}.md"
        output = {"run": run_id, "status": status, "stale": stale, "evidence": evidence}
        if args.failure_summary:
            output["failureSummary"] = failure_summary(cases, stale, secrets)
        print(json.dumps(output))
        return 0 if status == "PASS" else 1
    except (ValueError, OSError, subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
        message = redact(str(exc) or exc.__class__.__name__, secrets)
        if args.mode == "run":
            try:
                if not start:
                    start = {"source": start_state or {}, "profile": args.profile, "risks": risks, "environment": {}}
                planned = {c["id"] for c in cases}
                for item in items:
                    if item["id"] not in planned:
                        cases.append({**{k: item[k] for k in ("id", "argv", "cwd", "required", "why")},
                                      "started": None, "ended": None, "exit_code": None, "status": "NOT RUN",
                                      "reason": "verification interrupted before gate"})
                cases.append({"id": "planning-or-evidence", "argv": [], "cwd": ".", "required": True,
                              "why": "fail-closed planning and evidence", "started": None, "ended": utc(),
                              "exit_code": None, "status": "NOT RUN", "reason": message})
                run = {"id": run_id, "issue": args.issue, "started": started, "ended": utc(),
                       "start": start, "end": {"source": {"fingerprint": "UNAVAILABLE"}},
                       "stale": True, "status": "FAIL", "cases": cases}
                if args.private_run_dir:
                    evidence = append_private_release(args.private_run_dir, redact_object(run, secrets))
                else:
                    append_evidence(args.issue, redact_object(run, secrets), {})
                    evidence = f"out/IssueEvidence/{args.issue}.md"
            except (ValueError, OSError) as write_error:
                print("verify:local: evidence write failed: " + redact(str(write_error), secrets), file=sys.stderr)
                if args.failure_summary:
                    print(json.dumps({"run": run_id, "status": "FAIL",
                                      "failureSummary": failure_summary(cases, True, secrets)}))
                return 2
            if args.failure_summary:
                print(json.dumps({"run": run_id, "status": "FAIL", "evidence": evidence,
                    "failureSummary": failure_summary(cases, True, secrets)}))
        print("verify:local: " + message, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

"""Read-only failure lookup over authoritative Markdown, with an optional local cache."""
from __future__ import annotations

import bisect
import hashlib
import heapq
import json
import os
from pathlib import Path
import re
import tempfile

INDEX_VERSION = 1
MAX_SOURCE_BYTES = 16 * 1024 * 1024
MAX_CORPUS_BYTES = 64 * 1024 * 1024
MAX_INDEX_BYTES = 4 * 1024 * 1024
MAX_FORCED_RESULTS = 100

HEADING = re.compile(r"^#{1,6}\s+(.+)$")
ISSUE_REF = re.compile(r"(?<!\w)#([1-9][0-9]{0,7})\b")
RUN = re.compile(r"\bissue-([1-9][0-9]{0,7})-[0-9]{8}T[0-9]{6}-[a-f0-9]{12}\b")
LEDGER_CASE = re.compile(r"· `([\w.-]+)` · `?(FAIL|NOT RUN)`?(?=\s*·|$)")
CASE_ROW = re.compile(r"^\|\s*([\w.-]+)\s*\|\s*(True|False)\s*\|\s*(FAIL|NOT RUN|PASS|SKIP)\s*\|")
STATUS = re.compile(r"(?<![\w-])(NOT RUN|FAILURE|FAILED|FAIL|PASS|BLOCKED|HALT)(?![\w-])")
ERROR_CODE = re.compile(r"\b[A-Z][A-Z0-9]{1,31}(?:_[A-Z0-9]+){1,8}\b")
SENSITIVE = re.compile(
    r"security|data[- _]integrity|data[- _]loss|credential|secret|permission|auth|"
    r"csrf|rbac|nonce|replay|tamper|migration|corrupt|integrity|recovery|restore|"
    r"sha256 mismatch|source[- _]drift|보안|데이터 손상|권한|인증|무결성|복원", re.I)
MANDATORY = re.compile(r"mandatory|required|필수", re.I)
REGRESSION = re.compile(r"regression|retest|negative test|회귀|재시험", re.I)
RISK_TERMS = {
    "db": re.compile(r"\bdb\b|database|prisma|sqlite|migrat|data[- _]integrity|무결성|마이그레이션", re.I),
    "auth": re.compile(r"auth|csrf|rbac|permission|credential|security|secret|nonce|replay|권한|인증|보안", re.I),
    "scene": re.compile(r"scene|viewer", re.I),
    "worker": re.compile(r"worker", re.I),
    "storage": re.compile(r"storage|s3|upload", re.I),
    "deploy": re.compile(r"deploy|docker|compose|ghcr", re.I),
    "oci": re.compile(r"\boci\b|image|manifest|ghcr", re.I),
    "recovery": re.compile(r"recovery|backup|restore|snapshot|복구|복원", re.I),
}
# Use the current final manifest IDs so a lookup cannot turn a missing historical
# failure into permission to omit the associated final regressions.
REQUIRED_REGRESSIONS = {
    "db": ("affected-integration", "g7-browser", "master-migration-browser"),
    "auth": ("affected-integration", "g7-browser"),
    "scene": ("affected-integration", "scene-browser", "scene-worker-integration", "scene-worker-oci"),
    "worker": ("worker-release-contract", "scene-browser", "scene-worker-integration", "scene-worker-oci"),
    "storage": ("affected-integration", "affected-browser"),
    "deploy": ("affected-browser",),
    "oci": ("affected-browser",),
    "recovery": ("recovery-contract", "recovery-docker"),
    "unknown": ("affected-review",),
}
HIGH_RISK_REGRESSIONS = ("g7-policy", "g7-upgrade-policy", "oci-negative", "docker-roles")


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def encode(value: dict) -> bytes:
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode()


def read_bounded(path: Path, limit: int) -> bytes:
    if not path.is_file():
        raise ValueError("FailureIndex requires regular files")
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError("FailureIndex input exceeds its size limit")
    return data


def source_snapshot(root: Path, evidence: Path, safe_target) -> tuple[dict, dict]:
    ledger = root / "out" / "FailureLedger.md"
    safe_target(evidence)
    safe_target(ledger)
    paths = [ledger, *sorted(evidence.glob("*.md"))]
    if len(paths) > 4096:
        raise ValueError("FailureIndex source count exceeds its limit")
    sources = {}
    documents = {}
    total = 0
    for path in paths:
        safe_target(path)
        if path == ledger and not path.exists():
            continue
        raw = read_bounded(path, MAX_SOURCE_BYTES)
        total += len(raw)
        if total > MAX_CORPUS_BYTES:
            raise ValueError("FailureIndex corpus exceeds its size limit")
        rel = path.relative_to(root).as_posix()
        sources[rel] = digest(raw)
        documents[rel] = raw.decode("utf-8").splitlines()
    return sources, documents


def heading_positions(documents: dict) -> dict:
    return {path: [number for number, line in enumerate(lines, 1) if HEADING.match(line)]
            for path, lines in documents.items()}


def read_index(path: Path, sources: dict, documents: dict, safe_target) -> tuple[str, dict]:
    expected = heading_positions(documents)
    try:
        safe_target(path)
        if not path.exists():
            return "missing-fallback", expected
        envelope = json.loads(read_bounded(path, MAX_INDEX_BYTES))
        payload = envelope["index"]
        if (envelope["sha256"] != digest(encode(payload))
                or payload["version"] != INDEX_VERSION):
            raise ValueError("invalid FailureIndex checksum or version")
        if payload["sources"] != sources:
            return "stale-fallback", expected
        if payload["headings"] != expected:
            raise ValueError("FailureIndex heading coverage differs from source")
        return "current", expected
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return "invalid-fallback", expected


def rebuild(path: Path, sources: dict, documents: dict, safe_target) -> None:
    safe_target(path)
    path.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
    payload = {"version": INDEX_VERSION, "sources": sources, "headings": heading_positions(documents)}
    raw = encode({"sha256": digest(encode(payload)), "index": payload})
    if len(raw) > MAX_INDEX_BYTES:
        raise ValueError("FailureIndex exceeds its size limit")
    with tempfile.NamedTemporaryFile(mode="wb", prefix=".failure-index-", dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


def lookup_row(path: str, line_number: int, text: str, section_number: int, heading: str, redact) -> dict:
    case = CASE_ROW.match(text)
    ledger_case = LEDGER_CASE.search(text)
    explicit_issue = re.match(r"^- Issue #([1-9][0-9]{0,7})\b", text)
    heading_issue = ISSUE_REF.search(heading)
    stem = Path(path).stem
    run = RUN.search(text) or (RUN.search(heading) if not explicit_issue else None)
    issue = (explicit_issue[1] if explicit_issue else run[1] if run else
             stem if stem.isascii() and stem.isdecimal() else heading_issue[1] if heading_issue else None)
    module = re.search(r"· module ([^·]+?)(?= · |$)", text)
    status = STATUS.search(text)
    if case and case[3] in ("FAIL", "NOT RUN") and case[2] == "True":
        mandatory = True
    else:
        mandatory = bool(ledger_case or (MANDATORY.search(text) and
                         (REGRESSION.search(text) or status and status[1] != "PASS")))
    forced = []
    if mandatory:
        forced.append("required-gate")
    if SENSITIVE.search(text):
        forced.append("security-or-data-integrity")
    fields = {}
    for field in ("cause", "fix", "regression", "retest"):
        match = re.search(r"(?:· |: |; )" + field + r"\s+(.+?)(?= · |; (?:fix|regression|retest) |$)", text, re.I)
        if match:
            fields[field] = redact(match[1])[:240]
    log = re.search(r"\bdata/verify-local/[A-Za-z0-9_./-]+\.log\b", text)
    return {
        "issue": issue, "run": redact(run[0]) if run else None,
        "module": redact(module[1].strip("` ") if module else case[1] if case else ledger_case[1])[:120]
                  if module or case or ledger_case else None,
        "status": case[3] if case else ledger_case[2] if ledger_case else status[1] if status else None,
        "errorCodes": [redact(code) for code in sorted(set(ERROR_CODE.findall(text)))[:8]],
        "forced": forced, **fields,
        "log": redact(log[0]) if log and ".." not in Path(log[0]).parts else None,
        "source": {"path": redact(path), "line": line_number, "sectionLine": section_number,
                   "section": redact(heading)[:160] if heading else None},
        "excerpt": redact(text)[:400],
    }


def select_rows(query: str, risks: list[str], limit: int, sources: dict, documents: dict,
                positions: dict, redact) -> dict:
    target = query.casefold()
    issue_query = bool(re.fullmatch(r"[1-9][0-9]{0,7}", query))
    issue_ref = re.compile(r"#" + query + r"\b") if issue_query else None
    forced = []
    regular = []
    forced_total = 0
    total = 0
    observed = set(risks) | {risk for risk, pattern in RISK_TERMS.items() if pattern.search(query)}
    for path, lines in documents.items():
        headings = positions[path]
        section_names = {number: lines[number - 1].lstrip("#").strip() for number in headings}
        search_headings = {number: redact(name).casefold() for number, name in section_names.items()}
        for line_number, text in enumerate(lines, 1):
            if not text.strip():
                continue
            section_idx = bisect.bisect_right(headings, line_number) - 1
            section_number = headings[section_idx] if section_idx >= 0 else None
            heading = section_names.get(section_number, "")
            search_heading = search_headings.get(section_number, "")
            safe_text = redact(text)
            if issue_query:
                direct_match = bool(issue_ref.search(safe_text))
                section_match = (Path(path).stem == query or bool(issue_ref.search(search_heading)))
            else:
                direct_match = target in safe_text.casefold()
                section_match = target in search_heading
            if not direct_match:
                if not section_match:
                    continue
                finding = CASE_ROW.match(text) or LEDGER_CASE.search(text) or any(
                    pattern.search(text) for pattern in (STATUS, SENSITIVE, MANDATORY))
                if not finding and line_number != section_number:
                    continue
            row = lookup_row(path, line_number, text, section_number, heading, redact)
            row["source"]["sha256"] = sources[path]
            total += 1
            if row["forced"]:
                forced_total += 1
                observed.update(risk for risk, pattern in RISK_TERMS.items() if pattern.search(safe_text))
            score = ("required-gate" in row["forced"], direct_match, bool(row["module"]),
                     row["status"] in ("FAIL", "FAILURE", "FAILED", "NOT RUN"),
                     path != "out/FailureLedger.md", -line_number)
            heap, capacity = (forced, MAX_FORCED_RESULTS) if row["forced"] else (regular, limit)
            entry = (score, -total, row)
            if len(heap) < capacity:
                heapq.heappush(heap, entry)
            else:
                heapq.heappushpop(heap, entry)
    visible = [row for heap in (forced, regular) for _, _, row in sorted(heap, reverse=True)]
    return {"query": redact(query), "total": total, "omitted": total - len(visible),
            "forcedTotal": forced_total, "forcedOmitted": forced_total - len(forced),
            "requiredRegressions": {risk: list(REQUIRED_REGRESSIONS[risk] + (
                HIGH_RISK_REGRESSIONS if risk != "unknown" else ())) for risk in sorted(observed)},
            "results": visible}


def failure_index(root: Path, evidence: Path, logs: Path, args, limit: int, safe_target, redact) -> int:
    sources, docs = source_snapshot(root, evidence, safe_target)
    index = logs / "failure-index.json"
    if args.mode == "index":
        rebuild(index, sources, docs, safe_target)
        print(json.dumps({"index": index.relative_to(root).as_posix(), "sources": len(sources)}))
        return 0
    index_status, positions = read_index(index, sources, docs, safe_target)
    output = {"index": index_status, **select_rows(args.query, args.risk, limit, sources, docs, positions, redact)}
    output["status"] = "REFINE_QUERY" if output["forcedOmitted"] else "OK"
    if args.format == "json":
        print(json.dumps(output, ensure_ascii=False))
    else:
        for row in output["results"]:
            location = row["source"]
            print(f"{location['path']}:{location['line']}: {row['excerpt']}")
        for risk, checks in output["requiredRegressions"].items():
            print("Required regression " + risk + ": " + ", ".join(checks))
        print(f"FailureIndex {index_status} · {output['total']} matches · "
              f"{output['omitted']} omitted · {output['forcedOmitted']} forced omitted")
        if output["forcedOmitted"]:
            print("Required findings exceed the output limit. Refine the query and inspect the linked originals.")
    return 2 if output["forcedOmitted"] else 0

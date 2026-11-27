#!/usr/bin/env python3
"""Seal and slice private issue context against the current #281 source."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

import verify_local as verify
from workflow_route import RISKS, risk_of

RISK_NAMES = {"R0", "R1", "R2", "R3"}
ROLES = {"explorer", "developer", "reviewer", "architect", "visual-qa"}
FINAL_PROFILES = {"docs", "standard", "high-risk", "release"}
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,79}")
SOURCE_FIELDS = ("base", "head", "tree", "fingerprint")


def sha_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reference(value):
    if type(value) is not str or len(value) > 240 or not re.fullmatch(r"[A-Za-z0-9._/-]+", value):
        raise ValueError("invalid repository reference")
    rel = Path(value)
    if (rel.is_absolute() or rel.as_posix() != value or ".." in rel.parts
            or any(part.startswith(".") for part in rel.parts if part != ".codex")
            or not (value in ("AGENTS.md", "README.md") or rel.parts[0] in ("out", "src", ".codex"))
            or rel.suffix.lower() not in {".md", ".py", ".ts", ".tsx", ".mjs", ".js", ".json", ".toml", ".css", ".sql", ".prisma", ".yml"}):
        raise ValueError("reference is outside source and design documents")
    path = verify.ROOT / rel
    verify.safe_target(path)
    if not path.is_file() or path.stat().st_size > 16 * 1024 * 1024:
        raise ValueError("reference missing or outside size bound")
    return path


def text(value):
    if type(value) is not str or not value.strip() or len(value) > 500 or any(ord(c) < 32 for c in value):
        raise ValueError("invalid context text")
    if verify.redact(value, verify.secret_values()) != value:
        raise ValueError("credential-like context text")
    return value


def identifier(value):
    if type(value) is not str or not IDENTIFIER.fullmatch(value):
        raise ValueError("invalid context ID")
    return text(value)


def bounded(values, parse, maximum=24):
    if type(values) is not list or len(values) > maximum:
        raise ValueError("context array exceeds bound")
    return [parse(value) for value in values]


def fields(value, required):
    if type(value) is not dict or set(value) != set(required):
        raise ValueError("unexpected context fields")
    return value


def seal(plan, base):
    fields(plan, ("issue", "issue_url", "issue_body_sha256", "design", "risk", "risk_reason",
                  "requirements", "non_goals", "cases", "verification", "changed_paths", "open_items", "handoffs"))
    number = plan["issue"]
    if type(number) is not int or not 0 < number < 100000000:
        raise ValueError("invalid issue")
    if plan["issue_url"] != f"https://github.com/planner77/layoutManager/issues/{number}":
        raise ValueError("issue URL does not match repository")
    if type(plan["issue_body_sha256"]) is not str or not re.fullmatch(r"[0-9a-f]{64}", plan["issue_body_sha256"]):
        raise ValueError("issue body digest is required")
    design = reference(plan["design"])
    if design.suffix != ".md":
        raise ValueError("design must refer to a Markdown document")
    state = verify.source_state(base)
    risk = plan["risk"]
    if risk not in RISK_NAMES:
        raise ValueError("invalid workflow risk")
    if state["paths"] and RISKS[risk] < RISKS[risk_of(state["paths"])]:
        raise ValueError("Task Context risk is below source classification")
    text(plan["risk_reason"])
    bounded(plan["requirements"], identifier)
    bounded(plan["non_goals"], text)
    bounded(plan["open_items"], text)
    bounded(plan["changed_paths"], reference, 100)
    verification = fields(plan["verification"], ("profile", "reason"))
    profile = verification["profile"]
    if profile not in FINAL_PROFILES:
        raise ValueError("invalid final verification profile")
    verify.infer_risks(state["paths"], [], profile)
    if risk in {"R2", "R3"} and profile not in {"high-risk", "release"}:
        raise ValueError("high-risk context requires high-risk or release verification")
    text(verification["reason"])
    ac_ids, tc_ids = set(), set()
    reference_digests = {}

    def case(item):
        fields(item, ("ac", "tc", "criteria", "paths", "symbols", "references", "regressions"))
        ac, tc = identifier(item["ac"]), identifier(item["tc"])
        if tc in tc_ids:
            raise ValueError("duplicate test case")
        ac_ids.add(ac)
        tc_ids.add(tc)
        text(item["criteria"])
        bounded(item["paths"], reference)
        bounded(item["symbols"], identifier)
        for path in bounded(item["references"], reference):
            reference_digests[str(path.relative_to(verify.ROOT))] = sha_file(path)
        bounded(item["regressions"], identifier)
        return item

    if not bounded(plan["cases"], case, 48):
        raise ValueError("acceptance cases are required")
    owned = set()
    for role, handoff in plan["handoffs"].items():
        fields(handoff, ("ac_ids", "write_paths", "deliverable"))
        wanted = set(bounded(handoff["ac_ids"], identifier))
        writes = set(bounded(handoff["write_paths"], lambda value: str(reference(value).relative_to(verify.ROOT))))
        permitted = {p for item in plan["cases"] if item["ac"] in wanted for p in item["paths"]}
        if role not in ROLES or not wanted or not wanted <= ac_ids or not writes <= permitted:
            raise ValueError("handoff outside declared issues or files")
        if owned & writes or (role != "developer" and writes):
            raise ValueError("overlap or writes outside the developer role")
        owned.update(writes)
        text(handoff["deliverable"])
    return {"format": "layout-manager-task-context-v1", "source": {k: state[k] for k in SOURCE_FIELDS},
            "design_sha256": sha_file(design), "reference_sha256": reference_digests, "plan": plan}


def view(packet, role, issue_digest):
    fields(packet, ("format", "source", "design_sha256", "reference_sha256", "plan"))
    current = seal(packet["plan"], packet["source"]["base"])
    if packet != current or current["plan"]["issue_body_sha256"] != issue_digest:
        raise ValueError("stale Task Context; confirm current issue and source, then seal again")
    if role == "root":
        return packet
    plan = current["plan"]
    handoff = plan["handoffs"].get(role)
    if handoff is None:
        raise ValueError("role has no assigned work")
    cases = [case for case in plan["cases"] if case["ac"] in handoff["ac_ids"]]
    refs = {key for case in cases for key in case["references"]}
    return {"format": current["format"], "source": current["source"], "issue": plan["issue"],
            "issue_url": plan["issue_url"], "issue_body_sha256": issue_digest, "risk": plan["risk"],
            "verification": plan["verification"], "role": role, "handoff": handoff,
            "cases": cases, "reference_sha256": {key: current["reference_sha256"][key] for key in sorted(refs)}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("seal", "view"))
    parser.add_argument("file", type=Path)
    parser.add_argument("--base")
    parser.add_argument("--role", choices=("root", *sorted(ROLES)), default="root")
    parser.add_argument("--issue-digest", help="SHA256 of the current Issue body from source")
    args = parser.parse_args()
    try:
        if args.file.stat().st_size > 256 * 1024:
            raise ValueError("context input exceeds size bound")
        packet = json.loads(args.file.read_text())
        if args.mode == "seal" and args.base:
            output = seal(packet, args.base)
        elif args.mode == "view" and args.issue_digest:
            output = view(packet, args.role, args.issue_digest)
        else:
            raise ValueError("seal needs --base; view needs --issue-digest")
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        parser.exit(2, "Task Context rejected; check current issue, source, scope, and packet format\n")
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

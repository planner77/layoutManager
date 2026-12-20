#!/usr/bin/env python3
"""Plan conditional agent work for #284. The planner never spawns agents."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import verify_local as verify

RISKS = {"R0": 0, "R1": 1, "R2": 2, "R3": 3}
R3 = {"deploy", "oci", "recovery"}
VISUAL_ROLES = {"explorer", "developer", "visual-qa"}
GATE_CHANGE = re.compile(r"(?:^\.codex/|/(?:verify_local|workflow_|release_local))")
MIGRATION = re.compile(r"(?:^|/)(?:migrations?|prisma/migrations)(?:/|[.\-])", re.I)


def risk_of(paths):
    risks, _ = verify.infer_risks(paths, [], "release")
    if R3.intersection(risks) or any(verify.is_agent_instruction(path) or GATE_CHANGE.search(path)
                                    or MIGRATION.search(path) for path in paths):
        return "R3"
    if risks or not paths:
        return "R2"  # unknown and mixed operational signals require review
    return "R0" if all(path.endswith(".md") for path in paths) else "R1"


def route(*, paths, declared, mode, approved_pilot, independent_available, already_open, already_created,
          reason=None, role=None, distinct_work=False, shared_state=False, failures=0, approved_extra=False):
    risk = max((risk_of(paths), declared), key=RISKS.__getitem__)
    required = risk in {"R2", "R3"} or not approved_pilot
    limit = 3 if approved_extra else 2
    if not 0 <= already_open <= already_created or failures < 0:
        raise ValueError("invalid routing counters")
    available_slots = max(0, min(2 - already_open, limit - already_created))
    if mode == "single":
        available_slots = 0
    roles = []
    if required and available_slots:
        if independent_available:
            roles.append("reviewer")
    blocked = required and "reviewer" not in roles
    eligible = ((reason == "explicit" or reason == "independent" and distinct_work)
                and role in VISUAL_ROLES
                or reason == "diagnosis" and failures >= 2 and role == "architect"
                or reason == "complex" and role == "architect" and risk in {"R2", "R3"})
    if (not blocked and available_slots > len(roles) and approved_pilot and eligible and not shared_state
            and (distinct_work or reason in {"diagnosis", "complex"})):
        roles.append(role)
    return {"risk": risk, "mode": mode, "pilotApproved": approved_pilot,
            "rootModel": "gpt-6.3-astra", "rootEffort": "low" if risk == "R0" else "medium",
            "rolePlan": roles, "reviewRequired": required, "acceptanceBlockedWithoutIndependentReview": required,
            "reviewUnavailable": blocked, "useLegacySequence": not approved_pilot,
            "concurrentSubagentCap": 2, "createdSubagentCap": limit, "depthCap": 1,
            "executionBoundary": ("builtin" if approved_pilot else "separate-hard-off-cli") if roles else "no-spawn",
            "status": "BLOCKED" if blocked else "PLAN"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--risk", required=True, choices=RISKS)
    parser.add_argument("--mode", choices=("auto", "single", "multi"), default="auto")
    policy = parser.add_mutually_exclusive_group()
    policy.add_argument("--legacy-sequence", dest="approved_pilot", action="store_false",
                        help="restore the prior role sequence for this run")
    policy.add_argument("--pilot-owner-approved", dest="approved_pilot", action="store_true",
                        help="compatibility option for explicit approved routing plans")
    parser.set_defaults(approved_pilot=True)
    parser.add_argument("--review-unavailable", action="store_true")
    parser.add_argument("--open", type=int, default=0)
    parser.add_argument("--created", type=int, default=0)
    parser.add_argument("--failures", type=int, default=0)
    parser.add_argument("--reason", choices=("explicit", "independent", "diagnosis", "complex"))
    parser.add_argument("--role", choices=(*sorted(VISUAL_ROLES), "architect"))
    parser.add_argument("--distinct-work", action="store_true")
    parser.add_argument("--shared-state", action="store_true")
    parser.add_argument("--owner-approved-extra", action="store_true")
    args = parser.parse_args()
    try:
        state = verify.source_state(args.base)
        result = route(paths=state["paths"], declared=args.risk, mode=args.mode,
                       approved_pilot=args.approved_pilot, independent_available=not args.review_unavailable,
                       already_open=args.open, already_created=args.created, failures=args.failures,
                       reason=args.reason, role=args.role, distinct_work=args.distinct_work,
                       shared_state=args.shared_state, approved_extra=args.owner_approved_extra)
    except (OSError, ValueError):
        parser.exit(2, "invalid route input or unavailable source; review before continuing\n")
    print(json.dumps(result, indent=2))
    return 1 if result["status"] == "BLOCKED" else 0


if __name__ == "__main__":
    raise SystemExit(main())

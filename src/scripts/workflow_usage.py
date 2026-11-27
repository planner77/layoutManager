#!/usr/bin/env python3
"""Extract allowlisted usage metadata from Codex CLI events and rollout files."""
from __future__ import annotations

import argparse
from collections import Counter
import json
import math
import re
from pathlib import Path

TOKEN_FIELDS = ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens")
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.:/-]{0,79}")
THREAD = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")
EFFORTS = {"none", "minimal", "low", "medium", "high", "xhigh", "max", "ultra"}
MAX_FORK_HISTORY = 1_000_000


def label(value):
    if type(value) is not str or not LABEL.fullmatch(value):
        raise ValueError("invalid measurement label")
    # IDs and labels only. Never copy arbitrary CLI/server text into receipts.
    if re.search(r"(?i)(?:sk-|gh[pousr]_|github_pat_|token[:/])", value) or "://" in value:
        raise ValueError("credential-like measurement label")
    return value


def agent_label(value):
    if type(value) is not str or not value.startswith("/root/"):
        raise ValueError("invalid Codex agent path")
    if len(value) > 256:
        raise ValueError("agent path exceeds collection limit")
    for part in value[6:].split("/"):
        label(part)
    return value


def thread_id(value):
    if type(value) is not str or not THREAD.fullmatch(value):
        raise ValueError("invalid Codex thread ID")
    return value


def unique_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError("duplicate event field")
        value[key] = item
    return value


def events(path, *, numbered=False):
    with Path(path).open(encoding="utf-8") as stream:
        number = 0
        while line := stream.readline(16 * 1024 * 1024 + 1):
            number += 1
            if len(line) > 16 * 1024 * 1024:
                raise ValueError("event line exceeds collection limit")
            if line.strip():
                data = json.loads(line, object_pairs_hook=unique_object) if numbered else json.loads(line)
                if type(data) is not dict:
                    raise ValueError("invalid event object")
                yield (number, data) if numbered else data


def usage(value):
    value = value if isinstance(value, dict) else {}
    counts = {key: value.get(key) for key in TOKEN_FIELDS}
    for count in counts.values():
        if count is not None and (type(count) is not int or count < 0):
            raise ValueError("invalid Codex token count")
    for part, whole in ((TOKEN_FIELDS[1], TOKEN_FIELDS[0]), (TOKEN_FIELDS[3], TOKEN_FIELDS[2])):
        if counts[part] is not None and counts[whole] is not None and counts[part] > counts[whole]:
            raise ValueError("invalid Codex token subset")
    return counts


def cumulative(previous, current):
    for key, count in current.items():
        if previous[key] is not None and count is not None and count < previous[key]:
            raise ValueError("Codex cumulative usage decreased")
    return current


def total(values):
    return {key: (sum(column) if all(n is not None for n in column) else None)
            for key in TOKEN_FIELDS if (column := [value[key] for value in values])}


def cli(path):
    ids, children, usage_by_turn = set(), set(), []
    started = finished = failed = 0
    paths = path if type(path) is list else [path]
    if not paths or len(set(paths)) != len(paths):
        raise ValueError("CLI events need distinct files")
    for event in (event for source in paths for event in events(source)):
        kind = event.get("type")
        if kind == "thread.started":
            ids.add(thread_id(event.get("thread_id")))
        elif kind == "turn.started":
            started += 1
        elif kind == "turn.completed":
            finished += 1
            usage_by_turn.append(usage(event.get("usage")))
        elif kind == "turn.failed":
            failed += 1
        elif kind == "item.completed":
            item = event.get("item", {})
            if item.get("type") == "collab_tool_call" and item.get("tool") in ("spawn", "spawn_agent"):
                children.update(thread_id(value) for value in item.get("receiver_thread_ids", []))
    if len(ids) != 1:
        raise ValueError("CLI event file must identify one root")
    counts = total(usage_by_turn) if started == finished and finished and not failed else usage(None)
    return ids.pop(), children, counts, started, finished, failed


def rollout_header(payload):
    identity = thread_id(payload.get("id"))
    parent = role = agent_path = history = None
    source = payload.get("source")
    spawn = source.get("subagent", {}).get("thread_spawn", {}) if isinstance(source, dict) else {}
    if spawn:
        parent = thread_id(spawn.get("parent_thread_id"))
        role = label(spawn["agent_role"]) if spawn.get("agent_role") else None
        agent_path = agent_label(spawn["agent_path"]) if spawn.get("agent_path") else None
    if "subagent_history_start_ordinal" in payload:
        history = payload["subagent_history_start_ordinal"]
        if (type(history) is not int or not 2 <= history <= MAX_FORK_HISTORY
                or parent is None or parent == identity or payload.get("forked_from_id") != parent
                or payload.get("parent_thread_id", parent) != parent):
            raise ValueError("invalid forked rollout history metadata")
    return identity, parent, role, agent_path, history


def attributed_start(payload):
    attribution = payload.get("turn_attribution", {})
    turn = thread_id(payload.get("turn_id"))
    root = thread_id(payload.get("root_turn_id"))
    if (type(attribution) is not dict or attribution.get("turn_id") != turn
            or attribution.get("root_turn_id") != root):
        raise ValueError("inconsistent forked rollout turn attribution")
    parent = attribution.get("parent_turn_id")
    return turn, root, thread_id(parent) if parent is not None else None


def fork_history(stream, parent, history):
    """Consume the copied records and return the first owned event separately."""
    def next_record(expected):
        number, event = next(stream, (None, None))
        if number is None:
            raise ValueError("truncated forked rollout history")
        if number != expected:
            raise ValueError("missing physical record in forked rollout history")
        return event

    inherited = next_record(2)
    if inherited.get("type") != "session_meta":
        raise ValueError("missing inherited rollout metadata")
    inherited_header = rollout_header(inherited.get("payload", {}))
    if inherited_header[0] != parent:
        raise ValueError("inherited rollout parent identity mismatch")

    latest = None
    for number in range(3, history + 2):
        event = next_record(number)
        if event.get("type") == "session_meta":
            raise ValueError("duplicate metadata in forked rollout history")
        payload = event.get("payload", {})
        if event.get("type") == "event_msg" and payload.get("type") == "task_started":
            latest = attributed_start(payload)

    boundary = next_record(history + 2)
    payload = boundary.get("payload", {})
    if boundary.get("type") != "event_msg" or payload.get("type") != "task_started" or latest is None:
        raise ValueError("invalid forked rollout history boundary")
    turn, root, parent_turn = attributed_start(payload)
    if parent_turn != latest[0] or root != latest[1] or turn == parent_turn:
        raise ValueError("forked rollout boundary does not match inherited turn")
    return boundary, inherited_header


def rollout(path):
    header = ancestry = None
    models = set()
    counts = usage(None)
    pending_spawns, spawn_paths = set(), []
    started, completed = {}, set()
    parent_turns = set()
    open_turn = None
    open_turn_usage = missing_turn_usage = False
    stream = events(path, numbered=True)
    for number, event in stream:
        payload = event.get("payload", {})
        kind = payload.get("type")
        if event.get("type") == "session_meta":
            if header is not None:
                raise ValueError("duplicate rollout metadata")
            header = rollout_header(payload)
            _, parent, _, _, history = header
            if history is None:
                continue
            if number != 1:
                raise ValueError("forked rollout metadata must be the first record")
            event, ancestry = fork_history(stream, parent, history)
            payload = event["payload"]
            kind = payload["type"]
        if event.get("type") == "turn_context":
            effort = payload.get("effort")
            models.add((label(payload.get("model")), effort if effort in EFFORTS else None))
        elif kind == "task_started":
            turn = thread_id(payload.get("turn_id"))
            root = None
            if ancestry is not None:
                if event.get("type") != "event_msg":
                    raise ValueError("invalid forked rollout start event")
                _, root, parent_turn = attributed_start(payload)
                if open_turn is not None or turn in started:
                    raise ValueError("overlapping or repeated forked rollout start")
                parent_turns.add((parent_turn, root))
                open_turn = turn
                open_turn_usage = False
            elif "turn_attribution" in payload:
                try:
                    _, root, _ = attributed_start(payload)
                except ValueError:
                    pass
            if turn in started and started[turn] != root:
                root = None
            started[turn] = root
        elif kind == "task_complete":
            turn = thread_id(payload.get("turn_id"))
            if ancestry is not None:
                if (event.get("type") != "event_msg" or turn != open_turn
                        or payload.get("root_turn_id") != started[turn]):
                    raise ValueError("forked rollout completion does not match an owned start")
                missing_turn_usage |= not open_turn_usage
                open_turn = None
            completed.add(turn)
        elif kind == "token_count":
            snapshot = (payload.get("info") or {}).get("total_token_usage")
            if snapshot is not None:
                if ancestry is not None and (event.get("type") != "event_msg" or open_turn is None):
                    raise ValueError("forked rollout token snapshot outside an owned turn")
                counts = cumulative(counts, usage(snapshot))
                if ancestry is not None:
                    open_turn_usage |= all(counts[key] is not None for key in ("input_tokens", "output_tokens"))
        elif kind == "function_call" and payload.get("name") == "spawn_agent":
            pending_spawns.add(payload.get("call_id"))
        elif kind == "function_call_output" and payload.get("call_id") in pending_spawns:
            pending_spawns.remove(payload.get("call_id"))
            try:
                output = json.loads(payload.get("output", ""))
            except (ValueError, TypeError):
                continue
            if isinstance(output, dict) and output.get("task_name"):
                spawn_paths.append(agent_label(output["task_name"]))
    if header is None:
        raise ValueError("missing rollout metadata")
    identity, parent, role, agent_path, _ = header
    return {"thread": identity, "parent": parent, "role": role, "agentPath": agent_path,
            "modelEffort": [{"model": model, "effort": effort} for model, effort in sorted(models, key=repr)],
            "usage": counts, "spawnPaths": sorted(spawn_paths), "pendingSpawnCalls": len(pending_spawns),
            "closedTurns": len(completed) if started.keys() == completed else 0}, (
                header, ancestry, started, parent_turns, missing_turn_usage)


def duration(value, required=False):
    if value is None and not required:
        return None
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise ValueError("invalid duration")
    return value


def quality(value):
    fields = {"ac_pass", "ac_required", "tc_pass", "tc_required", "defects", "rework", "verify_runs"}
    if type(value) is not dict or set(value) - fields:
        raise ValueError("invalid quality fields")
    result = {key: value.get(key) for key in sorted(fields)}
    if any(n is not None and (type(n) is not int or n < 0) for n in result.values()):
        raise ValueError("invalid quality count")
    for key in ("ac", "tc"):
        passed, required = result[key + "_pass"], result[key + "_required"]
        if passed is not None and (required is None or passed > required):
            raise ValueError("inconsistent quality counts")
    return result


def measure(spec):
    attempts = spec["attempts"]
    if type(attempts) is not list or not attempts:
        raise ValueError("at least one attempt is required")
    output, all_usage, seen = [], [], set()
    for index, attempt in enumerate(attempts, 1):
        root, v1, cli_counts, turns, finished, failures = cli(attempt["events"])
        observed = [rollout(path) for path in attempt.get("rollouts", [])]
        profiles = [profile for profile, _ in observed]
        agents = {agent["thread"]: agent for agent in profiles}
        if len(agents) != len(profiles) or ({root} | agents.keys()) & seen:
            raise ValueError("duplicate thread across attempts; use a single cumulative rollout")
        seen.update({root} | agents.keys())
        history = {profile["thread"]: fork for profile, fork in observed}
        for _, ancestry, _, parent_turns, _ in history.values():
            if ancestry is not None:
                parent = history.get(ancestry[0])
                if (parent is None or parent[0] != ancestry
                        or any(parent[2].get(turn) != root_turn for turn, root_turn in parent_turns)):
                    raise ValueError("forked rollout history does not match the measured parent")
        max_depth = 0
        for agent in profiles:
            ancestor = agent
            visited = {agent["thread"]}
            while ancestor["thread"] != root:
                parent = ancestor["parent"]
                if parent in visited or parent not in agents:
                    raise ValueError("rollout outside the measured root tree")
                visited.add(parent)
                ancestor = agents[parent]
            max_depth = max(max_depth, len(visited) - 1)
        primary = agents.get(root)
        if primary and primary["parent"] is not None:
            raise ValueError("attempt needs a root rollout")
        if not primary:
            agents[root] = {"thread": root, "parent": None, "role": None, "agentPath": None,
                            "modelEffort": [], "usage": cli_counts, "spawnPaths": [],
                            "pendingSpawnCalls": 0, "closedTurns": 0}
        elif turns == finished and not failures and primary["closedTurns"] == finished:
            for key in TOKEN_FIELDS:
                left, right = cli_counts[key], primary["usage"][key]
                if left is not None and right is not None and left != right:
                    raise ValueError("root CLI and rollout usage disagree")
        children = [agent for agent in profiles if agent["thread"] != root]
        complete = (primary is not None and v1 <= agents.keys() and not failures
                    and 0 < turns == finished == primary["closedTurns"]
                    and all(cli_counts[key] is not None for key in ("input_tokens", "output_tokens"))
                    and not any(missing for _, _, _, _, missing in history.values()))
        for agent in agents.values():
            direct = [child for child in children if child["parent"] == agent["thread"]]
            complete = (complete and agent["closedTurns"] and not agent["pendingSpawnCalls"]
                        and Counter(agent["spawnPaths"]) <= Counter(child["agentPath"] for child in direct))
        counts = total([agent["usage"] for agent in agents.values()])
        complete &= all(counts[key] is not None for key in ("input_tokens", "output_tokens"))
        all_usage.append(counts if complete else usage(None))
        output.append({"attempt": index, "phase": label(attempt["phase"]), "role": label(attempt.get("role", "root")),
                       "requestedModel": label(attempt["model"]),
                       "requestedEffort": label(attempt["effort"]), "spawnReason": label(attempt["spawn_reason"]),
                       "spawnCountObserved": len(set(v1) | {child["thread"] for child in children}),
                       "maxDepthObserved": max(max_depth, 1 if v1 else 0),
                       "rootTurnCount": turns, "completedRootTurns": finished, "failedTurns": failures,
                       "wallSeconds": duration(attempt.get("wall_seconds"), required=True),
                       "testSeconds": duration(attempt.get("test_seconds")), "quality": quality(attempt.get("quality", {})),
                       "usageCoverage": "COMPLETE_OBSERVED_TREE" if complete else "UNKNOWN",
                       "observedUsage": counts, "agents": list(agents.values())})
    counts = total(all_usage)
    input_count, cached, out = (counts[key] for key in TOKEN_FIELDS[:3])
    return {"format": "layout-manager-codex-usage-v1", "issue": label(spec["issue"]), "run": label(spec["run"]),
            "workflow": label(spec["workflow"]), "usageScope": "per-thread cumulative; CLI root fallback",
            "usage": counts, "totalTokens": input_count + out if input_count is not None and out is not None else None,
            "uncachedInputTokens": input_count - cached if input_count is not None and cached is not None else None,
            "credits": None, "attempts": output}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path, help="private measurement manifest (JSON)")
    args = parser.parse_args()
    try:
        receipt = measure(json.loads(args.spec.read_text()))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        parser.exit(2, "usage collection stopped: malformed, inconsistent, or unreadable input\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()

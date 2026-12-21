"""Development-side validation of archived #282 evidence, never shipped."""

import re
import subprocess

from offline_oci import (
    HEX,
    INDEX,
    MANIFEST,
    REPO,
    ROLES,
    TOTAL,
    Stop,
    decode,
    descriptor,
    measure,
    need,
    raw,
    sha,
    small,
)


def release(build, directory, record, roles, plan_pin):
    # Reuse only the original local approval predicate and ref naming on the sender.
    from release_local import ROOT, affirmative_owner_reply, refs

    def read(name):
        path = directory / name
        need(path.stat().st_mode & 0o077 == 0, "PRIVATE_RECORD")
        return small(path)

    plan = decode(read("preflight.json"))
    digest = plan.pop("planSha256")
    src = plan["source"]
    commit, version = record["sourceCommit"], record["version"]
    expected = refs(version, commit)
    tops = {r: v["topDigest"] for r, v in roles.items()}
    need(
        plan["format"] == "RELEASE282-PREFLIGHT-V1"
        and plan_pin == digest == sha(raw(plan))
        and plan["refs"] == expected
        and all(src[k] is True for k in ("clean", "originMatches", "originMainMatches"))
        and (src["commit"], src["tree"], src["version"]) == (commit, record["sourceTree"], version)
        and plan["package"]["visibility"] == "private"
        and set(plan["baseline"]) == {"0.61.0", "0.61.0-migrate", "0.61.0-cpu-worker", "latest"}
        and all(re.fullmatch("sha256:" + HEX, digest_value) for digest_value in plan["baseline"].values())
        and plan["package"]["repository"] == "planner77/layoutManager"
        and plan["package"]["name"] == REPO.split("/")[-1]
        and set(plan["roles"]) == set(ROLES)
        and record["cleanAtBuild"] is True
        and plan["buildRecordSha256"] == sha(small(build / "build.json"))
        and measure(build / "source.tar", TOTAL)["sha256"] == record["sourceArchiveSha256"],
        "PLAN",
    )
    compat = plan["compatibility"]
    need(
        all(
            re.fullmatch(HEX, plan[k])
            for k in (
                "verifyRunSha256",
                "verifySourceFingerprint",
                "recoveryProofSha256",
                "recoveryArchiveSha256",
            )
        )
        and set(plan["paths"]) == {"build", "verifyRun", "recoveryInput"}
        and all(isinstance(v, str) and v for v in plan["paths"].values())
        and set(plan["toolSha256"])
        == {
            "release_local.py",
            "release_local_oci.py",
            "release_local_registry.py",
            "release_local_compat.py",
            "verify_local_recovery.py",
        }
        and all(re.fullmatch(HEX, v) for v in plan["toolSha256"].values())
        and compat["state"] == "CANDIDATE_COMPATIBLE"
        and compat["sourceCommit"] == commit
        and compat["to"] == version
        and compat["appHealth"] == "PASS"
        and compat["appRead"] in ("PASS", "AUTH_BOUNDARY")
        and re.fullmatch(HEX, compat["tablesSha256"])
        and all(type(compat[k]) is int and compat[k] >= 0 for k in ("cadCount", "sceneAssetCount"))
        and compat["readyPreservation"] in ("VERIFIED_REFERENCES", "NOT_EXERCISED")
        and re.fullmatch(r"0\.\d+\.\d+", compat["from"])
        and compat["schemaId"]
        and (compat["migration"] is None or isinstance(compat["migration"], str))
        and compat["worker"] in ("PUBLISHED", "IDLE"),
        "PREFLIGHT",
    )
    need(
        re.fullmatch("[0-9a-f]{40}", commit)
        and subprocess.check_output(
            ["git", "rev-parse", "--verify", commit + "^{tree}"],
            cwd=ROOT,
            stderr=subprocess.DEVNULL,
            timeout=30,
        )
        .decode()
        .strip()
        == src["tree"],
        "SOURCE_TREE",
    )
    with (build / "source.tar").open("rb") as f:
        need(
            subprocess.check_output(
                ["git", "get-tar-commit-id"], stdin=f, cwd=ROOT, timeout=30, stderr=subprocess.DEVNULL
            )
            .decode()
            .strip()
            == commit,
            "SOURCE_TAR",
        )
    for r, identity in roles.items():
        try:
            layout = build / ("oci-" + r)
            need(
                plan["roles"][r]
                == dict(
                    imageId=identity["imageId"],
                    topDescriptor=descriptor(layout / "index.json", INDEX),
                    manifestDescriptor=descriptor(
                        layout / "blobs/sha256" / identity["manifestDigest"][7:], MANIFEST
                    ),
                )
                and measure(build / (r + ".docker.tar"), TOTAL)["sha256"]
                == record["roles"][r]["dockerArchiveSha256"],
                "BUILD",
            )
        except Exception:
            raise Stop("BUILD", r) from None
    owner_bytes = read("owner.json")
    owner = decode(owner_bytes)
    need(
        owner["format"] == "RELEASE282-OWNER-GO-V1"
        and owner["presentedPlanSha256"] == digest
        and owner["sourceCommit"] == commit
        and owner["version"] == version
        and owner["roleDigests"] == tops
        and owner["candidateRefs"] == expected["candidate"]
        and owner["finalRefs"] == expected["final"]
        and all(type(owner[k]) is str and owner[k].strip() for k in ("recordedBy", "conversationRef"))
        and len(owner["conversationRef"]) <= 300
        and len(owner["verbatimOwnerReply"]) <= 4000
        and affirmative_owner_reply(owner["verbatimOwnerReply"]),
        "OWNER",
    )
    for stage, state in (("candidate", "CANDIDATE_VERIFIED"), ("final", "COMPLETE")):
        receipt = read(stage + ".receipt.json")
        obj = decode(receipt)
        journal = read(stage + ".journal.jsonl")
        rows = [decode(line) for line in journal.splitlines()]
        previous = "0" * 64
        confirmed = {}
        need(2 < len(rows) <= 10000 and journal.endswith(b"\n"), "JOURNAL")
        for i, row in enumerate(rows, 1):
            checksum = row.pop("sha256")
            need(
                row["seq"] == i
                and row["previous"] == previous
                and sha(raw(row)) == checksum
                and row["event"]
                in (
                    "BEGIN",
                    "REMOTE_INTENT",
                    "BLOB_CONFIRMED",
                    "CHILD_CONFIRMED",
                    "ROLE_CONFIRMED",
                    "VERIFIED",
                )
                and (row["event"] == "BEGIN") == (i == 1)
                and (row["event"] == "VERIFIED") == (i == len(rows)),
                "JOURNAL",
            )
            previous = checksum
            if row["event"] == "ROLE_CONFIRMED":
                r = row["role"]
                need(
                    r in roles and r not in confirmed and row["ref"] == expected[stage][r].split(":")[1],
                    "ROLE_REF",
                )
                intent = rows[i - 2]
                if not (
                    intent["event"] == "REMOTE_INTENT"
                    and intent["method"] == "PUT"
                    and intent["kind"] == "manifest"
                    and intent["reference"] == row["ref"]
                    and row["digest"] == tops[r]
                    and obj["readback"][r] == tops[r]
                    and rows[-1]["readback"][r] == tops[r]
                ):
                    raise Stop("READBACK", r)
                confirmed[r] = row["digest"]
        need(
            rows[0]["event"] == "BEGIN"
            and rows[0]["stage"] == stage
            and rows[0]["planSha256"] == digest
            and confirmed == tops
            and rows[-1]["readback"] == obj["readback"] == tops
            and obj["format"] == "RELEASE282-RECEIPT-V1"
            and obj["state"] == state
            and obj["planSha256"] == digest
            and obj["source"] == src
            and obj["refs"] == expected[stage]
            and obj["ownerRecordSha256"] == sha(owner_bytes)
            and obj["ownerConversationRef"] == owner["conversationRef"]
            and obj["ownerAuthority"] == "OPERATOR_RECORDED_OWNER_CONVERSATION_NOT_CRYPTOGRAPHIC"
            and obj["baseline"] == plan["baseline"]
            and obj["journalSha256"] == sha(journal)
            and obj["journalLastSha256"] == previous,
            "RECEIPT_" + stage.upper(),
        )
    return dict(plan=digest, final=sha(receipt), owner=sha(owner_bytes))

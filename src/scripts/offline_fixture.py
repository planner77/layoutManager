"""Synthetic sender used by contract tests and disposable Docker receiver only."""

import io
import shutil
import subprocess
import tarfile
from types import SimpleNamespace
from unittest.mock import patch

import offline_bundle as bundle
import release_local as release
from offline_oci import (
    INDEX,
    MANIFEST,
    REPO,
    ROLES,
    TOTAL,
    descriptor,
    measure,
    raw,
    sha,
)


def synthetic_archive(path, role, source, version):
    layers = [b"one", b"two"]
    config = dict(
        os="linux",
        architecture="amd64",
        rootfs=dict(type="layers", diff_ids=["sha256:" + sha(b) for b in layers]),
        config=dict(
            User="10001",
            Healthcheck={},
            Entrypoint=["sh", "scripts/scene-cpu-worker-loop.sh"]
            if role == "cpu-worker"
            else ["docker-entrypoint.sh"],
            Labels={
                "com.planner77.g7.image-role": role,
                "org.opencontainers.image.version": version,
                "org.opencontainers.image.source": release.ORIGIN,
                "org.opencontainers.image.revision": source,
            },
        ),
    )
    with tarfile.open(path, "w") as f:
        for n, b in [
            ("config", raw(config)),
            ("manifest.json", raw([dict(Config="config", RepoTags=["evil:hidden"], Layers=["a", "b"])])),
            *zip(["a", "b"], layers),
        ]:
            h = tarfile.TarInfo(n)
            h.size = len(b)
            f.addfile(h, io.BytesIO(b))
    return "sha256:" + sha(raw(config))


def sender(tmp, source=None, version="0.64.5", exporter=synthetic_archive, *, app_read="PASS"):
    tools = tmp / "tools"
    for k in bundle.TOOLS:
        (tools / k).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(bundle.ROOT / k, tools / k)
    for cmd in (
        ["init", "-q"],
        ["add", "."],
        [
            "-c",
            "user.name=Fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "commit",
            "-qm",
            "Synthetic tool snapshot",
        ],
    ):
        subprocess.run(["git", *cmd], cwd=tools, check=True)
    build, records = tmp / "build", tmp / "records"
    build.mkdir(mode=0o700)
    records.mkdir(mode=0o700)

    def put(p, data):
        bundle.create(p, raw(data))
        return sha(raw(data))

    source = source or release.git("rev-parse", "HEAD")
    release.source_archive(source, build / "source.tar")
    src = dict(
        branch="main",
        commit=source,
        tree=release.git("rev-parse", source + "^{tree}"),
        version=version,
        originMatches=True,
        originMainMatches=True,
        clean=True,
    )
    refs = release.refs(version, source)
    plan = dict(
        format="RELEASE282-PREFLIGHT-V1",
        source=src,
        refs=refs,
        roles={},
        baseline=release.BASELINE,
        paths=dict(build="synthetic", verifyRun="synthetic", recoveryInput="synthetic"),
        verifyRunSha256="1" * 64,
        verifySourceFingerprint="2" * 64,
        recoveryProofSha256="3" * 64,
        recoveryArchiveSha256="4" * 64,
        toolSha256={
            name: "5" * 64
            for name in (
                "release_local.py",
                "release_local_oci.py",
                "release_local_registry.py",
                "release_local_compat.py",
                "verify_local_recovery.py",
            )
        },
        compatibility=dict(
            sourceCommit=source,
            to=version,
            state="CANDIDATE_COMPATIBLE",
            appHealth="PASS",
            appRead=app_read,
            **{"from": bundle.VERSIONS[bundle.VERSIONS.index(version) - 1]},
            schemaId=release.compat.TREE_SCHEMA,
            migration=None,
            tablesSha256="6" * 64,
            cadCount=0,
            sceneAssetCount=0,
            readyPreservation="NOT_EXERCISED",
            worker="IDLE",
        ),
        package=dict(visibility="private", repository="planner77/layoutManager", name=REPO.split("/")[-1]),
    )
    record = dict(
        format="RELEASE282-BUILD-V1",
        roles={},
        version=version,
        sourceCommit=source,
        sourceTree=src["tree"],
        cleanAtBuild=True,
        sourceArchiveSha256=measure(build / "source.tar", TOTAL)["sha256"],
    )
    tops = {}
    for role in ROLES:
        path = build / (role + ".docker.tar")
        iid = exporter(path, role, source, version)
        layout = build / ("oci-" + role)
        result = release.oci.docker_archive_to_oci(path, layout, role=role, source=source, version=version)
        count = len(result.pop("layers"))
        tops[role] = result["topDigest"]
        record["roles"][role] = dict(
            **result, imageId=iid, layerCount=count, dockerArchiveSha256=measure(path, TOTAL)["sha256"]
        )
        plan["roles"][role] = dict(
            imageId=iid,
            topDescriptor=descriptor(layout / "index.json", INDEX),
            manifestDescriptor=descriptor(layout / "blobs/sha256" / result["manifestDigest"][7:], MANIFEST),
        )
    plan["buildRecordSha256"] = put(build / "build.json", record)
    pin = plan["planSha256"] = sha(raw(plan))
    put(records / "preflight.json", plan)
    owner = put(
        records / "owner.json",
        dict(
            format="RELEASE282-OWNER-GO-V1",
            presentedPlanSha256=pin,
            sourceCommit=source,
            version=version,
            roleDigests=tops,
            candidateRefs=refs["candidate"],
            finalRefs=refs["final"],
            recordedBy="fixture",
            conversationRef="fixture",
            verbatimOwnerReply="GO",
        ),
    )
    for stage, state in (("candidate", "CANDIDATE_VERIFIED"), ("final", "COMPLETE")):
        journal, prev = b"", "0" * 64
        for i, row in enumerate(
            [
                dict(event="BEGIN", stage=stage, planSha256=pin),
                *(
                    item
                    for r in ROLES
                    for item in (
                        dict(
                            event="REMOTE_INTENT",
                            method="PUT",
                            kind="manifest",
                            reference=refs[stage][r].split(":")[1],
                        ),
                        dict(
                            event="ROLE_CONFIRMED", role=r, digest=tops[r], ref=refs[stage][r].split(":")[1]
                        ),
                    )
                ),
                dict(event="VERIFIED", readback=tops),
            ],
            1,
        ):
            row.update(seq=i, previous=prev)
            prev = row["sha256"] = sha(raw(row))
            journal += raw(row) + b"\n"
        bundle.create(records / (stage + ".journal.jsonl"), journal)
        put(
            records / (stage + ".receipt.json"),
            dict(
                format="RELEASE282-RECEIPT-V1",
                state=state,
                refs=refs[stage],
                source=src,
                ownerConversationRef="fixture",
                planSha256=pin,
                ownerRecordSha256=owner,
                ownerAuthority="OPERATOR_RECORDED_OWNER_CONVERSATION_NOT_CRYPTOGRAPHIC",
                baseline=plan["baseline"],
                journalSha256=sha(journal),
                journalLastSha256=prev,
                readback=tops,
            ),
        )
    return SimpleNamespace(
        build=build, records=records, plan_sha256=pin, kind="RELEASE", output=tmp / "output", tools=tools
    )


def package(args):
    args.output.mkdir(mode=0o700)
    work = args.output / "scratch"
    work.mkdir(mode=0o700)
    with patch.object(bundle, "ROOT", args.tools):
        result = bundle.pack(args, work)
    return SimpleNamespace(
        pin=result["reviewSha256"],
        approval=args.output / "review.json",
        bundle=args.output / "bundle.tar",
        action="verify",
        exclusive=True,
    )

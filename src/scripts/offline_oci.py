"""Local byte checks only. No Docker, registry or project/test dependencies."""

import gzip
import hashlib
import io
import json
import re
import stat
import tarfile

ROLES = {"app": "", "migrator": "-migrate", "cpu-worker": "-cpu-worker"}
REPO = "ghcr.io/planner77/layoutmanager"
MEDIA = "application/vnd.oci.image."
INDEX = MEDIA + "index.v1+json"
MANIFEST = MEDIA + "manifest.v1+json"
CONFIG = MEDIA + "config.v1+json"
LAYER = MEDIA + "layer.v1.tar+gzip"
PLATFORM = {"os": "linux", "architecture": "amd64"}
MIB = 1024**2
OBJECT = 2048 * MIB
TOTAL = 8192 * MIB
HEX = r"[a-f0-9]{64}"


class Stop(ValueError):
    def __init__(self, code, role=None):
        super().__init__(code)
        self.code, self.role = code, role


def need(ok, code):
    if not ok:
        raise Stop(code)


def raw(obj):
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
    ).encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def decode(data):
    def unique(items):
        need(len(dict(items)) == len(items), "JSON_DUPLICATE")
        return dict(items)

    return json.loads(data.decode("utf8"), object_pairs_hook=unique)


def regular(path, limit):
    st = path.lstat()
    need(
        path.resolve() == path.absolute() and stat.S_ISREG(st.st_mode) and 0 < st.st_size <= limit,
        "FILE_BOUND_OR_PATH",
    )
    return st.st_size


def small(path, limit=8 * MIB):
    regular(path, limit)
    with path.open("rb") as f:
        data = f.read(limit + 1)
    need(len(data) <= limit, "METADATA_LIMIT")
    return data


def stream(source, limit, output=None):
    total, digest = 0, hashlib.sha256()
    while chunk := source.read(MIB):
        total += len(chunk)
        need(total <= limit, "BYTE_LIMIT")
        digest.update(chunk)
        if output:
            output.write(chunk)
    return {"size": total, "sha256": digest.hexdigest()}


def measure(path, limit=OBJECT):
    regular(path, limit)
    with path.open("rb") as f:
        return stream(f, limit)


def descriptor(path, media):
    info = measure(path, OBJECT if media == LAYER else 8 * MIB)
    return dict(mediaType=media, size=info["size"], digest="sha256:" + info["sha256"])


def graph(layout, role, version, source):
    files = {}

    def read(path, media):
        d = descriptor(path, media)
        files[path.relative_to(layout).as_posix()] = path
        return d

    def blob(d, media):
        need(re.fullmatch("sha256:" + HEX, d["digest"]), "DIGEST")
        path = layout / "blobs/sha256" / d["digest"][7:]
        need(raw(d) == raw(read(path, media)), "DESCRIPTOR")
        return path

    marker = layout / "oci-layout"
    need(small(marker) == b'{"imageLayoutVersion":"1.0.0"}\n', "LAYOUT")
    files["oci-layout"] = marker
    top = layout / "index.json"
    top_desc = read(top, INDEX)
    index = decode(small(top))
    (child,) = index["manifests"]
    need(
        child.pop("platform") == PLATFORM
        and raw(index) == raw(dict(schemaVersion=2, mediaType=INDEX, manifests=[child])),
        "INDEX",
    )
    manifest = decode(small(blob(child, MANIFEST)))
    cfg, layers = manifest["config"], manifest["layers"]
    need(
        raw(manifest) == raw(dict(schemaVersion=2, mediaType=MANIFEST, config=cfg, layers=layers))
        and type(layers) is list
        and 0 < len(layers) <= 200,
        "MANIFEST",
    )
    config = decode(small(blob(cfg, CONFIG)))
    settings = config["config"]
    labels = settings["Labels"]
    need(
        all(config[k] == v for k, v in PLATFORM.items())
        and settings["User"] in ("cad", "10001", "10001:10001")
        and settings["Entrypoint"]
        == (["sh", "scripts/scene-cpu-worker-loop.sh"] if role == "cpu-worker" else ["docker-entrypoint.sh"])
        and (role != "app" or type(settings.get("Healthcheck")) is dict)
        and labels["com.planner77.g7.image-role"] == role
        and labels["org.opencontainers.image.revision"] == source
        and labels["org.opencontainers.image.version"] == version
        and labels["org.opencontainers.image.source"] == "https://github.com/planner77/layoutManager",
        "CONFIG_IDENTITY",
    )
    diffs = config["rootfs"]["diff_ids"]
    need(config["rootfs"]["type"] == "layers" and type(diffs) is list and len(diffs) == len(layers), "ROOTFS")
    expanded = compressed = 0
    for d, expected in zip(layers, diffs):
        path = blob(d, LAYER)
        compressed += d["size"]
        need(compressed <= TOTAL, "COMPRESSED_LIMIT")
        with gzip.open(path, "rb") as z:
            info = stream(z, min(OBJECT, TOTAL - expanded))
        need(info["size"] and "sha256:" + info["sha256"] == expected, "DIFF_ID")
        expanded += info["size"]
    return dict(
        ref=REPO + ":" + version + ROLES[role],
        topDigest=top_desc["digest"],
        manifestDigest=child["digest"],
        configDigest=cfg["digest"],
        imageId=cfg["digest"],
        user=settings["User"],
        revision=source,
        version=version,
        role=role,
        layers=[d["digest"] for d in layers],
        diffIds=diffs,
        expanded=expanded,
    ), files


def graphs(root, version, source):
    roles, files = {}, {}
    for role in ROLES:
        try:
            roles[role], members = graph(root / ("oci-" + role), role, version, source)
            files.update({"oci-" + role + "/" + k: v for k, v in members.items()})
        except Exception as exc:
            raise Stop(exc.code if isinstance(exc, Stop) else "OCI_INVALID", role) from None
    need(len({r["imageId"] for r in roles.values()}) == 3, "DUPLICATE_ID")
    return roles, files


def tagless(layout, role, dest):
    # Docker's legacy manifest supports compressed layers. Never forward index annotations.
    cfg = role["configDigest"][7:] + ".json"
    names = [f"layer-{n}.tar.gz" for n in range(len(role["layers"]))]
    manifest = raw([dict(Config=cfg, RepoTags=[], Layers=names)])
    with tarfile.open(dest, "x") as tar:
        h = tarfile.TarInfo("manifest.json")
        h.size = len(manifest)
        tar.addfile(h, io.BytesIO(manifest))
        for name, digest in zip([cfg, *names], [role["configDigest"], *role["layers"]]):
            tar.add(layout / "blobs/sha256" / digest[7:], name, recursive=False)

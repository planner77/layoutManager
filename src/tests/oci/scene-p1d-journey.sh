#!/usr/bin/env bash
# Issue #225 P1-D: genuine HTTP App + independent Docker CPU Worker + Chromium.
# Owns ONLY new run-scoped Docker resources; no GHCR or operational resources.
set -Eeuo pipefail
mode=ci
if [[ "${1:-}" == --local ]]; then
  mode=local
  [[ "${GITHUB_ACTIONS:-}" != true ]] || { echo "local mode refuses CI context" >&2; exit 2; }
  [[ "${VERIFY_LOCAL_RUN_ID:-}" =~ ^[A-Za-z0-9-]{1,80}$ ]] || { echo "local run ID required" >&2; exit 2; }
  [[ "${VERIFY_LOCAL_SOURCE_FINGERPRINT:-}" =~ ^[a-f0-9]{64}$ ]] || { echo "local fingerprint required" >&2; exit 2; }
  run_key="${VERIFY_LOCAL_RUN_ID,,}"
  owner_run="$VERIFY_LOCAL_RUN_ID"
  source_sha="$(git rev-parse HEAD)"
  volume="layoutmanager-vl-p1d-${run_key}"
  app="layoutmanager-vl-p1d-app-${run_key}"
  network="layoutmanager-vl-p1d-net-${run_key}"
  image_prefix="cad-layout-viewer:vl-${run_key}"
  runtime_image="${image_prefix}-app"
  migrator_image="${image_prefix}-migrator"
  worker_image="${image_prefix}-worker"
  ownership_marker=P1D_LOCAL_ONLY
  echo "LOCAL_P1D_MODE source_commit=$source_sha worktree_identity_is_recorded_by_verify_local"
else
  if [[ "${GITHUB_ACTIONS:-}" != true || "${GITHUB_EVENT_NAME:-}" != pull_request ||
        "${GITHUB_REPOSITORY:-}" != planner77/layoutManager ]]; then
    echo "::error::P1D Docker test requires owned PR CI or explicit --local" >&2
    exit 2
  fi
  : "${GITHUB_RUN_ID:?}"
  : "${GITHUB_RUN_ATTEMPT:?}"
  : "${GITHUB_SHA:?}"
  [[ "${GITHUB_RUN_ID}" =~ ^[0-9]+$ && "${GITHUB_RUN_ATTEMPT}" =~ ^[0-9]+$ ]] || exit 2
  owner_run="${GITHUB_RUN_ID}-${GITHUB_RUN_ATTEMPT}"
  source_sha="$GITHUB_SHA"
  volume="layoutmanager-ci-p1d-${GITHUB_RUN_ID}-${GITHUB_RUN_ATTEMPT}"
  app="layoutmanager-ci-p1d-app-${GITHUB_RUN_ID}-${GITHUB_RUN_ATTEMPT}"
  network="layoutmanager-ci-p1d-net-${GITHUB_RUN_ID}-${GITHUB_RUN_ATTEMPT}"
  runtime_image=cad-layout-viewer:ci
  migrator_image=cad-layout-viewer:ci-migrate
  worker_image=cad-layout-viewer:ci-cpu-worker
  ownership_marker=P1D_CI_ONLY
fi
[[ "$source_sha" =~ ^[a-f0-9]{40}$ ]] || exit 2
[[ -f src/tests/oci/scene-p1d-probe.mjs ]] || exit 2
owned=false
app_owned=false
network_owned=false
cleanup(){
  local rc=$?
  trap - EXIT
  unset G7_P1D_SETUP_CODE
  if [[ "$rc" -ne 0 && "$app_owned" == true ]]; then
    local state health
    state="$(timeout 2s docker inspect "$app" --format '{{.State.Status}} {{.State.Running}} {{.State.OOMKilled}} {{.RestartCount}} {{.State.ExitCode}}' 2>/dev/null)" || state=UNAVAILABLE
    if [[ ${#state} -gt 128 || ! "$state" =~ ^(running|exited|created|restarting|paused|dead)[[:space:]](true|false)[[:space:]](true|false)[[:space:]][0-9]+[[:space:]][0-9]+$ ]]; then
      state=UNAVAILABLE
    fi
    health="$(curl --silent --output /dev/null --write-out '%{http_code}' --max-time 2 "$origin/api/health" 2>/dev/null)" || health=UNAVAILABLE
    if [[ ! "$health" =~ ^[0-9]{3}$ ]]; then health=UNAVAILABLE; fi
    echo "P1D_DIAG:APP_STATE status_running_oom_restart_exit=$state health_http=$health at_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >&2 || true
  fi
  if [[ "$app_owned" == true ]]; then
    docker rm -f "$app" >/dev/null 2>&1 || rc=1
  fi
  if [[ "$owned" == true ]]; then
    docker volume rm "$volume" >/dev/null || {
      echo "::error::P1D owned volume cleanup failed" >&2
      rc=1
    }
  fi
  if [[ "$network_owned" == true ]]; then
    docker network rm "$network" >/dev/null || {
      echo "::error::P1D owned network cleanup failed" >&2
      rc=1
    }
  fi
  exit "$rc"
}
trap cleanup EXIT

if docker volume inspect "$volume" >/dev/null 2>&1 ||
   docker container inspect "$app" >/dev/null 2>&1 ||
   docker network inspect "$network" >/dev/null 2>&1; then
  echo "::error::P1D refuses existing Docker resources" >&2
  exit 1
fi
version="$(node -p 'require("./src/package.json").version')"
for pair in "$runtime_image:app" "$migrator_image:migrator" "$worker_image:cpu-worker"; do
  image="${pair%:*}"
  role="${pair##*:}"
  image_id="$(docker image inspect "$image" --format '{{.Id}}')"
  [[ "$image_id" =~ ^sha256:[a-f0-9]{64}$ ]]
  image="$image_id"
  test "$(docker image inspect "$image" --format '{{index .Config.Labels "org.opencontainers.image.revision"}}')" = "$source_sha"
  test "$(docker image inspect "$image" --format '{{index .Config.Labels "com.planner77.g7.image-role"}}')" = "$role"
  if [[ "$mode" == local ]]; then
    test "$(docker image inspect "$image" --format '{{index .Config.Labels "com.planner77.local.source-fingerprint"}}')" = "$VERIFY_LOCAL_SOURCE_FINGERPRINT"
    test "$(docker image inspect "$image" --format '{{index .Config.Labels "org.opencontainers.image.version"}}')" = "$version"
    test "$(docker image inspect "$image" --format '{{index .Config.Labels "org.opencontainers.image.source"}}')" = 'https://github.com/planner77/layoutManager'
  fi
  case "$role" in
    app) runtime_image="$image_id" ;;
    migrator) migrator_image="$image_id" ;;
    cpu-worker) worker_image="$image_id" ;;
  esac
  echo "P1D_IMAGE role=$role id=$image_id"
done
port="$(python3 -c 'import socket; s=socket.socket(); s.bind(("127.0.0.1",0)); print(s.getsockname()[1]); s.close()')"
[[ "$port" =~ ^[0-9]{4,5}$ ]] || exit 2
origin="http://127.0.0.1:$port"

docker volume create --label com.planner77.purpose=ci-scene-p1d \
  --label "com.planner77.run-id=$owner_run" --label "com.planner77.mode=$mode" "$volume" >/dev/null
owned=true
# An internal Docker bridge suppresses published host ports. The App binds only
# host loopback on this bridge. Worker and probe still use --network none.
docker network create --opt com.docker.network.bridge.enable_ip_masquerade=false --label com.planner77.purpose=ci-scene-p1d \
  --label "com.planner77.run-id=$owner_run" --label "com.planner77.mode=$mode" "$network" >/dev/null
network_owned=true
test "$(docker volume inspect "$volume" --format '{{index .Labels "com.planner77.run-id"}} {{index .Labels "com.planner77.mode"}}')" = "$owner_run $mode"
test "$(docker network inspect "$network" --format '{{index .Options "com.docker.network.bridge.enable_ip_masquerade"}} {{index .Labels "com.planner77.run-id"}} {{index .Labels "com.planner77.mode"}}')" = "false $owner_run $mode"
shared=(
  --mount "type=volume,source=$volume,target=/data"
  -e G7_GREENFIELD_MODE=true
  -e G7_GREENFIELD_AUTOMATED=true
  -e DATABASE_URL=file:/data/db/cad.sqlite
  -e CAD_STORAGE_PATH=/data/cad
  -e CAD_STORAGE_BACKEND=local
  -e G7_DEPLOY_APP_IMAGE=cad-layout-viewer:local
  -e G7_DEPLOY_MIGRATOR_IMAGE=cad-layout-viewer:local-migrate
  -e "G7_RELEASE_SOURCE_COMMIT=$source_sha"
  -e "G7_P1D_OWNERSHIP_MARKER=$ownership_marker"
)
docker run --rm --network none --user 10001:10001 "${shared[@]}" \
  -e G7_AUTH_ENABLED=false -e G7_CAD_WRITE_CUTOVER_ENABLED=false \
  -e G7_GREENFIELD_INSTALL_ACK=CREATE_EMPTY_G7_DATABASE \
  --entrypoint node "$migrator_image" --import tsx scripts/g7-greenfield.ts auto

# The ownership marker is a separate, purpose-specific file outside the DB/CAD
# directories. A probe must refuse any volume without this exact marker.
docker run --rm --network none --user 10001:10001 \
  --mount "type=volume,source=$volume,target=/data" \
  --entrypoint sh "$migrator_image" -c \
  "test ! -e /data/ci-scene-p1d-ownership && printf '$ownership_marker\\n' > /data/ci-scene-p1d-ownership"
G7_P1D_SETUP_CODE="$(docker run --rm --network none --user 10001:10001 \
  --mount "type=volume,source=$volume,target=/data" \
  --entrypoint cat "$migrator_image" /data/db/first-admin.code)"
[[ "$G7_P1D_SETUP_CODE" =~ ^[A-Za-z0-9_-]{43}$ ]] || {
  echo "::error::P1D owned G7 setup code invalid" >&2
  exit 1
}
export G7_P1D_SETUP_CODE

docker run -d --name "$app" --user 10001:10001 \
  --network "$network" \
  --publish "127.0.0.1:$port:3000" \
  --cap-drop ALL --security-opt no-new-privileges \
  "${shared[@]}" \
  -e NODE_ENV=production \
  -e G7_AUTH_ENABLED=true -e G7_CAD_WRITE_CUTOVER_ENABLED=true \
  -e "G7_RUNTIME_ORIGIN=$origin" -e G7_RUNTIME_ALLOW_HTTP=true \
  -e SCENE_AUTO_BUILD_ENABLED=true -e SCENE_CPU_WORKER_ENABLED=true \
  "$runtime_image" >/dev/null
app_owned=true

ready=false
for ((i=0;i<60;i++)); do
  if curl --silent --fail --max-time 2 "$origin/api/health" >/dev/null; then
    ready=true
    break
  fi
  if [[ "$(docker inspect -f '{{.State.Running}}' "$app")" != true ]]; then
    echo "::error::P1D owned App container terminated before HTTP health" >&2
    exit 1
  fi
  sleep 2
done
if [[ "$ready" != true ]]; then
  echo "::error::P1D owned App HTTP health not ready" >&2
  exit 1
fi

export G7_P1D_ORIGIN="$origin"
export G7_P1D_VOLUME="$volume"
export G7_P1D_PROBE="$PWD/src/tests/oci/scene-p1d-probe.mjs"
export G7_P1D_SOURCE_SHA="$source_sha"
export G7_P1D_MODE="$mode"
export G7_P1D_WORKER_IMAGE="$worker_image"
export G7_P1D_OWNERSHIP_MARKER="$ownership_marker"
if [[ "$mode" == local ]]; then
  export G7_P1D_LOCAL_RUN_ID="$VERIFY_LOCAL_RUN_ID"
  export G7_P1D_SOURCE_FINGERPRINT="$VERIFY_LOCAL_SOURCE_FINGERPRINT"
fi
playwright_args=(--config playwright.scene-p1d.config.ts --reporter=line)
if [[ "$mode" == local ]]; then
  artifact_root="$PWD/data/verify-local/$VERIFY_LOCAL_RUN_ID/p1d-artifacts"
  mkdir -p -m 700 "$artifact_root"
  playwright_args+=(--output "$(mktemp -d "$artifact_root/attempt-XXXXXXXX")")
fi
(cd src && npx playwright test "${playwright_args[@]}")

# The proof was allowed only in a closed test volume. No PROD settings changed.
echo "P1D_HTTP_OCI_VIEWER_PROOF_PASS: isolated signed upload, worker and new-session viewer"

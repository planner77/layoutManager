# #288 운영자 안내 · 폐쇄망 이미지 반입

**2026-12-21 호스트 도구 v1.** 앱 이미지는 0.64.5 그대로다. 현재 운영에서는 [#287 운영자 안내](Issue287Operator.md)와 [전용 운영 디렉터리](Operation.md)를 사용한다. 아래 준비 사항은 지금 점검할 수 있다. 반입 단계는 해당 버전의 검증과 반입 승인이 끝난 뒤에만 사용한다.

## 1. 무엇을 준비하는가

| 담당 | 준비물 | 확인할 결과 |
| --- | --- | --- |
| 개발망 출고 담당 | [#282 정식 기록](Issue282.md), 동일 출고의 세 이미지 원본과 검증된 호스트 도구 | App, Migrator, CPU Worker가 같은 버전·출고 소스·linux/amd64에 속함 |
| 반입 승인 담당 | 별도 신뢰 경로로 전달한 승인본 | RELEASE 표시, 출고 버전·소스·세 원격 digest, 도구와 전체 묶음의 SHA-256이 일치 |
| 운영자 | 대상 호스트·Docker 환경과 여유 공간, 운영자가 관리하는 설정, 이전 버전 참조·영수증 | 올바른 호스트이며 기존 이미지와 이름 충돌이 없음 |
| 복구 담당 | 기존 설치의 동일 시점 복구점, 분리 보관한 키, 격리 복원할 새 볼륨 | 배포 전 [#283 복원 검증](Issue283.md) 결과를 확인할 수 있음 |

**파일을 받은 직후**에는 묶음 안의 스크립트를 실행하지 않는다. 승인된 Linux 또는 WSL 호스트에서 아래처럼 외부 승인본의 전체 파일 해시를 먼저 대조할 수 있다. 경로 변수는 실제 수신한 파일로 지정한다.

```bash
sha256sum -- "${BUNDLE_FILE:?받은 묶음의 경로를 지정하세요}"
```

다르면 파일을 격리하고 새로 요청한다. 같더라도 신원·호환성 검사와 반입 승인이 남는다. 묶음과 함께 온 체크섬 파일만으로 승인하지 않는다. 개발망의 TEST 묶음은 운영망에서 사용하지 않는다.

## 2. 대상 설치별 호환성

| 현재 상태 | 목표와 예상 판정 | 운영자 조치 |
| --- | --- | --- |
| 설치 없음 | 신규 설치 | 새 고유 빈 볼륨 확인. 승인된 설정으로 최초 설치 계획 검토 |
| 동일 버전·동일 설치·동일 이미지 | 기존 설치 기동 | 기존 볼륨·설정 보존. 다시 반입하거나 migration을 재실행하지 않는다 |
| 0.64.4 → 0.64.5 | COMPATIBLE 1단계 | 0.64.5 registry와 실제 plan 확인 후 이관 승인 |
| 0.64.3 → 0.64.5 | 0.64.4 경유 COMPATIBLE 2단계 | 두 단계와 기존 데이터 보존을 확인한다. [기존 출고 실증](IssueEvidence/287.md)은 새 호스트의 수용 증거와 분리한다 |
| 승인 DDL 단계 포함 | UPGRADE_MIGRATION_REQUIRED | 대상·경로·SQL·복구점 확인 후 해당 이관을 따로 승인 |
| 같은 버전 다른 소스나 참조, 미등록 경로, 역방향, 다른 플랫폼 | 중단 | 운영 설정과 저장된 설치 기록을 강제로 바꾸지 않는다. 복원 가능성을 먼저 확인한다 |

표는 현재 [등록 경로](../src/server/g7-operational/greenfield-upgrade-registry.ts)의 예다. 새 출고에서는 해당 버전의 실제 엔진 판정과 명세서가 일치해야 한다. 호환 경로가 있어도 현재 호스트의 복구점과 승인 확인이 필요하다.

## 3. 반입과 배포를 구분하는 절차

1. **사전 확인** · 사전 검증한 도구로 승인본·묶음·호스트를 읽기 전용으로 대조한다. 세 역할의 버전·소스·플랫폼·최상위 digest·내부 config·예정 참조와 충돌 여부를 확인한다. Worker를 사용하지 않아도 세 이미지를 받는다.
2. **이미지 반입** · 대상 호스트의 이미지 변경 작업을 독점한다. 반입 계획 ID와 세 역할을 확인해 해당 계획만 승인한다. 반입 후 세 역할이 모두 일치하는지 재조회한다. 여기까지는 서비스와 볼륨에 변경이 없어야 한다. 직접 docker load, 임의 태그 지정, pull 또는 build로 보완하지 않는다.
3. **운영 설정** · 기존 설정을 별도 보관한다. 운영자가 GHCR_IMAGE, GHCR_MIGRATION_IMAGE, GHCR_CPU_WORKER_IMAGE와 G7_RELEASE_SOURCE_COMMIT을 승인된 참조와 대조한다. CAD_DATA_VOLUME_NAME, CAD_HOST_PORT, G7_RUNTIME_ORIGIN은 해당 호스트 값으로 유지한다. 두 SCENE 플래그와 scene-cpu-worker 프로필을 [#287 기준](Issue287Operator.md)에 맞춘다. 예제 파일로 기존 .env를 덮어쓰지 않는다.
4. **배포 계획** · 신뢰한 운영 디렉터리에서 기존 G7 status와 plan으로 설치·목표, 프로젝트·볼륨, 직전 역할, writer, registryChain·enginePlanId를 대조한다. 반입 계획 ID를 배포에 사용하지 않는다. 미상 writer, 처리 중 Job, 예상 외 Worker 또는 HOLD가 있으면 변경을 멈춘다.
5. **적용과 기동** · 기존 설치 변경 전 작업 유입을 막고 승인된 절차로 쓰기를 정지한다. #283의 DB·CAD·Scene·설정 복구점과 새 격리 복원 결과를 확인한다. 상태가 바뀌었으므로 새 계획을 발급하고 별도 승인을 받는다. 이관 뒤 App은 정지 상태로 둔다. start용 계획과 Worker 활성화는 각각 별도 확인한다.
6. **적용 후 확인** · 세 이미지 ID와 실제 실행 컨테이너, App health, G7 상태, 단일 Worker·재시작 횟수, 실계정 로그인, 대표 도면 및 저장 Scene 재열람을 구분해 기록한다. 미실행은 그대로 남긴다. 호스트 외부 백업 보관도 별도 확인한다.

## 4. 멈춘 위치에 따른 대응

| 관측 | 조치 |
| --- | --- |
| 체크섬, 역할, 플랫폼, 등록 경로 불일치 | 기대값과 실제 결과를 역할별로 확인한다. 파일을 수정해 통과시키지 않는다 |
| 기존 이름이 이미 존재 | 기존 참조를 보존한다. 완료 기록과 실제 세 ID가 일치하면 재조회만 한다. 다른 ID면 승인 담당자에게 확인한다 |
| RepoDigests가 비어 있음 | 기존 온라인 모드는 이 상태를 거부한다. 새 기능에서는 외부 승인·반입 기록·실제 ID 모두 확인된 경우에만 전용 경로를 사용한다 |
| 일부 반입 후 중단 또는 응답 유실 | 재실행하지 않는다. 읽기 전용으로 저널과 실제 참조·ID를 대조한다. 남은 작업만 새로 계획한다 |
| 이관 실패 또는 기존 버전 복귀 필요 | 쓰기 중단과 원본 보존을 유지한다. 직전 이미지와 복구 시점의 schema·설정 호환성을 먼저 시험한다. 새 격리 볼륨에 복원해 DB 무결성·FK·파일 해시·READY를 확인한 뒤 별도 전환 승인을 받는다 |

기존 볼륨 삭제, down migration, 기존 설정 덮어쓰기, 이전 이미지 단독 교체를 복구 수단으로 사용하지 않는다. 장애 전달 시 버전, 단계, 역할, 정제된 오류와 변경 여부만 공유한다. 전체 inspect/config, 운영 파일, 인증 정보와 복구 키는 반출하지 않는다.

[구현 계약](Issue288.md) · [시험별 판정](Issue288Verification.md) · [Codex 구현 지시문](Issue288Codex.md)

## 5. 실행 예시와 작업별 승인

아래 명령은 Bash 기준이다. 개발망은 승인된 도구 커밋을 checkout한 전체 Git 저장소가 필요하다. 수신측은 Git이나 npm 없이 Linux amd64 및 glibc renameat2 지원 파일시스템, Python 3.12 표준 라이브러리, Docker CLI 및 Engine 29.8.0의 classic overlay2, Compose 5.5.1을 사용한다. 다른 조합에서는 중단한다. 전용 로컬 소켓을 사용하는 신뢰한 관리 계정과 플러그인, 독점 작업 창이 필요하다. 심볼릭 링크나 공유 쓰기 경로를 사용하지 않는다. 임시 공간과 Docker 저장소를 각각 확보한다. 임시 공간은 최대 묶음의 3배 이상, Docker는 남은 해제량 2배와 256 MiB 이상을 준비한다.

**개발망에서 생성** · 예시 경로를 실제 비공개 출고 디렉터리로 바꾼다. build에는 build.json·source.tar·역할별 docker.tar와 oci 디렉터리가 필요하다. preflight에는 preflight.json, owner.json 및 candidate와 final의 journal.jsonl, receipt.json을 둔다. 세 역할 모두 같은 출고여야 한다. 아래 두 출력은 서로 다른 새 디렉터리를 사용한다.

```bash
umask 077
cli=src/scripts/offline_bundle.py
python3 "$cli" pack --help
# 시험용 합성 build만 사용한다. TEST는 check까지만 허용한다.
mkdir -m 700 /private/trial
python3 "$cli" pack --kind TEST --build /private/synthetic/build --output /private/trial
# 정식 출고 증거와 당시 독립 보관한 계획 해시가 있을 때만 실행한다.
mkdir -m 700 /private/export
python3 "$cli" pack --kind RELEASE --build /private/release/build \
  --records /private/release/preflight --plan-sha256 "${APPROVED_PLAN_SHA256:?}" \
  --output /private/export
```

결과는 bundle.tar와 **승인 전 초안** review.json이다. 승인 담당자가 원출고 근거, 용도, version, sourceCommit, sourceTree, 세 역할의 ref·topDigest·manifestDigest·configDigest·imageId, tools.source 및 도구별 hash, compatibility와 bundle·manifest 해시를 대조한다. 승인 시 바이트를 그대로 보존한 review.json을 approval.json으로 별도 전달하고 SHA-256 64자리를 독립된 신뢰 경로에 기록한다. 출력된 reviewSha256만 그대로 복사해 승인하지 않는다. 이 절차는 전자서명 검증을 제공하지 않는다.

**수신측 준비** · 사전에 승인된 tools.source에서 아래 여섯 파일만 동일한 상대 위치에 설치한다. 각각 승인된 tools.hashes와 비교한다. 묶음 속 스크립트는 꺼내서 실행하지 않는다. 전용 디렉터리로 이동하고 기존 이력은 그대로 사용한다. 승인 파일은 소유자 전용 0600, 상태 디렉터리는 0700이어야 한다.

```bash
cd /opt/layout-host
sha256sum src/scripts/{offline_bundle,offline_oci,g7-deploy,g7-upgrade}.py \
  src/docker-compose.yml out/Issue288Operator.md
export DOCKER_HOST=unix:///var/run/docker.sock
unset DOCKER_CONTEXT DOCKER_TLS_VERIFY DOCKER_CERT_PATH DOCKER_API_VERSION
export LM_OFFLINE_STATE=/private/layout-history
# 최초 준비 때 한 번만 생성
mkdir -m 700 "$LM_OFFLINE_STATE"
cli=src/scripts/offline_bundle.py
files=(--bundle /inbox/bundle.tar --approval /private/approval.json --pin "${APPROVAL_SHA256:?}")
python3 "$cli" check "${files[@]}"
target=("${files[@]}" --state "$LM_OFFLINE_STATE")
python3 "$cli" verify "${target[@]}"
```

check는 파일만 검사한다. verify에서 daemon ID, 세 참조와 ID, observed 및 planId를 대조한다. READY는 반입 검토가 가능한 상태다. 기존 설치·이관·복원 가능 여부는 G7 단계에서 판단한다. 다른 관리자나 자동화가 이미지를 변경할 수 있으면 중단한다. 전용 상태 디렉터리를 모든 작업에서 공통으로 사용한다.

```bash
# 이번 planId에 대한 승인을 받은 뒤 독점 창에서만 실행
python3 "$cli" import "${target[@]}" --plan "${IMPORT_PLAN_ID:?}" --exclusive
# 중단·응답 유실·완료 모두 조회부터 한다.
python3 "$cli" reconcile "${target[@]}"
```

PARTIAL은 일부 작업이 기록된 상태다. ABSENT는 미반입, LOADED는 ID 확인, TAGGED는 이름까지 확인한 상태다. UNKNOWN 또는 강제 종료 뒤에는 Docker 작업이 끝났는지 먼저 확인한다. 독점 상태와 저널을 대조하고 남은 작업의 새 planId를 별도로 승인받는다. COMPLETE와 세 TAGGED를 확인한 뒤에만 다음 단계로 간다. SPACE 또는 JOURNAL이면 관측 결과만 보존하고 원인을 조사한다. 새 계획이 없으면 반입하지 않는다. 저널 훼손 시 삭제하거나 다른 디렉터리로 우회하지 않는다.

**운영자가 관리하는 설정 예시** · 0.64.5 신규 설치 예다. 기존 설치면 volume·포트·origin을 보존한다. 실제 출고 SHA는 승인본에서 확인한다. 아래 값은 전용 설정에 직접 반영한다.

```dotenv
GHCR_IMAGE=ghcr.io/planner77/layoutmanager:0.64.5
GHCR_MIGRATION_IMAGE=ghcr.io/planner77/layoutmanager:0.64.5-migrate
GHCR_CPU_WORKER_IMAGE=ghcr.io/planner77/layoutmanager:0.64.5-cpu-worker
G7_RELEASE_SOURCE_COMMIT=54311c3cd9cb3ce91a13f5b83bd7a387c35c00f9
CAD_DATA_VOLUME_NAME=layout-site-a-01
CAD_HOST_PORT=18300
G7_RUNTIME_ORIGIN=http://localhost:18300
SCENE_AUTO_BUILD_ENABLED=false
SCENE_CPU_WORKER_ENABLED=false
COMPOSE_PROFILES=
```

**배포 계획과 복구** · 신뢰된 호스트 셸에서만 버전별 승인 해시를 지정한다. 이전 오프라인 설치 또는 잔존 컨테이너가 있으면 그 버전의 키도 같은 JSON에 추가한다. 온라인에서 넘어오면 이전 digest와 #287의 previous pin을 유지한다. 같은 버전에서 저장된 참조 형태가 다르면 중단한다.

```bash
export LM_OFFLINE_PINS="$(printf '{"0.64.5":"%s"}' "${APPROVAL_SHA256:?}")"
deploy=(python3 src/scripts/g7-deploy.py /private/site.env)
"${deploy[@]}" status --json
"${deploy[@]}" plan --json
# 기존 설치는 쓰기 중지와 복구점 및 새 볼륨 복원 검증 후 다시 계획한다.
# 별도 승인받은 배포 계획만 사용
"${deploy[@]}" execute --approve-plan "${DEPLOY_PLAN_ID:?}" --json
# 업그레이드 뒤 별도의 기동 계획과 승인
"${deploy[@]}" plan --operation start --json
"${deploy[@]}" start --approve-plan "${START_PLAN_ID:?}" --json
```

기존 설치는 #283 복구 담당자가 동일 시점의 DB·CAD·Scene·설정과 키, 기존 승인본·도구·저널·이미지를 분리 보관한다. 외부의 승인된 복구 환경에서 새 볼륨 restore, verify 및 probe 결과와 원본 지문을 비교한다. 복구 도구는 이 묶음에 포함되지 않는다. HOLD 시 쓰기를 막고 원본을 보존한다. 새 볼륨 전환과 Worker 시작은 각각 별도 승인이 필요하다.

종료 코드 0은 해당 단계 성공, 1은 검사 또는 실행 중단, 2는 인자 오류다. APPROVAL_PIN·BUNDLE_HASH·MANIFEST_HASH·TOOL_DRIFT는 승인 경로와 원본 재확인, PRIVATE_PATH는 소유권·권한 확인, LOCAL_SOCKET·ENGINE·SPACE는 대상 환경 점검, EXISTING_REF·ID_CONFLICT는 기존 참조 보존과 격리, STALE_PLAN은 변경 조사와 재계획, G7_DEPLOY_OFFLINE_PROOF는 버전별 승인·도구·데몬·완료 이력 재대조가 필요하다. INPUT_OR_HOST는 누락 파일·호스트 의존성과 실행 권한을 확인한다.

HOLD에서 복구 담당자가 원본의 쓰기 정지와 백업 ID, 복원 대상이 존재하지 않는 고유 이름임을 확인한 뒤 별도 승인으로 실행할 수 있는 G7 격리 복원 예시다. 설정과 승인 해시는 위 상태를 유지한다.

```bash
python3 src/scripts/g7-upgrade.py /private/site.env restore \
  --backup "${G7_BACKUP_ID:?}" --restore-volume "${NEW_ISOLATED_VOLUME:?}"
```

RESTORED_ISOLATED 이후 원본과 복원본을 별도로 보존한다. 이 명령은 #283 외부 복구점 검증, 볼륨 전환이나 서비스 재개를 수행하지 않는다.

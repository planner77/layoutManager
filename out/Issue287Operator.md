# #287 운영자 안내 — 배포 전 Worker 안전 확인

**폐쇄망 준비** · [#288 운영자 안내](Issue288Operator.md)에서 준비물과 중단 기준을 확인한다. 현재 CLI는 RepoDigests가 없는 이미지의 임의 태그를 허용하지 않는다. 새 호스트 도구에서 별도 검증한 #288 완료 기록은 전용 모드에서만 사용한다.

[정식 출고](IssueEvidence/287.md)와 [로컬 운영](Operation.md)은 0.64.5다. 이 PC에서는 전용 운영 디렉터리의 Compose와 설정을 사용한다. 아래 저장소 기본 명령을 그대로 실행하면 이전 프로젝트를 가리킬 수 있다. 대상 호스트와 실제 컨테이너·볼륨을 먼저 확인한다.

## 1. 운영 작업별 안전 조건

| 작업 | 확인 및 조치 |
| --- | --- |
| 최초 설치 | 새 고유한 빈 volume, 승인 이미지와 source, .env 수동 설정. 자동 생성 flags 기본 false; App과 Migrator 정상 완료 뒤 별도 승인된 Worker 활성화만 |
| 동일 릴리스 재시작 | 기존 volume과 정확 digest/source/설정 유지, status→plan --operation start→별도 approve; App health만으로 Worker 정상 선언 금지 |
| 업그레이드 | 운영 쓰기 중단, Job 정리, 실제 단일 Worker 및 모든 writer 확인/정지, #283 복구점 및 새 격리 volume 복원 확인, target 세 역할의 승인 digest/source 확인, 새 plan→명시 승인. 이관 후 App/Worker 정지 유지, 별도 start 승인 |
| 복원 필요 | HOLD 유지·쓰기 중지, 실패 원본을 보존하고 #283 / #209에 따라 신규 빈 격리 볼륨 복원; 기존 데이터에 덮어쓰지 않음 |

## 2. 운영 준비 체크리스트

- [ ] 현재 설치 및 목표 릴리스 각각의 App/Migrator/CPU Worker 이미지 role/version/source/원격 digest와 실제 local image ID 매핑을 정확히 확인. 비활성/미지원 Worker 없는 이전 설치는 그 사실을 기록. 최신 main SHA와 정식 이미지 source SHA는 다를 수 있다. 운영 `latest` 금지.
- [ ] private .env의 GHCR_IMAGE, GHCR_MIGRATION_IMAGE, GHCR_CPU_WORKER_IMAGE(활성 시), G7_RELEASE_SOURCE_COMMIT, CAD_DATA_VOLUME_NAME, CAD_HOST_PORT, G7_RUNTIME_ORIGIN, 두 SCENE flags 확인. 동일 설치에 기존 volume 보존, 실제 운영 .env를 Git에 올리지 않음.
- [ ] App/Worker flags 및 browser Origin 일치, profile scene-cpu-worker는 승인된 단일 Worker에만 적용. Worker network none/HTTP 없음 유지. 실제 로컬 호스트 18300은 해당 PC 기록이며 다른 운영 호스트에 복사하지 않는다.
- [ ] 잘못된 프로필/누락/실행 중 Worker/타 프로젝트 연결/duplicate/기존 이미지와 target 혼합/알 수 없는 writer면 STOP. 작업 시간 독점, 처리 중 Job 확인, 승인된 정확 컨테이너만 운영자가 별도로 중지. 임의로 `down -v`, 강제 삭제, profile을 끄기만 해 writer 없는 것으로 간주 금지.

## 3. 이미지와 profile 준비

승인된 [출고](Issue282.md)·[복구점](Issue283.md)의 역할별 repository, manifest digest, 버전, source를 확인한다. 예시 파일을 복사할 때 기존 운영 설정을 덮어쓰지 않는다. Git 인증값은 배포용 파일에서 제외한다. 아래 꺾쇠 자리는 실제 승인값으로 바꾼다.

```dotenv
GHCR_IMAGE=<repository>@sha256:<App의 64자리 digest>
GHCR_MIGRATION_IMAGE=<repository>@sha256:<Migrator의 64자리 digest>
G7_RELEASE_SOURCE_COMMIT=<출고 이미지의 40자리 source>
SCENE_AUTO_BUILD_ENABLED=false
SCENE_CPU_WORKER_ENABLED=false
```

- 미사용 시 profile을 지정하지 않는다. Worker가 없으면 이미지를 요구하지 않는다. 같은 버전의 정지 Worker가 남으면 그 이미지도 `GHCR_CPU_WORKER_IMAGE`로 고정한다.
- 사용 시 두 플래그를 모두 `true`로 바꾸고 `COMPOSE_PROFILES=scene-cpu-worker`, `GHCR_CPU_WORKER_IMAGE=<repository>@sha256:<승인 Worker digest>`를 수동 설정한다. 표준 Compose 이름(project-service-1)을 사용하고 compatibility 모드는 사용하지 않는다. 쉘의 덮어쓰기와 App·Worker origin을 확인한다. 전환할 때 기존 실행 설정이 다르면 먼저 쓰기를 중단하고 기존 승인 설정에서 해당 컨테이너를 정지한 뒤 재계획한다.
- 목표 변경 전 이전 Worker가 남아 있으면 기존 승인 참조를 `G7_PREVIOUS_WORKER_PIN`에 기록하고 새 Worker는 목표 참조로 지정한다. 이관 직후에도 이전 컨테이너가 남아 있는 동안 해당 pin을 유지한다.
- 기존 설치 manifest가 버전 태그를 저장했다면 동일 버전 조회에서 참조 문자열을 바꾸지 않는다. `G7_APP_PIN`·`G7_MIGRATOR_PIN`에 별도 승인 `repository@sha256:…`를 넣는다. 이관 전 설치본 및 직전 버전 태그에는 `G7_PREVIOUS_APP_PIN`·`G7_PREVIOUS_MIGRATOR_PIN`을 사용한다. Docker RepoDigests와 ID의 실제 매핑이 없으면 중단한다. 태그, label, local ID만으로 승인할 수 없다. CLI가 서명이나 Owner GO의 진위를 대신 확인하지 않는다.

## 4. 조회와 명시 실행

아래는 저장소 루트에서의 **조회** 명령이다. private .env 경로로 바꾼다. 전체 config/inspect에는 비밀이 포함될 수 있으므로 공개 이슈·로그로 복사하지 않는다.
```bash
python3 src/scripts/g7-deploy.py .env status --json
python3 src/scripts/g7-deploy.py .env plan --json
```
실행은 운영 승인, #283 복구점, 모든 writer 상태 확인 및 해당 planId의 실제 검토 후에만 기존 `execute --approve-plan`을 사용한다. 업그레이드 후 별도 `plan --operation start`와 새 planId의 `start --approve-plan`이 필요하다. #287은 Worker 자동 시작 명령을 추가하지 않는다. 승인된 운영 Worker 활성화/재기동은 별도 검증된 Runbook에 따라 exact profile/service/image와 잠금/복구 상태 확인 후 수행하며 임의로 자동 실행하지 않는다. 오프라인 모드는 #288 운영자 안내를 따른다.

### 작업별 실행

첫 설치는 빈 새 volume과 setup 절차를 확인한다. 이관 시에는 먼저 아래 Writer 정지 절차와 #283 복구점·격리 복원 검증을 완료한다. `registryChain`과 `enginePlanId`, 중단 범위, 세 역할과 volumeKey를 검토한다. 승인한 작업 한 건만 실행한다.

```bash
# 신규 설치 또는 업그레이드. 바로 앞 execute용 planId를 사용한다.
python3 src/scripts/g7-deploy.py .env execute --approve-plan "$PLAN_ID" --json
# 동일 버전 재시작 또는 업그레이드 완료 후 별도 기동
python3 src/scripts/g7-deploy.py .env plan --operation start --json
# 별도 승인을 받은 뒤 start용 planId를 사용한다.
python3 src/scripts/g7-deploy.py .env start --approve-plan "$START_PLAN_ID" --json
```

기존 App 실행 중에는 동일 릴리스 start가 NOOP다. 재시작이 필요한 경우 승인된 점검 창에서 Job 정리와 Worker 정지 후 App을 별도로 정지하고 계획을 새로 만든다. `UPGRADE_MIGRATION_REQUIRED`에서 실제 등록된 순서와 SQL 승인 대상을 확인한다. 이관은 항상 App 정지로 끝난다.

### Worker 사용 시 운영자가 별도 실행할 명령

신규 작업 유입을 막고 처리 중 Job이 끝났는지 확인한다. 컨테이너 ID·마운트·출고를 대조한 단일 Worker에만 정지를 수행한다. 정지 후 status를 다시 확인한다.

```bash
docker compose --env-file .env -f src/docker-compose.yml --profile scene-cpu-worker stop cpu-worker
python3 src/scripts/g7-deploy.py .env status --json
```

이관과 별도 App 기동이 끝나고 업무·잠금·복구점과 #218 GO를 재확인한 뒤에만 아래를 실행한다. 이전 버전의 정지 컨테이너는 직접 start하지 않는다. 교체가 필요한 경우 기존 인벤토리를 보존하고 운영자가 교체를 별도 승인해야 한다.

```bash
docker compose --env-file .env -f src/docker-compose.yml --profile scene-cpu-worker up -d --no-deps --no-build --pull never cpu-worker
python3 src/scripts/g7-deploy.py .env status --json
```

### 실패와 복원

계획 변경은 기존 승인을 폐기한다. `observedEffects`에서 App 중지 요청·관측, 시작 요청, 복원 볼륨 생성 및 이관 요청 여부를 확인한다. HELPER_COMPLETE 뒤 사후 검사 실패는 이미 이관된 상태일 수 있다. 재실행하지 말고 DB와 manifest 및 모든 Writer를 점검한다. 시작에 실패해도 교체된 서비스를 임의로 정지하지 않는다. App 실행 가능성을 전제로 접근을 통제하고 정확한 컨테이너를 재확인한다. 잘못된 백업은 App 정지 및 격리 볼륨 생성 이후에 엔진에서 거부될 수도 있다. 정지 응답 유실·부분 실패는 실제 상태를 재조회하고 자동 재시도하지 않는다. HOLD에서 lock이나 journal을 지우지 않는다. 원본을 보존하고 승인된 #283 절차로 새 볼륨을 검증한다. #209 백업을 선택한 경우에 한해 모든 Writer가 정지하고 별도 복원 승인이 있는 상태에서 다음을 사용한다.

```bash
python3 src/scripts/g7-upgrade.py .env restore --backup "$BACKUP_UUID" --restore-volume "$NEW_UNUSED_VOLUME"
```

복원 무결성·권한·원본 해시·이전 이미지 호환을 격리 확인한 후 별도 전환 승인을 받는다. 호스트 파일 쓰기나 Docker 관리자와의 경쟁은 CLI만으로 배제할 수 없다.

## 5. Worker 상태별 조치

| 상태 | 의미 및 조치 |
| --- | --- |
| DISABLED | 자동 생성 미사용, Worker 강제 기동하지 않음 |
| MISSING | 활성 설정이지만 실제 Worker 없음. 설정·profile·승인 출고 근거 확인; 자동 생성 정상 아님 |
| STOPPED | 확인된 Worker 정지. 업그레이드 writer0 확인의 일부이지 전체 host writer 부재 증명은 아님 |
| RUNNING | 실제 컨테이너 실행 중, App/Worker 별개. 이관 전 운영자 중지와 재조회 |
| STALE_STOPPED | 검증된 이전 릴리스의 정지 Worker. 새 target이 검증되기 전 시작 금지 |
| CONFIG_MISMATCH / BLOCKED / WRITER_RUNNING | 변경 중지, 식별/권한/마운트/이미지/replica/출고 기록 대조, 재계획 |
| G7_DEPLOY_STALE_ATTACHMENT | 다음 이관 시 두 버전 이상 뒤처질 정지 App·Migrator·Worker가 남아 있다. 현재 설치 기준으로 돌아가 인벤토리와 복구점을 보존하고 별도 승인된 교체 또는 격리 복원으로 정리한 후 다시 계획한다. |
| RESTORE_REQUIRED | HOLD 유지, 새 볼륨 격리 복원 |
| NOT_VERIFIED | Health/tick/업무 상태가 확인되지 않음. 운영 장애 확정 금지 |

Status/plan JSON의 state/decision, blockers, nextAction과 role/Worker 상태 요약을 읽는다. 재조회 후 planId가 바뀌면 기존 승인 사용 금지. 임의 재시도, Worker 추가 기동, .env 자동 수정, 운영 DB 덮어쓰기 없음. #291의 실제 tick 및 장애 진단은 후속 기능이며 #287은 구조 및 writer 식별까지만 보증한다.

## 6. 적용 후 확인

정확 App image/health, Worker 활성 설정과 실제 상태를 독립 확인하고 login/Site 권한/대표 도면 원본·Scene/Job 결과 및 데이터 무결성을 확인한다. 새 쓰기 후 실패하면 양쪽 데이터를 보존하고 Owner 복구 결정을 받는다. 실제 운영·현장 수용과 GHCR 갱신은 별도 승인. 관련 [#211 기존 CLI 계약](Issue211.md), [#283 복구](Issue283.md), [#282 출고](Issue282.md), [#287 상세 설계](Issue287.md).

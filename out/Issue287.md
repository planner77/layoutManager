# Issue #287 — G7 호스트 배포 CLI의 CPU Worker 인식 및 안전한 쓰기 중단

2026-12-20 · **호스트 구현 및 검증 계약** · [Issue #287](https://github.com/planner77/layoutManager/issues/287) · [Epic #285](https://github.com/planner77/layoutManager/issues/285) · 기준 main `f2860f8d4935aec043aed08bc843faf7cead8096` / 0.64.4. 이미지 출고 source는 `dd65290640ac73a964ea1f8b26fbfe40fb7ce201`이며 main과 동일하다고 가정하지 않는다. 마지막 로컬 운영 기록은 0.64.3, 0.64.4의 실제 운영 전환은 미실행이다. [#286 증거](IssueEvidence/286.md), [운영자 안내](Issue287Operator.md).

## 0.64.5 인수 · 2026-12-21

최초 호스트 수정은 앱 버전을 유지했다. 이후 Owner 요청으로 0.64.5 PATCH를 출고하고 로컬 복원본에 적용했다. [실행과 독립 검토](IssueEvidence/287.md), [운영 상태 조회](Operation.md)를 우선한다. 아래 최초 버전·출고 상태는 해당 단계의 기록이다.

## 구현 반영 · 최초 base a773f07707bca4159af50290795c4937372636d5

- WP1~2는 g7-upgrade.py의 configuration, release, container_list, observe와 g7-deploy.py의 inspect, build_plan, apply에서 구현했다. 기존 _foreign_attachments와 분리된 App 판정을 단일 관측으로 통합했다. profile은 기본 config의 서비스 포함 여부로 확인한다. 등록 manifest와 같은 installId의 마지막 완료 이력으로 직전 릴리스를 판정한다. manifest 교체 직후 HOLD라면 동일 설치의 중단 journal을 복원 식별에만 쓴다.
- [운영자 입력](Issue287Operator.md)의 승인 pin과 정확한 Docker mapping을 요구한다. RepoDigests가 없는 임의 태그·local build를 운영 pin으로 인정하지 않는다. 시험은 임시 loopback Registry의 실 manifest를 사용한다. 승인 근거의 진위·호스트 Writer 부재·업무 상태는 현장 검증 사항이다.
- WP3은 기존 Python 검사와 #286의 필수 g7-compose를 별도로 연결했다. docker-roles가 생성한 이번 실행의 세 이미지와 과거 두 Git archive를 사용한다. WP4~5는 아래 문서와 [실행별 판정](IssueEvidence/287.md)을 따른다. 호스트 수정으로 앱 0.64.4와 기존 registry edge를 유지한다. 이하 기준선·오판·설계 시점의 서술은 과거 근거다.

## 1. 기준선 분석 및 범위

- [g7-deploy.py](../src/scripts/g7-deploy.py) L160–229: Compose config 기본 조회가 profile 비활성 서비스를 누락할 수 있고 App/Migrator pair만 검증한다. L256–307: app만 별도 조회, 모든 볼륨 연결을 검사하면서 cpu-worker를 외부 역할로 분류한다. 같은 프로젝트·정상 마운트를 가진 합성 Worker에 대해 Running=false/true 모두 G7_DEPLOY_VOLUME_FOREIGN을 이번 Python mock에서 재현했다. 실제 운영 장애 발생을 의미하지 않는다.
- L309–399: 계획 stamp는 App ID/state와 대상 pair, config/env/volume/engine을 묶지만 Worker 프로필, ID/이미지/상태, migrator 및 나머지 attachment 집합은 누락된다. stopped Worker를 단순 허용하는 변경만으로는 stale plan 방지가 불충분하다.
- L402 이후: 실제 start는 app만 --no-deps --no-build --pull never, upgrade는 #209에 위임하고 App STOPPED를 보장한다. 기존 App 기동 함수를 Worker까지 암묵 확대하지 않는다.
- [g7-upgrade.py](../src/scripts/g7-upgrade.py): inspect_pair가 source/role/version/linux-amd64 및 실제 ID/태그 검증을 한다. mutating 경로에서 App을 먼저 stop한 후 writer0 검사한다. 외부 writer 및 Worker를 **App stop 전** 검사하고, 이후 기존 전체 running mount 검사 유지. 직접 helper 호출(auto/apply/restore)도 우회할 수 없어야 한다.
- [Compose](../src/docker-compose.yml): cpu-worker는 scene-cpu-worker profile, G7 identity 공유, 별도 GHCR_CPU_WORKER_IMAGE, 단일 /data volume, 두 SCENE flags, network none/read_only/caps/resource limit. App health는 Worker tick이나 Job 성공을 보증하지 않는다. #291 정체/시도 관측 자체는 후속 범위.
- [#211](Issue211.md), [#283](Issue283.md), [#282](Issue282.md), [#218 정책](Issue218LeanPolicy.md), [#286](Issue286.md), [AGENTS](../AGENTS.md) 유지. #288은 본 작업의 역할 식별/오프라인 digest 매핑을 소비하고 #291은 상태 계약을 소비한다. #283 전체 종료 및 운영 배포는 구현 선행 조건이 아님.
- DB schema/registry edge/Scene 알고리즘/Job 재시도 횟수/flags 기본값/인증·보안 경계를 변경하지 않는다. #288 bundle 생성, #291 heartbeat, 앱 UI, 새 웹 API/포트 및 자동 GHCR·자동 운영 변경은 범위 밖이다.

## 2. 설계 — D287-1~6

### D287-1: 구성·프로필·실제 역할 조회 분리
1. 기존 env_file과 project를 그대로 사용한다. 기본 Compose config로 활성 구성, 명시 `--profile scene-cpu-worker config --format json`으로 전체 선언을 읽고 같은 프로젝트/volume/App/Migrator/identity인지 대조한다. 실제 활성 프로필은 Compose와 운영 입력(환경 포함)을 기준으로 확인하며 profile을 조회했다고 활성으로 간주하지 않는다. 명시 조회는 read-only; up/stop 인자로 무조건 전파 금지.
2. App·Worker에서 SCENE_AUTO_BUILD_ENABLED 및 SCENE_CPU_WORKER_ENABLED의 실제 값을 엄격 boolean으로 비교. 둘 다 false 및 Worker 비실행 = DISABLED, 둘 다 true + 승인 profile = ENABLED; 혼합/잘못된 값/환경 불일치/활성인데 profile 누락은 CONFIG_MISMATCH. 비활성에는 Worker 이미지 pull/실행을 강제하지 않되 존재하는 Worker와 attachment는 반드시 조사. 활성인데 Worker 없음은 명시 MISSING, stopped는 STOPPED로 표시(정상 자동 생성으로 취급 금지).
3. 양 구성에서 service/project identity, /data named-volume source, flags, origin, role별 ref 및 동일 설치 경계, Worker 격리 계약 검증. Compose 선언과 실제 컨테이너 인벤토리를 분리. 실제 원격 호스트/Compose 인자 및 .env 내용은 메모리 내부만 사용.

### D287-2: 3-role identity 및 기존/목표 구분
- 기존 inspect_pair를 재사용하고 role/version/revision/source/repository/linux-amd64, 고유 local image/config ID 및 승인 ref -> manifest digest -> local ID 매핑을 Worker까지 확장. pair API 호환 유지; 중복 검증 로직은 공통 읽기 전용 함수로 추출 가능. label 일치는 서명/출고 승인이 아님.
- 설치된 release는 #209 검증된 engine/manifest 결과 및 기존 #282 출고/#283 복구점의 승인 매핑과 연결. 현재 컨테이너 Image ID는 목표 태그가 아니라 실제 inspect로 대조. 정상 이전 release의 정지된 Worker를 외부 writer로 오인하지 않되 현재/목표/검증된 직전 release를 구별하고 근거 없는 구 이미지/임의 과거 버전은 차단. 업그레이드 뒤 이전 Worker는 STALE_STOPPED(검증된 이전 승인 매핑에서만), 자동 시작 금지. postcheck가 정상 STOPPED 상태를 오판하지 않도록 승인된 이전 인벤토리와 재검사를 결합한다.
- 승인 digest와 local image ID는 종류가 다르다. RepoDigests/정확한 digest pin 또는 #282/#283의 신뢰된 private evidence로 명시 매핑; 참조 손실이나 미확인 mapping은 UNKNOWN/BLOCKED. 승인 근거를 단순 label/임의 해시/태그로 대체 금지. #288에서 off-line load 후 RepoDigests 소실을 지원할 별도 패키지 계약을 구현하므로 여기서는 미확인 매핑을 허용하지 않는다.
- 문서/테스트에서 0.64.4 tag/label을 하드코딩한 제품 판정 금지. 기존 Worker 미지원/미사용 release pair 경로와 synthetic local test fixture는 기존 정책·명시된 테스트 신뢰 근거 유지. 새 공개 키/서명 체계나 승인 우회 플래그는 도입하지 않는다. 기존 승인 기록으로 입력 연결이 불가능하면 구현 착수 시 정확 private 매핑 전달 방식과 호환 영향 보고 후 Owner 결정(신뢰 경계 축소 금지).

### D287-3: 인벤토리와 판정
전체 `docker ps --all --quiet --filter volume=...`에 더해 프로젝트 service별 --all 조회(프로필 명시 조회 포함) 및 이름 충돌을 교차 확인한다. 컨테이너 ID 중복 제거/정렬, 실제 labels(project/service), Image ID/role, 실제 Mounts /data의 Type/Name/RW, 추가 source volume 접근, State.Running/Status(충돌·paused/restarting/dead 등 불확실 상태 보수적 차단), replicas와 목록/inspect 소실을 검사한다. 예상 밖 서비스/다른 프로젝트/위조 역할/마운트/ID/중복/누락/충돌은 fail closed. 단순 이름/label만 허용하지 않는다. 허용된 기존 App에는 기존 정지 계약 적용, active Migrator/Worker 및 미확인 writer는 변경 전 차단.

| 상황 | status 관측(상태 코드) | plan/execute 의미 |
| --- | --- | --- |
| 비활성 + Worker 없음/검증된 정지 | DISABLED | App 기존 흐름 유지, Worker 기동 0 |
| 활성 + 승인 profile, 정상 Worker 없음 | MISSING | 상태 경고; 승인 없는 생성 금지. fresh 설치 App만, 별도 Worker 활성화 지시 |
| 활성 + 정확한 Worker 정지 | STOPPED | 해당 Worker foreign 오판 0; upgrade 전 writer0 가능 |
| 동일 릴리스 App/Worker 정상 실행 | RUNNING | 관측과 동일 릴리스 App NOOP 허용, Worker 건강 NOT_VERIFIED; 새 writer 생성/재기동 없음 |
| 이전 release Worker 실행 또는 upgrade/restore 시 Worker 실행 | WRITER_RUNNING | status에 조치 표시, mutating plan/execute blocked; App도 정지하지 않음 |
| 활성 profile/flags 불일치, 비활성인데 Worker 실행 | CONFIG_MISMATCH | mutating block; 명시 조정 및 새 plan |
| 복제·타 프로젝트·wrong image/mount·unknown state | BLOCKED | 변경 0, 임의 삭제/강제 stop 금지 |
| 업그레이드 후 검증된 직전 Worker 정지 | STALE_STOPPED | 이전 Worker 기동 금지, 승인 target 및 별도 activation 재검증 |
| RESTORE_REQUIRED | 기존 HOLD | 기존 격리 복원만, 자동 재시도 없음 |

status는 알려진 안전한 관측값과 blocker/nextAction을 출력하도록 하되 기존 실패 exit code/JSON 소비자 계약 보존. 중대 UNKNOWN은 BLOCKED. 기존 key 유지, additive 필드 예: desiredWorkerEnabled, workerProfileActive, workerState, workerContainerId, workerImageId, runningWorkerVersion, targetWorkerImageId, workerIdentityStatus, workerReplicaCount, writerState, workerHealth=NOT_VERIFIED. 실제 노출 allowlist, 전체 inspect/env·path·raw error·secret 출력 금지. #291 tick/time/Job 관측은 추후 별도 필드.

### D287-4: 승인 및 변경 직전 재검사
기존 plan stamp / exact approve 64hex에 활성 profile/flags, 목표 3role identity 및 승인 근거 fingerprint, 설치 identity, sorted attachment/container set(ID, role, image ID, mount/RW, status/running, restart generation 등 안정된 상태), config/env/volume identity, engine planId, operation/effects를 결합. timestamp/tick 같은 변동값 전체를 넣어 계획이 영구 stale 되지 않도록 의미 있는 상태만 결합. 동작 직전 두 번째 조회와 하위 helper 진입 prewrite를 각각 검증; 실행 중 변화/조회 실패는 write 전 STOP, 계획 후 worker restart/replacement/status change/target retarget/mount/flag 변경 모두 stale. #209 migration exact planId 검증·기존 registry chain 순서 유지. 실행 후 소스/목표·App/Worker 정지 조건을 검증한다. 현재 helper의 stop app 후 writer0도 유지하고, 알려진 active worker/foreign writer는 stop app 전 차단. Host writer·Docker 관리자 동시 개입의 완전한 원자성을 주장하지 말고 배포 창 독점 및 #283 writer 증거 필요; 경쟁 발생 시 stop/partial state를 명시하고 자동 복구/재시도 금지.

### D287-5: 실행 정책
- status/plan은 read-only(기존 owned network-none readonly volume-nocopy probe 제외), 없는 볼륨 생성 금지. fresh: 빈/없는 승인 volume만 App+migrate 기존 dependency로 시작, cpu-worker 자동 start 없음. 기존 same-release start는 app --no-deps --no-build --pull never; 동일 정상 App NOOP는 Worker health 성공 아님. 승인 실행에서 예정 외 stop/start/delete/tag/pull/build 금지.
- upgrade: 작업자가 처리 중 Job 정리/Worker 정지 및 복구점 확보 후 새 plan; 검증된 정지 상태에서만 #209 auto/apply 위임. #209 App stop 부작용 전 재검증, 이후 writer0/backup/hold/postcheck, App 및 Worker STOPPED, 별도 start 승인 유지. restore는 새 빈 격리 volume, 기존 source 보호. 실패 시 알려진 원래 상태와 실제 효과를 보고; 임의 재기동/삭제/overwrite 금지.
- Worker activation은 기존 GO 및 운영자 별도 명시 절차; App start/execute/profile 조회가 Worker를 실행하지 않는다. 단일 Worker, 기존 Job/READY/원본/CAS, no new retry, flags 수동 관리 유지.

### D287-6: 영향 파일 및 문서
| 작업 | 파일/검토 접점 |
| --- | --- |
| WP1 기준선/역할 조회 | src/scripts/g7-deploy.py, 필요 시 공통 모듈과 g7-upgrade.py, 동일 역할 검증 재사용 |
| WP2 상태·승인·writer0 | 두 CLI, 실제 helper 경로 및 표준 stdout allowlist, 기존 테스트 호환 |
| WP3 회귀 | src/scripts/test_g7_deploy.py, test_g7_upgrade.py, src/scripts/verify_local_docker.py의 실제 격리 호출 경로 (새 시험이 manifest 안에서 실행되도록 연결) |
| WP4 사용자 문서 | 이 문서, Issue287Operator.md, Issue211.md, Operation.md, README.md, src/deploy/g7-runtime/README.md, .env.example 및 Compose 주석; 실제 구현과 맞게 갱신 |
| WP5 인수 | TestPlan/TestReport, 필요한 Architecture/Decisions/Requirements 정본 및 ChangeLog, IssueEvidence/287.md·JSON, FailureLedger.md append |

앱 스키마나 UI 변경은 없음. 버전 결정은 AGENTS 기준(호환 수정 PATCH 판단, 앱 기능 변경 없으면 별도 보고), #282 정식 출고는 이번 구현 승인과 별개.

## 3. AC 및 로컬 TC

| AC | TC | 입력/실행 환경 | 통과 기준 |
| --- | --- | --- | --- |
| AC287-01 프로필/역할 인식 | TC-287-01 | Python mock 기본 config vs 명시 profile config, flags false/true/혼합/누락, worker absent/stopped/running, 실제 Compose profile 조회 양쪽 | 정상 stopped foreign 아님; disabled/missing/config mismatch 분리; 조회 중 up/pull/stop/volume create 0 |
| AC287-02 identity | TC-287-02 | 다른 프로젝트/위조 label, role/source/version/arch/repository/digest/ID mismatch, old installed vs target, same name, unrelated mount, double/paused/restarting, inspect disappearance | 확인된 이전/목표 분리, unknown fail closed, exact match/replicas<=1, 원본 변경 0 |
| AC287-03 writer/계획 승인 | TC-287-03 | 계획 후 start/stop/recreate/restart, profile/flags/env/ID/mount/ref/attachment drift 및 reorder, 직접 helper auto/apply/restore, stale·잘못된 planId | reorder 동일, 의미 있는 drift 차단, App stop 전 active Worker/unknown writer 차단, 후속 writer0 유지, SQL 승인 대체 0 |
| AC287-04 배포 분기 | TC-287-04 | 격리 Compose 신규/동일 release start+NOOP, worker off/active-missing/stopped/running, 정상 호환/승인된 migration, HOLD | 승인 명령 효과만, 전후 container identity/data 지문, App/Worker STOPPED 후 별도 승인 start, 비활성 Worker 생성0, active Worker 변경0 |
| AC287-05 데이터·권한·실행 격리 | TC-287-05 | 실제 격리 App/Migrator/Worker build, 기존 approved 2D 합성 DXF→READY, Job running/stop/restart, #283 새 볼륨 restore, mismatched writer/partial failure | DB integrity/FK/CAD/Scene hash/READY/Job/CAS/G7 유지, network none/nonroot/단일 worker, 원본 불변, 복구점·동등성 실증 |
| AC287-06 증거·문서 | TC-287-06 | stdout·JSON secret injection, missing tool/stale evidence, 사용 가이드 및 링크, #286 plan/run 대조, 독립 QA | secret/raw config/log 0, 상태별 한국어 조치, 모든 필수 실행의 정확 source·env·명령·log hash 일치 및 PASS; 현장/출고 미실행 분리 |

TC-287-04/05는 mock만으로 대체 금지. 실제 격리 fixture는 #216 TestPlan의 고정 App/network 이름 주의사항을 따른다: 별도 namespace Compose 복제, unique named volume/container/network, loopback 임시 port, own nonce labels, 실행 전에 운영 ID/volume 미접촉 확인 및 테스트 전후 동일성, 소유 자원만 cleanup. --project-name 단독은 고정 이름 때문에 격리 아님. 기존 helper의 상대 위치 Compose를 복사하면 helper 바이트 SHA를 확인한다. 실제 Docker test를 자동 manifest의 docker-roles(또는 영향 검토로 명시한 별도 필수 실행)에 연결하여 항상 실행되게 한다. 합성 fixture에 운영 키/도면 사용 금지.

## 4. #286 강화 검증기 사용

실제 작업 전 최초 base SHA 기록. Python 3.12, Node 22.14 이상 23 미만, npm ci/Chromium/Docker 준비. root 단독 분석 후 R3, 변경 동결 뒤 필수 독립 reviewer 1명(필요 시 AGENTS caps 범위), 동일 파일 수정·재위임 금지. 검토 불가 시 BLOCKED. 기존 오류 검색:
```bash
base=$(git rev-parse HEAD)
python3 src/scripts/verify_local.py lookup --query 211 --limit 5
python3 src/scripts/verify_local.py lookup --query 283 --limit 5
python3 src/scripts/workflow_route.py --base "$base" --risk R3
(cd src && python3 scripts/test_g7_deploy.py && python3 scripts/test_g7_upgrade.py)
```
위 집중 검사는 진단이다. 구현 후 동일 최초 base로 전체 변경 경로 및 영향 검토, 기술 위험 worker/recovery/auth/db 명시(배포 자동 deploy), G7/Job/Scene 보존·복원 및 DB/Auth 경로를 실제 영향으로 포함한다. 필요 시 scene/storage 추가, 실제 UI 변경 시 관련 --unit/--e2e 추가.
```bash
python3 src/scripts/workflow_route.py --base "$base" --risk R3
args=(--issue 287 --base "$base" --profile high-risk
      --risk deploy --risk worker --risk recovery --risk auth --risk db)
python3 src/scripts/verify_local.py plan "${args[@]}"
# 계획상 경로/필수 검사/선정 이유/argv/누락을 모두 확인 후
python3 src/scripts/verify_local.py run "${args[@]}" --failure-summary
```
필수 ID: g7-compose, preflight, prisma-generate, typecheck, lint, affected-integration(G7 auth/migration/upgrade), worker-release-contract, recovery-contract, build, g7-browser, master-migration-browser, scene-browser, affected-browser, app-smoke, g7-policy, g7-upgrade-policy, oci-negative, docker-roles, recovery-docker, scene-worker-integration, scene-worker-oci, scene-http-oci-viewer. 검증기 자체 변경 시 cli-contract/workflow-contract도 포함. 출시 스크립트 변경 시 release-local-contract 추가. 검사 수 고정 금지. actual paths/required/order/argv/cwd/why/selected tests/selection_reason 동일, 필수 missing/SKIP/NOT RUN/FAIL 차단, stale=false, 파일별 실제 실행 여부와 독립 QA를 확인한다. 별도 #287 Docker 시험을 기존 manifest가 실행하지 않는다면 동결 전 누락 방지 등록/실행, 변경된 검증기 자체 회귀. 출고는 별개 `--issue 282 --profile release` 및 #282의 exact base/recovery receipt/Owner GO 요구.
문서 링크와 정책도 별도 docs 검사 또는 `src/scripts/verify_local_docs.py`로 확인. 계획과 실행 중 변경 금지; 변경되면 최초 base로 재시험. 원장 실패 ID/보완/재시험 append. 실제 #286 전용 출고 PASS를 #287로 상속 금지.

## 5. 실패 원장·인수 게이트

- #211 TC-211-P2: 실제 helper filter→frontend chain 누락/잘못된 edge, stdout secret 차단, 기존 compose command 계약. [FailureLedger](FailureLedger.md) #211 L1241~1249, TestPlan TC-211-P2.
- #283 profile 누락 KeyError, unknown writer/stop ACK 유실·복구 restart·archive truncation: [증거](IssueEvidence/283.md). App 없는 Worker만 실행 상태, 중지 상태 유지, 사내 host writer 부재 NOT_PROVEN을 유지.
- #218 nonroot migration dir/고정 patch count 회귀·분리 출력 경로·READY 재접속 원본 GET0: [증거](IssueEvidence/218.md), FailureLedger 첫 절.
- LM286-SELECT-01 및 출고 영수증 변조/경로 누락 차단: [#286 계획과 실제 기록](IssueEvidence/286.md). LM286-WIN-01 포트 예약 예외는 특정 호스트 관측, 포트 정책 전역 변경 금지.
- LM287-WORKER-01: 이번 mock에서 두 상태 FOREIGN 재현, 미보완; [준비 증거](IssueEvidence/287.md).
- 인수는 AC1~6 실제 PASS·독립 QA·필수 고위험 검증 및 문서 갱신·정확 main 비강제 반영 후 판정. 구현만 요청되었으므로 자동 GHCR 게시, latest 변경, 운영 전환, 이슈 강제 종료 금지. 실패/미실행/field gate는 분리. #285 진행 체크는 #287 실제 완료 후 갱신한다.

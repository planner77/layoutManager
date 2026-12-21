# #288 로컬 검증 계획

2026-12-21 · [설계 WP1~4](Issue288.md) · [운영 절차](Issue288Operator.md) · [계획 시점 실험](IssueEvidence/288.md) · [#286 검증기](Issue286.md)

**이 표는 구현 인수 조건이다.** 문서 준비 검증과 기존 0.64.5 PASS는 아래 결과에 합산하지 않는다. 기술 위험은 R3 및 high-risk 이상이다. 루트가 먼저 분석하고 구현을 동결한 다음 독립 QA를 받는다. [#284 라우팅 규칙](CodexWorkflow.md)을 따른다.

## WP5 · 검증 누락부터 방지

1. 새 `src/scripts/offline_bundle.py`만 입력하면 현재 `classify_path`에서 위험이 비어 있다. 구현 전에 `src/tests/test_verify_local.py`와 `src/tests/test_workflow_284.py`에 단독·혼합·삭제·이름 변경 경로의 실패 시험을 작성한다. 새 CLI, 공통 모듈, 시험, 격리 실행기, 호스트 배포 연결부가 각각 단독으로 변경된 경우도 포함한다.
2. `src/scripts/verify_local.py`의 위험 분류와 `manifest`에 하나의 경로 판정을 공유한다. 신규 경로는 최소 deploy와 oci, 필요한 recovery·worker를 자동 선택하고 standard/docs 하향을 거절한다. 라우터와 Task Context의 R3, 독립 QA 부재 시 BLOCKED도 확인한다. 수동 위험 추가만으로 끝내지 않는다.
3. 구현 시 고정 argv로 `offline-bundle-contract`(예정 `python3 scripts/test_offline_bundle.py`), `offline-bundle-docker`(예정 `python3 scripts/verify_local_offline.py`)를 등록한다. cwd는 src다. 실 Docker 검사는 docker-roles 뒤에 실행하고 도구와 daemon 사전검사, 시간 제한, 격리 소유권 및 정리를 포함한다. 셸 문자열과 운영자의 임의 실행 경로는 받지 않는다.
4. 새 모듈 단독 변경에서도 `g7-compose`와 `release-local-contract`를 포함시킨다. 현재 전자는 경로 목록, 후자는 release 프로파일 또는 release_local 경로에 의존한다. CLI/워크플로 계약, Worker·복구·G7 검사도 빠지지 않는지 확인한다. 실행 대상이 비거나 디스커버리 0건이면 실패한다. #282의 재계산에도 같은 manifest를 적용하고 기존 출고 검사를 약화하지 않는다.
5. 개발 중 집중 시험은 원인 분석용으로 사용한다. TEST 입력과 합성 RELEASE 검증 자료를 분리하고, 테스트 전용 신뢰 경로나 우회 플래그가 운영 CLI에서 동작하지 않음을 검사한다. 실제 운영 기록을 시험에 복제하지 않는다.

## AC와 시험별 판정

| 인수 기준 | 시험 | 입력과 관측 | 통과 조건 |
| --- | --- | --- | --- |
| AC288-01 출고 일치 | TC-288-01 | 정상 3역할, 후보만 존재, Owner·plan·journal·최종 readback 불일치, 누락·중복·역할 교환, TEST 반입 | 검증된 RELEASE만 정식 경로 통과. 실패 단계 및 역할 표시. 게시·외부 호출 0 |
| AC288-01 | TC-288-02 | top/index, manifest, config, layer 순서·길이·diff ID, label·image ID, source와 도구 커밋, 이전 버전 혼합, arm64 | 각 변조를 개별 검출. 세 역할의 이미지 ID는 상이하고 승인된 해당 config와 일치 |
| AC288-02 파일 보호 | TC-288-03 | 누락·추가·잘림·끝 패딩 손상·중복 JSON 키·파일과 명세서 동시 치환·거짓 외부 승인·무관한 승인 재사용 | load 전 거절. 외부 승인과 원문 해시를 따로 검증 |
| AC288-02 | TC-288-04 | 절대·상위 경로, Windows 경로, 중복, 유니코드 충돌, 링크 부모, 특수 파일, 개수·크기·해제량 경계 ±1, 확인 후 파일 교체 | 외부 쓰기 0, 자원 상한 준수. 실제 private 경로와 권한 검사 |
| AC288-03 정보 보호 | TC-288-05 | 합성 비밀 표식을 env·로그·키·백업·예외 입력에 심고 tar 멤버·출력·저널·공개 증거 검사. 실행 표식이 든 위조 도구 삽입 | 허용 파일만 포함. 비밀 노출 및 검증 전 실행 0. 승인된 이미지 내부의 정상 런타임 파일과 호스트 첨부 파일은 구분 |
| AC288-04 무망 반입 | TC-288-06 | 깨끗한 수신측, 무망 상태에서 verify→승인→import→재조회→G7 status/plan. profile off/on 및 이전 설치 | 외부 요청 0. verify 전후 동일. import는 승인된 세 역할만 추가. 컨테이너 기동·운영 데이터 변경 0. 기존 G7 계획 조회용 일시 helper는 별도 집계 |
| AC288-04 | TC-288-07 | RepoDigests 정상·공백·누락·충돌, 임의 tag, 동일 tag 다른 ID, 숨은 추가 태그, 기존 이름 충돌, daemon 교체 | 온라인 공백 거부 유지. 오프라인은 외부 연결 증거가 완전할 때만 공백 허용. 기존 ref→ID 불변 |
| AC288-04 | TC-288-08 | 역할 1·2·3 직전 및 직후 실패, 응답 유실, 강제 종료, 디스크 부족, 동시 실행, 오래된 계획 재생 | 부분 상태·실제 효과 기록. 자동 재시도·삭제·배포 0. 조회 후 잔여분 새 승인. 완료 재조회는 무변경 |
| AC288-05 설치와 복구 | TC-288-09 | 빈 설치, 동일 버전, 한 단계와 복수 단계 COMPATIBLE, 승인 DDL, 역방향·미등록·다른 설치. Worker 미사용·정지·실행과 미상 writer | 올바른 enginePlanId/registryChain. 계획 승인 분리. 참조·설정·writer 변경 시 중단. 이관 후 정지, start·Worker 승인 별도 |
| AC288-05 | TC-288-10 | 기존 G7 격리 시험에서 비루트 migrations 조회, 캡처 stdin 유실·잘림, 프로필 누락, 정지 ACK 유실, 복구점 불일치와 새 볼륨 복원 | 잘림·불확실 상태 중단, 원본 보존. DB integrity/FK·schema·설치·CAD·Scene/READY·구 이미지 기동 호환성 확인 |
| AC288-06 누락 방지 | TC-288-11 | 자동 위험·필수 검사 단독 및 혼합 입력, 계획과 실행의 경로/명령/로그 치환, Docker 부재, 시험 0건, 검증 중 소스 변화 | 자동 R3, 미실행·누락·stale 인수 거부. 정상 기록은 계획과 실행이 일치 |
| AC288-06 | TC-288-12 | 저장소와 개발 도구가 없는 깨끗한 대상에서 배포 문서만 보고 재현. 의존성 누락, 정상/실패 복구 안내 확인 | 승인된 호스트 의존성만 필요. 실행 help·종료 코드·설정·예시·호환성 표 일치. 개발망과 운영망의 승인 경계 유지 |

## 격리 실증과 회귀 이력

- 준비 단계에서 합성 G7 볼륨과 세 역할 이미지를 만든다. 발신측과 다른 빈 Docker daemon 또는 격리 VM을 준비하고 이미 승인한 기본 도구만 둔다. 수신측 Docker daemon과 CLI **모두** 외부 통신을 차단한다. 컨테이너 network none만으로 무망 판정을 하지 않는다. egress 차단 기록, DNS·HTTP 시도, Docker 이벤트와 인자 관측을 함께 확인한다. 인터넷 가능한 빌드와 수신측 무망 검증의 시간 범위를 분리한다.
- 비교 기준은 참조→ID, 컨테이너 ID·상태, 볼륨·설정 해시, 설치 및 DB/CAD 지문이다. 정상·비정상 전후 차이를 남기고 실패 시 예상 효과와 실제 효과를 비교한다. 최초 반입 후 승인 없이 execute/start하지 않는다. TC09~10에서만 별도 시험 승인으로 소유한 합성 설치를 변경한다. 운영 소켓·실데이터·기존 자원 정리는 금지한다.
- [실패 원장](FailureLedger.md)의 #218 비루트 migration과 고정 patch 수 가정, #283 ARCHIVE_TRUNCATED·profile KeyError·symlink, LM286-SELECT-01·LM286-RELEASE-01, LM287-PREP-01·LM287-WORKER-01·LM287-STOP-01 및 LM288-SELECT-01을 회귀에 매핑한다. [#283 근거](IssueEvidence/283.md), [#287 근거](IssueEvidence/287.md).

## 로컬 실행 순서

작업 시작 전 원격과 일치한 clean main에서 최초 base를 한 번 기록한다. 재개 시 기록한 값을 유지한다. Node 22.14 이상 22.x, lock과 일치하는 npm 의존성, Playwright 브라우저, Python, Docker와 Compose를 확인한다. `src`에서 `npm ci` 후 저장소 루트에서 실행한다. #287 TC-0645에서 umask 077이 0644 음성 fixture를 바꾼 이력이 있다. 시험의 실제 mode를 기록하고 022와 077 모두에서 비공개 출력 권한과 음성 조건을 직접 확인한다.

```bash
# 최초 변경 전에만 실행
base=$(git rev-parse HEAD)
python3 src/scripts/verify_local.py lookup --query 283
python3 src/scripts/verify_local.py lookup --query 287

# 변경 후 첫 계획과 동결본 계획에서 각각 확인
python3 src/scripts/workflow_route.py --base "$base" --risk R3
args=(--issue 288 --base "$base" --profile high-risk
      --risk deploy --risk oci --risk worker --risk recovery
      --risk db --risk auth --risk scene)
python3 src/scripts/verify_local.py plan "${args[@]}"
# 누락·환경 문제를 해소하고 인덱스·소스·시험·환경을 동결한 뒤 실행
python3 src/scripts/verify_local.py run "${args[@]}" --failure-summary
```

- UI·스토리지 변경이 추가되면 영향에 맞게 `--unit`과 `--e2e`, `--risk storage`를 추가한다. 고위험 프로파일에서 Markdown을 자동 확인한다고 가정하지 않는다. 변경된 문서에 `python3 src/scripts/verify_local_docs.py <경로들>`와 정책 검토를 별도로 수행한다.
- 최소 대조 대상은 preflight, prisma-generate, typecheck, lint, affected-integration, worker-release-contract, cli-contract, workflow-contract, release-local-contract, recovery-contract, 신규 두 검사, build, g7-browser, master-migration-browser, scene-browser, affected-browser, app-smoke, g7-policy, g7-upgrade-policy, oci-negative, docker-roles, g7-compose, recovery-docker, scene-worker-integration, scene-worker-oci, scene-http-oci-viewer다. 개수를 고정하지 않는다.
- 실제 JSON과 각 로그의 파일 해시, base·head·tree·경로·fingerprint·환경, selection_reason·selected_tests, 필수 여부·순서·id·argv·cwd·why, 각 시험의 실제 실행을 대조한다. 필수 missing/FAIL/SKIP/NOT RUN, stale=true, 검토 불가 시 인수하지 않는다. 수정 시 최초 base로 다시 실행한다.
- 독립 Reviewer는 소스·테스트와 실제 결과를 대조하고 승인 우회, 불완전 복원, 기존 참조 변경, 누락된 회귀를 점검한다. `out/IssueEvidence/288.md` 및 비공개 `data/verify-local/<run>.json`에 근거를 누적한다. 실패·수정·재시험을 원장에 연결하고 TestPlan·TestReport·운영 문서·변경 이력을 실제 결과로 갱신한다.
- 별도 출고 요청이 있을 때만 [#282](Issue282.md)의 정확한 출고 source와 전용 release 검증 및 #283 복구 입력을 사용한다. 실제 현장 수용, 정식 출고 및 #285 전체 통합 인수를 이 시험 결과로 대체하지 않는다.

## 실행 구현

- [#286](Issue286.md)에서 offline_ 계열, test_offline_ 계열, verify_local_offline 및 두 G7 호스트 진입점을 공통 분류한다. 필수 offline-bundle-contract와 offline-bundle-docker를 각각 단위 계약과 실제 격리 실증에 사용한다. #282의 별도 출고 검증도 같은 manifest로 재계산한다.
- 수신측 검사는 Ubuntu 24.04의 Docker·Compose 시스템 바이너리와 Python 3.12 표준 라이브러리를 사용한다. 호스트 관리자 승인 하에 중첩 dockerd가 가능한 전용 Linux 시험 호스트에서 수행한다. 발신측에서 현재 run 이미지와 #286 이전 0.64.4 원본을 준비하며 수신측은 호스트 소켓과 저장소를 연결하지 않은 일회용 privileged 컨테이너다. 외부망 없이 합성 자료만 사용한다. 바깥 컨테이너와 내부 Docker의 범위를 혼동하지 않는다.
- 0.64.4→0.64.5 오프라인 호환 이관과 재기동은 전용 실증, 다단계·DDL·READY·외부 writer·HOLD·격리 복원은 g7-compose와 #283 고정 회귀에서 판정한다. 승인 담당자의 원본 진위 확인이나 현장 재해 복구 완료를 자동 판정하지 않는다.

동결 계획과 실행에는 위 args에 `--synthetic-auth-clock monotonic --unit tests/unit/issue218-release-contract.test.ts --unit tests/unit/standalone.test.ts`를 추가한다. 기본 umask 022이며 077로 전용 계약을 별도 확인한다. 기존 #287의 G7 합성 시간 경계와 #218 패키징·migration 가시성 회귀를 유지한다.

무망 시험에서도 승인된 ID로 기동하고 합성 도면을 등록한다. 후속 반입 전후 설정과 DB·CAD 지문, 이관 및 기동 후 integrity/FK와 지문, HOLD 시 새 볼륨 RESTORED_ISOLATED 및 원본·복원본 일치를 대조한다. API 요청 집계는 dockerd의 경로 등록 로그를 제외한다. 종료 코드 2의 인자 차단과 1의 호스트 설정 누락도 수신측에서 확인한다.

TC01은 #282의 정상 appRead 두 종류와 실패 거부를 검사한다. TC09는 독립 helper의 빈 db·cad 계획과 잘못된 출발 버전·목표·경로·승인 필드를 추가 검증한다. TC11은 기존 Scene 이탈·삭제와 신규 반입 경로 진입·이탈·삭제를 함께 검사한다.

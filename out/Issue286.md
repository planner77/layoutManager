# #286 로컬 검증 대상 선택과 누락 방지

[구현 이슈 #286](https://github.com/planner77/layoutManager/issues/286) · [상위 #285](https://github.com/planner77/layoutManager/issues/285) · [검토 기준 0.64.2 / 74ce4bc](https://github.com/planner77/layoutManager/commit/74ce4bc89083a342d18d8a00ebaccc73877d74a4) · 2026-12-20

**2026-12-20 인수·Main 반영·이슈 종료 완료** · 구현 기준은 0.64.2의 `fb24285`, 반영 커밋은 [1f6ac18](https://github.com/planner77/layoutManager/commit/1f6ac186836a764cb03540dceec45162620b248c)이다. 선택기는 아래 위험을 자동으로 합산한다. [실행 증거와 독립 검토](IssueEvidence/286.md)에서 AC1~3과 TC-286-01~07의 통과 근거를 확인한다. [#287 배포 CLI](https://github.com/planner77/layoutManager/issues/287)와 [#289 Viewer](https://github.com/planner77/layoutManager/issues/289)는 독립적으로 착수할 수 있다.

**0.64.4 패치** · 최초 인수 이후의 기준은 `b97e68b`다. 변경 경로가 검증 중 바뀌거나 지정 파일이 실제 실행되지 않는 경우를 추가로 차단한다. 기존 Main 반영과 이번 실행은 [검증 기록](IssueEvidence/286.md)에서 구분한다.

## 지금 사용할 절차

프로젝트 루트에서 실행한다. `base`는 작업 시작 직전의 실제 커밋이다. 이미 커밋한 작업은 첫 변경의 부모 SHA를 사용한다. 변경 후의 HEAD를 새 기준으로 잡으면 앞선 커밋이 빠진다. 아래 예시는 Bash용이다. 준비 환경은 [운영 가이드](Operation.md)의 로컬 실행 예시를 따른다.

```bash
# 첫 변경 전에 한 번만 기록한다. 재개할 때는 기록해 둔 SHA를 사용한다.
base=$(git rev-parse HEAD)
```

아래에서 변경에 맞는 한 묶음을 고른다. 예시의 `--issue`는 실제 작업 번호로 바꾼다. 라우터의 `--risk`는 검토 등급 하한이고 검증기의 `--risk`는 기술 위험 추가다. 표의 경로는 R등급과 기술 위험을 자동 판정하므로 임시 중복 지정은 생략할 수 있다. 라우터는 신고 인자가 필수여서 예시에서는 알려진 하한을 준다. 파일명에 드러나지 않는 위험은 두 명령에 각각 추가한다.

**일반 UI를 변경할 때** · 예를 들어 `src/features/master/master-manager.tsx`만 변경했다면 다음과 같이 계획한다.

```bash
python3 src/scripts/workflow_route.py --base "$base" --risk R1
args=(--issue 286 --base "$base" --profile standard
      --unit tests/unit/master-tree.test.ts --e2e tests/e2e/master.spec.ts)
python3 src/scripts/verify_local.py plan "${args[@]}"
```

**Scene 데이터만 변경할 때** · `src/domain/scene-payload.ts`는 기본 Scene 시험을 자동으로 선택한다.

```bash
python3 src/scripts/workflow_route.py --base "$base" --risk R2
args=(--issue 289 --base "$base" --profile high-risk)
python3 src/scripts/verify_local.py plan "${args[@]}"
```

**#289에서 Viewer와 목록 상태를 함께 바꿀 때**

```bash
python3 src/scripts/workflow_route.py --base "$base" --risk R2
args=(--issue 289 --base "$base" --profile high-risk
      --unit tests/unit/viewer-source.test.ts
      --unit tests/unit/scene-status-controller.test.ts
      --e2e tests/e2e/viewer.spec.ts
      --e2e tests/e2e/upload.spec.ts)
python3 src/scripts/verify_local.py plan "${args[@]}"
```

**#287에서 G7 배포 스크립트를 바꿀 때**

```bash
python3 src/scripts/workflow_route.py --base "$base" --risk R3
args=(--issue 287 --base "$base" --profile high-risk)
python3 src/scripts/verify_local.py plan "${args[@]}"
```

1. `source.paths`에 실제 변경이 모두 있는지 먼저 본다. 다음으로 `risks`, `selected_tests`, `cases[].id`, `required`, `why`, `missing`을 확인한다. 라우터의 `PLAN`은 독립 QA를 실제로 수행했다는 뜻이 아니다.
2. **plan 종료값 0만으로 통과시키지 않는다.** 필수 항목에 `missing`이 있거나 아래 표의 검사가 빠지면 원인을 해결한 후 다시 계획한다. UI는 변경에 맞는 단위·브라우저 시험을 모두 지정한다. 경로는 `src/` 기준이며 여러 개는 옵션을 반복한다. 기존 예시는 출발점이다. 새 회귀 시험이 필요하면 구현과 함께 추가한다.
3. G7에서 Worker 실행, 인증, DB, 복구까지 바꾸면 `--risk worker`, `--risk auth`, `--risk db`, `--risk recovery` 중 해당 영역을 추가한다. 변경과 관계없는 검사를 일괄 추가하지 않는다. 경로가 혼합되면 두 예시를 연달아 실행해 결과를 합산하지 말고 한 계획에 모든 필요 항목을 포함한다.
4. 같은 셸에서 위 선택 인자를 유지하고 최종 소스를 동결한 뒤 실행한다.

```bash
python3 src/scripts/verify_local.py run "${args[@]}" --failure-summary
```

실행 결과의 `status=PASS`, `stale=false`, 필수 항목별 PASS, 검토된 SHA·환경·실행 범위 일치를 확인한다. 실패 시 [#281 증거 절차](Issue281.md)에 따라 원래 결과를 보존한다. 외부 반입·GHCR 게시·운영 데이터 접근은 이 명령의 범위 밖이다.

## 변경 경로별 자동 판정

다음 표는 **각 파일 하나만 변경하고 기술 위험을 따로 주지 않은 경우**다. 변경 전 열은 격리 Git 저장소에서 CLI 계획으로 확인했다. 자동 판정은 현재 구현을 따른다. R 등급은 더 높은 사용자 선언이 없을 때의 최소값이다. 필수 검사 개수는 진단용이며 테스트에서는 ID와 인자를 비교한다.

| 변경 경로 | 변경 전 standard 계획 | 자동 위험과 최소 프로파일 | 필수 검사 묶음 |
|---|---|---|---|
| `src/features/cad-viewer/viewer.tsx` | R1 · 기본 6개 | scene · R2 · high-risk | 기본 + 공통 고위험 + Scene + UI |
| `src/features/cad-list/scene-build-status.tsx` | R1 · 기본 6개 | scene · R2 · high-risk | 기본 + 공통 고위험 + Scene + UI |
| `src/domain/scene-payload.ts` | R1 · 기본 6개와 affected-review | scene · R2 · high-risk | 기본 + 공통 고위험 + Scene |
| `src/scripts/g7-deploy.py` | R1 · 기본 6개 | deploy · R3 · high-risk | 기본 + 공통 고위험 + 배포 |
| `src/scripts/g7-upgrade.py` | R1 · 기본 6개 | deploy · R3 · high-risk | 기본 + 공통 고위험 + 배포 |
| `src/viewers/core/source.ts`, `src/server/scene/scene-repository.ts` 각각 | R2 · standard 거부 | 기존 scene · R2 · high-risk 유지 | 기본 + 공통 고위험 + Scene |
| 일반 표시 전용 `src/features/**` UI | R1 · 기본 6개인 예가 있음 | 다른 위험이 없으면 R1 · standard | 기본 + UI |
| `src/scripts/verify_local.py`, `src/tests/test_verify_local.py`, `src/vitest.config.ts` 각각 | 시험과 설정만 변경하면 R1 가능 | deploy · R3 · high-risk | 기본 + 공통 고위험 + 배포 + cli-contract + workflow-contract. Vitest 설정 변경은 단위 미지정 시 master-tree 단위 시험으로 실행기 확인 |
| `src/tests/test_release_local.py`, `src/tests/test_release_local_oci.py` 각각 | R1 가능 | deploy · R3 · high-risk | 기본 + 공통 고위험 + 배포 + release-local-contract |
| 일반 안내 Markdown만 | docs 사용 가능 | R0 · docs | docs-links, docs-policy-review |

| 묶음 | 필수 ID와 적용 조건 |
|---|---|
| 기본 | `preflight`, `prisma-generate`, `typecheck`, `lint`, `build`, `app-smoke` |
| 공통 고위험 | `g7-policy`, `g7-upgrade-policy`, `oci-negative`, `docker-roles` |
| Scene | `affected-integration`에 `tests/integration/scene-persistence.test.ts` 포함, `scene-browser`, `scene-worker-integration`, `scene-worker-oci`, `scene-http-oci-viewer` |
| UI | `affected-integration`에 명시한 단위·통합 시험 병합, `selected-browser`에 명시한 E2E 반영. 둘 중 하나라도 없으면 필수 `affected-review`에 빠진 옵션을 기록해 인수 차단 |
| 배포 | `affected-browser` 및 공통 고위험의 두 G7 정책 시험을 확인 |

각 ID는 한 번만 계획한다. UI와 Scene이 겹쳐도 일반 Scene 시험만으로 UI 선택을 충족하지 않는다. Viewer 본체는 Scene 복원·저장과 원본 전환을 직접 처리하므로 정확한 경로로 R2를 판정한다. 일반 표시 컴포넌트 전체를 Scene으로 올리지 않는다. DB·인증·Worker·복구 등 추가 위험의 필수 검사와 release 추가 조건은 그대로 합산한다.

## 선택 오류와 결과 판독

- `classify_path`가 기술 위험, 앱 경로, UI 및 단위 시험 요구를 분리한다. `scene/`, `scene.`, `scene-`은 경로 세그먼트 시작에서만 인식한다. `scenery.ts`는 제외한다. 두 G7 파일은 정확한 경로만 추가 매핑한다. 일반 Markdown은 분리하고 `AGENTS.md`·`AGENTS.override.md`는 문서 검사 외에 R3 독립 검토와 `workflow-contract`를 유지한다.
- `features` 아래 UI 여부가 불명확한 모듈도 두 옵션이 필요하다. 현재 단위만 허용한 예외는 트리 계산 모듈 `src/features/master/master-tree.ts`다. UI 효과가 생기면 예외에서 제거한다. `components`와 API 외 `app` 화면도 위험과 무관하게 두 옵션을 요구한다.
- `affected-review`에 `missing="--unit, --e2e"`가 보이면 둘 다 추가한다. 하나만 표시되면 해당 옵션만 추가한다. `--unit`은 `tests/unit/` 또는 `tests/integration/`의 `.test.ts`, `--e2e`는 `tests/e2e/`의 `.spec.ts`를 사용한다. 존재하지 않는 경로, 중복, 링크는 거절한다. 기본 Playwright가 제외하는 `master-migration.spec.ts`는 `--risk db`의 전용 검사로 실행하고 UI용 파일은 따로 고른다. 실제 변경을 다루는지는 검토자가 확인한다.
- `selection_reason`에서 경로와 추가 위험을 대조한다. plan과 run JSON의 `selected_tests`(run은 start/end)와 순서대로 나열한 `id`, `argv`, `cwd`, `required`, `why`가 같아야 한다. `docker-roles` 뒤에 의존 OCI 시험이 온다. 검증기 자체는 R3로 두 계약 검사를 실행한다. 출고 재검사는 위험·선택 경로·명령뿐 아니라 필수 순서와 선정 근거도 다시 대조한다.

### 지정한 시험이 실제로 실행됐는지 확인하기

- `docs`는 `--unit`과 `--e2e`를 받지 않는다. 안내 문서만 바꿨으면 시험 인자를 빼고 `--docs-review`에 검토자와 결론을 적는다. 시험도 실행하려면 해당 위험에 맞춰 standard 이상으로 계획한다.
- 파일을 지정해 직접 실행하는 Vitest와 Playwright 검사는 종료값이 0이어도 **각 파일에서 하나 이상 실제 통과한 시험**이 있어야 한다. `no passing test reported for …`가 나오면 표시된 파일의 전체 SKIP, 실행 필터, 결과 파일 생성 여부를 확인한다. 일부 시험만 건너뛰었다면 해당 AC를 실제로 검증했는지 로그와 별도로 대조한다.
- `plan`과 실행 JSON의 `selection_reason`을 대조한다. 작업 파일이 같아도 인덱스 변경으로 `source.paths`에 경로가 추가·삭제되면 stale이다. 스테이징과 작업 파일을 확인한 다음 최초 base로 다시 계획한다. 출고 검증도 base·경로, 양 끝의 프로파일·위험과 선택 시험을 재확인한다.
- 출고 사전 검사에서 `release_local.py preflight --base "$base"`에 최초 40자리 SHA를 별도로 제공한다. 기존 인자와 [실행 절차](Operation.md)를 함께 확인한다. 파일명은 `<실행 ID>.json`을 유지한다. 다른 실행이나 다른 검사 로그는 해시가 맞아도 사용할 수 없다. 시험 경로와 명령을 함께 바꾸는 경우까지 차단하도록 비공개 출고 영수증 전체를 실행 폴더의 `receipt.sha256`과 대조한다. 원본이 없으면 새 검증이 필요하다.

| 관찰 | 조치 |
|---|---|
| PASS | 필수 검사별 성공과 소스·환경 일치를 확인한다. R2/R3는 별도 독립 QA까지 확인한다. |
| FAIL | 첫 실패의 로그를 확인하고 원인과 수정을 원장에 연결한 후 새 계획으로 재실행한다. |
| NOT RUN 또는 필수 SKIP | missing, 선행 실패, 도구 설치와 시간 제한을 확인한다. 누락을 해소하고 전체 필수 검사를 다시 실행한다. |
| stale=true 또는 환경 불일치 | 시작과 종료의 SHA·fingerprint·환경을 비교한다. 변경을 동결하고 최초 base로 다시 계획·실행한다. 기존 증거는 보존한다. |

## 로컬 검증 계획

| ID | 검증 방법 | 통과 기준 |
|---|---|---|
| TC-286-01 · AC1 | 위 다섯 경로와 기존 Scene 두 경로를 각각 단독 입력한다. | 자동 R등급과 위험 일치. docs·standard 거부, high-risk에서 필요한 ID·argv 포함. UI는 시험 선택 후 확인 |
| TC-286-02 · AC1 | 일반 UI와 Scene UI 각각 무선택, unit만, e2e만, 양쪽 선택을 시험한다. | 누락 옵션만 affected-review에 기재. 양쪽 선택 시에만 해제. UI와 auth·deploy 혼합도 동일 |
| TC-286-03 · AC2 | 임시 Git에서 커밋 차이·staged·unstaged·미추적·삭제·위험 경로 진입 및 이탈 rename을 만든다. | 실제 source.paths와 기대 집합 일치. 이전 경로 위험 유지. 잘못된 base 거부. 로그·생성물 제외, AGENTS 예외 유지 |
| TC-286-04 · AC2 | UI+Scene+배포에 worker·auth를 추가하고 중복도 입력한다. 순수 문서와 AGENTS 변경은 따로 확인한다. | 위험 합집합·최고 등급 유지, ID 중복 0, docker-roles가 의존 시험보다 먼저 실행. 일반 문서는 앱 시험 0, AGENTS는 workflow-contract 유지 |
| TC-286-05 · AC2 | 라우터 auto·single·review-unavailable와 Task Context 낮은 등급을 시험한다. | R2/R3에 검토자 부재 시 BLOCKED. 수동 하향 무효. R1 일반 표시 UI에 불필요한 독립 검토 추가 없음 |
| TC-286-06 · AC3 | 동일 입력의 plan과 run에서 id·argv·cwd·required·why의 순서 및 선택 경로를 비교한다. 잘못된 경로·중복·링크도 주입한다. | 정상 실행의 계획 항목 일치. 선택 경로 오류 거부. 종료 시 추가되는 환경·소스 오류는 별도 비교. 출고 재검사에서 누락·변조 거절 |
| TC-286-07 · AC3 | 필수 도구 부재·실행 실패·시간 초과, 소스/환경 변경과 보완 후 재실행을 격리 시험한다. | 실패 또는 필수 NOT RUN이면 비영 종료. 소스 변경은 stale, 환경 변경은 환경 검사 실패. 이전 PASS 재사용 금지. 원본 증거 보존 및 재시험 연결 |

### 구현 담당자의 실행 순서

검증기 자체는 R3다. 문서만 변경한 준비 단계의 결과는 구현 인수에 재사용하지 않는다. 완전한 개발용 체크아웃에서 Python 3.12, Node 22.14 이상 23 미만, 잠금 파일의 의존성, Playwright Chromium, Docker Engine·Compose와 독립 검토자를 준비한다. 개발용 DB·CAD·컨테이너와 실행별 출력 경로를 격리한다. PR·GitHub Actions는 사용하지 않는다.

```bash
# 구현 전 기록해 둔 base를 사용한다.
python3 src/scripts/verify_local.py lookup --query 281 --limit 5
python3 src/scripts/workflow_route.py --base "$base" --risk R3

# 변경 전 재현과 변경 후 집중 회귀
(
  cd src || exit 1
  python3 -m unittest -v tests/test_verify_local.py tests/test_workflow_284.py &&
  python3 -m unittest discover -s tests -p test_release_local.py -k ReleaseSelectedTests
)

# 소스를 동결하고 실행 계획을 먼저 검토한다.
args=(--issue 286 --base "$base" --profile high-risk --risk deploy)
python3 src/scripts/verify_local.py plan "${args[@]}"
```

`cli-contract`와 `workflow-contract`를 모두 확인한다. 검증기 단독 변경에서도 두 계약이 필요하다. 출고 검증기를 변경하면 `release-local-contract`도 확인한다. `dev-check`는 진단 전용이다. 전체 manifest가 확정된 뒤 `python3 src/scripts/verify_local.py run "${args[@]}" --failure-summary`를 실행한다. 실제 누락·실패를 해결하지 못하면 #286을 열어 둔다.

### 실패 이력과 적용 범위

- [#281 첫 실패와 재시험](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/out/IssueEvidence/281.md#L620-L629)처럼 실패를 덮어쓰지 않고 원인·수정·회귀·실제 재시험을 연결한다. [전환 준비 미완료](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/out/FailureLedger.md#L3526-L3536)와 제품 결함을 분리한다.
- [#218](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/out/FailureLedger.md#L1-L15)의 공유 trace 폴더 충돌, 비루트 Migrator 접근, 패치 개수 고정 실패를 반영한다. 출력 경로를 분리하고 고정 건수보다 필요한 검사와 의존 순서를 확인한다.
- 본 과제의 판정은 로컬에서 재현 가능한 검증 선택·증거 계약에 한정한다. 운영망의 실도면과 GPU 시험을 선행 조건으로 추가하지 않는다. 후속 작업에서 확인된 현장 오류는 비식별 조건으로 재현하여 별도 회귀를 추가한다. 운영 전환과 출고는 [#282](Issue282.md)·[#283](Issue283.md) 절차를 따른다.

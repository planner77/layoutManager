# #286 로컬 검증 대상 선택과 누락 방지

[구현 이슈 #286](https://github.com/planner77/layoutManager/issues/286) · [상위 #285](https://github.com/planner77/layoutManager/issues/285) · [검토 기준 0.64.2 / 74ce4bc](https://github.com/planner77/layoutManager/commit/74ce4bc89083a342d18d8a00ebaccc73877d74a4) · 2026-12-20

**현재 상태는 설계와 기준선 확인까지다.** 자동 분류 코드에는 아직 반영되지 않았다. 지금 변경을 검증할 때는 아래 수동 지정 절차를 사용한다. #286 구현 인수 후 [#287 배포 CLI](https://github.com/planner77/layoutManager/issues/287)와 [#289 Viewer](https://github.com/planner77/layoutManager/issues/289)는 서로 독립적으로 착수할 수 있다.

## 지금 사용할 절차

프로젝트 루트에서 실행한다. `base`는 작업 시작 직전의 실제 커밋이다. 이미 커밋한 작업은 첫 변경의 부모 SHA를 사용한다. 변경 후의 HEAD를 새 기준으로 잡으면 앞선 커밋이 빠진다. 아래 예시는 Bash용이다. 준비 환경은 [운영 가이드](Operation.md)의 로컬 실행 예시를 따른다.

```bash
# 첫 변경 전에 한 번만 기록한다. 재개할 때는 기록해 둔 SHA를 사용한다.
base=$(git rev-parse HEAD)
```

아래 두 예시 중 실제 변경에 맞는 **한 묶음**을 선택한다. `workflow_route.py --risk`는 검토 등급이며 `verify_local.py --risk`는 검사할 기술 영역이다. 자동 판정이 부족한 현재는 두 값을 모두 지정한다.

**#289에서 Viewer와 목록 상태를 함께 바꿀 때**

```bash
python3 src/scripts/workflow_route.py --base "$base" --risk R2
args=(--issue 289 --base "$base" --profile high-risk --risk scene
      --unit tests/unit/viewer-source.test.ts
      --unit tests/unit/scene-status-controller.test.ts
      --e2e tests/e2e/viewer.spec.ts
      --e2e tests/e2e/upload.spec.ts)
python3 src/scripts/verify_local.py plan "${args[@]}"
```

**#287에서 G7 배포 스크립트를 바꿀 때**

```bash
python3 src/scripts/workflow_route.py --base "$base" --risk R3
args=(--issue 287 --base "$base" --profile high-risk --risk deploy)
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

## 현재 누락과 구현 후 판정표

다음 표는 **각 파일 하나만 변경하고 기술 위험을 따로 주지 않은 경우**다. 현재 열은 격리 Git 저장소에서 실제 CLI의 plan을 실행한 결과다. 목표 열은 구현할 규칙이다. R 등급은 더 높은 사용자 선언이 없을 때의 최소값이다. 필수 검사 개수는 진단용이며 테스트에서는 ID와 인자를 비교한다.

| 변경 경로 | 현재 standard 계획 | 목표 위험과 최소 프로파일 | 목표 필수 검사 묶음 |
|---|---|---|---|
| `src/features/cad-viewer/viewer.tsx` | R1 · 기본 6개 | scene · R2 · high-risk | 기본 + 공통 고위험 + Scene + UI |
| `src/features/cad-list/scene-build-status.tsx` | R1 · 기본 6개 | scene · R2 · high-risk | 기본 + 공통 고위험 + Scene + UI |
| `src/domain/scene-payload.ts` | R1 · 기본 6개와 affected-review | scene · R2 · high-risk | 기본 + 공통 고위험 + Scene |
| `src/scripts/g7-deploy.py` | R1 · 기본 6개 | deploy · R3 · high-risk | 기본 + 공통 고위험 + 배포 |
| `src/scripts/g7-upgrade.py` | R1 · 기본 6개 | deploy · R3 · high-risk | 기본 + 공통 고위험 + 배포 |
| `src/viewers/core/source.ts`, `src/server/scene/scene-repository.ts` 각각 | R2 · standard 거부 | 기존 scene · R2 · high-risk 유지 | 기본 + 공통 고위험 + Scene |
| 일반 표시 전용 `src/features/**` UI | R1 · 기본 6개인 예가 있음 | 다른 위험이 없으면 R1 · standard | 기본 + UI |
| 일반 안내 Markdown만 | docs 사용 가능 | R0 · docs | docs-links, docs-policy-review |

| 묶음 | 필수 ID와 적용 조건 |
|---|---|
| 기본 | `preflight`, `prisma-generate`, `typecheck`, `lint`, `build`, `app-smoke` |
| 공통 고위험 | `g7-policy`, `g7-upgrade-policy`, `oci-negative`, `docker-roles` |
| Scene | `affected-integration`에 `tests/integration/scene-persistence.test.ts` 포함, `scene-browser`, `scene-worker-integration`, `scene-worker-oci`, `scene-http-oci-viewer` |
| UI | `affected-integration`에 명시한 단위·통합 시험 병합, `selected-browser`에 명시한 E2E 반영. 둘 중 하나라도 없으면 필수 `affected-review`에 빠진 옵션을 기록해 인수 차단 |
| 배포 | `affected-browser` 및 공통 고위험의 두 G7 정책 시험을 확인 |

각 ID는 한 번만 계획한다. UI와 Scene이 겹쳐도 일반 Scene 시험만으로 UI 선택을 충족하지 않는다. Viewer 본체는 Scene 복원·저장과 원본 전환을 직접 처리하므로 경로를 명시해 R2로 제안한다. 일반 표시 컴포넌트 전체를 Scene으로 올리지 않는다. DB·인증·Worker·복구 등 추가 위험의 필수 검사와 release 추가 조건은 그대로 합산한다.

## 구현 순서

1. **먼저 실패를 재현한다.** [검증기 시험](../src/tests/test_verify_local.py)과 [라우터 시험](../src/tests/test_workflow_284.py)에 동일 경로 표를 넣는다. 변경 전 기대값과 실제 차이를 경로별로 기록한다. 현재 [위험 정규식](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/src/scripts/verify_local.py#L30-L38)은 scene 뒤 하이픈과 g7- 접두사를 놓친다. [영향 선택](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/src/scripts/verify_local.py#L199-L241)은 features를 생략하고 위험 정규식 일치를 UI 시험 선택 충족으로 오인할 수 있다.
2. **경로 분류를 한 곳에서 계산한다.** [source_state](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/src/scripts/verify_local.py#L78-L116)의 기준 커밋 차이, 작업 트리와 인덱스, 미추적 파일, 이름 변경 양 끝 및 제외 규칙을 유지한다. `verify_local.py`에 경로별 기술 위험 집합, 애플리케이션 여부, UI 시험 필요 여부와 근거를 반환하는 공통 함수를 둔다. 경로 세그먼트 경계로 `scene/`, `scene.`, `scene-*` 및 기존 viewers를 판정한다. 두 G7 스크립트와 Viewer 본체는 정확한 경로로 매핑한다. `scenery` 같은 부분 문자열은 제외한다. 일반 문서는 먼저 분리하고 AGENTS 지침의 예외는 보존한다.
3. **기술 위험과 시험 선택을 독립적으로 합친다.** `infer_risks`는 모든 경로의 위험과 사용자가 추가한 위험을 합치고 기존 하향 금지를 적용한다. `manifest`는 같은 분류로 UI 여부를 판단한다. `src/features/**`의 실행 코드에는 영향 시험을 요구하고 UI 컴포넌트·화면·스타일 및 UI 여부가 불명확한 코드는 양쪽 시험을 요구한다. 확인된 순수 로직만 단위 시험으로 한정한다. 다른 파일의 위험·고정 시험이 누락된 UI 선택을 가리지 않게 한다. 기존 `validate_selected_tests`의 실재 경로·중복·심볼릭 링크 거부를 유지한다.
4. **검토 등급과 증거를 맞춘다.** [workflow_route.risk_of](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/src/scripts/workflow_route.py#L19-L28)는 이미 `infer_risks`를 호출한다. 별도 정규식 복제를 피하고 [workflow_context](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/src/scripts/workflow_context.py#L81-L97)의 낮은 등급·프로파일 거부를 회귀로 고정한다. 호출자가 추가한 기술 위험은 검토 계획에도 해당 R등급으로 신고한다. `plan`과 `run`이 공유하는 manifest에서 각 검사에 결정적 `why`를 부여한다. 실행별 시간·상태는 비교에서 제외한다. [release_local.verify_run](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/src/scripts/release_local.py#L309-L352)의 위험 재추론·선택 경로·필수 명령 재구성 호환성을 확인한다. 기존 증거를 수정하지 않는다.
5. **최종 문서와 결과를 맞춘다.** [#281](Issue281.md), [#284](Issue284.md), [작업 가이드](CodexWorkflow.md), [운영 가이드](Operation.md)의 임시 안내를 실제 동작과 대조한다. 아래 시험을 통과한 뒤에만 이 문서의 상태를 바꾼다. [시험 계획](TestPlan.md), [시험 보고](TestReport.md), [실행 증거](IssueEvidence/286.md), [실패 원장](FailureLedger.md)에 결과를 연결한다. 앱 로직·버전·DB·배포 정책은 변경하지 않는다.

## 로컬 검증 계획

| ID | 검증 방법 | 통과 기준 |
|---|---|---|
| TC-286-01 · AC1 | 위 다섯 경로와 기존 Scene 두 경로를 각각 단독 입력한다. | 목표 R등급과 위험 일치. docs·standard 거부, high-risk에서 필요한 ID·argv 포함. UI는 시험 선택 후 확인 |
| TC-286-02 · AC1 | 일반 UI와 Scene UI 각각 무선택, unit만, e2e만, 양쪽 선택을 시험한다. | 누락 옵션만 affected-review에 기재. 양쪽 선택 시에만 해제. UI와 auth·deploy 혼합도 동일 |
| TC-286-03 · AC2 | 임시 Git에서 커밋 차이·staged·unstaged·미추적·삭제·위험 경로 진입 및 이탈 rename을 만든다. | 실제 source.paths와 기대 집합 일치. 이전 경로 위험 유지. 잘못된 base 거부. 로그·생성물 제외, AGENTS 예외 유지 |
| TC-286-04 · AC2 | UI+Scene+배포에 worker·auth를 추가하고 중복도 입력한다. 순수 문서와 AGENTS 변경은 따로 확인한다. | 위험 합집합·최고 등급 유지, ID 중복 0, docker-roles가 의존 시험보다 먼저 실행. 일반 문서는 앱 시험 0, AGENTS는 workflow-contract 유지 |
| TC-286-05 · AC2 | 라우터 auto·single·review-unavailable와 Task Context 낮은 등급을 시험한다. | R2/R3에 검토자 부재 시 BLOCKED. 수동 하향 무효. R1 일반 표시 UI에 불필요한 독립 검토 추가 없음 |
| TC-286-06 · AC3 | 동일 입력의 plan과 run에서 id·argv·cwd·required·why의 순서 및 선택 경로를 비교한다. 잘못된 경로·중복·링크도 주입한다. | 정상 실행의 계획 항목 일치. 선택 경로 오류 거부. 종료 시 추가되는 환경·소스 오류는 별도 비교. 출고 재검사에서 누락·변조 거절 |
| TC-286-07 · AC3 | 필수 도구 부재·실행 실패·시간 초과, 소스/환경 변경과 보완 후 재실행을 격리 시험한다. | 실패 또는 필수 NOT RUN이면 비영 종료. 소스 변경은 stale, 환경 변경은 환경 검사 실패. 이전 PASS 재사용 금지. 원본 증거 보존 및 재시험 연결 |

### 구현 담당자의 실행 순서

검증기 자체는 R3다. 일반 문서만 바뀐 이번 준비 작업과 분리한다. 완전한 개발용 체크아웃에서 Python 3.12, Node 22.14 이상 23 미만, 잠금 파일의 의존성, Playwright Chromium, Docker Engine·Compose와 독립 검토자를 준비한다. 개발용 DB·CAD·컨테이너와 실행별 출력 경로를 격리한다. PR·GitHub Actions는 사용하지 않는다.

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

`cli-contract`와 `workflow-contract`를 모두 확인한다. 현재는 검증기만 변경하면 전자만 자동 선택될 수 있으므로 두 시험 파일에 실제 회귀를 추가하고, 단독 검증기 변경도 두 계약을 검사하도록 보완한다. `dev-check`는 진단 전용이다. 전체 manifest가 확정된 뒤 `python3 src/scripts/verify_local.py run "${args[@]}" --failure-summary`를 실행한다. 실제 누락·실패를 해결하지 못하면 #286을 열어 둔다.

### 실패 이력과 적용 범위

- [#281 첫 실패와 재시험](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/out/IssueEvidence/281.md#L620-L629)처럼 실패를 덮어쓰지 않고 원인·수정·회귀·실제 재시험을 연결한다. [전환 준비 미완료](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/out/FailureLedger.md#L3526-L3536)와 제품 결함을 분리한다.
- [#218](https://github.com/planner77/layoutManager/blob/74ce4bc89083a342d18d8a00ebaccc73877d74a4/out/FailureLedger.md#L1-L15)의 공유 trace 폴더 충돌, 비루트 Migrator 접근, 패치 개수 고정 실패를 반영한다. 출력 경로를 분리하고 고정 건수보다 필요한 검사와 의존 순서를 확인한다.
- 본 과제의 판정은 로컬에서 재현 가능한 검증 선택·증거 계약에 한정한다. 운영망의 실도면과 GPU 시험을 선행 조건으로 추가하지 않는다. 후속 작업에서 확인된 현장 오류는 비식별 조건으로 재현하여 별도 회귀를 추가한다. 운영 전환과 출고는 [#282](Issue282.md)·[#283](Issue283.md) 절차를 따른다.

# Codex 워크플로 운영 가이드

R0/R1은 root 통합, R2/R3는 root와 독립 QA를 기본 적용한다. 역할별 모델은 클라이언트와 계정에서 실제 확인한 범위로 기록한다. [#284 설계와 AC](Issue284.md), [실행 증거](IssueEvidence/284.md), [#281 검증](Issue281.md), [#282 출고](Issue282.md), [#283 복구](Issue283.md).

## 착수와 검증

[#286 경로별 실행 예시](Issue286.md)에서 자동 위험과 검사 ID를 확인한다. 일반 UI는 R1·standard, Viewer 본체와 Scene은 R2·high-risk, G7 배포와 검증기는 R3·high-risk가 하한이다. 경로에 없는 위험은 검증기의 `--risk`와 라우터의 검토 등급에 각각 반영한다. UI의 `--unit`과 `--e2e`는 직접 선택한다. `PLAN` 이후 독립 검토자의 실제 결과와 같은 소스의 실행 증거를 확인한다.

1. Issue·기준 SHA·변경 경로·필수 AC/TC·이전 실패를 확인한다. 자동 감지와 사용자 위험을 합치고 높은 위험을 적용한다.
2. `npm --prefix src run verify:local -- lookup --query <issue/module/code> --format json`에서 소스·줄·재시험 근거를 찾는다. `--limit`로 일반 결과 수를 조정한다. 강제 항목과 생략 수는 별도다. `verify:local index`는 Git 제외 검색 캐시를 재생성한다. 누락·오래된 캐시는 원본을 읽는다. 필수 결과가 상한을 넘으면 REFINE_QUERY와 종료 2를 반환한다. 조회 범위를 좁혀 원본을 확인한다.
3. Issue별 비공개 Task Context와 아래 모델/검증 프로파일을 결정한다. 예측할 수 있는 명령·집계는 로컬 도구에 맡긴다. 변경된 요구·소스·증거는 다시 결합한다.
4. 반복 개발은 `npm --prefix src run verify:local -- dev-check --issue <n> --base <sha> --check <id> --failure-summary`를 사용한다. 선택 가능 ID는 `verify:local --help`의 `--check`에 표시된다. affected unit/browser에는 `--unit`/`--e2e`를 명시한다. 시작·종료 소스와 격리 설정을 확인하며 로그를 보존한다. 결과의 `acceptance=false`는 최종 검증과 구분한다.
5. 구현을 동결한 뒤 기존 `verify:local plan/run`으로 고정 필수 manifest를 실행한다. 출력의 FAIL/NOT RUN 또는 소스/관측 환경 차이는 차단이다. `run --failure-summary`로 실패 항목·종료·원본 로그 위치를 조회하고, 판정에 필요할 때 원본 로그 일부를 확인한다. SHA·fingerprint·환경·범위가 다른 PASS의 재사용은 금지한다.

## Task Context

`data/workflow-284/`처럼 Git 제외·접근 제한 디렉터리에 파일을 둔다. Issue 본문 SHA256은 현재 GitHub 원본에서 계산한다. 자료 전문이나 예제 밖의 실사용 데이터/인증정보는 포함하지 않는다.

```json
{
  "issue": 284,
  "issue_url": "https://github.com/planner77/layoutManager/issues/284",
  "issue_body_sha256": "<64 lowercase hex>",
  "design": "out/Issue284.md",
  "risk": "R3",
  "risk_reason": "verification and release changes",
  "requirements": ["R5"],
  "non_goals": ["production changes"],
  "cases": [{
    "ac": "AC05",
    "tc": "TC284-05",
    "criteria": "required failures block acceptance",
    "paths": ["src/scripts/verify_local.py"],
    "symbols": ["manifest"],
    "references": ["out/Issue281.md"],
    "regressions": ["TC281-03"]
  }],
  "verification": {"profile": "high-risk", "reason": "gate contract"},
  "changed_paths": ["src/scripts/verify_local.py"],
  "open_items": ["independent review"],
  "handoffs": {"reviewer": {"ac_ids": ["AC05"], "write_paths": [], "deliverable": "findings and evidence"}}
}
```

```bash
umask 077
python3 src/scripts/workflow_context.py seal data/workflow-284/context-input.json --base "$base" > data/workflow-284/context.json
python3 src/scripts/workflow_context.py view data/workflow-284/context.json --issue-digest "$issue_digest" --role reviewer
```

동일 root에 결합한 probe를 새로 시작한다. 역할에게 해당 출력과 완료 조건만 전달하고 전체 대화 fork를 피한다. 파일 소유권은 경로별 한 명이며 읽기와 구현이 충돌할 때 순차 검토를 선택한다. 실제 작업 트리에 필요한 권한은 root가 확인한다.

## #286 검증 도구를 바꿀 때

검증기·출고 계약 시험과 Vitest 설정도 R3이다. 실행 중 스테이징을 바꾸지 않는다. [계획과 실행 대조](Issue286.md)에서 경로와 필수 검사 순서, 각 파일의 실제 통과 기록을 확인한다. 내장 위임을 사용하지 않는 작업은 `--legacy-sequence`로 별도 CLI 계획을 확인하고 아래의 읽기 전용 검토 절차를 적용한다.

## 모델·조건부 모드

root가 단독으로 요구사항과 위험도를 분석한 뒤 [역할별 모델과 추론 강도](AgentModels.md)를 참고해 필요한 역할만 계획한다. 아래 설정 예시는 실제 CLI 기본값과 실행 방법을 설명한다.

- `python3 src/scripts/workflow_route.py --base <sha> --risk R1`로 계획을 출력한다. 기본 `auto`는 감지·신고 위험 중 더 높은 값을 적용한다. R0/R1은 root가 처리하고 R2/R3는 root와 별도 독립 Reviewer를 계획한다. 추가 위임은 명시 요청, 분리 가능한 독립 작업, 반복 실패 진단 또는 복합 위험에 적용하며 필요성·결과·비용을 기록한다.
- `single`은 추가 역할 없는 계획이며, 필수 독립 QA는 증거를 확보할 때까지 인수를 차단한다. `multi`는 명시 요청에 필요한 역할을 계획하며 cap과 독립 기준을 공유한다. `--legacy-sequence`는 이전 순서와 `separate-hard-off-cli`를 선택한다. 이때 root와 각 역할은 내장 위임을 끈 별도 CLI에서 시작한다. 기존 자동화의 `--pilot-owner-approved` 명시 호출은 호환되며 두 옵션 중 하나를 사용한다. Owner 결정의 정본은 실행 증거다.
- root 포함 동시 3명, depth 1, 누적 역할 2회는 독립 세션을 운영하는 root가 적용하는 계획 한도다. 누적은 실제 생성 목록과 대조하고, Owner 추가 승인 시 계획에 1회를 추가한다. 모델이 없으면 계정에서 확인된 Sol 또는 GPT-6.1 Sol 지원 effort를 쓰고 요청·실제 모델과 effort·사유를 기록한다. 필수 QA 불가는 BLOCKED와 NOT RUN으로 보고한다.
- 신뢰된 프로젝트에서 `.codex/config.toml`은 GPT-6.3 Astra medium과 `agents.enabled=true`, `max_depth=1`, `max_concurrent_threads_per_session=2`를 적용한다. 새 세션의 `config/read`로 실제 설정과 프로젝트 신뢰 여부를 확인한다. CLI 버전과 모델 지원은 `codex --version`, `model/list` 및 실행 기록으로 확인한다.
- root가 단독 분석을 마친 후 라우터를 실행한다. 라우터는 계획만 출력한다. `PLAN`과 `builtin`이 함께 나온 경우 root가 직접 내장 도구로 계획된 역할만 호출한다. 선택 역할은 작업을 분리할 수 있을 때 실행하고, Reviewer 자리를 확보해 구현 동결 뒤 호출한다. `no-spawn`은 단독 수행이며 `BLOCKED`이면 호출과 인수를 중단한다. 분석 이전이나 단순히 기능이 켜졌다는 이유로 호출하지 않는다.
- 역할별로 최소 Task Context와 기준 SHA·허용 경로를 지정한다. Reviewer는 구현에 참여하지 않은 새 맥락에서 읽기 전용으로 판정한다. 전체 대화 상속을 피하고 root가 실제 모델·effort·호출 수·깊이·검토 결과를 확인한다. CLI 0.171.0과 0.172.0에서 깊이 1 설정에도 깊이 2가 관측됐다. 하위 역할은 재위임하지 않는다.
- 설정·독립성 확인 불가, 내장 도구 부재 또는 한도 위반 시 내장 호출을 중단한다. 기존 호출도 한도에 합산한다. 별도 CLI에서는 `-c agents.enabled=false`로 위임을 끄고 실제 비활성을 확인한다. 예를 들어 독립 Reviewer는 `codex -m gpt-6.2-sol -c 'model_reasoning_effort="high"' -c agents.enabled=false --sandbox read-only`로 시작한다. 한도나 독립성을 지킬 수 없으면 필수 QA는 BLOCKED로 남긴다.
- `.codex/agents/` 역할은 apps/plugins를 끄고 범위를 지시하는 클라이언트 호환성 자료다. 독립 CLI에서 해당 역할 지시와 모델을 적용할 때도 `-c features.apps=false -c features.plugins=false`를 지정하고 상속된 통합 기능과 권한을 읽어 확인한다. custom role의 샌드박스·승인 정책은 부모에 종속된다. read-only 검토를 강제할 때는 별도 read-only CLI 또는 격리 환경과 최소 connector 자격을 사용한다. 단일 writer·원격 쓰기 금지·누적 cap은 현재 Work/CLI 전체에서 주장할 수 있는 공통 기술 장벽이 아니며, root가 권한·도구·호출 이벤트·diff를 확인한다. subagent에게 spawn·remote write·릴리스·이슈 갱신을 맡기지 않는다.

[OpenAI Codex 모델](https://learn.chatgpt.com/docs/models), [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [설정 정본](https://learn.chatgpt.com/docs/config-file/config-reference), [App-server](https://learn.chatgpt.com/docs/app-server), [AGENTS 로딩](https://learn.chatgpt.com/docs/config-file/agents-md).

## 계측과 비교

`codex exec --json`의 stdout CLI 이벤트와 해당 root/child rollout 파일을 로컬 접근 제한 디렉터리 또는 원래 설치의 세션 폴더에서 읽는다. export에는 thread ID·scope·모델·effort·usage 숫자와 품질 카운터만 남긴다. 비공개 raw CLI 파일의 프롬프트/로그/원문/세션 경로를 복사해 공유하지 않는다.

```json
{
  "issue": "284",
  "run": "comparison-1",
  "workflow": "legacy",
  "attempts": [{
    "events": "/private/cli.jsonl",
    "rollouts": ["/private/root.jsonl", "/private/child.jsonl"],
    "phase": "verification",
    "role": "reviewer",
    "model": "gpt-6.2-sol",
    "effort": "medium",
    "spawn_reason": "qa",
    "wall_seconds": 90.2,
    "test_seconds": 46.8,
    "quality": {"ac_pass": 3, "ac_required": 3, "tc_pass": 5, "tc_required": 5, "verify_runs": 1, "rework": 0, "defects": 0}
  }]
}
```

`python3 src/scripts/workflow_usage.py <private-measurement.json>`을 실행한다. 같은 thread를 resume하면 각 CLI 이벤트 파일을 attempts 항목의 events 배열에 실행 순서대로 넣고 전체 rollout의 누적치를 한 번만 집계한다. 다른 thread에서 재시도한 실행은 별 attempt에 기록한다. 설치 버전의 CLI root 카운트와 rollout의 root 카운트가 일치하는지 확인하고 자식은 per-thread로 한 번씩 합산한다. Cached는 input의 하위값, reasoning은 output의 하위값이다. `null`은 UNKNOWN이다. 자식 rollout, 완료된 turn usage 또는 전체 집계 범위를 확인하지 못하면 총합을 UNKNOWN으로 보존하고 관측 부분만 참고한다. 테스트 시간은 verifier case 시간, 전체 시간은 콜드/웜 상태와 재시도를 밝혀 별도로 기록한다. 토큰에서 구독 크레딧이나 실제 API 금액을 환산하지 않는다.

0.172.0의 native 자식 rollout에 부모 이력이 복제되면 시작 오프셋, 부모 thread, 부모 turn의 일치가 확인된 접두 구간을 제외한다. 잘리거나 맞지 않는 메타데이터는 집계를 거부한다. 원본 CLI·rollout을 보존하고 실제 형식을 확인한 뒤 다시 수집한다.

정식 A/B는 각 이슈 구현 전 base와 원본 요구·AC, 의존성·실행 환경, 동일 모델/effort를 고정한다. #206/#215/#201을 각각 영향 분석으로 분류한다. 동일 feature commit에 함께 들어간 #206/#215는 과제 입력과 채점 기준을 분리한다. 기준 소스를 isolated worktree에서 export해 이후 구현·시험 증거·remote·worktree 간 경로가 없는 별도 격리 작업 공간에 배치한다. legacy와 후보 각각 구현·최종 필수 검증·독립 QA 횟수·재작업·결함을 계측하며 시험 집합과 hard gates를 고정한다. 결과 파일에서 모든 필수 AC/TC가 PASS하고 보안·데이터 무결성·복구 퇴행이 0이어야 한다. R3는 별도 release/dev-check와 독립 QA 불가 음성 사례로 확인한다. 순서를 교차해 반복하고, 모델 변경 비교는 그 다음 별 실험이다. 단일 계획/호환 프로브의 감축량은 전체 구현 절감률로 보고하지 않는다. 30–50% 감소는 가설이며 품질·토큰·시간 결과가 미달이면 원인과 조정 또는 되돌리기를 기록한다.

## 활성화와 되돌리기

승인 범위와 시행 SHA는 [#284 실행 증거](IssueEvidence/284.md)에 기록한다. 작업 하나를 되돌리려면 새 세션에서 라우팅에 `--legacy-sequence`를 지정하고 Manager 설계 → Developer 구현 → 독립 QA → Manager 인수를 수행한다. 프로젝트 전체를 되돌리려면 활성화 변경을 대상으로 별도 revert를 검증한 뒤 root가 #279 절차로 반영한다. 이전 모델 설정이 필요하면 새 CLI에서 명시적으로 선택하고 설정을 다시 읽는다. #281 최종 검증, #282 출고 승인, #283 복구 및 현장 수용을 적용한다.

공통 요청문

> 이슈와 기준 SHA에서 영향·AC/TC·이전 실패를 확인하고 Task Context를 유지하세요. 현재 승인된 역할 정책을 따르고 필수 독립 QA와 exact-source 로컬 게이트를 완료하세요. 비밀 없는 실제 결과와 미실행을 IssueEvidence에 보존하세요. PR과 Actions 없이 진행하며 원격·출고·운영은 해당 승인을 따르세요.

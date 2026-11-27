# Codex 워크플로 운영 가이드

[#284 설계와 AC](Issue284.md), [실행 증거](IssueEvidence/284.md)를 따른다. Owner 활성화 전에는 현행 Manager 설계 → Developer 구현 → 독립 QA → Manager 인수를 적용한다. 역할별 모델은 클라이언트/계정에서 실제 확인한 범위로 기록한다. 코드, DB, release authority의 정본은 각각 기존 모듈과 [#281](Issue281.md), [#282](Issue282.md), [#283](Issue283.md)다.

## 착수와 검증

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

## 후보 모델·조건부 모드

| 역할 | 모델과 effort 후보 | 호출 조건 |
| --- | --- | --- |
| root 기본 통합 | GPT-6.2 Sol medium, 명확한 R0 low | pilot 활성화 후 일반 분석·구현·인수 |
| Explorer | GPT-6 Luna high 또는 Sol low/medium | 독립된 제한 범위 탐색에 이점 |
| Developer | GPT-6.2 Sol medium/high | 분리 가능한 파일 또는 worktree |
| 독립 Reviewer | GPT-6.2 Sol medium/high | 현행 단계 및 pilot R2/R3. 권한·무결성·AC의 실제 증거 확인 |
| Architect | GPT-6.2 Astra high/xhigh | 복합 위험 또는 제한된 수정 2회 후에도 원인 불명 |
| Visual QA | GPT-6.1 Terra medium 또는 Sol | 실제 CAD/UI 화면 이해가 판정에 필요 |

- 승인 후 후보 auto는 기본 단일 root 실행이다. 격리된 R0/R1 변경은 보통 0 spawn, R2/R3는 독립 QA가 필수다. 명시 요청이나 분리가 가능한 독립 작업, 반복 실패 진단에만 위임한다. 선택 위임은 필요성과 예상 결과·비용을 먼저 기록한다.
- 후보 `single`은 새 CLI에서 `-c agents.enabled=false`를 사용한다. 필수 독립 QA가 필요한 경우 별도 독립 세션의 증거를 확보할 때까지 인수를 차단한다. `multi`는 명시 요청에 대해 필요한 역할만 호출하며 cap과 독립 기준은 auto와 같다. 테스트 예시는 실제 R2/R3 인수와 별개다.
- `python3 src/scripts/workflow_route.py --base <sha> --risk R1 --mode auto`는 계획을 출력한다. 실제 Owner 판정 기록 후에만 `--pilot-owner-approved`를 전달한다. 이 플래그는 승인 자체의 증거가 아니다. 상향만 허용하며 root 포함 동시 3명, depth 1, 누적 subagent 2회가 기본이다. 누적 상한은 root가 사용 전 실제 생성 목록과 대조한다. Owner 추가 승인 시 계획에 1회 추가를 표시할 수 있다. 사용 가능 모델이 없으면 계정에서 확인된 Sol 또는 GPT-6.1 Sol 지원 effort로 전환하고 요청/실제 모델·effort·사유를 기록한다. 필수 QA 불가는 BLOCKED와 NOT RUN으로 보고한다.
- 저장소 신뢰와 설정은 사용 환경에서 `codex --version`, `features list`, app-server `config/read`·`model/list`, 새 CLI 최소 실행의 rollout으로 확인한다. `.codex/config.toml`의 동시 2 제한은 0.172.0의 정규화 `agents.max_concurrent_threads_per_session` 값에서도 확인했다. CLI 0.171.0과 0.172.0에서 `agents.max_depth=1`을 설정한 실제 호출에 depth 2가 관측됐다. 역할이 있으면 라우팅 출력의 `separate-hard-off-cli` 방식을 사용한다. root와 각 독립 역할을 `-c agents.enabled=false`인 새 CLI 세션에서 실행하고 관련 Task Context만 전달한다. 검토는 read-only, 구현은 소유한 격리 작업 경로를 사용한다. 기존 승인·독립성 요건은 해당 역할에 유지한다. 계정에서 실제 지원한 모델과 effort를 `-m gpt-6.2-sol -c 'model_reasoning_effort="medium"'`처럼 명시한다. legacy alias 및 deprecated feature는 진단에만 사용한다. 설정 변경 후 새 프로세스로 readback한다. 장기 실행 app-server와 CLI 버전이 다를 수 있으므로 실제 세션에서 다시 확인한다.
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

Owner가 AC별 proof와 실제 비용·품질을 검토한 뒤 R0/R1 역할 통합과 후보 라우팅을 별도로 승인하면 결정 기록과 시행 SHA를 IssueEvidence에 남긴다. 위험 실패·미계측·권한 부족 시 기존 진행과 검증을 적용하고 필요한 독립 검토를 확보한다. Pilot 중단은 새 세션에서 후보 옵션을 제거하고 현행 역할 순서로 돌아간다. 프로젝트 설정 회귀는 검증된 이전 파일을 기준으로 별도 로컬 변경을 검증한다. 도구/문서 롤백은 앱·이미지·실제 데이터를 바꾸지 않는 작업이다. #279 가드와 #282 출고/#283 복구 계약은 계속 적용한다.

공통 요청문

> 이슈와 기준 SHA에서 영향·AC/TC·이전 실패를 확인하고 Task Context를 유지하세요. 현재 승인된 역할 정책을 따르고 필수 독립 QA와 exact-source 로컬 게이트를 완료하세요. 비밀 없는 실제 결과와 미실행을 IssueEvidence에 보존하세요. PR과 Actions 없이 진행하며 원격·출고·운영은 해당 승인을 따르세요.

# #284 Codex 워크플로 설계 및 수용 기준

원문은 [GitHub #284](https://github.com/planner77/layoutManager/issues/284), 실제 실행과 미실행은 [IssueEvidence/284](IssueEvidence/284.md)를 따른다. 기준 소스는 `2aed971b696be4cb1aafa00b623399b7bd8817ec`이다. 초기 checkout에는 다른 버전과 사용자 수정 두 건이 있어 별도 worktree를 사용한다.

## #286 경로 판정과 검토 등급

[선택기 보완안](Issue286.md)은 `workflow_route.risk_of`가 사용하는 #281 위험 추론을 공통 기준으로 유지한다. 일반 UI는 R1과 영향 시험, Scene을 직접 제어하는 두 화면과 payload는 R2, G7 배포 도구는 R3로 계획한다. 검증기 자체의 변경도 R3다. 검토자 부재·낮은 Task Context 등급·프로파일의 차단 조건은 유지한다. 자동 판정이 반영되기 전에는 [작업 가이드](CodexWorkflow.md)의 수동 등급 지정을 사용한다.

## ADR-284 — 계측 후 승인형 전환

검증 CLI와 그 증거에 영향을 주는 이 활성화 작업은 R3로 분류하고 기존 설계·구현·독립 QA·인수 순서를 적용한다. Owner가 비교 판정 후 승인한 기본 라우팅은 R0/R1의 root 통합과 R2/R3의 필수 독립 QA를 적용한다. 작업별 되돌리기는 `--legacy-sequence`, 저장소 전체 되돌리기는 활성화 변경에 대한 별도 검증과 revert를 사용한다. [워크플로 가이드](CodexWorkflow.md), [승인과 실행 증거](IssueEvidence/284.md), [#281 검증](Issue281.md), [#282 출고](Issue282.md), [#283 복구](Issue283.md).

1. 원격 Main과 일치하는 기준 SHA, 기존 문서 해시, CLI/계정·지원 effort를 확인한다. 변경 전 CLI JSONL을 용도 제한 입력으로 실행하고 원본은 로컬 비공개로만 다룬다.
2. 역할/단계별 usage와 품질을 독립 기록한다. per-thread 집계와 root 집계는 중복 합산하지 않는다. Task Context와 실패 조회는 원본 검증이 가능한 캐시로 제공한다.
3. 개발 중 선택적 검사는 수용 영수증과 분리한다. 기존 최종 manifest와 실패/미실행 차단은 계속 적용한다.
4. CLI 설정은 프로젝트 신뢰·설정 layering·실제 모델/effort·호출 이벤트로 검증한다. 라우터는 감지·신고 위험을 결합해 계획을 출력한다. 필수 독립 QA가 불가하면 수용을 차단한다. 설치 CLI에서 관측한 depth 2 호출에 따라, 역할은 독립된 hard-off 세션에서 실행한다.
5. 같은 입력의 작은 프로브와 대표 이슈 A/B를 구분한다. Owner 활성화 이전에 품질 기준과 실제 토큰을 함께 판정한다.

| AC | 검증 항목 |
| --- | --- |
| AC01 | root 예산·하위 AGENTS 합계·로딩 검증, 문서/이력 매핑·anchor/실제 링크 |
| AC02 | CLI 계정 모델 목록 및 최소 실행, 역할 effort, unsupported 음성, config layering/legacy |
| AC03 | auto/single/multi, fail-safe 위험, 독립 검토 차단, caps, 읽기/쓰기 경계 및 실제 spawn evidence |
| AC04 | Task Context source drift·역할 slice, FailureIndex 강제 회귀·stale fallback·정본 보존 |
| AC05 | dev-check 비수용, 최종 manifest, source/env·증거 변조·FAIL/NOT RUN 차단 및 기존 음성 회귀 |
| AC06 | 문서 변경 전 baseline, retry/agent 합산, cached/reasoning 비가산, UNKNOWN, 개인정보 최소화 |
| AC07 | 동일 조건 R0/R1/R2·R3 음성, 품질/토큰/시간 비교 및 관측 한계 |
| AC08 | 운영 가이드·활성화·되돌리기, PR/Actions 0, direct Main과 Owner GO/복구/현장 게이트 유지 |

## 공통 필수 규칙 이전 대조

| 기존 근거 | 현재 진입점 |
| --- | --- |
| 기준 AGENTS Lifecycle #279/#281 및 하단 팀·작업 완료 규칙 | root 정책과 작업 순서, #281 증거 계약 |
| #279 direct Main/PR0/Actions0 및 #229·#231 역사 게이트 | root 원격·출고·복구, Issue282 readback 및 Owner 승인 |
| 기존 G7·#102·#218·#201 권한, 마이그레이션·검증·현장 경계 | root 제품 불변식 및 WorkflowReferences의 변경 조건별 정본 |
| 기존 Location/Current, Source/Viewer, local/S3, 비밀과 데이터 및 Schema 규칙 | root 제품 불변식, Database/Architecture/Requirements |
| AGENTS/README의 이슈·실패·릴리스 기록과 문서 참조표 | 기준 Git blob, IssueEvidence 및 WorkflowReferences의 원래 참조표 |
| 기존 Architecture/Operation/Decisions/TestPlan/TestReport 본문 | 원래 파일 바이트를 편집 없이 색인 아래 유지 |
| FailureLedger/IssueEvidence·SHA/CI/Owner 결과 | 원래 경로 append-only 정책과 기준 Git blob |

원본 SHA256은 AGENTS.md `d00b64e784e8524b00fd9f92289a9a5226b58a8c03ad2405b6ac36a11b80aafb`, README.md `6a6d7a82dfb97850fcf3e7de027c5b7713c4b1b55b999c3d2af2a369934a2ff6`다. 기준 SHA의 원본 조회를 사용하면 기존 anchor와 상대 링크를 보존한다.

# Issue #288 · 로컬 Codex 구현 지시문

아래 블록을 planner77/layoutManager의 로컬 Codex 세션에 전달한다. [구현 설계](Issue288.md)와 [검증 계획](Issue288Verification.md)을 함께 사용한다.

```text
planner77/layoutManager Issue #288을 구현하고 로컬 인수 검증을 완료하라. 계획만 다시 작성하고 끝내지 마라.

1. 최신 원격 main, 지정 remote, 로컬 변경, AGENTS.md와 README, #285·#288 및 #209·#211·#218·#229·#231·#279·#281~#284·#286·#287을 확인하라. 사용자 변경을 보존하고 깨끗한 작업공간의 최초 기준 SHA를 고정하라. out/WorkflowReferences.md, out/Issue288.md, out/Issue288Verification.md, out/Issue288Operator.md, out/IssueEvidence/288.md와 실패 원장의 LM288-SELECT-01 및 연관 회귀를 읽어라. 설계 기준 879dd247 이후 차이를 확인하고 영향 경로·AC/TC·설계 변경을 먼저 기록하라. 0.64.5 출고 소스와 후속 문서 커밋은 서로 다르다.

2. 단일 root로 분석한다. R3 및 high-risk 이상을 적용한다. #284 라우터 계획과 독립성 조건을 지키고 구현 동결 후 독립 Reviewer가 실제 코드·시험·증거를 검토하게 하라. 필수 독립 QA 불가 시 인수를 보류한다.

3. WP5의 경로 누락 시험부터 작성한다. offline_bundle.py 단독 변경과 모듈·시험·실행기 각각의 단독 변경이 #286에서 배포 위험으로 선택되게 하라. 고정 명령의 offline-bundle-contract, offline-bundle-docker, g7-compose, release-local-contract 및 필요한 복구·Worker 검사가 누락되지 않도록 등록하라. 검증기 자체와 #282 재검산의 회귀도 확인하라.

4. WP1~4를 구현하라. 개발망 TEST/RELEASE 생성, 외부 승인본과 세 역할 OCI 원본 대조, 읽기 전용 사전점검, 계획 ID를 받은 명시적 반입, 부분 실패의 읽기 전용 재확인, G7 배포 계획 연결을 분리하라. 먼저 격리 Docker에서 태그 없는 반입과 로컬 실행 참조의 G7 호환성을 실증하라. 원격 top/index·manifest·config·실제 ID를 역할별로 연결하라. 기존 #287 온라인 검사를 약화시키지 마라. 승인 근거 없는 RepoDigests 누락, 충돌·이전 버전 혼합·변조·경로 이탈·불명 writer는 차단한다. 실제 출고 자료가 없으면 운영용 생성은 차단하고 합성 시험을 계속하라.

5. out/Issue288Verification.md의 TC-288-01~12를 실행하라. 독립된 무망 수신 daemon과 합성 볼륨에서 정상·음성·부분 실패·새 볼륨 복원·업그레이드·후속 기동을 확인한다. 운영 데이터와 기존 참조는 보존한다. 개발 중 집중 시험과 최종 증거를 구분하라. 최초 base로 workflow_route.py와 verify_local.py plan 및 run --failure-summary를 실행하라. high-risk에 deploy, oci, worker, recovery, db, auth, scene를 포함한다. 변경에 따른 추가 위험과 시험을 빠뜨리지 마라. 계획 및 실행의 명령·순서·선정 사유·시험별 결과·환경·경로·fingerprint·로그 해시와 stale=false를 검증하라. 누락, 필수 FAIL/SKIP/NOT RUN, 오래된 결과는 원장에 기록하고 원인을 고쳐 같은 최초 base로 재시험하라.

6. 실제 CLI help, 오류 코드, 호스트 의존성, 설정 예시와 오프라인 운영·복구 순서를 확인해 README 및 관련 설계·운영·호환성·TestPlan·TestReport·ChangeLog를 갱신하라. out/IssueEvidence/288.md에 실행별 근거와 독립 QA 결과를 추가하고 비공개 JSON·로그를 보존하라. 원장과 실패·수정·재검증을 연결하라. 호스트 도구만 바뀌면 앱 버전을 유지한다.

7. 모든 필수 검증과 QA가 통과하면 AGENTS.md에 따라 변경 범위를 검토하고 커밋하라. 실제 Actions 전역 비활성과 main·태그 보호, 최신 원격 일치를 재확인한 뒤 비강제 direct main 반영과 정확 SHA 재조회를 수행하라. 준비 문서에 한정한 예외 승인은 구현에 적용하지 마라. PR·GitHub Actions·강제 push, GHCR 게시·latest·태그 변경, 실제 운영 반입·배포·서비스 조작·이슈 자동 종료를 하지 마라.

8. AC별 결과, 실행 ID와 필수 통과/실패/미실행, 독립 QA, 변경 파일, 실제 사용 명령과 운영자 후속 조치, commit 및 원격 상태, #285 잔여 조건을 보고하라. 정식 반입 실증이 없으면 그 한계를 명시하라.
```

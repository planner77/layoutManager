# CAD Layout Manager 개발 규칙

DXF/DWG 도면 등록·검색·버전과 Viewer를 관리한다. 앱·설정·테스트·migration은 `src/`, 문서는 `out/`, 런타임과 비공개 증거는 Git 제외 `data/`에 둔다. 앱 버전의 정본은 `src/package.json`이다.

## 정책과 작업 순서

1. [README](README.md)에서 현재 소스와 운영 경계를 확인한다. 기존 변경을 보존하고 status·브랜치·지정 remote·로그·버전을 비밀 없이 확인한다. 기준 SHA와 변경 영향 범위를 고정한다. 필요한 이력은 `rg`·한정 범위로 읽는다.
2. GitHub Issue, 적용 ADR, 요구·AC·TC, 영향 경로, 이전 실패/회귀를 확인한다. [Issue281](out/Issue281.md)과 [실패 원장](out/FailureLedger.md), 해당 `out/IssueEvidence/<번호>.md`를 검색한다. 범위·설계·필수 회귀와 검증 프로파일을 먼저 기록한다. 충돌·위험 불명확 시 상위 위험과 강한 게이트를 적용하고 중요한 구조/업무 경계·데이터 손실·별도 승인 사항은 Owner 결정을 확인한다.
3. **단일 에이전트 우선.** root가 혼자 요구사항·인수 조건·영향 경로·실패 이력과 [#284 위험도](out/CodexWorkflow.md)를 분석한 후에만 서브 에이전트 필요성을 판단한다. **R0/R1**은 root 단독 수행이 기본이고 **R2/R3**는 구현 동결 후 독립 QA가 필수다. 선택 역할은 독립 검토, 수정 경로가 분리된 병렬 구현, 전문 판정 또는 대량 탐색의 이득이 분담 비용보다 클 때만 추가한다. 호출 전 사유·범위·산출물을 기록하고 필요한 맥락만 전달한다. [역할·모델·추론 강도](out/AgentModels.md)를 참고하고 재위임과 동일 파일 동시 수정을 금지한다. 필수 독립 QA가 불가하면 인수를 차단한다. 내장 멀티 에이전트는 활성화하되 root만 분석 후 라우터 계획에 따라 필요한 역할을 직접 호출한다. `no-spawn` 또는 `BLOCKED`이면 호출하지 않는다. 동시 추가 2명·누적 2회·깊이 1을 지키고, 누적 1회 추가는 Owner 승인 시에만 허용한다. 위임 제한이나 독립성이 확인되지 않으면 내장 호출을 중지하고 운영 가이드의 별도 CLI 절차를 따른다. 이전 역할 순서는 `--legacy-sequence`로 선택한다. root가 범위·최종 통합·commit/push를 책임지고, 대행 시 실제 주체·모델·effort·사유를 기록한다.
4. 영향 있는 로컬 필수 manifest를 [verify:local](out/Issue281.md)로 실행한다. 문서는 docs와 정책 검토, 코드는 standard 이상과 typecheck·lint·관련 자동시험·build·필요 E2E와 smoke, DB·인증·권한·Scene/Worker·스토리지·복구·출고는 high-risk/release와 격리·음성·업그레이드/복원 시험을 적용한다. 개발 중 집중 검사는 진단용이다. 필수 FAIL/NOT RUN 또는 오래되거나 다른 SHA/fingerprint/환경의 결과는 인수를 차단한다. 비치명 Known Issue는 영향·복구·후속 Issue를 기록한 명시 Owner 예외 범위에서 판정한다.
5. 정확한 source·환경·명령·AC/TC·PASS/FAIL/SKIP/NOT RUN·log locator를 기존 IssueEvidence/JSON에 append한다. 원인·보완·회귀·재시험을 기존 실패 ID에 연결한다. 원본을 수정하거나 미실행을 PASS로 기록하지 않는다. 자동 증거와 사람/에이전트 판정, 공식 지원과 직접 실증을 구분한다.
6. 관련 설계 정본/README, 필요한 ChangeLog와 테스트 추적을 갱신한다. status·diff·staged diff와 비밀·런타임·산출물 제외를 검토하고 검증된 범위를 Conventional Commit으로 기록한다. 작성자 설정은 기존 설정을 사용한다. 앱 기능 추가는 MINOR, 호환 수정은 PATCH, 근본 변경은 Owner와 협의한다.
7. 완료 보고에 변경·문제·독립 검토·실제 시험과 미실행·잔여 AC·commit/push·버전·출고/복구 상태를 기록한다. 같은 SHA·환경·검증 범위에서만 증거를 참조한다. 미충족 필수 게이트나 AC가 있으면 이슈를 열어 둔다.

정책 우선순위는 최신 Owner 결정, 이 문서의 공통 안전 규칙, 변경 영역 정본의 구체 계약, 해당 Issue의 승인된 설계·AC 순서다. 예전 PR/CI·출고·운영 명령과 결과는 역사 자료다. [변경 영역별 필수 참조](out/WorkflowReferences.md)에서 세부 진입점을 확인한다.

## 로컬 검증·원격·출고·복구

- [#279](https://github.com/planner77/layoutManager/issues/279)는 모든 작업에서 **PR 0, GitHub Actions 0**을 적용한다. 읽기 전용으로 확인된 지정 remote와 정확한 소스만 사용한다. root가 fetch 후 실제 Actions 비활성·Main의 PR/required-check 제거 및 deletion/non-fast-forward 보호를 readback하고, 확인 시 비강제 direct Main push와 정확 SHA readback을 수행한다. Force push·보호 우회·history rewrite·무단 commit/branch/tag 삭제를 금지한다.
- [#282](out/Issue282.md) 출고는 clean exact source/remote Main·전용 release manifest, 검증된 [#283](out/Issue283.md) 복구점·기존/후보 호환, 정확 버전·SHA·App/Migrator/CPU Worker 세 digest를 결합한 실제 Owner GO를 요구한다. Candidate/final 각 단계의 세 digest·OCI provenance·불변 baseline을 원격으로 확인한다. 부분 성공·불확실 응답·중복 ref는 STOP과 읽기 전용 조정으로 처리한다. 자동 재시도·기존 tag/이미지 덮어쓰기 금지. GHCR App latest는 [출고별 Owner 결정](out/Issue282.md)을 따른다. 0.64.4의 출고 전 기준은 0.64.3 App digest다. 정식 게시 확인과 해당 이동 승인이 있어야 기준을 갱신한다. 과거 #229 자동 경로 HOLD와 #231 태그 보호를 우회하지 않는다.
- 운영 배포·현장 수용은 별도 승인과 실제 증거가 필요하다. 이관/배포 전 SQLite와 CAD·Scene·G7·설정·이미지의 동일 시점 복구점을 검증하고 격리된 새 volume에 복원한다. DB/FK·schema·파일 hash·실행·호환 결과를 검증한다. 알려지지 않은 writer·부분 실패·증거 불일치에서 멈춘다. Git revert, OCI digest rollback, 데이터 복원은 다른 절차다. 운영 데이터/설정 삭제·덮어쓰기·down migration이나 다운그레이드로 데이터가 손실되는 결정은 별도 Owner 승인 사항이다.
- `.env`, `remote_repo_url`·`remote_repo_token`, credential URL/header, 앱/서버 인증값, 실제 DB·CAD·Scene·개인정보·백업/키는 응답·로그·코드·Git에 노출하지 않는다. 앱과 빌드에 Git 비밀을 넘기지 않는다. 테스트는 소유한 격리 자원에서 수행한다. 배포 구성은 `src/Dockerfile`, `src/docker-compose.yml`과 운영 정본을 따른다. Root build context의 `.dockerignore`와 SQLite 단일 writer/replica 경계를 유지한다.

## 제품 불변식과 변경 영역

- Location은 사업부→제품→사업장/법인→동→층 ID chain이며 각 단계 부모 ID+이름 Unique, CadLocation ID는 최종 층을 식별한다. Location별 Current 최대 하나, 교체 트랜잭션 및 교차 Location Version 참조의 DB 차단을 유지한다. [Database](out/Database.md)는 DB schema 단일 정본이다.
- 파일 조회는 Version ID, 업무 규칙·파일 I/O는 서버 계층을 사용한다. S3 설정은 서버 변수에 두고 기존 locator별 local/S3로 조회한다. 기존 원본 자동 이동 금지. 원격 PUT은 DB transaction 전, 응답 불확실만으로 원본 삭제 금지.
- DXF는 dxf-viewer 또는 three-dxf-viewer, DWG는 libredwg-web Adapter를 사용한다. Manager/Adapter와 browser-only 로딩 경계 및 DWG parse/render 구분을 유지한다. DWG→DXF 경유·지원 범위를 벗어난 CAD 원본 편집을 금지한다. 외부 패키지 수정 전에 Wrapper와 영향 분석을 우선한다. [Architecture](out/Architecture.md), ADR-004와 해당 Issue 적용.
- Viewer 변경은 도면/보기/작업 그룹·실행 항목, Renderer/Role/G7·Drawer·Canvas 수명주기·접근성·예외 근거를 Issue에 남긴다. ADR-127, FR-MENU-EXT와 [ViewerPanelPolicy](out/ViewerPanelPolicy.md)를 적용한다. Scene/Worker는 [#218 GO 경계](out/Issue218LeanPolicy.md), 통합 트리의 actor/Version/SHA 및 cache 무효화는 [#201](out/Issue201.md)을 따른다.
- 인증·권한·쓰기·감사 또는 마이그레이션 경로를 수정하기 전에 [#102 Owner 업무 정책](out/Issue102.md)과 [G7 운영 Runbook](src/deploy/g7-runtime/README.md)을 확인한다. 승인된 익명 CAD 읽기와 보호 API 경계, 서버 Actor/담당 Site·업무 권한·CSRF 및 삭제 확인의 실제 강제, Audit와 G7 서명·호환 게이트를 유지한다.
- 기능 변경은 [Requirements](out/Requirements.md), 구조 변경은 [Architecture](out/Architecture.md), 결정 변경은 [Decisions](out/Decisions.md)를 읽는다. 작업 전 [TestPlan](out/TestPlan.md), 완료/출고 전 [TestReport](out/TestReport.md)의 관련 절을 읽는다. 실행 환경은 [Operation](out/Operation.md), 버전/릴리스는 [ChangeLog](out/ChangeLog.md)와 정합성을 검증한다.

## 기록 보존

구 AGENTS의 원본과 anchor는 [기준 SHA의 AGENTS.md](https://github.com/planner77/layoutManager/blob/2aed971b696be4cb1aafa00b623399b7bd8817ec/AGENTS.md) 또는 같은 Git blob에서 읽는다. 이슈별 진행·출고·실패 이력을 이 파일에 누적하지 않는다. 변경 분야의 설계·실행·증거 정본으로 연결한다. 문서/정책 변경은 [워크플로 계약](out/Issue284.md)의 문서 크기·유효 로딩·참조 계약을 검사한다.

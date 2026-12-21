# 변경 영역별 설계·확인 문서

[AGENTS.md](../AGENTS.md)의 작업 경로별 참조표다. 해당 조건의 정본과 AC/TC를 검색해 읽는다. 본문에 남은 과거 PR/CI 실행 절차는 #279 전환 전 기록이다. 현재 규칙 충돌 시 [Issue281](Issue281.md), [Issue282](Issue282.md), [Issue283](Issue283.md)의 실행 계약 및 해당 영역의 후속 승인 ADR을 적용한다.

- #288 오프라인 반입 변경은 [구현 설계](Issue288.md), [운영자 절차](Issue288Operator.md), [AC·TC와 검증기 변경](Issue288Verification.md), [Codex 지시문](Issue288Codex.md), [준비 증거](IssueEvidence/288.md)를 함께 확인한다. 0.64.5의 실제 운영과 구분한다.

- Worker와 Scene 기능 활성화 범위는 [Issue218LeanPolicy](Issue218LeanPolicy.md)에서 GO-DEV와 GO-PILOT을 확인한다. Adapter fidelity, A2 parity, 장애·격리는 [Issue218](Issue218.md)에서 F01–F05, S01–S06, FX01–FX08 및 관련 실제 시험을 확인한다.
- #201 분류 트리의 권한 상실·session generation·actor/Version/SHA·마이그레이션·시험 선택 결합은 [Issue201](Issue201.md)의 ADR-T201-09~23과 TC를 적용한다.
- 운영 8300 접속과 기존 출력 digest·현장 제한은 [Operation](Operation.md)의 최신 실제 배포 기록으로 확인한다.
- [Workflow #284](Issue284.md)는 제안 및 로컬 시험 계약이다. [워크플로 실행 가이드](CodexWorkflow.md)에서 계측, 후보 라우팅, 활성화와 되돌리기를 확인한다.

## 상세 문서와 필수 참조 시점

| 문서 | 목적 | 반드시 참조하는 상황 |
| --- | --- | --- |
| [Issue218Sandbox](Issue218Sandbox.md) | Chromium 격리·Node DXF Parser 공식 근거와 실제 재현 실험 | #218 sandbox/profile/Node 대안·GO 검토 전 |
| [Issue201](Issue201.md) | 외곽선·구역 단일 트리와 Version별 분류 요구·ADR·AC·TC | 통합 트리·폴더/소속·권한 폐기·Tree migration 변경 또는 #201 인수·출고 전 |
| [Issue196](Issue196.md) | 의미론적 구역 ADR·API·Snap·Geometry·계층·권한·AC | 구역 생성/수정, Version mapping, Reset, 카테고리 또는 구역 UI 변경 전 |
| [Requirements](Requirements.md) | 상세 기능/비기능 요구사항, 범위 | 기능 추가·수정·삭제 전 |
| [Architecture](Architecture.md) | 구조와 Component 책임 | 구조 변경, 신규 Module, Viewer 변경 시 |
| [ViewerPanelPolicy](ViewerPanelPolicy.md) | #138 Viewer 조회·작업 보조 창의 공통 drag/Drawer·위치 복원·Canvas 입력 경계·반응형·수명주기 지침 | Viewer 내 검색·목록·트리·편집·도구 창의 요구사항 등록, 설계/구현, 코드 리뷰/수용 시험 시 (예외 사유도 기록) |
| [Database](Database.md) | Schema 및 변경 이력 | Table/Column/Index/Constraint 변경 전후 |
| [TestPlan](TestPlan.md) | Unit, Acceptance Criteria, Test Case | 구현 Unit 시작 전 |
| [TestReport](TestReport.md) | 실제 테스트 및 Viewer 평가 | Unit 완료 및 Release 전 |
| [Operation](Operation.md) | 설정·Build·실행·장애 대응 | 환경 또는 실행 방법 변경 시 |
| [G7 Runtime Runbook](../src/deploy/g7-runtime/README.md) | 서명된 운영 Gate, 격리·승인 Migration, 동일 Snapshot Restore와 HOLD 복구 | Runtime/Auth/CAD 권한 연결, Migration·Restore·Rollback 구현·시험·운영 전환 검토 시 |
| [Decisions](Decisions.md) | 주요 판단, 승인 상태, Trade-off | 중요한 선택 또는 기존 결정 변경 시 |
| [ChangeLog](ChangeLog.md) | 버전별 변경사항 | Version 변경 또는 Release 시 |
| [Issue8](Issue8.md) | GitHub #8 요구사항·구현·CI 수용 근거 | Issue #8 변경 추적 또는 유사 목록 필터 변경 시 |
| [Issue93](Issue93.md) | 기본 Current·전체 버전 검색 토글 및 목록/API URL 분리 | 도면 목록 검색·버전 필터·페이지네이션 변경 시 |
| [Issue9](Issue9.md) | GitHub #9 전역 로딩 요구사항·구현·CI·릴리스 근거 | 전역 로딩, 중복 요청 방지 또는 비동기 입력 차단 변경 시 |
| [Issue10](Issue10.md) | GitHub #10 전체 화면 요구사항·설계·CI 근거 | Viewer 전체 화면, ESC/종료, 컨테이너 resize 또는 view state 보존 변경 시 |
| [Issue38](Issue38.md) | Viewer 앱형 메뉴·도킹 셸/ESC 상태·후속 U2/U3/U6 계약 | Viewer shell·도킹·메뉴·검색/선택 ESC 변경 시 |
| [Issue39](Issue39.md) | Viewer 메뉴와 레이어 패널 표시 상태 독립/접근성·포커스·회귀 근거 | 레이어 메뉴·도크 접기/Renderer·fullscreen 레이어 UX 변경 시 |
| [Issue51](Issue51.md) | 원본/생성 객체 통합 선택·편집 가능 판정·트리/Canvas 동일 선택 집합 | 객체 선택·편집 권한/Geometry·Overlay·선택 모드 변경 시 |
| [Issue52](Issue52.md) | 브라우저 GeneratedDocument·Command/Undo·Redo·이력 메모리 및 보안 범위 | 생성 개체 변형·Undo/Redo·Tree/Scene/JSON 투영·#53~#56 변경 시 |
| [Issue42](Issue42.md) | U5 업무 타입 지정·이름 및 schemaVersion 2 JSON 계약·#65 보안 승인 경계 | Viewer 타입 선택·외곽선 임시 확정·JSON/Tree 연계 변경 시 |
| [Issue40](Issue40.md) | U3 외곽선 ON/OFF·Worker 취소·임시 확정/JSON 보존 정책 및 AC 추적 | 외곽선 메뉴·객체 선택·취소·임시 Overlay/Renderer·ESC 변경 시 |
| [FailureLedger](FailureLedger.md) | Issue별 실패 정본의 공통 검색 인덱스와 역사적 실패 기록 | Issue 착수·실패·재시험·회귀 선택 시 |
| [Issues215-206](Issues215-206.md) | 로그인 상태 표시·Three DXF Canvas 배경색 요구/설계/AC | 공통 Header/세션 표시·Viewer 배경/Material/export 변경·인수 전 |
| [Issue287](Issue287.md) | CPU Worker 역할·배포 계획과 writer 차단 | G7 host CLI/Worker 배포·#288 반입 준비 전; [운영자 안내](Issue287Operator.md) |
| [Issue286](Issue286.md) | 경로별 자동 위험과 영향 시험 선택 | 검증기 변경 및 UI·Scene·G7 검증 전 |
| [Issue281](Issue281.md) | 로컬 검증 CLI·프로파일·위험별 중단·증거 계약 | 신규 Issue 구현·로컬 검증·출고 판정 전 |
| [Issue283](Issue283.md) | 로컬 복구점·암호화·격리 복원·호환성·실제 운영 증거 경계 | 백업/복원 CLI·volume snapshot·복구 인수 전 |
| [Issue282](Issue282.md) | 로컬 3-role 출고·증거·정확 digest 승인·부분 게시 중단 | 수동 릴리스 CLI·GHCR 준비·게시 판정 전 |
| [IssueEvidence](IssueEvidence/281.md) | Issue별 append-only 시험·실패·미실행 증거 (281 예시) | 해당 Issue 결과 기록·회귀 재사용 전 |
| [Issue25](Issue25.md) | 기본 immersive 진입, native 수동 선택, 복귀·툴바·회귀 수용 | Viewer 전체 화면 기본 진입/링크/포커스/레이어·검색 변경 시 |
| [Release 0.20.0](Release-0.20.0.md) | 0.20.0 병합·태그·GHCR 게시 근거 | 0.20.0 릴리스 확인 및 운영 이미지 식별 시 |
| [Release 0.21.0](Release-0.21.0.md) | 0.21.0 병합·태그·GHCR 게시 근거 | 0.21.0 릴리스 확인 및 운영 이미지 식별 시 |
| [Issue105](Issue105.md) | G3 격리 로그인·초기 변경·세션 수명/회수·Actor·Cookie AC/TC | 로그인/암호 변경·Session/Actor 구현·G3 검증 및 G4/G6 인계 시 |
| [Issue104](Issue104.md) | 최초 관리자·Secret·복구·격리 CLI/TC/운영 OFF | G2~G7 관리자 정책·복구 검토 시 |
| [Issue103](Issue103.md) | G1 User/Session/Role·Site·SpecialGrant/Audit/RecoveryNonce 격리 SQL·Prisma 계약 및 원자성·복구 시험 | Auth DB/세션/권한/복구·백업 검토 및 #102 G0→G7 선행 조건 확인 시 |
| [Issue107](Issue107.md) | G5 PROD Nginx/DEV 직결 격리 Preview, 테스트·실 LAN 인계 | Proxy/접속 경로·정상 Viewer/API/Upload/Health 검증, 운영 환경 변경 경계 |
| [Issue108](Issue108.md) | G6 사내 PC 2대/Nginx·DEV 및 인증 업무 E2E·동일 시점 SQLite/CAD/S3 백업·격리 Migration·실 Restore·Rollback 수용, 오프라인 EV 증거 검사와 운영 OFF 범위 | G6 테스트 설계·실행·증거 판정, LAN/Viewer/기존 CAD 호환, DB/CAD/S3 복구·현장 QA, G7 #109 운영 Go/No-Go 선행 수용 확인 시 |
| [Issue109](Issue109.md) | G7 운영 Auth·CAD 쓰기 단계별 활성화, 이중 승인 게이트/Owner Go/No-Go, 동일시점 DB·CAD·S3 백업·실복구·롤백 및 운영 NO-GO 계약 | 인증/인가·기존 CAD 쓰기 권한 전환, 정식 Prisma migration, 운영 Nginx/Compose/배포, 승인 증거 확인, 장애 중단·롤백 계획·수행 전 **반드시** 참조 |
| [S3-4-B1 Runbook](../src/deploy/g7-s3/S3-4-B.md) | #109 G7 격리 복원본의 UID/0700·0600·SQLite 메모리 복제/Version·Current/FK·CAD/S3-export SHA 검증, Snapshot 한계·B2 실제 OCI/복구/롤백 승인 경계 | S3-4-B1/B2 복제본 검사·실복구 계획·Snapshot/Schema/rollback 검토, 구현·리뷰·회귀 테스트·운영 Go/No-Go 전 반드시 참조 |
| [S3-4-B2 Runbook](../src/deploy/g7-s3/S3-4-B2.md) | #142 OCI 4개 App/Migrator/rollback raw bytes SHA·Source/Schema/Role 검증의 비인가 경계, 실제 Registry/동일 Snapshot/7 Migration/restore/rollback 후속 게이트 | S3-4-B2-1~B2-5 OCI 검증·복구 설계/코드/리뷰/테스트 및 S3-4-C 신뢰 바인딩·Owner GO 이전 반드시 참조 |
| [S3-4-B2-2 Runbook](../src/deploy/g7-s3/S3-4-B2-2.md) | #142 단일 Snapshot writer barrier 주장 패킷의 순수 시간·Source Epoch·Version/Current·Local CAD/버전 S3 인벤토리 검사와 실제 현장 증거/신뢰 한계 | B2-2A~B2-5 기획·구현·리뷰/테스트, 현장 freeze·온라인 백업·복구/승인 판단 전 반드시 참조 |
| [S3-4-B2-2B Runbook](../src/deploy/g7-s3/S3-4-B2-2B.md) | #142 합성 격리 SQLite/CAD/S3 Buffer byte·FK·Version/Current·SNAP/Source 한계 및 현장 승인 게이트 | B2-2B 코드·리뷰/테스트, 실제 현장 Writer/Backup/Restore 승인 설계와 S3-4-C/Owner GO 전 반드시 참조 |
| [S3-4-B2-3 Runbook](../src/deploy/g7-s3/S3-4-B2-3.md) | #142 기존 CAD 6+격리 Auth 후보 1개의 일회용 Prisma History/합성 CAD 보존·Audit append-only 장애주입 검증, 실 Source 한계 | S3-4-B2-3 구현/테스트/리뷰, 실제 Site Clone/Restore 및 B2-4/B2-5 Owner 승인 검토 시 필수 참조 |
| [S3-4-B2-4 Runbook](../src/deploy/g7-s3/S3-4-B2-4.md) | #142 합성 동일 SNAP의 Source→G7 후보→Rollback SQLite/Local CAD/S3 Export Byte, 4 OCI Role 로컬 계약, 장애 주입·실 복원 NO-GO | B2-4 구현/테스트·B2-5 현장 증거 인수·Owner 실제 Restoring 승인 검토 시 필수 참조 |
| [S3-4-B2-5 Runbook](../src/deploy/g7-s3/S3-4-B2-5.md) | #142 합성 readiness/EV·QA·SNAP 17항목/OCI 4 Role·Source Epoch·CR ID 참조 대조, 실 현장 증명 불가·Owner NO-GO | B2-5 구현·리뷰·Unit/CI, 사내 QA/Source Snapshot 증거 검토 및 S3-4-C/S3-5 승인 판단 전 반드시 참조 |
| [S3-4-C Runbook](../src/deploy/g7-s3/S3-4-C.md) | #151 현장 반입만·원본 증거 반출 금지·Owner Managed QA/내부 receipt SHA+Ed25519 2-key 검증 및 현장 NO-GO, 독립 Trust Anchor/Source 진위 검증은 별도 | S3-4-C0 설계·Unit·PR 리뷰, 현장 실제 B2 증거 수용·서명·S3-5 릴리스별 Owner GO 검토 전 반드시 참조 |
| [S3-5 Runbook](../src/deploy/g7-s3/S3-5.md) | #154 Owner Managed 현장 수용 보고 후 S3-5 릴리스별 GO/NO-GO *오프라인* 서명·C0 영수증/Release Scope·24h Window 검사 및 운영 NO-GO | S3-5-R0 설계/Unit/PR 리뷰와 #153 실제 운영 릴리스별 Owner GO/롤백/컷오버 승인 전 반드시 참조 |
| [Issue31](Issue31.md) | DXF 다중 선택·볼록/정밀 외곽선·실험 상태·P4 권한 보류 | Viewer 선택·외곽선/Worker/JSON 변경 시 |
| [Issue26](Issue26.md) | DXF TEXT/MTEXT 색인·world 좌표 focus·검색 범위/검증 | Viewer 검색·Pan/Zoom·Worker·BLOCK/INSERT·DWG 텍스트 지원 검토 시 |
| [Issue66](Issue66.md) | Migrator 최소 의존성·크기 측정/OCI manifest·복구 계약 | Docker migrator/CI/GHCR 및 버전·패키징 변경 시 |
| [Issue28](Issue28.md) | 운영 이미지 경량화·Migration 분리·측정/롤백 | Dockerfile, Standalone, Compose, GHCR 변경 시 |
| [Issue24](Issue24.md) | 기준정보 계층·이관·층별 Current 요구/설계/AC | 기준정보·계층 등록·제품 조회·legacy 이관 변경 시 |
| [Issue102](Issue102.md) | G0 내부 LAN PROD Nginx/DEV App 직접 접속, Owner 경량 보안 범위·잔여 위험 수용·G0~G7 운영 게이트 | 운영/개발 배포 경로·Nginx/직접 포트, 인증·Site/Version 권한·기존 CAD API 전환, 위험 범위·운영 Go/No-Go/수용 기준 변경 시 |
| [Issue76](Issue76.md) | GitHub Squash 기본 메시지 관리자 설정·CI 진단·Main 실행명 확인 | 저장소 설정·PR/Main CI run-name 변경 시 |
| [Issues124-126-127](Issues124-126-127.md) | 목록 고정/밀도·DXF fallback·Viewer 그룹 메뉴/Drawer 설계와 AC | 목록/Viewer UI·복구·새 릴리스 검증 시 |
| [Issues88-90](Issues88-90.md) | M6 영속 Memo 공유 링크, M7 G7 Scope·DB 검색 및 Current 정책·수용 범위 | Viewer Memo/전역 검색·Source 변경·권한·메뉴·배포 검토 시 |
| [Epics81-160](Epics81-160.md) | #81 Memo × #160 Scene 중복 ID·Reset Snapshot, 회귀·현장 S7 경계 | Memo/Scene/초기화/Owner 통합 변경 시 |
| [README](../README.md) | 사용자/개발자 프로젝트 안내 | 기능·구조·설정·실행방법 변경 시 |

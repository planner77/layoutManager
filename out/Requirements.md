## FR-288 · 오프라인 반입 요구사항 · 구현 예정

동일한 출고의 App·Migrator·CPU Worker와 도구를 외부 승인본에 대조하고, 네트워크 없이 사전점검과 명시적 반입을 분리한다. 기존 참조·데이터를 보존하고 오류의 단계와 역할을 표시한다. [AC288-01~06 및 TC-288-01~12](Issue288Verification.md) · [운영자 조치](Issue288Operator.md)

## FR-287 · 배포 Writer와 변경 승인

[AC287-01~06](Issue287.md)을 따른다. App·Migrator·CPU Worker의 설치 및 목표 역할과 승인 digest, 실제 마운트·세대를 대조하고 불명확한 연결과 실행 중 Writer가 있으면 변경 전에 차단한다. 승인 후 재검사와 복구 HOLD를 유지하며 Worker 기동은 운영자가 별도로 승인한다.

## #218 자동 Scene의 지원 범위 안내 (2026-11-29)

DXF 원본 등록 성공과 자동 생성의 지원 범위 초과를 목록에서 구분한다. Worker가 지원하지 않는 DXF 구성은 원본 또는 기존 검증된 Scene을 보존한다. [L-01~08 수용 기준](Issue218.md#issue-218-종료-준비--2026-11-29)

## #201 단일 통합 트리 요구 (2026-11-13)

외곽선·구역 혼합 탐색과 Version별 분류 폴더, 기존 Zone 계층·타입·카테고리 보존, 세션 overlay·권한·수명주기 격리가 요구된다. 요구/ADR/TREE-01~06·TC 정본은 [Issue201](Issue201.md). Manager 선행 설계 완료, 구현/시험 NOT RUN.

#201 분류·감사 이력이 있는 Version은 삭제409로 보존하고, 부분 schema는503으로 차단한다. soft-delete는 보존 정책을 우회하지 않는다. 상세 계약은 [Issue201](Issue201.md) ADR-T201-22다.

## #215 / #206 기능 요구 (2026-11-12)

R215 서버 관측 로그인 상태와 R206 브라우저 공통 Three DXF Canvas 선호색의 요구와 수용 기준은 [Issues215-206](Issues215-206.md)에서 관리한다. R206의 HEX 입력은 전체 값을 검증하며 잘못된 입력은 마지막 유효 색을 유지한다. 터치로 배경을 탭하면 현재 대화상자만 닫힌다. 구현·보완·남은 수용 항목은 [#206 증거](IssueEvidence/206.md), 공통 0.62.0 시험과 한계는 [TestReport의 2026-11-12 기록](TestReport.md#u-issues-215-206-20261112)에서 확인한다.

Browser Builder가 생성한 READY Scene의 과거 대비 보정은 [명시 원본 대조](Issues215-206.md#206-저장-scene의-명시-원본-대조)에서 정의한다. 원본 조회는 사용자가 대조를 실행할 때 시작한다.

## #282 로컬 3-role 출고 (2026-11-11)

R282-1–4: 정확 source/version/3-role digest와 현재 필수 시험·실제 sealed 복구 baseline·후보 호환성을 결합한 수동 출고. 구체 plan에 대한 실제 Owner GO 전 원격 쓰기0, partial/unknown 이후 자동 재개0. 상세 요구·AC 정본은 [Issue282](Issue282.md); 로컬 synthetic PASS와 실제 출고를 구별한다.

---

## #283 로컬 복구 설계 (2026-11-11)

R283-1–4 및 AC283-1–8: 실제 저장 위치/설정 분리 inventory, 일관 capture, 새 소유 volume 복원, 정확 image/schema 호환과 rollback 경계. 요구·설계·AC·시험 정본: [Issue283](Issue283.md). PR/Actions 호출0, 실제 결과는 TestReport/IssueEvidence에 기록한다.

---

## #281 / #279 우선 요구 — 로컬 검증 (2026-11-11)

새 변경은 PR0/Actions0, 영향 기반 로컬 검증과 append-only Issue 증거를 사용한다. 필수 FAIL/NOT RUN은 차단하며 local PASS는 GHCR/운영/현장 수용이 아니다. 상세 요구·AC·경계의 정본은 [Issue281](Issue281.md). 아래 PR/CI 요구는 해당 시점의 역사이며 새 일반 Gate를 구성하지 않는다. 구현 및 실제 시험 범위는 [Issue별 증거](IssueEvidence/281.md)와 [TestReport](TestReport.md)를 따른다. GHCR/운영·외부 baseline은 별도 상태로 유지한다.

---

## #218 L-05 — Scene 목록 상태 조회·재시도 보완 (2026-11-08)

**FR-218-L05-LIST:** 기존 #225 자동 Job/단일 CPU Worker·G7 게시·검증된 Scene 복원과 승인된0.61.0 운영 근거를 재사용한다. 이번 Unit은 홈/Location의 상태 조회 결함을 수정한다. 표시된 DXF ID는 중복 제거 후 누락 없이 API 상한100개 단위로 순차 조회하며 DWG는 제외한다. 탭 숨김·목록 변경·수동 갱신·해제 이후 이전 응답/오류/타이머가 새 상태 또는 재시도 권한을 되살리지 않아야 한다.

**FR-218-L05-RECOVERY:** 알려진 pending 행만 제한된 자동 polling/통신 오류 복구를 허용한다. 초기·terminal 조회 오류는 명시적인 상태 갱신으로 복구하며 통신 실패를 Job FAILED로 바꾸지 않는다. 서버가 반환하는 allowlisted 실패·차단·재시도 대기 사유만 표시하고 Worker 내부 stage/code의 사용자 문구를 제공한다. 재시도 POST의 기존 G7·Site·Origin/CSRF·멱등 조건을 유지한다. 정확한 AC/설계는 [Issue218](Issue218.md) 최신 L05 절, 실제 결과는 TestReport를 따른다.

소스0.61.1 PATCH와 기존0.61.0의 같은 schema/data/runtime 계약을 등록한다. 새 Entity/Worker/DDL·운영 배포·registry/tag 변경은 포함하지 않으며 #218 전체 완료와 #268 지원 확대는 별도다.

---

## #225 G3 — 승인 범위와 실제 파일럿 전환 (2026-11-08)

Owner의 **운영 전환·Worker 활성화 승인**을 실행해 검증된 제한 LINE subset의0.61 단일 CPU Worker 파일럿을 활성화했다. 수치 RPO/RTO SLA 없이 새 복구점/실측 시간·백업 데이터 보존·전환 쓰기 중단·신규 성공 데이터 선보존을 적용한다. 기존 도면 backfill/계정·권한 변경/전체 도면 지원 확대는 범위에 포함하지 않는다. TestPlan G3A01–06과 TestReport U-225-G3-20261108이 실제 수용 근거이며 #218/#268은 독립이다.

---

## #225 G2 — 실제0.58 복제본의0.61 호환성·측정 (2026-11-08)

FR-225-G2-CLONE: immutable 실제 OR58 archive를 새 private nonce-owned 복제본으로만 복원하고, 정식 App/Migrator/CPU Worker3digest를 고정하여 등록된 공식0.58→0.61 migration/상태/앱 실행과 기존 업무 행·CAD 보존을 확인한다. 원래 운영 자원·archive·계정/권한을 변경하지 않는다. signed candidate의 동일3digest RR2/RR3 근거와 신규 actual-clone 시험을 구분한다. 구현/AC 정본은 Issue225 및 TestPlan G2C01–07이다.

최신 사용자 답변은 “소규모 조직에서 내부적으로 운영할 예정이라 딱히 기준이 없습니다.”이다. 이에 수치 RPO/RTO 목표를 임의 설정하지 않고 실제 백업 지점과 복구 소요를 보고한다. 백업 시점 데이터 보존/복구, 전환 중 accepted write0, 신규 성공 데이터를 지우는 단순 rollback 방지는 유지한다. 정량 SLA 준수나 임의 데이터 손실 수용으로 해석하지 않는다. G3 운영 GO는 구체 검증/계획 검토 뒤 별도다.

---

## #225 G1-SCHEMA — 복원 동등성과 등록 스키마 구분 (2026-11-08)

FR-225-G1-SCHEMA: OR58 복원 archive의 DB는 기존 integrity/FK·전체 행/파일 동등성에 더해 repository에 등록된 정확한0.58 release/schema·migration history와 일치해야 한다. 두 사본에 같은 DDL drift가 있어도 복원 대상으로 수용하지 않는다. 검사 실패는 대상 volume 생성 전에 차단하고 검사 런타임 부재·잘못된 결과를 성공으로 대체하지 않는다. 구현 설계/AC는 Issue225 G1-SCHEMA와 TestPlan G1S01–06을 따른다.

Owner A안에 따라 #225 종료 범위는 현재 검증된 좁은2D DXF subset의 단일 Worker GO-PILOT이다. FUP5-STATIC-XY는 별도 #268로 추적한다. OR58-ACTUAL/FUP1/REGISTRY의 기존 완료 증거를 재사용하되 독립 writer 배제·RPO/RTO 기준 수용·G2/G3는 별도 판정한다. 운영 변경·flags 활성화·새 출고 승인이 아니다.

---

## #225 FUP4 — 미지원 section/table 및 BLOCK/INSERT 지원 범위 설계 (2026-11-08)

**현재 작업은 DESIGN_ONLY다.** FR-FUP4-DESIGN은 불변 실제 DXF의 집계 관측과 공식 format 근거를 구분하여, 다음 최소 offline 구현 Unit과 후속 Unit의 정확한 수용/거부 경계를 정한다. 새 converter·scanner·fixture 코드, dependency/package/CI, 제품 parser/Builder/admission/Worker/Schema/flags, 운영 배포는 이번 작업에서 변경하지 않는다. 기존 FUP3의 전체 실제 도면 UNSUPPORTED·payload0과 source0.61.0/operating0.58.0·pilot NO-GO를 유지한다.

FR-FUP4-COVERAGE: 첫 DXF_SECTION 거부에서 멈추지 않고 section/header/table vocabulary와 BLOCK/INSERT 의존 관계의 bounded aggregate gap을 조사한다. structural metadata 수용과 geometry/text 의미 지원을 구별하고 unknown 항목은 임의 무시하지 않는다. private 불변 archive 사본과 허용된 CAD metadata3열만 사용하며 공개 문서에는 원본 이름·handle·text·font·좌표를 넣지 않는다. FR-FUP4-SEMANTICS: local block base→scale→rotation→insertion, nested composition, layer0/BYLAYER/BYBLOCK 및 visibility/weight 상속, mirrored/nonuniform/zero scales, attribute/array/OCS/Z/xref/layout 경계, graph·확장 budget·precision·새 source-bound identity를 implementation-ready 계약으로 정한다. canonical 계약/primary references는 Architecture FUP4 한 곳에 두고 이 절과 TestPlan은 추적만 유지한다.

---

## #225 FUP3 — HEADER/TABLES·layer/style offline 후보 (2026-11-08, 구현 전)

사용자의 다음 작업 요청에 따라 기존 primitive geometry에 제한된 HEADER/TABLES·layer/style 의미를 연결하는 별도 offline 실험을 구현한다. FR-FUP3-STYLE은 기본색/truecolor·BYLAYER·layer off/frozen/locked·entity visibility·continuous linetype·lineweight resolution을 명시적으로 처리한다. 미지원 의미를 숨김/metadata로 간주하여 생략하지 않는다. STYLE table의 존재/제한된 record 검증은 TEXT/font 렌더링 지원과 다르다.

새 `offline-cpu-styled-primitives@1 / node-cpu-styled-primitives@0.1.0+cad-scene-1 / CANDIDATE`를 사용하고 FUP2 identity/tool/DTO 및 제품 parser/Builder/admission/Worker/Queue/Schema/DB/flags를 유지한다. src/tests 전용이며 앱0.61.0/운영0.58.0은 바꾸지 않는다. 실제 전체 도면의 CLASSES/BLOCKS/TEXT 등은 여전히 전체거부·payload0이며 원본 bytes/SHA를 보존한다. 정확 문법·resolution·DTO 계약은 Architecture FUP3가 단일 기준이고 AC/TC는 TestPlan FUP3를 따른다.

---

## #225 FUP2 — 승인된 offline primitive 후보 구현 (2026-11-08)

FUP2 canonical subset 보완: LWPOLYLINE은 open/closed flag 모두 첫 vertex를 마지막에 반복하는 표현을 지원하지 않는다. group70=0이더라도 동일 좌표로 되돌아오는 유효 DXF가 존재할 수 있으며, 이 후보의 거부는 제한된 canonical subset의 UNSUPPORTED 판정이다. 전체 DXF 형식의 invalid 판정으로 확대하지 않는다. 원래 flag를 바꾸거나 terminal vertex를 삭제하여 통과시키지 않는다.

사용자의 다음 단계 구현 요청에 따라 LINE/CIRCLE/ARC/straight LWPOLYLINE의 제한된 offline 후보를 구현한다. 파일 전체를 검증하고 원본 bytes/SHA를 보존하며, 미지원 의미가 하나라도 있으면 후보 payload를 반환하지 않는다. 실제 실도면 전체는 여전히 UNSUPPORTED가 기대값이다.

FR-FUP2-IDENTITY: 새 `node-cpu-primitives@0.1.0+cad-scene-1`은 test-only `CANDIDATE` identity다. 제품 `SceneManifest`/READY DTO가 아니며 기존 `validSceneScope`·저장 payload validator·Worker/Queue/Schema/Builder allowlist를 변경하거나 기존 LINE Builder로 위장하지 않는다. 별도 offline full validator/restorer와 fresh Browser geometry 검증을 구현한다. FR-FUP2-PRECISION: millimetre 기준 tessellation+Float32 변환 합산 오차 최대0.1mm, 기존 입력/segment/resource 상한을 유지한다. FR-FUP2-BOUNDARY: src/tests 아래 실험 도구만 추가하고 앱 버전0.61.0·운영0.58을 유지한다. 공개 제품 기능/릴리스는 별도 MINOR/수용 절차다. 상세 의미/AC는 Architecture/TestPlan FUP2 구현 계약을 따른다.

---

## #225 FUP1 — 실제 DXF CPU 확장과 격리 clone 정상 인증 (2026-11-08, 요구사항)

사용자는 실도면 CPU 지원 확장과 복원 clone의 정상 인증 후속 작업을 승인했다. 첫 최소 Unit은 원본 bytes를 변경하지 않는 제한된 DXF capability inventory와 fresh clone의 합법적인 로그인 경로 준비다. 실제 파일은 strict UTF-8/LINE-only 조건 밖이며, 선언 encoding·Entity·layer/block/text/좌표 특성을 먼저 측정한 뒤 가장 작은 renderer 지원 집합을 결정한다. 이 Unit의 분석 성공은 변환/READY 성공이 아니다. 지원 확대는 별도 versioned builder와 기존 identity 보존을 요구하며 silent omission·부분 결과를 FULL/READY로 게시하지 않는다.

clone 인증은 새 소유 volume에 정확 backup을 복원하고 사용자가 정상 UI에 직접 입력하는 기존 계정 로그인만 허용한다. 원래/보존 restore volume과 원본 파일은 변경하지 않는다. 원래 세션·cookie·DB 인증 material 추출/복사, 계정 재설정/role 변경, origin 검증 완화, 운영 배포/flags/registry 변경은 범위 밖이다. 세부 AC/절차는 TestPlan FUP1 및 Architecture FUP1을 따른다.

---

## #225 ARV — 인증 업무 조회·READY 검증 (2026-11-08)

사용자의 `검증 진행하세요`에 따라 실제 운영0.58의 기존 계정으로 허용된 읽기 전용 업무/Location·Current·원본 조회와 READY 잔여를 검증한다. 정상 사용자 로그인만 사용하며 비밀번호/쿠키/session/setup code를 DB·로그에서 가져오거나 계정·권한을 변경하지 않는다. 운영 배포·0.61 upgrade·flags ON·신규 운영 도면/Scene 생성은 승인 범위에 포함하지 않는다. READY는 실제0.58 schema/데이터·0.61 Worker 지원 범위를 먼저 확인하고 격리 시험·기존 CI·운영 미실행을 구분한다. 기존 공개 CAD 읽기 계약(FR-P4-G0-BIZ-01)을 유지하며 로그인 후 기능 관측과 접근 인가 차단 시험을 구분한다. 운영 source와 격리 restore clone의 관측을 합치지 않는다. 세부 AC는 TestPlan ARV, 실제 결과는 TestReport가 정본이다.

---

## #225 OR58 — 운영 0.58 복원 근거 확보 (2026-11-08, 요구사항·관측 추적)

사용자가 다음 작업으로 운영 0.58의 동일 스냅샷 backup/schema/RPO/restore/old App startup 검증을 요청했다. FR-225-OR58은 실제 설치·정확 기존 이미지와 DB/CAD/G7 identity의 일관된 recovery point를 결합하고, 새 빈 소유 volume에서 기존 App만 시작하여 데이터/조회 보존을 검증한다. 업그레이드·운영 volume 덮어쓰기·flags/설정 변경·latest/Git tag·issue 종료는 범위 밖이다. RF-09를 운영 baseline에 적용하며 실행 AC/TC는 TestPlan OR58, 절차·중단 경계는 Operation OR58을 정본으로 한다. 도구/임시 시험과 실제 운영 관측을 구분한다. 실제 운영 capture/복원·old startup의 관측 결과와 독립 writer/인증 조회의 미충족은 TestReport U-225-OR58-ACTUAL-20261108을 따른다.


OR58 startup 보완: host port publish에 의존하지 않고 internal network와 host 공개0을 유지한 채 컨테이너 내부 loopback HTTP를 검사한다. 실제 port-validator HALT와 capture/restore 성공을 구분하고 보호 규칙을 낮춰 통과시키지 않는다.

---

## #225 승인된 작업1–4의 충족 범위 (2026-11-08)

독립 reader·Owner/Actions capability12/거부14의 실제 외부 감사 수용·최종 보호/시험 자원 정리·legacy disable/거부·권한/보호 Environment·private candidate3와 exact final3 승격의 실제 근거를 확보했다. 원 strict helper의 PENDING/directFF 기대값 불충족 및 공동 rule 실패의 인과 한계는 소급 PASS로 바꾸지 않는다.

충족 범위는 승인된 통제·registry 출고 검증과 정직한 파일럿 판정이다. 실제0.58 운영 DB의 동일 스냅샷/schema/RPO/restore/old App start 근거는 미확인이고 GO-PILOT NO-GO다. 실도면·운영 배포·flags 활성화·latest/Git tag 변경·issue 종료는 별도다. 추적 관계와 실제 수치는 TestPlan/TestReport가 정본이다.

---

## #225 DOT — 실제 문자 분류에 따른 bounded ID 호환 (2026-11-08)

actual taxonomy2의 fixed singular upload prefix/식별자39자 alpha·digit·hyphen·dot/기타 조건 참을 근거로 singular ID1–200자에 literal dot을 허용한다. plural charset은 그대로 두며 raw 단독 . 또는 ..·encoded path·traversal·다른 repo/origin/route 거부와 raw query/단일 descriptor session을 유지한다. UUID suffix·점 위치/개수 등의 형식은 확정하지 않는다. 상세 AC/TC는 TestPlan DOT01–05, 실제 결과는 TestReport가 정본이다.

---

## #225 TAX — 미관측 경로의 비밀 값 없는 분류 (2026-11-08)

candidate2의 실제 업로드 주소 거부로 유한 두 경로의 호환 가정은 검증되지 않았다. 후속 진단은 고정 vocabulary 일치/segment 길이·문자 분류 등 bounded raw/resolved 구조와 현재 FS predicate 조건을 관측하며 URI·UUID·unknown segment·query 값은 공개하지 않는다. 기존 fixed POST/별도 보호 환경/단일 요청·재시도0 경계를 유지하고 publisher는 변경하지 않는다. 상세 AC/TC는 TestPlan의 TP-225-UPLOAD-TAXONOMY를 따른다.

---

## NFR-225-FS — 유한 업로드 경로와 단일 descriptor session (2026-11-08)

고정 GHCR package의 실제202 응답으로 발급된 세션만 해당 로컬 blob의 digest/size/검증 경로에 결합해 한 번 소비한다. 허용 origin/namespace는 기존과 같고 공개 1차 실측이 보여주는 `blobs/upload` 및 `blobs/uploads` 두 경로만 지원한다. raw query byte를 보존해 기대 digest만 덧붙이며 임의 URL·다른 repo·manifest·중복/충돌 query와 세션 재생은 거부한다. 현재 진단은 경로 조건 실패만 증명하므로 실제 폐기된 URI가 단수형이었다고 주장하지 않는다. 구현/TC는 TestPlan의 FS01–05, 실제 결과는 TestReport가 정본이다.

---

## NFR-225-UL — 보호된 레지스트리 업로드 형식 진단 (2026-11-07)

후보 게시가 실제 registry 응답 형식 검증에서 중단되면, 기존 데이터·태그를 읽기 전용으로 확인하고 원인 규명 전 허용 형식을 확대하지 않는다. 기존 push 권한을 증명하지 못한 로컬 인증에 새 권한을 요구하는 대신, exact source/full CI·Owner Main attempt1·실제 환경 검토에 묶인 별도 진단으로 고정 package의 빈 blob-init POST를 한 번만 관측할 수 있다. 원본 URL·opaque ID/query 값·credential은 메모리 밖으로 남기지 않고, 제한된 구조·길이·hash만 산출한다. 후보·정식 이미지 게시 및 운영 승인으로 해석하지 않는다. 상세 AC/TC는 [TestPlan](TestPlan.md)의 TP-225-PROTECTED-UPLOAD-DIAGNOSTIC, 실제 실행 여부는 [TestReport](TestReport.md)를 따른다.

---

## FR-225-B1-G7 신규 릴리스 조건 (2026-11-04)

- 신규 0.60.0 스키마 ID·Job 기준선, 0.59→0.60 승인 MIGRATION과 리뷰된 DDL/Checksum/복구 세트가 필수다.
- Job Version/User/Site FK, 단일 RUNNING partial UNIQUE, 4필드 멱등·CAS/유한 retry 및 업로드 원자적 Enqueue 보전.
- Zone/Outline/Memo 업무와 기존 Source/Current/메모·구역 데이터가 2행 Migration 이력 이후에도 동일하게 동작해야 한다.
- 실제 미구현 Worker/사용자 UI는 GO-PILOT 차단이며, 현장/복수 Worker 전체 검증은 GO-DEV를 차단하지 않는다.

---

## R-218-LEAN — 현행 Owner 요구사항·GO 정본 (2026-11-04)

아래 역사적 R-218-A2/A1·#208 AC 중 P1-B 코딩 전 *전면 운영 승인*을 요구하는 부분은 [Issue218LeanPolicy](Issue218LeanPolicy.md)로 대체한다. 확정 목표는 승인 사내 2D DXF 최초 업로드 직후 브라우저 비의존 **단일 CPU Worker 자동 Scene 생성·영속화**, 최소 상태·재시도다. 기능별 필수 증거는 실제로 개발/변경하는 단계에만 적용한다.

| ID | 현재 필수 구현 범위 | 현재 제외/후속 |
| --- | --- | --- |
| FR-218-L01 | 원본 immutable+SHA/Version/Scope, atomic Version+Job 및 중복 방지 | 다중 Worker 경쟁·복수 지역 |
| FR-218-L02 | WebGL 없는 서버 DXF→Three/DTO v2→manifest/full validator/readback; CPU·RAM·timeout·비루트·파일/네트워크 격리 | 서버에서 GUI/WebGL 복원 |
| FR-218-L03 | 단일 Worker stale 복구·한정 재시도, 원본/기존 READY 불변, G7 인가/게시 전 재검사·CAS/감사 | 분산 Lease/Fencing/2 Worker 매트릭스 |
| FR-218-L04 | 2D LINE/(LW)POLYLINE/ARC/CIRCLE/TEXT/MTEXT/BLOCK/INSERT/Layer/WCS 지원 범위·미지원 명시, 검증된 subset 원본 선택 | 원본 Entity 100% 매핑·모든 특수 Entity |
| FR-218-L05 | QUEUED/RUNNING/READY/FAILED·필요한 RETRY/BLOCKED, 목록/재시도·브라우저 복원/표시 | 3종 실 고객 CAD·GPU/2PC 전체 인수 |
| NFR-218-L01 | 변경된 실제 기능·직접 연관된 실패를 검사하고 정확 PR HEAD의 현재 repository-required CI 성공. GO-DEV와 GO-PILOT 구분 | 아직 미구현 기능의 full matrix를 GO-DEV 차단으로 사용 |

**현재 구현이 없는 Worker/P1-C/P1-D는 미완료**. 실험 성공을 운영 READY로 기록하지 않고, 기존 CI YAML을 변경하지 않은 상태에서 기존 필수 체크를 건너뛰지 않는다. [Issue218](Issue218.md), [Architecture](Architecture.md), [Decisions](Decisions.md), [TestPlan](TestPlan.md) 참조.

---

## R-218-FX — Scene Fidelity v2 후속 요구사항

[Issue218](Issue218.md) FX01–FX08이 수용 정본이다. Material 렌더 속성, 실제 Geometry class/parameters·buffer/index/groups/drawRange와 원본 선택 index를 닫힌 DTO 계약으로 보존한다. 원본 index·binding은 동일 scope/source에 한정하고 fresh world bounds로 기존 보수적 coverage를 재평가한다. 저장된 READY·mappedCount·bounds를 신뢰해 선택 가능성을 확대하지 않는다. v1은 immutable legacy UNKNOWN, 지원하지 않는 payload는 fail closed한다. 신규 Writer는 v2, CAD_SCENE_SCHEMA/Builder/Renderer identity는 유지한다.

---

## R-218-A2 후속 검증 — live Adapter 및 프로세스 안전성

기존 R-218-A2-02/03/04를 [Issue218](Issue218.md)의 A2-F01–F05/S01–S06으로 추적한다. 동일 합성 원본·전체 글꼴·Version/Scope로 실제 Adapter와 독립 후보를 비교하고, 별도 컨테이너의 timeout/SIGKILL/실제 OOM/Node uncaught·unhandled/browser late error 및 각 장애 후 새 변환·복원을 검증한다. 원본 Entity 매핑·복원 선택 인덱스·geometry 클래스 표현 차이는 PARTIAL로 구분한다. 이 요구는 영속 Worker/자동 게시나 sandbox 보안 승인이 아니며 제품0.58.1과 운영 GO 보류를 유지한다. 실제 결과는 [TestReport](TestReport.md)를 따른다.

---

## R-218-A2 CI 수용 보완 (2026-11-03)

R-218-A2-01/03의 전체 검증·자원 상한은 유지한다. 시험 선택은 실제 Playwright discovery로5+4 전체를 보장하고, 동일 입력/바이트/전체 좌표 검사를 유지하면서 시험 장치의 메모리/보고 비용을 제한한다. AC/TC R09/R10은 [Issue218](Issue218.md)/[TestPlan](TestPlan.md), 실제 증거는 [TestReport](TestReport.md)와 [FailureLedger](FailureLedger.md). 아래 최초 NOT RUN은 당시 상태이며 현재 전체 운영 GO는 여전히 BLOCKED다.

---

## R-218-P1-A2 — 실제 CPU-only 변환기 선행 검증(2026-11-03)

| ID | 요구사항 | 수용 증거 |
| --- | --- | --- |
| R-218-A2-01 | 독립 Chromium SwiftShader 또는 공식 Node parser의 **실제 DXF**→Object3D→CUSTOM_DTO→Manifest/SHA/full validator→Restore | 정확 CI HEAD/컨테이너 실 결과; synthetic Three Group만으로 PASS 불가 |
| R-218-A2-02 | WCS/BBox·LINE/CIRCLE/LWPOLYLINE/TEXT/MTEXT/한글/중첩 INSERT/Layer/Unit/Origin/Stable ID의 동일 DXF #212 Browser 비교 | 허용 오차(합성 1e-5 단위), 렌더 인스턴스·누락 Entity matrix 및 #113 별도 현장 SLA |
| R-218-A2-03 | Node/DTO limit 100k/32MiB/2M/depth128, 폭증·비지원/순환 BLOCK fail closed, CPU/RAM/time/UID10001/폐쇄망/async error=0 | 실제 OOM/kill/timeout/restart/late async injection 및 로그 |
| R-218-A2-04 | 검증되지 않은 경로는 운영 READY 불가. G7/SceneRepository/Current/원본 데이터 불변, #216 immutable release 독립 | 코드 diff/PR Gate 및 후속 P1-B/C/D 분리 |

현재 실험·테스트 코드만 작성, 시험 **NOT RUN**, GO **BLOCKED**. 상세 [Issue218](Issue218.md), [TestPlan](TestPlan.md), [TestReport](TestReport.md).

---

## R-216 — 0.58.1 release/G7 upgrade acceptance (2026-11-03)

| ID | 요구·차단조건 | 근거/시험 |
| --- | --- | --- |
| FR-216-01 | package/lock/OCI/tag 0.58.1 일관, 기존 v0.58.0 tag/digest 불변, #212/#208 Main 코드 포함, #218 자동 Worker 제외 | TC-216-01,09 |
| FR-216-02 | 동일 zones schemaId/baseline/checksum/dataContract/runtimeContract의 명시 0.58.0→0.58.1 COMPATIBLE edge; 0.56/0.57 경유 전체 체인 검증, drift·downgrade·미등록 거부 | TC-216-02,03 |
| FR-216-03 | GHCR 이미지 양쪽 신규면 candidate→digest→public pair, 양쪽 기존이면 SKIP, 부분 pair면 FAIL; 정확 release tag/source commit, amd64·role·revision 검증 | TC-216-05,06 |
| FR-216-04 | 기존 installId/DB·CAD/SceneAsset/Current/Auth/Audit/Memo/Zone/Outline/Volume 보존; 사용자 수동 .env, 계획 SHA 승인·백업/격리복구·분리 start | TC-216-04,07 |
| NFR-216-01 | PR CI Static/Unit/Build/일반 Chromium 2 shard/G7 Greenfield/Signed/Legacy/Docker 성공 전 병합 금지, GHCR 실 digest/현장 수용을 별도 검증 | TC-216-08,09,10 |

현재 소스 반영 단계이며 실제 CI 성공/릴리스 게시·운영 수용은 NOT VERIFIED. out/Issue216.md와 out/TestPlan.md를 따른다.

---

## R-208-A1 판정 갱신 — 직접 Node 변환 NO-GO, 서버 독립 대안 필요 (2026-11-03)

[CI #457](https://github.com/planner77/layoutManager/actions/runs/41520729471): synthetic Unit assertion `962/962 PASS`에도 pinned `three-dxf-viewer@1.0.44`가 `window` 브라우저 전역에 의존하는 비동기 작업 4건을 unhandled rejection으로 방출해 전체 Quality FAIL. 이 경우 반환 Scene/manifest가 있어도 CPU-only 무인 Worker의 안정 실행이나 충실도 수용으로 볼 수 없다. 직접 Node PoC는 이후 `SCENE_CONVERTER_UNAVAILABLE`로 **fail-closed**하고 upstream DXF parser를 호출하지 않아야 한다.

**업데이트된 게이트:** (1) Node direct=NO-GO, (2) Headless Chromium 별도 서버 프로세스/소프트웨어 WebGL 또는 공식 Node 파서의 실제 DXF→Scene/저장 후보/복원과 비동기 오류0, 메모리·CPU·시간 상한/재시작 복구를 입증하기 전 전체 자동화 GO 금지, (3) 독립 `THREE.Group`→CUSTOM_DTO/restore 단위 성공은 DXF 파싱 검증을 대체하지 못함, (4) 기존 G7 인가/영속 큐/Scene CAS/도면 목록 Job 상태 요구는 그대로 미구현. 오류 전역 무시·window polyfill·가짜 test pass·READY 오인 금지. 문서 [Issue208](Issue208.md), [ADR](Decisions.md), [TestPlan](TestPlan.md).

---

## FR-VIEWER-MENU-EXT — Issue #127 완료 후 신규 요구사항 메뉴 연계 (2026-10-27 수립, 2026-11-03 최신화)

| ID | 요구사항 / 수용 해석 | 추적 |
| --- | --- | --- |
| FR-MENU-EXT-01 | 신규·변경 Viewer 요구분석 때 그룹 메뉴 필요 여부를 우선 판정한다. Viewer·도면 목록·전역 운영 내비게이션 범위를 구분하고, 필요하면 기존 `도면/보기/작업` 그룹의 정확한 실행 아이템명 및 동작·Drawer를 **Issue 본문에 명시**한다. 상단 메뉴 불필요도 판단 근거 기록. | #127, AGENTS, TC-MENU-EXT-001 |
| FR-MENU-EXT-02 | 개별 상단 버튼의 무분별한 추가 금지. 상위 그룹은 메뉴 아이템을 노출하는 트리거이며 하위는 실행 가능한 action/link/checkbox/radio. 새 그룹(예: `관리`)은 권한/기능과 메뉴 밀도 근거·ADR 변경이 있을 때만 생성; 텅 빈/가짜/미승인 명령 활성화 금지. | #37, #65, #127, TC-MENU-EXT-002 |
| FR-MENU-EXT-03 | #56 JSON Import/Export, #91 GLB/glTF Export는 `도면`; #55/#49 편집, #71/#73 외곽선, #82/#85/#88/#90 메모 생성·트리·링크·검색은 `작업`; #85 전체 메모 가시성은 `보기`. 상세 제어는 기존 하단/우측 Drawer 및 대화상자에 둔다. | [이슈별 매핑](Issues124-126-127.md), TC-MENU-EXT-003 |
| FR-MENU-EXT-04 | 지원 Renderer·실제 선택/로드/온오프/권한에 맞는 disabled+사유·checked/expanded 표기; #109 운영 활성·#83/#65 영속 기능은 실제 G7 인증·RBAC·Scope·지원 Schema에서만 서버 명령 활성. 메뉴 숨김은 API 권한 검사를 대신하지 않음. | #65/#71/#73/#81/#88/#90/#91, TC-MENU-EXT-004 |
| NFR-MENU-EXT-01 | 신규 명령 통합으로 Canvas DOM/Source/Worker 재생성·선택/가시성/Undo 변경 0, ESC 한 입력에 한 계층, focus 복귀·키보드·모바일·fullscreen 및 메뉴 밀도 회귀 0. | #127 ADR-053 및 ADR-127, TC-MENU-EXT-003/005 |

이 항목은 **후속 개발 시 적용할 요구/시험 기준**이다. 현재 #127(v0.42.0) 구현 완료를 변경하지 않으며 목록 `/` 메모 검색과 전역 `운영 > 서버 로그`(#62)는 별도 내비게이션에 둔다. #84 스냅·#86 일정/완료는 세부 Drawer 내부의 기능으로, 독립 상단 메뉴 아이템을 추가하지 않는다. 자세한 실제 매핑은 [Issues124-126-127](Issues124-126-127.md) 참조.

---

## R-208 / P1-A — 서버 단독 DXF Scene 변환 사전 게이트 (2026-11-03)

Issue #208은 서버 독립 Worker/영속 큐/Version별 Scene 작업 상태/안전 진단이 목표다. **현재 P1-A 후보에만** 지원 라이브러리의 Node CPU-only 직접 변환 PoC, 기존 Scene identity·material normalization·CUSTOM_DTO validator/restore, 안전한 상태·단계·retry 분류와 실행형 합성 시험을 추가한다. Node parser/폰트/WebGL 제약과 16MiB 실험 입력 cap은 운영 기능/상한 변경이 아니다. 서버 독립성·브라우저 Scene fidelity/CPU·RAM/OCI 검증 및 G7 내부 Actor/Site 재인가/DB transactional enqueue/CAS/감사·UI는 후속 P1-B/C/D이며 완료로 표시할 수 없다. 수용 기준 및 미검증 항목은 [Issue208](Issue208.md); 실 DXF·2PC는 #113/#193.

---

## R-212 — 수동 Scene 진단·자원 제한·성공 상태 정합성 (2026-11-02)

1. Scene Build 활성 시 Source SHA·DXF 구조·upstream parser/font/geometry·Optional index·textIndex·DTO 직렬화/도메인 Validator를 각각 안전한 phase/code·성공/경고/실패/경과시간으로 분리하고 원인을 모르면 UNKNOWN 또는 결합 converter 실패로 유지한다.
2. 완전한 `CUSTOM_DTO`/manifest SHA·크기·scene scope/ID·typed attribute 및 기존 32MiB/100k node/2M attribute scalar/depth128 검증을 통과하기 전 Scene 게시 후보를 노출하지 않는다. 이론적 BLOCK 확장량을 실측된 Scene Object3D 수와 동일시하거나 오류를 숨겨 일부 도면만 READY로 만들지 않는다.
3. 서버 `READY_SCENE` 복원, 브라우저 검증 후보 `THREE_SCENE_ARTIFACT_READY`, 레거시 대체 표시 `FALLBACK_DXF_DISPLAYED_SCENE_FAILED`를 구분하고 후자에서는 Scene 저장 비활성/POST0. Scene 업로드 서버 권한·Revision/게시 검증 변경 금지.
4. 민감 오류 전문·Stack·원본/좌표/Handle/SHA·내부 경로/토큰은 공개 Metric/화면/CI 출력에 기록하지 않는다. Browser-local 단계 통계는 Job/worker 로그가 아니다. Cancel/Renderer 전환/Version 변경은 stale 진단을 폐기한다.
5. #212는 기존 브라우저 수동 변환 경로만 수정. 최초 DXF 업로드 후 server CPU-only 자동 Scene, Durable Job Queue, JobID/상태 UI는 #208 별도 AC. 필드/실 CAD·GPU 성능의 미확인 조건은 #113/#193. [구현 계약](Issue212.md).
6. 0.64.1부터 Browser READY의 저장 크기는 52MiB, 전체 scalar는 800만 개다. 기존 개별 Shape·인덱스·노드·깊이 검사는 적용한다. 파선의 검증된 Float32 거리 속성을 저장하고 복원한다. [설계](Issue212.md#0641--운영-도면의-browser-ready-용량-보완)

---

## R-211 — 통합 Docker Host CLI (2026-11-02)

Owner 확정: 단일 호스트 인터페이스, 상태 자동판별 후 계획·위험·영향·Plan SHA 승인, 운영자 수동 `.env` 변경. 5가지 상태(FRESH_INSTALL/RESTART_SAME_RELEASE/UPGRADE_COMPATIBLE/UPGRADE_MIGRATION_REQUIRED/RESTORE_REQUIRED)와 BLOCKED를 지원한다. source Volume 자동 생성 없는 read-only inspect/status/plan, installed/target/running/health/businessAcceptance 별도 표시, project/volume 해시 식별, App+Migrator 이미지 ID 검증, exact Schema planId, 호환 업그레이드 성공 후 App STOPPED·별도 시작을 요구한다. #209 하위 엔진이 마이그레이션, 백업·복구, SQLite/원본/Scene/Memo/Zone/Outline/Audit 보존을 담당한다. S3/Expert/레거시/다운그레이드/.env 자동수정/무인 승인·복구는 제외한다. [Issue211](Issue211.md), [TestReport](TestReport.md).

---

## #209 — 기존 Greenfield 보존형 업그레이드 (2026-11-02 설계)

[Issue #209](https://github.com/planner77/layoutManager/issues/209)의 구현 승인 범위는 코드·격리 합성 시험·PR CI 시작이다. 운영 DB/Volume 수정, 배포·GHCR·병합 및 CI 완료 모니터링은 포함하지 않는다. 아래는 계획/수용 기준이며 실제 PASS는 TestReport/FailureLedger에만 기록한다.

- **FR-209-01 상태 판정:** 최초 빈 설치, 동일 릴리스 재시작, 호환 업그레이드, 승인 필요 Schema migration, BLOCKED를 분리한다. 유효한 자동 Greenfield manifest+실제 exact baseline/checksum/DDL/FK/trigger+등록 release contract를 함께 검증한다. 런타임의 과거 Schema 읽기 허용은 쓰기 migration 권한이 아니다.
- **FR-209-02 선언적 경로:** 초기 지원은 동일 semantic-zones Schema의 0.56.0→0.57.0→0.58.0 명시 edge 및 전체 chain이다. SemVer/schemaId만의 승인, 임의 버전/다운그레이드, 같은 버전의 다른 source/image 재채택은 금지한다. 향후 edge는 버전 관리된 pre/post 검증·SQL checksum·데이터/운영 계약을 등록한다. 실제 과거 Schema 경로를 이번에 등록했다고 주장하지 않는다. Fixture로 다음 동일/변경 Schema와 건너뛰기 엔진을 검증한다.
- **FR-209-03 보존:** installId, 계정·Session·Grant·Audit, 기준정보 UUID, Version/Current/삭제 암호, Scene/메모/외곽선/구역 및 원본 hash/연결을 보존한다. 설정 코드 재발급·초기화·빈 seed 재실행·marker만 바꿔 DB를 합격시키는 행위는 금지한다.
- **FR-209-04 보전/승인:** host에서 기존 App 정지 확인→동시 실행 lock/maintenance→SQLite 일관 백업과 CAD·설치 메타데이터 복구 세트→격리 복원 검증→적용/post-check→atomic manifest commit. Schema DDL은 정확 plan hash에 대한 명시 승인 후에만 실행한다. 권한/볼륨/디스크/불완전 backup/lock/무결성 오류는 fail-closed다.
- **FR-209-05 장애:** durable journal의 source/target/plan/단계/backup/checkpoint로 중복·재시도·crash를 구분한다. 불확실한 조합은 RESTORE_REQUIRED로 보존·차단한다. restore는 검증한 세트를 새 빈 격리 대상에 복원하며 원본을 자동 덮어쓰거나 downgrade하지 않는다.
- **FR-209-06 운용/보안:** preflight/plan/apply/status/restore 또는 동등 CLI, 안전한 code+stage+retry/recovery+action 출력. 임의 SQL/경로/DB·CAD bytes/Secret/설정 코드를 출력하지 않는다. S3/Expert/Legacy·manifest 없는 비빈 Volume은 unsupported/BLOCKED다. 실제 OCI provenance와 환경변수 주장/로컬 합성 시험을 구분하고 arbitrary digest pair를 승인하지 않는다.

AC1–AC7의 추적은 TestPlan TC-209-01–10을 따른다. 이 설계는 아래 역사적 '모든 버전 교체 차단' 정책을 **등록된 자동 Greenfield 경로에 한해서만** 확장하며 Legacy 이관 폐기를 번복하지 않는다.

---

## #204 / #202 — 기준정보 이름 불변 식별과 기본 목록 메모 조건 (2026-11-02, 구현 계약)

| 요구사항 | 계약 | 수용 시험 |
| --- | --- | --- |
| FR-204-01 | 사업부·제품·사업장/법인·동·층의 UUID와 부모 FK는 불변이며 기존 name만 편집한다. 참조·비활성 상태도 이름 변경 가능; 시스템 미분류 제품은 예외로 이름 잠금. | TC-204-01/02 |
| FR-204-02 | trim/NFC 후 빈값·길이·제어문자와 같은 부모 중복을 기존 정책으로 거절. 반복 이름 변경은 Version/Location/Current/메모/구역 FK와 원본 SHA·bytes를 보존한다. 표시 이름 컬럼·Schema·migration 추가 없음. | TC-204-01/03/04 |
| FR-202-01 | 기본 도면 목록에 제목/본문 메모 문자열 조건을 추가한다. 두 필드는 OR, 기존 파일명·설명·위치·형식 조건과는 AND. 결과 단위는 Version 1행이며 다중 메모로 중복·total/paging 변화 없음. | TC-202-01/02 |
| FR-202-02 | 비어 있지 않은 메모 조건에는 #90과 동일한 실제 G7 ACTIVE/Session/Role/서명 Site 범위∩SiteGrant∩활성 Site가 필수다. 삭제/잘못된 SHA 메모와 미인가 Site는 결과·count·snippet 모두 제외한다. 빈 조건은 기존 공개 목록 동작을 보존한다. | TC-202-03/04 |
| FR-202-03 | Current 기본/전체 버전 토글·페이지·새로고침·뒤로가기에서 메모 조건 보존. 안전한 제한 스니펫·일치 개수·정확한 Version+Memo 직접 링크로 결과 근거를 제공한다. 전용 #90 검색 유지. | TC-202-02/05 |
| FR-202-04 | DB SQL로 조건·정렬·count·pagination 수행; DXF 다운로드/파싱이나 전체 메모 application cache 금지. 1k/10k/100k 합성 SQL 시간/계획/응답 상한을 실측하고 운영 SLA와 구분한다. | TC-202-06 |

이 계약의 구현 책임과 AC는 Architecture/Decisions/TestPlan을 따른다. 실제 결과는 TestReport/FailureLedger만 정본이며 신규 PR CI는 시작 이후 모니터링하지 않는다.

---

## PR #200 / #196 — 오류 복구 보완 요구

- OFF에서 불필요한 Zone GET/503 console 오류0, ACTIVE 인가 조회 실패 후 보호 데이터 폐기와 retry 접근 유지, 재시도만으로 Canvas/Manager/Source 재생성0. 동일 Version renderer-only 전환은 완료 source GET 정확1회이며 full reload/Version/error 재시도 격리는 보존한다. 상세 수용 기준은 [Issue196](Issue196.md)/[TestPlan](TestPlan.md), 실제 실패·수리는 FailureLedger/TestReport를 따른다.

---

## #196 의미론적 공간 구역 (2026-11-01, 구현 계약)

FR-ZONE-01~05 및 AC-ZONE-01~08의 정본은 [Issue196](Issue196.md)다. 층 소속 불변 Zone ID/메타데이터·사용자 지정 계층과 exact Version/SHA/Scene geometry를 분리하며, 독립 Site 카테고리·공동 편집/작성자 또는 Site Admin 삭제·단순 Polygon·명시 재매핑을 제공한다. 위치 5단계/OutlineType/원본 CAD는 독립이다. G7 승인 경계, Reset 보존·무효화, UI/Snap/트리·패널/접근성, 합성 시험과 실제 현장 수용 구분은 상세 계약을 따른다. 설계 기록은 실제 구현/검증 PASS가 아니다.

---

## Issue #191 — 위치 기준정보 트리 UX 요구사항 (2026-11-01)

| ID | 요구사항 | 수용 기준 |
|---|---|---|
| FR-191-01 | 5단계 기준정보 단일 트리 탐색·전체 경로·SITE/LEGAL_ENTITY·미분류 표시 | AC-01; TC-191-UNIT-01/E2E-01 |
| FR-191-02 | 루트/직계 자식 추가, 선택 상세 편집, 명시적 저장·취소/삭제 확인, 성공 후 선택·확장 보존 | AC-02; TC-191-E2E-01 |
| FR-191-03 | ID/부모/미분류 불변, 활성 조상·중복·FK 이력 삭제/권한 차단 | AC-03/07; TC-191-INTEGRATION-01, 기존 G7 |
| FR-191-04 | 전체 이름 검색+조상, 비활성 API 필터, 검색/빈 상태 구분 | AC-04; TC-191-UNIT-02/E2E-03 |
| FR-191-05 | Current 미지정/이전 버전 포함 층별 버전 이력 링크 유지 | AC-05; TC-191-E2E-01, 기존 TC-MASTER-003/005 |
| FR-191-06 | ARIA 트리/로빙 Tab/Arrow·Enter·Space, 좁은 화면 1열 | AC-06; TC-191-E2E-01 |
| FR-191-07 | 기존 서버 Runtime Session/Site Grant/CSRF/Audit 유지, 테스트·문서 변경 | AC-07/08; 기존 Signed/Greenfield CI |

[설계 및 검증 정본](Issue191.md). 기존 FR-MASTER 및 도면 등록·Current·재분류 계약의 의미를 변경하지 않는다. 실제 CI PASS 여부는 별도 TestReport.

---

## FR-EPIC-81-160 — Memo/Scene 교차 식별자·CAS 보존 (2026-11-01)

- **FR-EPIC-81-160-01:** 동일 Version/SHA 내 동일 Origin/ID가 중복되면 Snap 후보/기존 선택/재배치에서 배제한다. 기존 Memo 마지막 WCS 불변, BROKEN 표시, 제3 ID 자동 재바인딩 금지. 정상 후보와 FREE WCS 메모 배치는 허용한다.
- **FR-EPIC-81-160-02:** `SOURCE_ONLY/ALL`은 요청 및 DB live Snapshot의 ID/Revision 1:1 비교(중복/누락/Stale 거절)와 기존 Scope/Actor/Scene CAS가 참일 때만 실행한다.
- **FR-EPIC-81-160-03:** 기존 #81 하위 M1~M7 / #160 S0~S6을 중복 구현하지 않는다. S7/G7/실 DXF/GPU/2PC/Owner 시험은 #160/#113/#96/#190에서 계속 추적한다. [상세](Epics81-160.md).

---

## PERF-MEMO-186 — 실제 원인 분리 및 현장 성능 AC (2026-11-01)

1. 1k/10k synthetic LINE + 100 Memo 핀의 `rAF` frame baseline과 0 Memo/100 Visible/100 CSS-hidden 코호트를 같은 pan 조건에서 구분하여 p50/p95/max·budget 초과를 원본/수정 후 각각 수집한다. 숫자는 실제 PC/GPU SLA 승인이 아닐 것.
2. Memo 100개까지 WCS→Canvas 동일 camera/viewport로 묶어 계산, 기존 단건 API fallback/finite/culling/preview/candidate/drag/ESC/keyboard/touch/label 정확도 유지; UI/Canvas 파일/Scene 데이터 불변.
3. Dispose 후 2회 이상 동일 workload 재진입에서 CDP 강제 GC JS Heap, DOMCounters/Worker/listener, inspector/Next cache/Three retained references를 각각 비교하고 원인이 확증된 문제만 누수로 분류. Heap 증가 단독으로 leak-free 또는 leak 확정 금지.
4. 성능 병목 개선 시 현재 Owner 정책 #172 Site Editor 공동 수정/작성자·Site Admin 삭제와 Memo 스냅 100 binding/20k candidate 제한을 훼손하지 않을 것.
5. #186 현장 수용은 #96 2PC Auth/Session/Audit 신규 설치와 #113 real DXF/GPU/Vram 및 Owner 서명 별도 충족 필요. 기존 CAD 외부 반출/레거시 migration은 범위 밖.

---

## FR-MEMO-172 — 동사업장 Editor 공동 수정 / 제한 삭제 (2026-11-01)

1. Editor 이상은 현재 서버 Session/Role/Site Grant가 허용하는 Version의 타 작성자 Memo 본문·WCS 좌표·일정/완료·표시/그룹·영속 Anchor를 수정 가능. 생성자/생성시각 불변, 변경자/감사 기록과 CAS 필수.
2. Memo DELETE는 원래 작성자 또는 같은 Site Grant 보유 Admin만; 다른 Editor/Reader/미승인 Admin/회수된 Session/위조 Header는 403·401. DB 행 soft delete/Audit 보존.
3. `SOURCE_ONLY` 관련 Memo Anchor BREAK는 EDIT로 공동 수정 가능. `ALL` 삭제는 전체 대상의 작성자 소유 또는 Site Admin 조건 미충족 시 모두 rollback.
4. Viewer는 승인된 GET actor 및 Admin capability로 삭제 버튼 비활성화, 서버 요청 재검사 필수. Viewer/Server/Actor 재조회 경계에서 stale 상태가 데이터 쓰기를 승인하지 않음.
5. 기존 Group 관리 소유권, Source/Scene/Version/SHA/Current·미인가 DB 변경 금지. 합성 CI와 실 사내 2PC 현장 수용 분리(#96/#113/#172).

---

## Epic #37/#49/#50 통합 보완 요구 (0.54.1 후보)

- EPIC-INT-01: 메뉴의 비활성 링크는 키보드·마우스로 이동/다운로드할 수 없고, 활성 링크·Layer 패널·Canvas/Tree는 정상 유지해야 한다.
- EPIC-INT-02: GENERATED 편집·회전·Undo/Redo·JSON v2를 수행하고 SOURCE 또는 혼합 선택의 편집을 거부한다. 원본 CAD content SHA가 불변이어야 한다.
- EPIC-INT-03: 서버 로그 타임라인 조회 410과 확인된 LOG_STORE_UNAVAILABLE 503 실패 시, 실패한 Timeline 단계만 초기화한다. 권한 오류/알 수 없는 실패는 전체 민감 Row를 비워야 한다. 서버 인가·감사·no-store 불변.
- 상세 계약은 [Epics37-49-50](Epics37-49-50.md), 시험은 TestPlan TC-EPIC-*, 실제 결과는 TestReport. #63 원시 로그 수집과 현장 인수는 이번 PR 범위 밖이다.

---

## R5b #91 — 보이는 메모 내보내기 계약 (0.54 로컬 코드·합성 수용, 2026-11-01)

R5a0.53의 Browser/전체 gate·게시 이후 별도 stacked branch의0.54.0에서 진행한다. R5a Draft PR184 게시 이후 Architecture bridge로 구현했고 R5b의 최종 코드·합성 범위를 로컬 수용했다. 실제 실행 범위와 현장/Owner 잔여는 TestReport 최상단을 따른다. R5a의 공개 Source/local Generated 정책, 원본 baseline·단위·부분 산출·single-job·인가 재검사는 유지한다.

- **R5B-REQ1 선택:** 메모는 기본 OFF이며 DXF/Generated와 독립적으로 전체/명시 선택한다. 브라우저 메모와 서버 메모는 namespace로 구분한다. 화면의 그룹 숨김·일괄 숨김과 명시 export 포함은 독립이다. 삭제·편집 중 Preview·저장 불확실 항목은 포함하지 않는다. Memo-only와 DXF+Generated+Memo 조합을 지원한다.
- **R5B-REQ2 출처/인가:** 서버 메모 opt-in 시에만 현재 actor 전후 증명과 fresh 보호된 Memo GET을 실행한다. 같은 GET 응답의 actorId/Version/SHA/Scene envelope가 실제 조회 actor와 scope를 증명해야 하며 A→B→A도 거절한다. 기존 목록 필드는 호환 유지하고 새 route/쓰기 권한은 추가하지 않는다. 각 row의 Version/SHA/UUID/revision·논리삭제·bounded100 목록을 검사하고 최종 download 직전 같은 선택 row와 actor를 다시 확인한다. 실패 시 이전 서버 제목/본문/개수/preview를 제거하고 전송을 막는다. 안정된 Site403으로 그룹이 제거되면 unavailable server 선택 key도 제거해 공개 local-only로 복구할 수 있게 하며, 생존 local 선택은 유지하고 기존 부분 동의는 무효화한다. 공개 Source/local-only에는 Memo 권한을 요구하지 않는다. 기존 local 메모가 없는 ACTIVE/익명 상태에서 가짜 local Memo fallback을 생성하지 않는다.
- **R5B-REQ3 표시 좌표:** 서버 canonical anchor 또는 같은 Memo revision의 현재 Viewer SESSION projection을 사용한다. projection에는 버전·SHA·Viewer generation·Memo revision·target 상태를 함께 캡처하고 fresh row와 일치해야 한다. stale revision/projection을 새 revision으로 재라벨하지 않는다. BROKEN은 마지막 WCS와 경고를 내보내며 현재 선택의 부분 산출 동의를 요구하고 새 대상에 자동 연결하지 않는다. 임시 target ID/localAnchor 관계를 서버 영속 참조로 내보내지 않는다.
- **R5B-REQ4 실제 텍스트:** bundled NanumGothic으로 제목·전체 본문·줄바꿈을 PNG texture plane에 그려 일반 GLTFLoader에서 실제 보여야 한다. anchor pin+leader가 같은 WCS에서 표시된다. extras-only 또는 일부 문자를 자른 성공은 불가다. 글자 높이는 미터로 명시하며 화면 CSS labelOffset을 사용하지 않고 고정 WCS offset으로 배치하며, 화면 라벨과 다른 교환용 배치라는 설명을 표시한다. 입력 높이는0.001..10m이며 기본값은 선택 extent(미터)/60을0.01..1m로 제한하고 Memo-only에는0.1m를 사용한다.
- **R5B-REQ5 metadata:** 허용 값은 source Version/SHA·단위/원점/축, Memo namespace/id/revision/title/content/anchorWcs/표시 방법·BROKEN 여부와 활성 일정·완료 필드다. 작성/수정자 ID·이메일·권한·cookie/token·DB/storage locator·raw DTO/group 전체는 제외한다. 그룹 이름 등 부가 metadata는 실제 필요가 확인된 allowlist에만 추가한다.
- **R5B-REQ6 예산/실패:** 총 Memo100, 개별 texture2048×2048, 누적8,388,608 pixels, 전체 decoded64MiB/파일32MiB를 유지한다. 제목100/본문2000 모델 한도를 지키고 행·글자 수를 몰래 줄이지 않는다. font/glyph/Canvas/PNG 실패·예산 초과는 동의로 우회하지 않고 명시 실패시킨다. 취소·close·unmount·Version/Renderer/actor 변경 후 늦은 download0, owned texture/material/geometry/canvas/URL cleanup을 확인한다.

## R5 #91 — 교환 파일 내보내기 요구사항 (구현 전, 2026-11-01)

현재 #91 원문 전체를 읽고 기존 Scene/Generated/Memo 계약과 대조했다. 기반은 R4 `458d3da6257b0d9a9cbabdd2f60a74d44860fef4`/0.52.0이다. **R5a0.53.0(core) → R5b0.54.0(Memo/조합 UX)** 두 작은 stacked PR로 나누되 둘 다 구현·검증해야 #91 기능 AC를 종합 판정한다. 최초 설계 시점 둘 다 NOT RUN이었으며 이후 구현·검증한 실제 로컬 수용 범위는 TestReport 최상단을 따른다. 기존 JSON 상태 복원/원본 다운로드/DB 저장과 다른 읽기 전용 교환 기능이다.

- **R5-REQ1 범위:** DXF+three-dxf-viewer의 `도면 > GLB/glTF 내보내기`에서 GLB 또는 단일 embedded glTF, DXF 전체/선택 Layer, 확정 추가 개체 전체/명시 선택, R5b의 Memo 전체/명시 선택을 독립 조합한다. 기본은DXF만 포함, 추가개체/Memo는명시 opt-in. local Generated와 서버 Outline은 namespace로 구분한다. 서버 항목은 현재 인가 조회 DTO가 있을 때만 목록/내보내기에 포함한다. 선택0/지원0/로딩·오류·미지원 renderer는실행거절/사유표시다.
- **R5-REQ2 원본 의미:** DXF는 **원본 기준 imported Scene baseline**이며 임시 SceneWork 이동·회전·hide를 포함하지 않는다. 전체/선택 Layer는 명시 설정이 우선해 화면 hide와 독립이며 포함 안내를 표시한다. Generated는 확정 effective geometry를 사용하고 삭제/Preview/ghost/선택highlight/카메라/grid/UI는제외한다. 내보내기 때문에 기존 visibility/selection/Undo/SceneWork/원본 bytes/DB/Current를 변경하지 않는다.
- **R5-REQ3 품질/누락:** Layer 선택은 기존 표시 렌더 레이어와 일치하며 mixed-BLOCK/READY의 원본별 매핑 불명은 품질 경고와 partial acknowledgement 대상으로 남긴다. line dash/linewidth/Points.size 손실은 기하 제외와 별도 집계한다. export 전 지원 render object/primitive/vertex 수와 Layer별 제외 건수·고정 사유를 표시한다. Render node 수를 원본 Entity 수로 속이지 않는다. READY Scene에 canonical Source 전체 건수/누락 근거가 없으면 `null/확인 불가`와 explicit partial 경고를 표시한다. upstream 누락이 없다고 추정하지 않는다. 실제 제외 또는 Source coverage unknown이면 현재 snapshot/options에 결합한 사용자 부분 산출 체크가 필수다. 선택한 그룹의 지원 객체가0이면 빈 성공 대신 차단한다.
- **R5-REQ4 좌표/포맷:** glTF2.0 GLB는 `.glb`/`model/gltf-binary`, JSON은 `.gltf`/`model/gltf+json` 단일 파일이다. buffers/images는 GLB 내부 또는 data URI만 허용하고 외부 참조0을 검사한다. DXF INSUNITS의 검증된 값만 m 환산하며0/미상/미지원 code는단위 명시 선택 전 차단한다. 오른손계 `(x,y,z)→s*(x-ox,z-oz,-(y-oy))`와 선택범위 중심 기본 origin/custom origin을 사용하고 source unit/배율/origin/축변환을extras에 남긴다. origin 차감은 Float32 생성 전에 수행한다. 이미 renderer Float32에 잃은 원본 정밀도는 복구했다고 주장하지 않는다.
- **R5-REQ5 보안/수명:** 공개 CAD/이미 브라우저에 있는 Source·local Generated 내보내기는 G7 ACTIVE의 익명 사용자 및 OFF/BLOCKED에서도 허용한다. local-only를 보호된 Outline/Version/Site GET 권한에 묶거나 새 원본 GET으로 재인가하지 않는다. 안정된 익명 Session401은 actor 증거로 허용하며 Version/SHA/load/snapshot fingerprint로 로컬 범위를 검증한다. 서버 Outline 그룹을 선택한 경우에만 fresh Session과 보호된 Outline GET200의 actor·Version/SHA/Scene·row revision을 준비 및 최종 download 전에 재검증한다. 조회 거부/실패는 해당 그룹 비활성+사유로 표시하고 cached 행 또는 거짓 빈 목록을 쓰지 않는다. 선택된 서버 그룹의 검증 실패는 전체 job을 폐기한다. R5b 서버 Memo도 보호된 조회 원칙을 따른다. 서버 쓰기나 #172 owner 정책 확대는 없다.
- **R5-REQ6 Memo(R5b):** 권한 있는 Memo의 현재 WCS(영속 canonical 또는 같은 revision에 유효한 세션 연결 projection), 제목/본문을 실제 보이는 texture plane+leader/pin으로 표현한다. extras-only 성공은 금지한다. bundled NanumGothic으로 한글/줄바꿈을 검증하고 외부 font/image 요청을 만들지 않는다. 제목/본문·일정/완료의 필요한 값과 ID/revision/scope만 whitelist하며 사용자 식별자·token·email·권한·DB locator를 export하지 않는다. 화면 CSS label offset은 미터로 오인하지 않고 export용 글자 높이(m)/WCS 배치를 명시한다.
- **R5-REQ7 UI/취소/한도:** 기존 스타일의 modal에서 그룹별 count·Layer/개체 체크·format·unit·origin·partial acknowledgement를 제공한다.320px 내부 scroll/keyboard/focus trap+복귀/ESC 한계층/44px 접근성을 검증한다. 준비/직렬화/인가 재확인 단계와 취소를 제공하되 실제 중단 불가한 exporter CPU 작업은결과폐기/정리까지 진행중임을 정직하게 표시한다. 중복 job0, 취소·실패·전환에 늦은download0, 임시 geometry/material/texture/BlobURL를 owned finally에서 해제한다.
- **R5-REQ8 검증:** 양 포맷을 새 GLTFLoader context로 roundtrip해 hierarchy/group/선택제외/좌표·scale·색·holes·Memo texture를 확인한다. mm/unknown/survey-unit 구분·큰WCS BLOCK·중첩INSERT·unsupported/partial·권한/actor race·반복취소와 합성small/10k LINE 계측을 수행한다. 실 CAD/GPU/2PC는자료미제공으로NOT RUN이며 코드/합성 PASS와 구분한다. No automatic3D solids, CAD 편집/GLB Import/새Schema·서버저장은범위밖이다.

## R4 #174 — 다중 메모 스냅·연결 유지 이동 (구현 전, 2026-11-01)

근거: [#174](https://github.com/planner77/layoutManager/issues/174) 원문과 댓글0개를 확인했다. R3 기능과 CI repair를 포함한 `f179d59604e552bfd42389420be4851e5a5d0f2e`/0.51.0 기반 다음 기능 후보0.52.0이다. 기존 M3 코어/세션 계약은 [Issues84-167](Issues84-167.md)을 유지한다. 아래 코드·합성 범위만 구현하며 #174는 현장 잔여 때문에 OPEN 유지한다.

- **R4-REQ1 후보:** 현재 Canvas CSS viewport 안에 투영되는12 CSS px 범위의 보이는 안전한2D Endpoint/Vertex/Center를 나열한다. 유한 좌표만으로 offscreen 후보를 허용하지 않는다. 기본은 거리·동률 ENDPOINT→VERTEX→CENTER이며 사용자는 다른 후보를 클릭/키보드/터치로 고르거나 스냅 안 함을 선택한다. 원래 요청 WCS와 선택 후보 WCS를 분리하며 확정 시 자동 최근접을 다시 선택해 수동 결정을 덮어쓰지 않는다. 선택은 Version/SHA/Viewer·대상/카메라 generation에 결합하고 숨김·삭제·변환·전환된 stale 후보는 명시 재선택 요구로 거부한다. BLOCK instance와 같은/반복 Handle은 렌더 instance ID로 구분하며 서버 Source 증명으로 승격하지 않는다.
- **R4-REQ2 이동:** ATTACHED 메모 WCS 이동에 연결 유지/해제를 명시 선택한다. 유지하면 동일 target의 현재 inverse transform으로 localAnchor를 새로 구하고 이후 이동/회전/Undo/Redo에 drift 없이 투영한다. DETACH는 요청한 WCS에 FREE로 남고 자동 제3 대상 재연결을 하지 않는다. BROKEN/FREE에는 유지가 불가하며 삭제된 target의 마지막 WCS를 보존한다. 임시 세션 관계와 서버 영속 관계는 UI/전송을 구분한다.
- **R4-REQ3 서버:** 새 명시 anchor reposition 동작은 기존 Session/Origin/CSRF/Role/Site와 Memo 작성자-only·Memo/Scene/필요한 target revision CAS를 유지한다. 현재 target matrix는 서버 DB geometry/허용 transform에서 구한다. 브라우저 matrix/localAnchor/actor/target 재지정 주장은 받지 않는다. World+localAnchor+Memo revision+EDIT Audit를 한 transaction으로 확정하고 오류·감사 실패는 전체 rollback한다. #172 공동편집 정책은 변경하지 않는다.
- **R4-REQ4 UX/수명:** 기존 MemoEditor/공용 패널에서320px·키보드·touch·실제 pin pointer drag를 지원한다. 후보 선택과 패널 DnD/Canvas pan이 충돌하지 않아야 한다. 실패/ESC/취소·stale 응답은 이전 Memo/관계를 보존한다. Renderer/Version/reload에서 임시 관계·pending candidate/listener를 정리하고 영속 관계만 서버에서 복원한다.
- **R4-REQ5 검증/성능:** 실제 다중 target pointer 이동·회전·Undo/Redo·delete→BROKEN→동일 ID Undo 복구·visibility·Source-only 경계를 합성 Browser로 검증한다. 제품 Memo100개와 후보 정점20,000개 상한을 유지한다.1k/10k target-query 및 bounded100-Memo store의 합성 반복/aggregate 부하에서 p50/p95/max·프레임·메모리(지원 시)·dispose/남은 listener를 실측한다. 이는 단일 Viewer1k/10k Memo 지원이 아니다.16.7ms frame budget 대비 관측을 적고 실 PC2대/사내 DXF/GPU/실규모 기준은 #96/#113/#172 연계 NOT RUN으로 둔다.

## R3 #71/#73 — 서버 타입 확정과 영속 트리 요구사항 (구현·로컬 수용, 2026-11-01)

상태: 구현 전 작성한 계약을 최종 source와 대조했고 Manager가 로컬 범위를 수용했다. 실제 실행 범위·잔여와 게시 상태는 [TestReport의 R3-20261101](TestReport.md)을 따른다. 운영 DB 이전·배포·실환경 수용을 뜻하지 않는다.

기준은 R2 `a1bfe7e`/0.50.0, 후보 버전은0.51.0이다. [#71](https://github.com/planner77/layoutManager/issues/71), [#73](https://github.com/planner77/layoutManager/issues/73) 원문과 #73의 Scene-first 후속 댓글을 다시 읽었다. 과거 미구현 게이트는 최신 Auth/Canonical/Business/R2 코드 근거와 구분하며, 로컬 개발 수용으로 운영 승인·현장 수용을 대체하지 않는다.

- **R3-REQ1 / U5-01,02,05:** 타입은 R2의 Global Catalogue 그대로이며, Viewer 선택 목록만 서버가 검증한 현재 Version/SHA/Scene revision에 결합한다. Reader/Editor/Admin은 자신의 활성 Site·서명 범위 안에서 읽고, Editor/Admin만 writer 활성·CSRF/Origin 검사 후 확정한다. Global 타입 Admin 권한은 도면 쓰기 권한이 아니다. 이름 검색/페이지,0건/401/403/503/네트워크 오류를 표시하고, 임의 lab 타입·scopeKey·actor/header·삭제 비밀번호를 권한으로 쓰지 않는다. 비활성 타입은 신규 선택·저장에서 제외한다.
- **R3-REQ2 / U5-01~04:** 기존 `작업 > 외곽선 생성`의 공용 tools 창에서 Preview→업무 타입1개+이름→`타입 지정·서버 확정`을 수행한다. 요청 직전 Preview/context를 고정하고 서버 성공 후에만 서버 UUID 결과를 트리/Overlay에 추가하고 Preview를 정리한다. 실패·응답 불확실 때 기하 Preview를 보존하며 성공처럼 표시하지 않는다. 원래 미분류 `임시 확정`과 기존 미분류 저장은 별도 명시 경로로 유지하되 자동 타입 할당/재분류하지 않는다. 서버 확정 때문에 임시 GeneratedDocument·Undo에 복제 객체를 추가하지 않는다. 이름은 trim/NFC,1..100 UTF-16 units,Cc/Cf/Cs 거부, 미입력 기본 `외곽선 N`, 중복 허용이다.
- **R3-REQ3 / U5-03,05:** 타입 변경은 geometry/kind/Handle/SHA/algorithm/변환을 바꾸지 않는다. `SOURCE_CANONICAL`은 현재 서버 원본 bytes/SHA/Handle 및 #97 검증기를 통과해야 하고, `APP_CREATED`는 독립 WCS 기하·허용 변환 검증을 거친다. 렌더 기반 APP_CREATED에 `persistable=true`나 Source attestation을 꾸며 넣지 않는다. Scene/Version/SHA 불일치409, 권한·세션 재검사, active 타입 조회, 객체·receipt·성공 감사는 하나의 transaction에서 확정한다. 기존 Outline Editor 공동 편집과 Memo 작성자-only 정책을 유지한다.
- **R3-REQ4 / U5-05:** 새 typed POST는 actor+Version+Idempotency-Key에 대해 재시작 후에도 같은 생성 결과를 식별한다. 같은 key/동일 요청은 중복 UUID·CREATE 감사 없이 기존 결과를 반환하고, 다른 요청은409이다. 현재 도면 읽기/쓰기 권한을 잃으면 재시도도 거절한다. 이미 완료된 생성은 타입이 나중에 비활성화되어도 재생성 없이 조회할 수 있으나 삭제된 결과를 부활시키지 않는다. receipt/Outline/Audit 실패는 모두 rollback한다. 동시 같은 key·다른 key 및 응답 소실을 실제 DB/HTTP로 시험한다.
- **R3-REQ5 / U6-PROD-01~03:** 기존 `작업 > 외곽선 목록`/공용 우측 트리 창에서 서버 UUID와 브라우저 임시 ID를 구분하고, 불변 typeId 기준으로 그룹화한다. 현재 타입 이름·정렬·비활성 상태는 authorized Outline 조회의 참조 JOIN을 사용한다. inactive 전체 catalogue는 Reader/Editor에게 공개하지 않는다. null type은 `미분류`로 유지한다. 타입 rename/deactivate/reactivate 뒤 참조·외곽선 기하/revision을 바꾸지 않는다. Source mapping/entityCount가0이거나 Source Worker가 실패해도 올바른 현재 Version/SHA의 APP_CREATED 조회·트리/Overlay는 가능해야 한다.
- **R3-REQ6 / U6-PROD-02~04:** 개별/그룹 visibility와 트리 선택·WCS focus/highlight는 Viewer 메모리 상태이며 DB visible/revision/Scene/DXF를 바꾸지 않는다. 같은 Viewer의 창 재열기/명시 재조회는 생존 UUID의 visibility를 보존하고 새 객체는 표시한다. Reload·Renderer/Version·계정 변경은 기본 표시로 초기화한다. 서버 Overlay를 local GeneratedDocument 편집/Undo 대상으로 위장하지 않는다. 권한 회수·계정 전환·stale 비동기 응답·삭제 후 재조회에서 이전 서버 목록/강조를 제거한다. **동일 Version/SHA/WCS의 APP_CREATED는 Source-only reset·Scene 재게시 후에도 복원/표시/Focus/Show·Hide를 유지한다.** 생성 당시 Scene revision과 현재 pointer의 차이만으로 숨기지 않는다. 이 정책은 SOURCE_CANONICAL 검증 출처를 가진 APP_CREATED도 포함한다. 변경 요청은 별도로 현재 expectedSceneRevision과 object revision을 검사하므로 오래된 쓰기409는 유지된다.
- **R3-REQ7 / U5-04,U6-PROD-01,04:** 기존 서버 live Outline 한도100/Version과 임시 한도100을 유지하고, 서버 조회는 total/offset/limit 및 안정 정렬을 제공한다. Viewer는 한도 안의 전체 snapshot만 정상 복원하고 임의 첫 페이지를 전체로 표시하지 않는다. 타입 선택은 페이지당50(최대100) 검색으로100개 이후 타입도 선택할 수 있어야 한다. 트리는 참조 타입만으로 구성하며 큰 전체 catalogue를 전부 받아오지 않는다.200개 혼합 트리와100개 이후 catalogue의 키보드/스크롤/320px/native fullscreen·창 이동을 시험하고 계측 결과를 기록한다.
- **R3-REQ8 / U5-04,05,U6-PROD-05:** v1 미분류 및 Source typed-v2 JSON 호환을 유지한다. 서버 결과의 read-only JSON projection은 조회/내보내기 시점 현재 type 이름을 snapshot으로 사용하고, 서버 UUID와 browser transport ID를 구분한다. 트리에서 SOURCE_CANONICAL은 기존 Source-v2, APP_CREATED 검증 mode는 기존 Generated-v2로 각각 내보내며 혼합을 Source-v2로 승격하지 않는다. 서버 snapshot의 엄격한 `exportSource:'SERVER_SNAPSHOT'` 표시는 import 때 새 browser UUID를 발급하고 서버 식별자를 버리도록 할 뿐 권한을 부여하지 않는다. 기존 unmarked 사용자 Generated-v2의 UUID 유지와 local v1/v2/v3 export는 변경하지 않는다. JSON import는 서버 UUID/권한/Idempotency-Key로 재사용하지 않는다. 새 receipt schema는 빈 Greenfield의 새 baseline에만 추가하고 과거 baseline/DDL/승인 identity·기존 볼륨은 유지한다.

추적은 [TestPlan의 TC-R3](TestPlan.md), 세부 Interface는 [Architecture](Architecture.md), schema 단일 기준은 [Database](Database.md)이다. 초기 구현/시험 상태는 모두 NOT RUN이다. R2 원격 CI에 실제 실패가 발생하면 R3 구현보다 선행 보완을 우선한다.

## R2 #65 — Global OutlineType 영속 CRUD 요구사항 (구현 전, 2026-10-31)

- R2-REQ1 / AC-U4-01: 서버 UUID인 Global Type의 생성·이름/설명/정렬 수정·비활성·복구·목록을 Admin에게 제공하고 새 세션/재로그인에서도 같은 DB 결과를 조회한다. id/createdAt/createdBy는 불변, revision은1에서 시작한다. 물리 DELETE API는 제공하지 않는다.
- R2-REQ2 / AC-U4-02/05: G7 ACTIVE 및 검증된 Session에서 default active catalogue GET은 Reader/Editor/Admin, includeInactive 및 관리 기능은 Admin만 가능하다. POST/PATCH는 writer 활성+정확 Host/Origin/CSRF가 필수다. 역할·세션 철회/만료는 매 transaction 재검사한다. 다른 Site Grant 자동 부여·익명 CAD GET 변경·Memo 공동 편집 확대 금지. auth 전 catalogue 내용/개수/스키마 metadata를 반환하지 않는다.
- R2-REQ3 / AC-U4-03: 이름1~100 UTF-16 code units, 설명null/최대500, 정렬0~9999 정수, trim/NFC 및 Cc/Cf/Cs 거부를 기존 normalizer와 동일하게 적용한다. nameKey는 NFC+locale-independent lowercase로 계산하여 전역 DB Unique(비활성 포함)를 보장한다. client nameKey/scope/id/actor는 받지 않는다. 잘못된 입력400, 중복·stale revision409, 없는 타입404, 미인증401/무권한403/미준비503을 안전하게 구분한다.
- R2-REQ4 / AC-U4-03/04: 업데이트는 expectedRevision CAS이며 동시 수정2개 중1개만 성공한다. 권한 재확인·mutation·revision 증가·append-only type audit가 하나의 SQLite transaction으로 commit/rollback한다. 감사 INSERT 실패 때 타입 변경도 rollback한다. nullable CadOutline.outline_type_id는 실제 SQLite FK이고 타입 변경·비활성/복구 뒤 id와 기존 참조를 유지한다.
- R2-REQ5 / AC-U4-04/05: 새 빈 Greenfield의 별도 latest baseline만 타입/FK를 포함한다. old/business/anchor/memo baseline의 DDL·marker·checksum·기존 지원 동작은 그대로 검증한다. 이전 schema에서 API가 자동 DDL을 실행하거나 이름/분류를 이관하지 않는다. 새 pristine 설치·재기동·격리 백업/Restore의 타입/참조/Audit 증거를 확보하고 실제 운영 이전·배포와 구분한다.
- R2-REQ6: 기존 Viewer types 명령은 Admin/schema/writer capability 뒤 실제 관리 폼을 공용 tools panel에서 연다. 생성/수정/비활성/복구, active+inactive 검색·페이지, conflict 재조회, loading/error/권한 회수 처리, normal/native fullscreen·320px·키보드/ESC/포커스·drag가 동작한다. 타입 관리 열기/닫기로 Canvas/Source/Worker 재로딩·Selection/Undo 변경이 발생하지 않는다. `/lab` 시안 데이터와 운영 catalogue는 독립이다.
- R2-REQ7: R2의 타입 catalogue/FK를 R3 #71/#73이 소비한다. R2에서 기존 브라우저 typed-v2 metadata를 서버 권위로 바꾸거나 typed Outline 저장의 남은 검증을 우회하지 않는다. Source canonical 및 APP_CREATED 원칙, 실제 CAD bytes/SHA·Current·Version lifecycle은 불변이다.

## R1 #60/#61/#62 — 운영 로그 조회 구현 요구사항 (2026-10-31, 구현 전)

- R1-REQ1: 기존 활성 G7 세션의 Admin+별도 logs:read 권한만 조회. 매 API/SSR/직접 URL에서 재검사하며 익명 CAD, Memo author-only, 운영 activation 불변. 직접 문서·RSC 진입도 미인증401/무권한403의 HTTP 응답으로 거절하고, G7/Bootstrap/Audit 장애는503·rate 제한은429로 구분한다. 권한 없는 HTTP200 shell을 최종 수용으로 대신하지 않는다. 비인가 응답은 내용·건수·시각·저장소 상태를 포함하지 않는다.
- R1-REQ2: `/api/operations/logs` GET 필터 from/to UTC(기본1시간, 최대24시간·보존기간 이내), level,event,operation,component,source,outcome,requestId,jobId,errorCode, limit(기본50/최대100), opaque cursor를 AND로 적용한다. 잘못된 값/중복/미지원 query는400. 인가 후 검증·조회한다.
- R1-REQ3: timestamp DESC/logId DESC, immutable snapshot 페이지, stale cursor410. 별도 reader가 필터를 적용한 후 페이지를 자른다. 기존 tail200개 결과를 필터링하는 방식 금지. scan bytes/file/line/time/결과 크기 모두 제한하고 partial·skipped·disabled·IO error를 구분한다.
- R1-REQ4: 안전한 DTO만 반환: logId,timestamp,level,event,source,component,operation,appVersion 및 검증된 requestId/jobId/outcome/elapsedMs/errorCode/httpStatus/stage. raw JSON/stack/path/body/actor credential 미포함. app-structured-only coverage 상시 명시.
- R1-REQ5: 허용/거부 감사는 기존 Audit 저장소 사용, 정제된 requestId/action/outcome/actor만. 검색 원문 저장·재귀 logger 금지. 보수적 유한 rate limiter, store failure가 CAD 요청을 실패시키지 않음. private,no-store 및 Cookie Vary 적용.
- R1-REQ6: 별도 `/operations/logs` 화면, 권한자 메뉴, 최근 목록/필터/적용·비우기/더보기/새검색·수동갱신/안전 상세. requestId/jobId 재조회 결과를 시간순 timeline 표시; 일부 페이지는 전체로 표현하지 않음. UTC/현지 시각 표기, 텍스트 레벨, empty/denied/disabled/partial/410/503 UI, 320px·keyboard·race/abort 지원. Viewer lifecycle 불변.
- R1-REQ7: 로그 전체 export와 자동 refresh는 선택 기능이므로 이번 구현에서 제공하지 않는다. 안전한 requestId/jobId 복사만 허용한다. Next/Docker/Nginx raw 로그는 미포함이며 기존 운영 CLI 안내 유지.

## #55/#56 생성 개체 WCS 회전과 브라우저 JSON v2 (2026-10-31, v0.48.0 후보)

| 요구 | 수용 기준 | 시험 |
|---|---|---|
| FR-E5-01 | GENERATED-only, 동일 Version/SHA·기존 선택을 그대로 사용, 원본·혼합·숨김·다른 도면 전체 거부 | TC-E5-UNIT-001/003, E2E-001 |
| FR-E5-02 | 각도(+) 반시계 WCS XY, 단위 표시·수동 Pivot X/Y, 그룹 Bounding Box 중심 기본, 부동소수/경계 거부 | TC-E5-UNIT-001/002/003, E2E-001 |
| FR-E5-03 | ↻ 핸들 Ghost, ESC·PointerCancel·resize·camera·renderer 취소, PointerUp만 1회 원자 확정+Undo, Hole/MultiPolygon 불변 | TC-E5-UNIT-002/004, E2E-002 |
| FR-E6-01 | Browser 생성 객체 JSON v2 스키마 `cad-generated-objects`에 UUID/Version/SHA/INSUNITS/base/effective/유한 Affine/허용 작업·메타데이터/가시성/Provenance 포함 | TC-E6-UNIT-001, E2E-001 |
| FR-E6-02 | v1 Source-only 및 typed v2 Legacy 검증/복원 분기, 새 v2와 혼동 금지, Source/RENDER를 인증하지 않음 | TC-E6-UNIT-002 |
| FR-E6-03 | 안전한 파일 크기·개수·정점·변환 이력/중복·단위·Version/SHA·기하/연산 합치 검증, 전체 검증 후 원자 교체, 기존 편집이 있으면 확인, 실패 시 원본 Document/Undo/Redo 보존 | TC-E6-UNIT-003/004, E2E-001 |
| NFR-E5/E6-01 | 도면 `도면` 그룹 JSON, `작업 → 선택·편집 도구` 회전, 공용 Drawer(#127/#138)·원본 DXF/Current/DB/서버 API/인증·기존 Export 계약 불변 | Viewer E2~E4 + TC-E5/E6 |

**제외**: Scale/Shear/Z/Mirror, JSON 자동 서버 저장/가져오기, 다른 Renderer/DWG, 레거시 JSON v3의 원본 출처 자동 인증, 복원 이전 Undo 재생. [설계](Issues55-56.md) · [ADR-063](Decisions.md). CI와 실도면 수용은 별개.

---

## #139/#138/#137 Viewer 통합 요구사항 (2026-10-31, v0.47.5 후보)

R-139: R2007+ UTF-8/BOM 우선, 구형 ANSI_949/932/936/950/12xx 엄격 판정, 오류 원인 분리, 기존 한글 TEXT/MTEXT WCS 검색 결과 보존. R-138: Layer/Outline/Tools/TEXT 공용 이동 패널, 원래 Drawer edge/독립 z-order/Reset/키보드/ESC/compact dialog 및 Canvas 재초기화 0. R-137: Viewer 좌측 상단 첫 링크로 전체 목록(/) 이동, 기존 버전 목록 링크 유지, 미저장 작업 이탈 확인. 자세한 구현 경계 [Issues137-139](Issues137-139.md). 현장 실증 별도.

---

## #88/#90 M6/M7 영속 메모 링크·전체 검색 (2026-10-31)

M6 #88: 승인된 단일 영속 메모의 Version+UUID URL 복사, 로드/권한/원본 SHA/WCS 검증 후 카메라 포커스, 숨김 상태 임시 강조, 실패 시 안전한 안내. M7 #90: `/` 검색 대상 메모 분리, Current 기본/이전 Version 선택, Site 기반 DB 전체 검색·페이지/그룹/작성자/완료/마감일 및 M6 링크 이동. 세션 메모 비공유, 도면 Current-only 변경 금지. 수용기준 [Issues88-90](Issues88-90.md); 테스트 작성 시 NOT RUN.

---

## #84 M3 + #167 S6 Origin-aware CAD Memo/Reset (2026-10-31)

- #84: Version/SHA Scope 내 서버 영속 APP_CREATED 객체 또는 canonical 검증 SOURCE handle에 FREE 메모를 명시적으로 연결한다. local/WCS 두 좌표를 분리해 이동·회전 시 World를 서버에서 재산출하고, 대상 삭제는 마지막 World WCS를 유지하며 BROKEN_ANCHOR로 표시한다. 작성자-only Memo 변경·G7 Site Grant·CSRF/Origin·CAS/Audit 불변.
- #167: Viewer 작업 메뉴(#127)의 DXF 기반 객체만 초기화와 전체 초기화 두 명령은 각각 데이터 범위·개수·현재 Version 설명/확인을 제공한다. SOURCE_ONLY는 원본 Scene 작업 상태만 복귀시키고 APP_CREATED/FREE Memo를 보존한다. ALL은 서버에서 현재 Version 대상 전체 live IDs/Revision snapshot을 검증한 후 모든 Memo/Outline을 soft delete+감사 한 거래에 반영한다. 타 Version·원본 DXF·Current·immutable READY Scene·기준 정보 변경 절대 금지.
- 새 빈 Greenfield baseline/Prisma 관계/거부 테스트, 기존 설치 자동 DB 갱신 없음. #172 Memo Editor 공동 수정 정책/실 CAD·현장 #96/#113 미완료를 합성 CI로 우회하지 않는다. 상세 [Issues84-167](Issues84-167.md).

---

## #166 Scene S5 — 구현 전 요구사항·수용 경계 (2026-10-30)

기준 Main `bdde565`의 S0~S4를 소비한다. 최신 #160/#166 Owner 정책이 과거 일반 작업의 `mappedSource > 0` 전면 게이트보다 우선한다. 아래는 구현 지시이며 PASS 기록이 아니다.

| 요구 | 구체적 수용 기준 | 시험 |
| --- | --- | --- |
| SC-S5-01 / AC-S5-01,02 | 일반 Click/Modifier/Box는 검증된 Scene Stable ID/Origin을 사용한다. Canvas RENDER는 DXF_IMPORTED 렌더 객체 단위이며 SOURCE(정밀 Handle)/GENERATED(APP_CREATED)와 구분한다. 병합 Mesh/LineSegments/BLOCK은 표시된 렌더 객체 전체가 단위이고 개별 원본 Entity 선택을 주장하지 않는다. Layer/Undo/전환/dispose에서 stale 선택 제거 | S5-01,02,07 |
| SC-S5-02 / AC-S5-02,05 | 원본 Worker 실패·Handle 부재·mappedSource=0·READY Scene에서도 지원 렌더 객체 선택/생성/목록/자유 WCS 메모 가능. 정밀 원본 모드는 별도 명시 진입이며 SHA/Handle/mapping/canonical 기존 검증을 보존한다. 렌더 수를 mappedSource로 보고하지 않는다 | S5-02,06,07 |
| SC-S5-03 / AC-S5-03 | 지원되는 유한 WCS XY 평면 Line/LineLoop/LineSegments 및 평면 triangle Mesh에서 APP_CREATED 생성. drawRange/index/world matrix 반영, 비평면/Points/불량 index/퇴화/자기교차를 허용 범위에 따라 거절한다. CONVEX와 PRECISE의 폐영역·hole·0.02 WCS tolerance 계약을 구분하고 렌더 기하 결과를 원본 CAD 정확성으로 주장하지 않는다 | S5-03,04 |
| SC-S5-04 / AC-S5-03,04 | DXF_IMPORTED 표시/숨김·Translate·Rotate는 immutable 기준 Scene에 대한 별도 브라우저 명령/Undo 차분이다. 기준 bytes/Scene Artifact 및 원본 DXF/Current 불변. APP_CREATED는 기존 GeneratedDocument 생성·삭제·이동·회전 명령을 재사용한다. 혼합 Origin 변형/삭제는 전체 거절하고 일부만 실행하지 않는다 | S5-05 |
| SC-S5-05 / AC-S5-03,06 | APP_CREATED provenance는 선택적이며 render Stable ID를 sourceEntityIds Handle로 위장하지 않는다. 기존 Tree/세션 Memo/JSON 소비 경로에 Geometry·Version·Origin을 일치시킨다. Scene-derived JSON은 별도 명시 browser-only 경계, 기존 strict 원본 export parser/서버 attestation을 완화하지 않는다 | S5-04,06,07 |

권한/서버 Scope·CAS·Audit는 현행 그대로. S5 세션 편집에 신규 DB/API가 없으므로 서버 영속화·감사를 수행했다고 주장하지 않는다. #55 회전 UX/#56 JSON 편집 import/#65 타입/#71 확정/#73 영속 트리/#83 메모 저장/#84 연결 앵커는 중복 구현하지 않는다. 자유 WCS 메모가 기본이며 미래 anchor의 불일치/대상 삭제는 마지막 WCS 보존+BROKEN_ANCHOR, 임의 재연결 금지 계약을 유지한다. S6 reset·병합·GHCR·배포·실자료 사용은 제외한다. 구현·로컬 수용과 PR CI/현장 수용은 별도 상태이다.

---

## #164/#165 통합 Scene S3/S4 — 구현 전 요구·수용 게이트 (2026-10-30)

기준 Main `0e6e91c`의 #168 S0/S1/S2 계약을 재사용하여 단일 PR에서 파생 Scene 영속화 후 Scene-first Viewer를 연결한다. 다음 표는 구현 지시이며 실행 결과가 아니다. **CI 성공 관측 전 AC 완료 체크 금지**. #98 CadOutline/#83 Memo 독립 API 구현과 APP_CREATED 영속 복원 통합은 PENDING이며 본 PR이 이를 대신 완료하지 않는다.

| 요구/Issue AC | 이번 구현·수용 범위 | Test Case |
| --- | --- | --- |
| SC-S3-01 / AC-S3-01,03 | 기존 Scene scope/Stable ID/Origin 및 CUSTOM_DTO 검증 재사용. Version의 실제 source SHA와 builder/renderer/schema/frame 결속, immutable bytes+manifest·CurrentScene revision CAS, READY 게시 | SC-09,10 |
| SC-S3-02 / AC-S3-02,05 | Local/Mock S3 prepare→readback verify→DB pointer/audit commit. 실패·stale·중복·동시성에 기존 READY와 원본/업무정보 보존. orphan 추적·유예 GC 계약 및 재시도 | SC-10,11 |
| SC-S3-03 / AC-S3-04 | 신규 쓰기는 기존 #96 G7 gate/Session/Role/실 Version Site/Origin/CSRF/Audit 재사용. gate OFF에서 익명 쓰기 금지; 잘못된 Scope·권한·byte/schema 입력 거절. APP_CREATED/Memo CRUD 중복 금지 | SC-12 |
| SC-S3-04 / AC-S3-06 | 신규 Greenfield baseline과 격리 migration/기동 계약. 현행 정확 baseline 호환 분리, 임의 schema drift 허용 금지. 실제 DB에 적용하지 않음 | SC-13 |
| SC-S4-01 / AC-S4-01,02 | READY Scene 전송·검증·복원 후 Layer/WCS/Fit/Zoom/문자 검색. 새 context/reload에서 original GET=0, converter 호출=0, parseDxfOutlineIndex=0을 각각 관측. renderer UUID 대신 domain ID 사용 | SC-14,15 |
| SC-S4-02 / AC-S4-03 | missing/corrupt/incompatible/unavailable 상태와 명시 생성·재생성 안내. 자동 원본 다운로드·재파싱·업무정보 삭제 금지. 기존 dxf-viewer의 사용자 명시 fallback 보존 | SC-16 |
| SC-S4-03 / AC-S4-04,05 | Version/renderer/reload/abort/resize/fullscreen 및 cleanup 회귀; #126/#127/#138 UI 규약. 미지원 source 진단/정밀 선택 기능은 구체적 disabled 사유. APP_CREATED·메모 연결은 기존 책임과 미구현 범위를 표시 | SC-15,16,17 |
| SC-S4-04 / AC-S4-06 | Typecheck/Lint/Unit/Integration/Build/E2E와 실제 역할/실패 기록 후 단일 PR·CI 시작. 현장 2PC·실 DXF/DRM·배포와 합성 Browser 2context를 구분 | SC-18 |

일반 Scene 읽기는 기존 공개 CAD 정책을 유지하되 G7 AUTH가 활성화된 경우 요청별 Session/Version Site 읽기 권한을 확인한다. 읽기에 쓰기 전용 CSRF·Editor 권한을 강제하지 않는다. 최초 변환/재생성은 명시적 작업이며 client bytes는 미신뢰 입력이다. Manifest SHA 일치는 DXF 기하 동등성·서버 canonical attestation 증명이 아니다.

제외: S5 일반 선택/편집 gate 전환, S6 reset, #98/#83 CRUD/DDL, 병합·GHCR·배포·실 DB/storage/migration 활성화·이슈 종료. #164/#165 전체 AC에서 독립 업무 영속 의존 부분은 잔여로 남긴다.

---

## #161–#163 CAD Scene S0/S1/S2 — 구현 전 요구·AC (2026-10-30)

최신 Owner #160 정책과 이번 사용자의 **단일 PR** 지시가 과거 독립 PR/전면 Source mapping gate보다 우선한다. S0→S1→S2 순서를 같은 PR 안에서 지킨다. 원본 특정 Entity 재계산에 필요한 검증만 조건부로 유지하며 S5 일반 선택 UI 구현은 후속이다.

| 요구 | 구현/수용 기준 | 시험 |
| --- | --- | --- |
| SC-S0-01 | 순수 SceneAsset/SceneObject/AppObject/CadSceneObjectRef 계약; DXF_IMPORTED/APP_CREATED 불변 생성 Origin, optional sourceRef/derivedFrom, Version/source SHA/Scene schema/builder/WorkingRevision/상태 검증; renderer uuid는 관계키 금지 | SC-01 valid/invalid/중복/위조/타 Scope |
| SC-S0-02 | 원본·immutable 기준 Scene·working delta·APP_CREATED·Memo 독립 수명, Reset/CAS/Auth/CRUD 소유권 및 포맷 후보 ADR | SC-02 문서/도메인 계약 |
| SC-S1-01 | 실제 Three adapter 변환 직후 render tree와 GeneratedDocument에 새 계약 적용. 동일 source/builder/schema에서 재현 가능한 app ID; handle 없는 개체/반복 INSERT/병합 BLOCK에서도 ID를 생성하며 source 연결은 확인 가능할 때만 부여 | SC-03 실제 tree/경로 ID + SC-04 Generated 이력 |
| SC-S1-02 | SOURCE↔DXF_IMPORTED, GENERATED↔APP_CREATED 명시 호환; 생성·복제·계산 결과는 APP_CREATED, 편집/Undo/Redo/show-hide 뒤 Origin/ID 보존. 기존 읽기 전용 SOURCE/혼합 edit 정책 유지 | 기존 selection/generated/memo/JSON 회귀 |
| SC-S2-01 | 실제 three-dxf-viewer@1.0.44 getFromPath synthetic DXF → bytes → 새 Browser/Three context 복원. Three JSON/GLB/glTF/전용 포맷 실제 비교, geometry/material/text/layer/hierarchy/selection trace/WCS 한계 공개 | SC-05 Browser PoC |
| SC-S2-02 | asset bytes SHA/길이와 trusted 기대 Version/source/builder/renderer/schema/frame 검증 후 복원. 잘못된 format/손상/중복 Origin-ID/앱 overlay 혼입·외부 자원 로딩 차단 | SC-06 음성 시험 |
| SC-S2-03 | LINE/CIRCLE/ARC/LWPOLYLINE/nested·repeated mixed BLOCK/TEXT/MTEXT/large WCS fixture의 충실도·크기·압축·시간 및 실패를 기록. S3 manifest/CAS/rebuild/성능 예산을 제안하되 운영 활성화하지 않음 | SC-07 계측표 |

범위 제외: 신규 DB/Prisma/API, 정상 로더의 Scene cache cutover(S3/S4), S5 편집/선택 gate 변경, S6 reset 실행 UI, 사용자 GLB export(#91), 실제 DXF/DRM H0~H3, 배포/GHCR. 기존 Auth/Site/Audit 및 원본 DXF bytes/Current/Version을 변경하지 않는다. 합성 PASS와 CI/현장 수용은 별도 상태이다.

---

## Issue #109 현행 신규 설치 요구사항 (2026-10-30; #153 이후 개정)

- FR-109-01: **기존 기본** `src/docker-compose.yml`과 HTTP 포트 3000, `docker compose --env-file .env -f src/docker-compose.yml up -d --pull always` 명령으로 별도 사전 수동 SQL/Seed/24시간 서명 작업 없이 새 볼륨에 신규 설치.
- FR-109-02: 데이터 원본/구 이력 0, final CAD/G7 Auth Schema 단일 baseline. Docker 재시작에 DB/CAD/Role/Site/Audit 유지. 다른 내용이 있는 볼륨·marker 없는 DB·부분 설치·Schema drift·이미지 정합성 위반은 fail-closed; 구 DB 삭제·업그레이드 금지.
- FR-109-03: 최초 실행에서 `/g7-runtime/setup`으로 이동, 웹 최초 관리자 설정. UID 소유 0600 host setup-code 1시간, Origin/Host/CSRF·재시도 제한, Admin 단일 생성·Role+Audit atomic, 재사용 불가, 초기 비밀번호 강제변경.
- FR-109-04: 초기 Site 0개 상태에서도 Admin 글로벌 관리 기능으로 사업부→제품→사업장/법인을 생성한다. Admin 본인에게 해당 Site Grant를 명시 부여한 뒤 동→층을 생성한다. User Site Grant는 사용자별 명시 설정이며 미할당 Site의 기준정보·CAD 쓰기는 거부한다.
- FR-109-05: Viewer 익명 읽기·CAD 등록/Current/삭제 password·기존 Session(8h/30m/3개)·Role/Site/CSRF·감사 원자성·부정 접근 차단을 유지. Owner 24h 서명 갱신 없이 일반 계정 사용; 설치/Schema/릴리스 일관성은 매 요청 확인.
- FR-109-06: 버전 0.44.2 신규 릴리스 후보와 App/Migrator 이미지 쌍 식별. 실제 OCI Digest/Source 독립 검증 및 LAN 2PC/DXF 수용은 Owner 현장 업무이며 CI 성공으로 대체 불가.
- AC: Unit/Integration/Playwright 신규설치 UI + Docker App/Migrator 최초 설치/재시작·CRUD·실패 주입, Typecheck/Lint/Build/E2E가 PR CI에서 실행. 필수 테스트를 생략하거나 과거 실패를 성공 처리하지 않는다. Issue #109은 실제 수용 전 OPEN.

---

## #153 Greenfield 요구사항 (2026-10-29)

- FR-GF-001: 기존 저장된 데이터 입력 0; 새 독립 DB/CAD 볼륨에 현재 기능만 설치.
- FR-GF-002: 최종 CAD/Auth 초기 Schema·필수 보안 트리거/FK·무결성 검증, 이미 초기화된 DB 재설치 거부.
- FR-GF-003: 일회성 Admin 생성·초기 비밀번호 변경·Site/Role Grant·Session·Origin/CSRF·Audit.
- FR-GF-004: 별도 보관 DXF 수동 업로드 및 신규 Version/Current/삭제 비밀번호/Viewer 동작 확인.
- FR-GF-005: 신규 Owner 서명에 현재 Release App/Migrator Digest·Site·Origin·유효기한/Scope만 필수; 과거 DB Migration/HOLD/Snapshot/rollback pair는 필요 없음.
- AC: 신규 빈 DB + 합성 DXF + LAN 수용으로 검증하며 기존 DB·데이터 호환 테스트는 제외한다.

# 상세 요구사항

## FR-G7-153 — 실제 운영 경로 통합 요구사항 (2026-10-29)

- FR-153-P2-SITE: 승인 Site의 업무 active 상태와 Runtime 신뢰 유효성을 분리한다. Admin의 정상 비활성화 후에도 로그인·관리·재활성화 및 다른 활성 승인 Site의 CAD 쓰기가 동작해야 한다. 비활성 Site 쓰기와 누락/미승인 Site는 계속 거부한다.
- FR-153-P2-LOCK: Migration/Restore 실행 프로세스 SIGKILL·재시작 후 문서화된 명시 복구가 lock 잔재 때문에 막히지 않아야 한다. 살아 있는 동시 실행은 계속 차단하며 HOLD·동일 Snapshot·서명/Scope/Schema/CAD/Audit 검증은 보존한다.

- FR-153-A: 기존 G2/G3 Auth/Session과 G4 Role/Site/Audit를 실제 별도 Runtime API와 로그인·운영 화면에 연결한다. 초기/복구 계정은 명시 CLI, 8h/30m/3개 Session, 만료·강제 회수·비활성화·초기 변경·HttpOnly/SameSite·Origin/CSRF·실패 제한을 보존한다.
- FR-153-B: 기존 CAD 익명 GET과 Viewer를 보존한다. Runtime CAD 등록/Current/DELETE는 현재 DB Session·Editor/Admin·명시 Site·Version 소속 및 별도 Write Scope를 검증하며 DELETE 암호도 유지한다. 기준정보·재분류 변경을 통한 Site 우회도 차단한다.
- FR-153-C: 변경과 안전한 UTC Actor/Action/Target/Revision/Request ID Audit를 같은 거래에 저장한다. 거부/실패도 기록하며, Audit 장애로 업무 변경이 남아서는 안 된다. Append-only·365일 보존·민감정보 미기록, 자동 purge 미노출을 유지한다.
- FR-153-D: 기존 CAD 6개와 격리 Auth 7번째 Migration의 이력/체크섬/Schema/FK를 검사한다. 합성·격리 Clone에서 실제 적용·중단/실패·재실행·동일 DB/Local CAD/versioned S3-export Snapshot Restore를 실행하고 이전 6개 Schema 호환성을 확인한다. 실제 OCI 이전 이미지 실행과 현장 전환은 별도 현장 선행조건이다.
- FR-153-E: 새 Runtime Gate는 기존 pure R0와 분리한다. 기본 OFF, 별도 로컬 Trust·Owner 서명·릴리스/Schema/Site Scope·24h 이내 유효기간·복구 HOLD를 검사하고 Auth와 CAD Write를 구분한다. 설정/검증 실패는 BLOCKED이며 Preview/Staging 권한을 운영으로 승격하지 않는다.
- 범위: #153 단일 구현 브랜치/PR과 최신 HEAD PR CI 시작. Owner Managed QA 적용, 신규 Issue·실 운영 변경·정식 게시·Tag·병합·배포 없음. DXF/DWG·원본 SHA/Version/Current·Outline/Memo 호환성 유지.

## FR-G7-S3-5R0 — Owner Managed 릴리스별 오프라인 승인 형식 검사 (2026-10-28)

- FR-R0-001: #142/#151 현장 Owner 수용 완료 보고는 공개에 `OWNER_ATTESTED_FIELD_ACCEPTANCE_COMPLETE`, 외부 독립 재검증 `NOT_EXTERNALLY_VERIFIED`; 실 증거·키·Digest/Hash/ID/경로·개인정보의 외부 반출 금지. 일반 수용이 릴리스별 운영 GO가 되지 않도록 구분한다.
- FR-R0-002: S3-5 릴리스별 `decision`, Scope/Schema/Source+Rollback Source, App/Migrator+Rollback 4개 distinct OCI digests/버전, SNAP/Epoch/CR, Owner 승인ID, Operator 및 다른 Rollback Operator, 승인/유효 UTC·24h 이내 window를 필수화. 매칭할 C0의 이전 서명/17 Receipt 및 별도로 신뢰된 현장 Release Identity·Scope를 요구한다.
- FR-R0-003: 외부 Packet의 Key 신뢰 금지. 현장 별도 승인된 Ed25519 Owner/QA Roots로 C0 영수증과 새로운 Owner Release-Specific Signature를 검증; Release·Scope·Window·Owner 서명 변조/미완료 C0/NO_GO/실제 운영 승인없는 경우 `BLOCKED/PENDING`.
- FR-R0-004: 합성 긍정도 `LOCAL_RELEASE_DECISION_CONSISTENT_NOT_ACTIVATED`, `operationalGo/authEligible/writeEligible/runtimeActivated=false` 등 운영 허가 Bool 불변. 결과는 고정 Reason/상태만, 민감 입력 Echo/로그 금지.
- NFR-R0-001: 순수 신규 모듈/합성 Unit/문서/오직 정확 미게시 15개 Path·Squash Title, CI + Owner Review 게이트. `src/prisma/**`, `preflight.ts`, 기존 API/Runtime Route, Dockerfile/Compose/Nginx/.env, 원본 증거, GHCR/운영 실행에 변경 0.
- FR-R0-005: 별도 #153 실제 S3-5 릴리스별 Owner GO·이미지/DB/보안 Rollback 검증 이전 운영 Auth/CAD Write·Prisma·배포 금지.

## FR-G7-S3-4C0 — Owner Managed 현장 비반출 영수증 Trust Binder 준비 (2026-10-28)

- FR-C0-001: 프로그램/합성 템플릿만 승인된 방법으로 현장 반입. 실제 OCI/SQLite/CAD/S3 증거·Registry/Source/해시·실 EV/QA/SNAP/CR·서명·Trust Anchors·신원/URL/Path/Secret은 GitHub/CI/채팅 반출 금지; 현장 Owner가 내부 보존·권한·폐기·검증을 관리한다.
- FR-C0-002: 기존 B2-5 `DISPOSABLE_EVIDENCE_RECONCILED_NOT_SITE_PROOF` 미신뢰 Packet 17개 체크가 완결되어야 하고, Check/EV 매칭 17개 영수증의 bytes(Uint8Array 1~65536 B)와 선언된 SHA-256을 직접 비교한다. Source/Schema/SNAP/Epoch/CR/OCI 4 역할 Digest 바인딩 변경, 원본 누락/중복/위조는 BLOCKED.
- FR-C0-003: 출처가 외부 입력에 포함되지 않은 별도 승인된 현장 Ed25519 Owner/QA 신뢰 공개키 2개로 Canonical 서명문을 검증. 잘못된 키·동일 키·누락·바꿔치기·기한/UTC/서명 변경/손상은 BLOCKED. 현장 시각은 사이트의 신뢰 가능한 시계를 호출자가 제공; Code 자체가 인가자·신뢰루트를 판별하거나 실제 인간 독립 QA를 입증하지 못하는 한계를 명시한다.
- FR-C0-004: 형식 미완료 `PENDING`, 결함 `BLOCKED`, 일치 `LOCAL_SIGNED_RECEIPTS_CONSISTENT_NOT_SITE_GO`만 출력. 임의 원본 Bytes/사용자·EV/QA ID/Hash/Key/Signature/Path를 Reason이나 Response로 반사하지 않고 실제 Source/Registry/Restore/운영·Auth/CAD Write GO 플래그는 항상 false.
- NFR-C0-01: 순수 Unit·문서 및 Owner Managed CI 보완으로 기존 15개에 `src/tests/e2e/issues124-126-127.spec.ts` 1개를 더한 정확 GHCR 미게시 16개 Path 범위만 변경. `src/prisma/**`, 운영 API/Compose/Nginx/Dockerfile/기존 CAD 쓰기, 실제 Site Data/Registry 접근/GHCR Publish/Owner GO 전부 금지. S3-5 별도 릴리스별 Owner 승인 전 개발 코드 병합만으로 활성화 금지.
- FR-C0-005: 실제 B2 현장 QA/Writer/Snapshot/복구·Rollback 실증 및 현장 증거 승인 여부는 **별도 수행해야 하는 운영 AC**. 이 PR의 서명 테스트/합성 CI 성공으로 B2 실제 수용을 대체하지 않는다.

## #142 S3-4-B2-5 — 합성 증거 참조 검증 요구사항 (2026-10-28)

- 정확한 17 S3-4-A 체크의 PASS/FAIL/NOT_RUN/CANCELLED와 별도 untrusted Ledger의 EV/QA/SNAP/Source Epoch/Schema/4 OCI Digest/UTC 바인딩을 대조한다. 모든 이름·상태·식별자와 필드를 엄격 검사; 중복, 누락, 위조, 교환, 순서 오류, 비정상 Status, 비밀/경로 입력 시 BLOCKED. NOT_RUN은 PENDING, 성공도 DISPOSABLE_EVIDENCE_RECONCILED_NOT_SITE_PROOF만 반환한다.
- 어떤 결과에서도 실 QA·Registry·Snapshot·Migration·Restore/Rollback·Owner GO/runtimeActivated 플래그는 false. 실제 사내 출처 증명과 B2-5 현장 수용, S3-4-C/S3-5/운영 Auth 활성화는 완전히 별도이며 Owner 승인 필요.
- B2-5 개발 PR 변경은 Runbook 포함 승인된 15개 Path로만 제한, 활성 SQL/배포·이미지 게시 금지.

## #142 B2-4 — 격리 Restore/Rollback Byte Replay 요구사항 (2026-10-28)

- FR-G7-B2-4-01: 정확 Scope/SNAP/Epoch를 가진 합성 `source/candidate/rollback` SQLite·Local CAD·S3 Export·Marker의 Byte Buffer 검증, 객체 개수/DB Version·Locator/S3 claimed VersionId 일대일 일치, Local·S3 백엔드 모두 포함, 수정/누락/중복/초과 바이트 fail closed. 복귀 DB는 Source SQLite 바이트와 `Buffer.equals` 일치 필수, Candidate는 7번째 Auth 후보가 적용된 CAD 보존·Auth/Audit 불변식을 기존 B2-3 검증기로 확인.
- FR-G7-B2-4-02: 원본 App/Migrator 및 Rollback App/Migrator 4-role OCI locally digest-pinned manifest/config, Source/Version/Schema/Role/플랫폼 계약은 기존 B2-1 검사기로 비교. 태그만 있는 ref/역할 누락/잘못된 rollback schema/상반된 claim은 `OFFLINE_OCI_PAIR_BLOCKED`. Real Registry/Signer/실행/호환성 입증 `rollbackCompatible:false`.
- FR-G7-B2-4-03: 임의 파일경로·실 CAD·DB/S3/OCI I/O, Writer stop, 온라인 backup, 운영 Prisma Migration/Restore·Rollback/OCI Pull/Compose/Nginx/실 RTO/RPO 측정 불허. 동일 `SNAP-*`는 주장형으로만 취급하여 `sameSnapshotRestored:false`, `restoreExecuted:false`, `rollbackExecuted:false`, `operationalGo:false`. #142/#109/#96 OPEN/BLOCKED.
- NFR-G7-B2-4-01: 명시 15개 파일과 정확 `G7-S3-4B2-4-NO-GHCR` Squash 제목만 publish=false, 운영 Prisma/배포/서비스 변경은 예외 불허. 합성 테스트 완료 후 최신 PR HEAD Codex 리뷰/CI 게이트, Owner 별도 승인 전 병합·GHCR 금지.

## #142 B2-3 P2 — Audit 행 보존 강제 요구 (2026-10-28)

- FR-G7-B2-3-06: Audit append-only 검사에서 UPDATE/DELETE 예외가 각각 발생하는지뿐 아니라 전체 `AuditEvent` Row가 변경 전과 동일한지 **각 시도 직후** 확인한다. 이미 변경된 행/삭제된 행/다른 행 부수 변경이 있으면 `AUDIT_NOT_APPEND_ONLY/BLOCKED`, `auditAppendOnlyChecked=false`.
- FR-G7-B2-3-07: 같은 이름의 `AFTER UPDATE/DELETE + RAISE(FAIL)` 악성 Trigger를 각각 합성 후보 SQLite에 넣어 실제 변경이 남는 경우를 차단하는 음성 회귀 추가. 기존 정상 BEFORE/ABORT Audit append-only 양성 유지, 메모리 Clone 외 I/O/운영 Migration/Writer/GO 금지.

## #142 B2-3 P2 요구 — Local Locator 실 소속 확인 (2026-10-27)

- FR-G7-B2-3-04: `CadFileVersion`의 Local `storage_path` 첫 UUID는 해당 DB Row의 `location_id`, 두 번째 UUID는 `id`와 일치해야 한다. 두 합성 DB before/after와 CAD Asset Claim에 동일한 잘못된 Locator가 있을 때도 `LOCAL_LOCATOR_OWNER_INVALID/BLOCKED`. S3 저장 Object UUID는 DB Version UUID와 독립이므로 동일성 강제는 금지.
- FR-G7-B2-3-05: `exact(unknown)` 타입 가드에서 명시적으로 null을 제외하고 `Object.keys/hasOwn`를 호출하여 TypeScript Typecheck/Docker Build를 정상 처리. B2-3 스키마·운영 API·Migration/전환 기능 변경 없이 기존 15-path no-GHCR 범위만 사용.

## #142 B2-3 — 격리 7 Migration·검증·장애주입 요구 (2026-10-27)

- FR-G7-B2-3-01: 활성 CAD 6개 원본 Migration SQL과 quarantined 6개 SQL 복사본의 동일성·7번째 Auth 후보의 운영 경로 부재 확인, gated Prisma CLI 일회용 DB에 정확 7개 Migration/완료 History·8 Auth Table 검증.
- FR-G7-B2-3-02: 합성 CAD Local DXF/S3-export DWG 2개 Version/Current/nextVersion·SHA/Storage Path 및 CAD 기준정보 7 Tables의 6→7 SQL 전후 완전 보존, FK·Quick Check 0·8 Auth Tables와 Audit UPDATE/DELETE 차단 증명. `assessS34B23DisposableMigration` 상태 양성은 `DISPOSABLE_SEVEN_SCHEMA_INVARIANTS_ONLY` 및 모든 Site/운영 GO false.
- FR-G7-B2-3-03: FK 위반·Version/Current/SHA 변경·Local/S3 Byte 손상·후보 Auth Table/Trigger 누락·가짜 Audit Trigger·7번째 SQL Transaction 실패, 미승인 입력/경로는 BLOCKED. 실제 DB/CAD/S3/Writer·운영 Prisma·GHCR·Nginx/Compose/배포/Auth/CAD Write 기능 건드리지 않음.
- NFR-G7-B2-3-01: 정확 B2-3 no-GHCR Squash 제목과 15개 명시 파일 allowlist만 publish=false, 활성 migration·Dockerfile/Compose/운영 Route 및 비허용 파일/Workflow는 거부. #142/#109/#96 OPEN/BLOCKED와 현장 수용 보류.

## #142 B2-2B — S3 Locator Unique 보완 요구 (2026-10-27)

- FR-G7-B2-2B-06: 정상 도면의 S3 object UUID와 DB Version UUID는 다를 수 있지만 모든 합성 S3 객체 Locator는 `CadFileVersion.storagePath` Unique와 일치해야 한다. 서로 다른 Version binding이 동일 S3 locator를 재사용하면 Byte/hash/VersionId 주장 및 DB ID가 달라도 `DUPLICATE_S3_LOCATOR/BLOCKED`.
- FR-G7-B2-2B-07: SQLite 합성 복제본의 `uq_storage_path` Unique 인덱스가 없는 경우에도 코드 독립 검사로 재사용을 차단하고, 서로 다른 S3 Object Locator 2건의 정합성은 수용한다. 실 운영 Source VersionId 인증/Writer 정지/Owner GO는 포함하지 않는다.

## #142 PR #145 P2 보완 — S3 Object Locator 독립성 (2026-10-27)

- FR-G7-B2-2B-04: S3 파일의 객체 경로 UUID와 DB Version ID의 동일성을 강제하지 않는다. 별도 합성 Object mapping의 `s3ObjectLocator`(정규형 `s3:bucket:cad/<object_uuid>/original.ext`)를 DB `CadFileVersion.storage_path`와 정확히 대조하고 파일 형식을 검증한다. 두 UUID가 달라도 올바른 바이트/위치/버전과 경로 매핑이면 합성 단계의 일관성 통과.
- FR-G7-B2-2B-05: S3 locator 누락·형식 오염·잘못된 Bucket/Object UUID 또는 Local object에 S3 locator 포함 시 fail-closed. 반환값에 실제 Bucket/Path/ID를 포함하지 않으며, DB/영속 Migration/실 S3 접근·운영 인증/쓰기와 분리. 실제 현장 입증 없이 운영 수용/GO 불가.

## #142 S3-4-B2-2B — Disposable Bytes 사전 검증 요구 (2026-10-27)

- FR-G7-B2-2B-01: B2-2A에서 BLOCKED인 writer/Source Epoch/SNAP 패킷은 다음 단계에서 수용하지 않는다. 새 입력은 별도 공급한 합성 SQLite·Local CAD/S3 export/marker Buffer와 1:1 opaque L/V key ↔ disposable DB UUID mapping으로 제한하고 임의 파일 경로·site credential·S3 network 요청 금지.
- FR-G7-B2-2B-02: SQLite Buffer SHA·실 quick_check/FK·전체 Location/Version/Current/next_version/locator, Local/S3 Bytes SHA/length·Marker SNAP/Epoch/VersionId **주장** 사이의 불일치·누락/중복·추가 private binding·지원하지 않는 Auth Schema를 안전 reason code/`BLOCKED`로 처리. 반환값에는 데이터·원본 경로·객체 Key를 포함하지 않는다.
- FR-G7-B2-2B-03: 모든 긍정 결과를 `DISPOSABLE_BYTES_CONSISTENT_NOT_SITE_PROOF`로 제한하고 `writerQuiescenceVerified/sameSnapshotVerified/sourceObjectVersionsVerified/provenanceVerified/operationalGo/runtimeActivated=false` 고정. 실제 현장 Source 입증 및 Owner GO는 별도 CR과 독립 원본 검증 후에만 가능.
- NFR-G7-B2-2B-01: 별도 Main 기반 Branch/PR, B2-2B 정확 no-GHCR Squash 제목·15개 명시 허용경로만 publish=false; Dockerfile/active Prisma/Route/Compose/Nginx/다른 Workflow 경로 fail-closed. PR 최신 HEAD CI/리뷰 확인 전 병합·GHCR/Issue 종료 금지.

## #142 S3-4-B2-2A — Writer Barrier 패킷 일관성 검증 요구 (2026-10-27)

- FR-G7-B2-2A-01: 동일 `SNAP-*`/Source Epoch/승인된 형식의 `OP-*`·`CR-*`·`BAR-*`, 시작·종료 UTC 및 `activeWriters=0/writesDuringCapture=0` 주장 불일치/캡처기간 초과 BLOCKED.
- FR-G7-B2-2A-02: SQLite backup hash 주장, FK/Current/Audit 무결성 0, DB Version/Location nextVersion, Local CAD/S3 **버전 지정** 객체 Key/hash/byte-count의 1:1 일치와 S3 Snapshot marker version 필요. 중복/누락/역할 혼동/미승인 필드는 거부.
- FR-G7-B2-2A-03: 패킷 형식만 검증하며 실제 원본 Reader·중지 임대·Snapshot/SQL·S3 API verification은 수행하지 않는다. 모든 검증/GO 필드 false, 현장 실증 없는 GO/운영 Auth/Write 금지.

## #142 S3-4-B2-1 — OCI 증거 Bytes 기초 검증 요구 (2026-10-27)

- FR-G7-B2-1-001: OCI App/Migrator/rollback App/Migrator 4개 manifest+config Byte digest, 선택된 Linux/amd64 단일 manifest, source/version/schema/role label이 사전 기대 identity와 맞는지 확인.
- FR-G7-B2-1-002: `latest`/태그 전용·다른 Registry/Index 미해석·Config 변경·잘못된 Role·Rollback 동일 Source/Version·라벨 부재를 `BLOCKED` 처리.
- FR-G7-B2-1-003: 로컬 bytes content-match는 Registry provenance·서명·rollback 호환성/실복구/Owner GO를 의미하지 않으며 6개 `false` gate 필드 고정. 사내 원본·접속 정보 비반출.
- FR-G7-B2-1-004: 활동은 비운영 pure source/합성 tests/docs+GHCR exact allowlist에 제한. 활성 Migration, Dockerfile/Compose, 실 G7 Auth/CAD 운영 기능·실 DB/CAD/S3 무변경.

## Issue #138 — 이동 가능한 Viewer 조회·작업 보조 창 공통 요구 (2026-10-27)

| 요구 ID | 정책 / 검증 |
| --- | --- |
| FR-VIEWER-138-01 | 기존 #127 그룹 메뉴 및 좌/우/하단 Drawer 초깃값 유지. 데스크톱 Layer/Outline Tree/TEXT Search+결과/Outline 생성·편집 및 후속 Viewer Memo 보조 창을 **제목의 전용 drag handle**로 자유 이동. 창별 독립 floating position·z-order/닫기/기본위치 복원, 동일 세션 재열기 위치 유지. |
| FR-VIEWER-138-02 | 본문 검색·Tree 선택·텍스트 입력·Canvas Pan/Zoom/영역선택/GENERATED WCS 이동·메모 drag와 패널 drag 분리. ESC 최상위 1단계, PointerCancel·unmount 정리 및 키보드/포커스 접근성. |
| FR-VIEWER-138-03 | Shell CSS pixel 위치 clamp 및 resize·200%·CSS/native fullscreen 안전, 320/375px mobile은 #127 단일 modal Drawer. 창/메뉴/로딩/확인 z-index가 hit-test/포커스를 방해하지 않음. |
| NFR-VIEWER-138-01 | 열림/이동/닫힘/복원이 Canvas DOM·Manager/Adapter·CAD GET·Worker·GPU 재생성 및 Layer/Selection/Undo/Search 상태 변경을 일으키지 않음. Renderer/DWG 기존 capability/운영 Auth·DB/API·원본 불변. |
| PROC-VIEWER-138-01 | 향후 새로운 Viewer 조회/작업 창의 모든 이슈 본문과 AC에 공통 `ViewerPanelPolicy.md` 적용 여부·예외 사유·메뉴/초기 edge/모바일·Drag 충돌·ESC·수명주기·테스트를 명시. 확인 모달/독립 페이지/툴팁은 기본 예외. |

[ViewerPanelPolicy](ViewerPanelPolicy.md), [#138](https://github.com/planner77/layoutManager/issues/138), ADR-053-R1 참조. 기존 #26/#40/#43/#127 완료 범위에 증분 적용할 별도 작업이며 이 문서 갱신은 기능 완료를 뜻하지 않음.


## #109 S3-4-B1 격리 복원본 무결성 요구 (2026-10-27)

- FR-G7-S3-4B1-01: 일회용 `/tmp/cad-g7-s3-b-*`만, UID/0700/0600·Symlink/FIFO 차단 및 local/S3-export 경로 traversal 불허. 운영 DB/CAD/S3 접근 경로 없음.
- FR-G7-S3-4B1-02: readonly SQLite quick_check, FK 0, Current↔Version same owner, nextVersion, 실제 원본 bytes SHA/length; local+S3-export 두 종류 반드시 검증. Candidate Auth schema marker와 실제 table 경계 대조.
- FR-G7-S3-4B1-03: 실패시 BLOCKED, 성공도 ISOLATED_INTEGRITY_ONLY/NO-GO 고정. Snapshot ID는 원본 단일 시점의 독립 증명이 아니며 실 증거·OCI B2 단계로 이관.
- 새 운영 Migration/Compose/.env/GHCR 이미지 릴리스 변경 없음.


## #109 S3-4-A — 오프라인 증거 패킷 Requirements (2026-10-27)

- FR-G7-S3-4A-01: App/Migrator/rollback OCI digest 형식뿐 아니라 동종 version/source·후보 schema ID·commit과의 모순을 fail-closed; `latest`는 digest가 아니다.
- FR-G7-S3-4A-02: 17개 검증 결과 Status(FAIL/CANCELLED/NOT_RUN/PASS)와 사내 `EV/QA` 식별자 및 UTC 테스트 시간; DB/CAD/S3 복원 관련 체크는 같은 `SNAP`를 필수로 확인. 빈값·불일치·unknown field 거부.
- FR-G7-S3-4A-03: 입력 원본은 repo 밖 UID 소유 0600 절대경로, 결과는 상태·카운트·사유 코드만. 원문 도면/사내 로그/주소/Secret 반출 없음.
- FR-G7-S3-4A-04: 완성된 패킷도 Owner GO가 아니며 `operationalGo=false`/`runtimeActivated=false` 고정. 실제 Registry/복구 실증은 B/C, 현장 활성화는 S3-5.
- 운영 Migration·Auth/Write/Compose·Nginx/실 DB·CAD·S3·GHCR 이미지 신규 게시 0.


## Issue #109 S3-3 — CAD API 권한·Audit 원자성 준비, 운영 OFF (2026-10-27)

- **기능:** 기존 CAD Multipart POST·Current PUT·Version DELETE에서 서버 DB의 최신 Session/Role/Site를 같은 Prisma Transaction 안에 재조회하고 승인된 Editor/Admin+Site만 쓰기 허용한다. DELETE는 기존 삭제 비밀번호도 요구하며, CAD DB 변경과 CAD_UPLOADED/CAD_CURRENT_CHANGED/CAD_VERSION_DELETED Audit INSERT 중 하나라도 실패하면 DB를 롤백한다. 기존 업로드 보상·삭제 Job, 익명 GET/Viewer·CAD 데이터 규약은 유지한다.
- **운영 차단:** `NODE_ENV=production`에서는 S3-3 프리뷰 활성화 불가. 정확한 S3-2 disposable DB/marker/7 migration, loopback origin, `G7_S3_AUTH_API_PREVIEW_ONLY=true`, `G7_S3_CAD_PREVIEW_ONLY=true`, `G7_AUTH_ENABLED=false`, `G7_CAD_WRITE_CUTOVER_ENABLED=false` 조건만 격리 시험 허용. 별도 Prisma Client와 0700 root 하위 로컬 CAD 저장소 이용. 운영 Migration·실 DB/CAD/S3·Compose/Nginx/.env·GHCR 게시·인증/쓰기 활성화 없음.
- **시험·잔여:** synthetic integration(Unit) 검증 코드 추가; 실제 PR CI는 시작 전이므로 결과 `NOT RUN`. 일회용 Preview Cookie의 Path는 `/api/g7-operational`이므로 다른 CAD 경로의 프로그램 시험에서는 테스트용 Cookie를 명시적으로 넘기며 운영 브라우저 인증이 활성된 상태는 아님. S3-4는 OCI/운영 Migration/실복구·신뢰 release binding, S3-5는 릴리스별 Owner GO 및 현장 수용. 기존 유사범위 PR #128은 미병합·충돌 상태이며 자동 병합하지 않는다. #109/#96 OPEN/BLOCKED.
- **후속 정확 Squash:** `#109 | S3-3 Isolated CAD write and Audit [G7-S3-3-NO-GHCR]` 및 개별 파일 allowlist만 GHCR 미게시. 내부 로그/비밀번호/IP/실 도면 반출 금지. [S3-3 Runbook](../src/deploy/g7-s3/S3-3.md).


## #109 S3-2 운영 Auth/Admin 예약 API 요구 추적 (2026-10-26)

| ID | 계약 | 검증 |
| --- | --- | --- |
| FR-P4-G7-S3-2-01 | G3 Login/InitialChange/Session/Change/Logout API 및 독립 `cad_g7_s3_session` Cookie Path, 원래 `cad_session` 거부 | G7-S3-2-001/002 |
| FR-P4-G7-S3-2-02 | G4 Role/Site/SpecialGrant grant/revoke/disable, 현재 Session/DB 권한·CSRF·Audit 및 제한적 감사 조회 | G7-S3-2-003~005 |
| FR-P4-G7-S3-2-03 | 명시적 Admin Bootstrap/Recovery CLI에서 비밀번호 Secret/nonce/Session 회수+감사 원자성, 운영 startup 미호출 | G7-S3-2-006 |
| FR-P4-G7-S3-2-04 | G4 Admin users:manage+Audit 선행 인가, 비밀번호 KDF 후 원자적 계정 생성+ACCOUNT_CREATED Audit; 새 계정 Role 0/mustChangePassword=true | G7-S3-2-007 |
| FR-P4-G7-S3-2-05 | Live Operating DB 대신 G7-S3 disposable Prisma + UID/root/marker/URL/Schema/FK 검증, 데이터 오염 시 503 | G7-S3-2-008 |
| NFR-P4-G7-S3-2-01 | 프로덕션 `NODE_ENV=production`에서는 env와 관계없이 404, nonproduction에서도 127.0.0.1·추가 test flag·Auth/Write OFF, 기존 CAD URL 무변경 | G7-S3-2-009 |
| NFR-P4-G7-S3-2-02 | S3-4 실제 Release/Operation 승인 전 프로덕션 Route Auth/API/정식 Migration/Compose/Nginx/GHCR·실 DB/CAD/S3 변경/ON 없음 | S3 Runbook/PR scope |
| NFR-P4-G7-S3-2-03 | 정확 Squash `#109 | S3-2 Operational Auth/Admin API [G7-S3-2-NO-GHCR]`·23개 파일 허용 시만 GHCR skip, 그 외 fail-closed | G7-S3-2-CI-001~004 |


## Issue #57 — L1 구조화 로깅 요구 및 근거 (2026-10-27)

| ID | 기준 | 테스트 |
| --- | --- | --- |
| FR-57-01 | 기존 writeLog 단일 emitter, 업로드 stage/첫 실패/requestId/공개 JSON·HTTP header 보존 | TC-OBS-001~007, TC-LOG-004 |
| FR-57-02 | Schema v1/안전 확장 field allowlist, LOG_LEVEL/FORMAT·warn/error 동일 라우팅 | TC-L1-001/002/003 |
| FR-57-03 | 임의 Error/stack·CRLF·Secret·path/Locator/CAD bytes stdout/stderr 미노출 | TC-LOG-003/005, TC-L1-002 |
| FR-57-04 | Health 200 debug-only/503 error, app·framework·CLI 출처 명확히 구분 | TC-L1-004, Issue57 inventory |
| FR-57-05 | 기존 업무 API/DB/Viewer/Prisma/G7 Auth 불변, 영속 로그/조회 권한 후속 분리 | 기존 Unit/Integration/E2E, diff |


## Issues #124/#126/#127 요구 (2026-10-26)

FR-124-01 홈 전용 sticky+compact 및 기존 Current/검색/anchor 보존, FR-126-01 DXF Three 기본/explicit/DWG 호환, FR-126-02 source 실패와 분리한 단발 renderer fallback·수동 탈출·자원/임시작업 보호, FR-127-01 두 정보+접근 가능한 설명/그룹 명령, FR-127-02 상태 독립 overlay Drawer/ESC/focus/Canvas 보존. 세부 요구와 원격 AC 전체의 추적은 [Issues124-126-127](Issues124-126-127.md) 기준. G7·운영 DB/API·원본 불변.


## Issue #109 S3-1 — 운영 인증 Schema·정식 Migration Candidate·이중 Gate 요구 (2026-10-26)

| ID | 요구사항 | 검증 |
| --- | --- | --- |
| FR-P4-G7-S3-1-01 | 운영 Prisma Schema에 G1~G4 8개 모델/정확한 CAD FK·Index, 기존 CAD 모델/원본·Version·Current·SHA/삭제 hash 변경 없음 | G7-S3-001/003 |
| FR-P4-G7-S3-1-02 | CAD 6개 원본 Migration과 바이트 동일한 이력 + 신규 additive S3 `202610260002_g7_operational_auth` 정식 SQL 후보. 기존 자동 운영 Migrator 이력에는 추가 금지 | G7-S3-001/002 |
| FR-P4-G7-S3-1-03 | Prisma CLI는 테스트 전용 canonical/UID 소유 `/tmp` fixture·DB/marker/두 URL·명시 Test Flag·Auth OFF를 만족하지 않으면 SQL 이전 fail-closed | G7-S3-002/004 |
| FR-P4-G7-S3-1-04 | App/Migrator 동일 버전+Source SHA·immutable digest pair·Capability·Schema ID·registry/DB/FK/rollback 증거 불충족 시 Release Gate 거부 | G7-S3-005/006 |
| FR-P4-G7-S3-1-05 | 릴리스별 Owner GO ID·scope·기간·변경 ID·snapshot/rollback pair 불일치, Auth OFF/Write만 ON일 때 Operation/Write Gate 거부 | G7-S3-007/008 |
| NFR-P4-G7-S3-1-01 | S3-1 런타임 기능 ON/영속 API/기존 CAD API 변경 없음, `runtimeActivated=false`, OCI/운영 DB/CAD/S3·GHCR·Compose/Nginx/.env 미변경 | Diff/Unit |
| NFR-P4-G7-S3-1-02 | 정확한 S3-1 Squash 제목 `#109 | S3-1 Operational schema and gates [G7-S3-1-NO-GHCR]` 및 허용 파일만 GHCR 제외, 예상 외 경로·유사 제목 fail-closed | G7-S3-CI-001~003 |



## Issue #109 G7 S2 — 증거 준비 GHCR 비게시 요구 (2026-10-26)

| ID | 요구 및 검증 기준 | Test |
| --- | --- | --- |
| FR-P4-G7-S2-CI-01 | 정확한 `#109 | S2 private-evidence readiness [G7-S2-NO-GHCR]` Squash 첫 줄+S2 지정 파일 목록+Main 브랜치 push만 `publish=false`; 다중 줄 본문 허용 | G7-S2-CI-001 |
| FR-P4-G7-S2-CI-02 | 운영 CAD/Prisma/Compose, S1 전용 파일, 임의 소스/Workflow가 하나라도 포함되면 `stderr` 오류와 nonzero 종료·GHCR 게시 방지 | G7-S2-CI-002 |
| FR-P4-G7-S2-CI-03 | 접미 텍스트·오타·공백 변형의 유사 제목이 S2 GHCR 미게시 예외를 통과할 수 없음 | G7-S2-CI-003 |
| NFR-P4-G7-S2-CI-01 | S1 예외 무회귀 및 다른 일반 runtime/tag 릴리스 정책 보존, 신 HEAD CI 검증 전 병합 금지 | G7-S2-CI-004~005 |
| NFR-P4-G7-S2-CI-02 | 내부 원본 증거 비반출, 오프라인 검사 `operationalGo:false`, 실 운영/Auth/Prisma/Compose/Nginx/GHCR 변경 및 이슈 종료 없음 | S2 Runbook |


## Issue #109 G7 S1 — PR #125 P1 재발방지 추가 요구 (2026-10-26)

| ID | 추가 필수 조건 | 증거 |
| --- | --- | --- |
| FR-P4-G7-S1-06 | Main GHCR skip은 승인 Squash `첫 줄 완전 일치` + Stage/docs allowlist 충족만, suffix/오타는 fail-closed, 거부 결과 stderr 명시 | TC-P4-G7-CI-001~002 |
| FR-P4-G7-S1-07 | 명시 Stage Prisma CLI config는 디렉터리 realpath·UID·symlink, DB명·동일 URL/스토리지·manifest Schema·Stage 승인 검증 전후 **SQL 무실행**, 운영 파일 불변 | TC-P4-G7-DB-001 |
| NFR-P4-G7-S1-02 | 수정 HEAD PR CI 이전 PASS 소급 금지·실 운영 API/Prisma/Compose·GHCR 및 Owner GO 분리 | CI 실패 원장/Issue109 |


## Issue #109 G7 S1 — Staging 구현 요구/검증 (2026-10-26)

| ID | S1 구현 조건 | TC | 경계 |
| --- | --- | --- | --- |
| FR-P4-G7-S1-01 | Staging capability/운영 승인 ID·고정 digest/schema manifest·기본 OFF G7_AUTH_ENABLED, 별도 CAD_WRITE_CUTOVER gate·Linux tmp 경로 안전 검사 | TC-P4-G7-001~003,013~014 | 운영 route 불변 |
| FR-P4-G7-S1-02 | G1~G4 세션·로그인/암호·Admin 단발 CLI, 8h/30m/3개 제한·revoke·Role/Site/Version/Grant/Audit 원자성 | TC-P4-G7-007~008 | Staging API만 |
| FR-P4-G7-S1-03 | Staging 분리 DXF JSON/base64 Upload/Current/DELETE Editor+Site(삭제 기존 암호 AND); 서버 권위 Permission+DB 변경+Audit 단일 거래; GET 익명 | TC-P4-G7-004~006 | 기존 multipart API 교체 아님 |
| FR-P4-G7-S1-04 | 독립 공식 Prisma Schema/Migration(CAD 6개+G7 1개)·FK/Unique, 같은 스냅샷 복구 E2E | TC-P4-G7-009~011 | 운영 migrator 불변 |
| NFR-P4-G7-S1-01 | S1 테스트는 disposable DB/CAD만, #108 실 PC·S3 수용과 Owner GO별도; 신규 영속 API/Audit purge OFF | TC-P4-G7-012~015 | 운영 GO PENDING |

[Issue109](Issue109.md), ADR-051-G7-S1. Staging 실행/CI 결과가 확인되기 전 PASS로 기록하지 않는다.


## Issue #109 G7 — 기본 OFF·승인·실복구 요구 추적 (2026-10-26)

| ID | 목표 계약 | TestPlan TC | 현 단계 |
| --- | --- | --- | --- |
| FR-P4-G7-01 | 검증된 G7-capable App/Migrator digest·정식 Schema+Owner GO·`G7_AUTH_ENABLED` 기본 false 이중 게이트, 불일치 fail-closed | G7-001~003,013 | 문서 설계 |
| FR-P4-G7-02 | 기존 익명 CAD GET 유지, `G7_CAD_WRITE_CUTOVER_ENABLED` 기본 false; POST/Current Editor+Site, DELETE Editor+Site+기존 비밀번호 AND 및 Audit 원자성 | G7-004~006 | 미구현 |
| FR-P4-G7-03 | 단발 Admin/Session 8h/30m/3개·revoke/Role·Site·Version·Audit 365일/별도 grants | G7-007~008 | 격리 구현·운영 미연결 |
| FR-P4-G7-04 | 동일 snapshot DB/CAD/S3 안전 backup·정식 migration dry-run·실 Restore/rollback, 원본·Current·Version 불변/호환 App pair | G7-009~011 | #108 Owner 수용 / 개별 원본 증거 ID 검토 필요 |
| FR-P4-G7-05 | 사내 두 PC PROD Nginx/DEV direct E2E와 G0~G6 HEAD/Run/사내 증거·Owner 별도 Go/No-Go | G7-012~013 | 승인 대기 |
| NFR-P4-G7-01 | #98/#83/#65/#60 신규 API 및 Audit 물리 purge 별도 승인 전 OFF; docs-only PR 운영 변경 0 | G7-014~015 | 준비 중 |

G7 설계 flag는 현재 실 운영 env/코드에서 작동하지 않는다. 상세 [Issue109](Issue109.md), [ADR-051-G7-PLAN](Decisions.md).


## Issue #108 / G6 — 현장 실증과 운영 승인 분리 (2026-10-26)

| ID | 요구사항 | 수용 구분 |
| --- | --- | --- |
| P4-G6-R01 | G0~G5 정상 User/Session/Role/Site/Version/Audit, 익명 기존 GET, 향후 POST/Current Editor+Site/DELETE 추가 삭제 암호 AND | 기존 G1~G4 격리 시험 ≠ 실제 보호 Route E2E |
| P4-G6-R02 | 사내 PROD Nginx 실 접속 PC 2대, Viewer·업무 호환 및 DEV direct 별도 DB/CAD, 비의도 Backend port 비노출 | G5 Preview ≠ 현장 EV 증거 |
| P4-G6-R03 | 공통 snapshotId SQLite online backup/local CAD/**실 S3 bytes** → 격리 Prisma migration FK/Current/Version/SHA → 실 restore/이전 App+Migrator+DB rollback | mock S3 Integration ≠ 실 S3 Restore |
| P4-G6-R04 | PASS/FAIL/CANCELLED/NOT_RUN, 각 Run/Job/HEAD 및 사내 EV ID와 운영자/QA/Owner 판정; 불투명 코드만 공개 | offline verifier는 자체 기입 형식 검사만 |
| P4-G6-R05 | 운영 Auth/Admin/API/Prisma/Compose/Nginx/.env, 실 CAD/S3, Audit purge OFF | #109 별도 Owner Go/No-Go 필요 |

[Issue108](Issue108.md), [TC-P4-G6-001~007](TestPlan.md), [TestReport](TestReport.md). OWNER_ACCEPTED_SCOPE는 기능/복구 요건을 해제하지 않는다.


## Issue #106 G4 — 인가·Grant·Audit 요구사항 (2026-10-26)

| ID | 업무 계약 | TC |
| --- | --- | --- |
| P4-G4-R01 | 기존 익명 CAD GET 보존; POST/Current Editor+담당 Site, DELETE 추가 기존 비밀번호 AND | 001,008 |
| P4-G4-R02 | 현재 G3 Session/계정/Role/Site/SpecialGrant/Version→Site를 같은 트랜잭션에서 확인, 401/403 및 Grant 회수 즉시 효력 | 001~004,007 |
| P4-G4-R03 | Admin만 Grant/계정 disable, DB FK/Unique/직렬화 및 마지막 Admin 보호 | 002,004,006~007 |
| P4-G4-R04 | 권한 성공·거부/Grant/Create/Edit/Delete Audit safe fields, Revision CAS, 실패 시 rollback/append-only | 002,005~009 |
| P4-G4-R05 | audit:read와 logs:read는 서로 다른 Admin SpecialGrant; 신규 영속 API 익명 불가 | 003,008 |
| P4-G4-R06 | 365일 cutoff·파기 미승인, 운영 Auth/API/Prisma/Compose·실 CAD OFF, #109 G7 승인 전 차단 | 005,009 |

[Issue106](Issue106.md) 기준. 격리 TC 작성/PR CI 시작을 실제 운영 승인·실 LAN 검증 PASS로 기록 금지.


## Issue #105 G3 — 격리 세션 요구 (2026-10-26)

[P4-G3-R01~06 요구·AC·TC](Issue105.md)를 이번 Unit 기준으로 추가한다. 유효 credential 로그인/초기 암호 변경·logout, 32 byte token/hash 저장, 절대 8h·idle 30m·원자 최대 3개, disable/password/recovery 회수, 서버 DB Actor와 정상 HTTP cookie/Origin/CSRF 계약을 구현한다. 초기 변경 계정에는 일반 세션을 발급하지 않고 credential 재입력 변경 후 새 로그인을 요구한다. 상세 응답 401/403/409/429 및 거래 경계는 Issue105가 기준이다.

#102 Owner R1에 따라 추가 공격·탈취 강화는 비범위이며 기존 정상 guard는 유지한다. 기존 공개 CAD GET 익명, 미래 POST/Current Editor/Admin+Site 및 DELETE 추가 기존 비밀번호 AND 계약을 보존한다. G3는 비운영 서비스/fixture 검증만이며 Auth Route·운영 Prisma/Compose/DB·CAD 기능은 G7 전 OFF. 실제 구현/시험 상태는 TestReport를 따른다.

## Issue #104 G2 — 관리자 단발 생성/복구 요구사항 (2026-10-26)

| 요구 ID | 기능·업무 기준 | 구현 및 Test |
| --- | --- | --- |
| P4-G2-R01 | 최초/복구 .env Flag 기본 OFF·동시 ON 거부/명시 실행만, 실패 기본 거부 | `bootstrap.ts`/`admin-setup.ts`; TC-P4-G2-001~002 |
| P4-G2-R02 | 실행 UID 0400/0600 regular 절대 Secret, symlink/invalid bytes 거부, 최소 8자+scrypt/원문 로그 0 | `password.ts`/`admin-setup.ts`; TC-P4-G2-003~004 |
| P4-G2-R03 | 미초기화 DB 최초 Admin UUID/Role/Audit 원자 생성, 동시 실행 1회·재시작/기존 User 비승격 | `auth-g2/store.ts`; TC-P4-G2-004~006,009 |
| P4-G2-R04 | 기존 ACTIVE Admin nonce 1회·세션 전량 폐기/비밀번호·Audit 원자성, 실패 rollback | G1/G2 adapter; TC-P4-G2-007~008 |
| P4-G2-R05 | 지정 사내 운영자 실행·Owner 책임·실 명칭/Secret SOP 비공개, 실 운영 Auth/API/Prisma G7 전 OFF | `auth-g2-isolated.ts`/문서; AC4/PR diff |

공격·탈취 대응 강화는 Owner #102 범위 밖이나 Secret 비로그·기능 원자성 유지. 기존 CAD GET은 익명 유지; G3 #105, G4 #106, G6 #108, G7 #109 후속. [Issue104](Issue104.md).

## Issue #102 G0 — 6개 Owner 업무 정책 승인 / 요구 추적 (2026-10-25)

**최신 승인 우선:** 아래 과거 `FR-P4-G0-R1-04`의 Reader 익명 조회 금지·삭제 Admin-only 등 **권장/미확정 값은 이 요구표로 대체**한다. [Issue102](Issue102.md), ADR-051-R1.

| 요구 ID | 승인 범위 및 수용 기준 | 후속 확인 |
| --- | --- | --- |
| FR-P4-G0-BIZ-01 | 공개망 인바운드 제한 사내 LAN의 **기존 공개 CAD 목록·검색/위치·Version·Current·Viewer·DXF/DWG 다운로드는 익명 조회**. 로그인·Reader·SiteGrant 없이 작동, 익명 User/Actor를 위장하지 않음. 신규 영속 메모·외곽선·타입, 감사·로그·관리 GET는 예외 | Owner 승인 / G5·G6 정상 GET E2E |
| FR-P4-G0-BIZ-02 | `PUT /api/cad-locations/:id/current`: **로그인된 Editor/Admin + 담당 Site/Version**. Admin 무범위 자동 전체 접근 불가, 동일 Location Current 0~1개 유지 | Owner 승인 / G4·G6 |
| FR-P4-G0-BIZ-03 | `DELETE /api/cad-files/:versionId`: **로그인된 Editor/Admin + 담당 Site/Version + 기존 삭제 비밀번호** 세 조건 모두 만족. Actor/Revision 감사 및 Current/원본 무결성, 비밀번호 단독 인가 금지 | Owner 승인 / G4·G6 |
| FR-P4-G0-BIZ-04 | 최초 Admin 생성·단발 복구 **실행 = 지정 사내 운영 담당자, 운영 책임 = Owner**. 재시작 자동 재설정 금지 | Owner 승인 / 실제 담당·Secret SOP는 G2 |
| FR-P4-G0-BIZ-05 | **Audit 365일 이내 보존, 이후 만료 기록 정리**. 정리 실행/주기/방법·Backup/Restore/예외 세칙 승인 전에 물리·자동 파기 금지 | Owner 원칙 승인 / SOP G4·G6·G7 |
| FR-P4-G0-BIZ-06 | **Owner 승인:** `POST /api/cad-files`는 로그인 Editor 이상+담당 Site, 익명 CAD GET와 달리 등록 Actor/Site 검증·Audit 필요, 현재 운영 Route 미변경 | #106/#108 기능 시험 · #109 Go/No-Go |
| NFR-P4-G0-BIZ-01 | G0 PR은 Markdown-only, 실 Auth/관리/영속 API/Prisma/DDL/Nginx/Compose/.env/운영 DB·CAD·S3 변화 0. G7 별도 Go/No-Go 전 운영 OFF | G0 정적 diff / G7 |

공개 CAD GET는 누구나 볼 수 있으므로 **Site/Version 읽기 기밀성을 제공하지 않는다**. Role+SiteGrant는 승인된 쓰기 및 별도 보호 리소스에만 필수. HTTP 공격/탈취 대응 비범위 결정은 그대로다. 업무용 Reader Role을 없애거나 임의 관리자/로그 API 익명 공개를 뜻하지 않는다.


## Issue #107 G5 — 요구사항별 최종 구현 상태 (2026-10-26)

- FR-P4-G5-01/02: 독립 PROD Nginx→App 및 DEV 직접 연결용 Preview Compose·데이터 분리 구현, [PR CI #40224438075](https://github.com/planner77/layoutManager/actions/runs/40224438075) 두 Job success. 구현 완료/현장 접속 실측 미수행.
- NFR-P4-G5-01: 실제 Version Viewer 경로 ` /cad/versions/ID/viewer `·목록·Health/정적 리소스·원본 GET 정상 경로 검증 도구와 Unit 성공. 실제 사내 업로드·다운로드·Cookie 및 사용자 PC E2E는 #108로 인계(`NOT RUN`).
- NFR-P4-G5-02: Owner R1에 따라 침투·탈취 방어 강화는 비범위; 운영 Nginx/Compose/인증 API/Prisma는 별도 #109 승인 전 미활성.
- 본 섹션이 아래 2026-10-25 작성 당시의 `PR CI 미확인` 상태보다 최신 증거다. 새 기능 요구는 발견되지 않아 재구현하지 않는다.


## Issue #103 / G1 P1 감사 추적 상세화 (2026-10-26)

- **REQ-G1-AUD-01:** Site 권한 부여/회수 Audit 이벤트는 행위 관리자(actor), 영향받은 사용자(affectedUser), 대상 Site 및 action/requestId를 **서버 DB FK 기준으로 분리 보존**한다. Revocation 뒤 Grant 행이 삭제되어도 두 사용자의 동일 Site 변경 이력을 혼동하지 않을 것. Fixture `AuditEvent`의 Site action은 affectedUser/site NOT NULL 검사, Actor·Site·User FK/변경 불가 Trigger 유지; `TC-P4-G1-005`.
- **REQ-G1-QA-01:** 최초 CI에서 `store.ts:134 TS1002`로 실패한 Typecheck·Docker baseline TypeScript를 새 HEAD에서 재검증한다. 이전 SKIPPED 단계를 PASS로 대체하지 않는다. 운영 DB/API/migration G7 전 OFF.



## Issue #103 / P4-D1 G1 — 격리 영속 DB 요구/추적 (2026-10-25)

- **REQ-G1-01:** User(id 불변/loginName unique/passwordHash/status/mustChange), Session(tokenHash/8h/30m/3개), Role/Site/SpecialGrant(audit:read/logs:read 분리), Audit(append-only/365일 정책), RecoveryNonce(hash 1회) 제약/FK; TC-P4-G1-001/002/003/008.
- **REQ-G1-02:** `BEGIN IMMEDIATE` writer serial, 세션 4번째 발급·시간 역행·만료 touch·중복 nonce 실패, 관리자 전용 Role/Site/SpecialGrant+Audit/비활성·회수·복구 원자 rollback; TC-P4-G1-003/004/005/007/008.
- **REQ-G1-03:** 기존 CadSite 실 FK와 Version→CadLocation→Building→Site 관계 조회, Admin Site 자동 허용 없음, 원본 bytes/SHA/Current/delete password/5단계 CAD 불변; TC-P4-G1-001/006/009.
- **REQ-G1-04:** **격리 Fixture SQL/Prisma 설계만** 적용. 운영 Prisma/schema/migrations/API/Runtime/Compose/GHCR 변경 금지. 실제 사내 DB/CAD/S3 일관 백업·복구 및 Owner G7 운영 승인은 별도; TC-P4-G1-001/009 및 정적 Diff·PR CI.
- 선행 정책: #102 ADR-051-R1. 2026-10-25 #102 Owner 5개 승인: 기존 CAD 목록/Viewer/다운로드 익명 GET 유지, Current=Editor/Admin+담당 Site, Version 삭제=Editor/Admin+담당 Site+기존 삭제 비밀번호, 최초 Admin/복구=지정 사내 운영 담당자(Owner 책임), Audit 365일 경과 이력 정리 원칙. 관련 문서 PR #114는 병합·CI 완료 미확인. POST 업로드 권한, Secret/실 담당자, Audit 물리 정리·백업 복원 세칙, 실제 배포는 PENDING; #103 G1 운영 활성화 승인 아님. 상세 [Issue103](Issue103.md).


## Issue #107 / G5 — 내부망 간소 PROD/DEV 정상 연결 (2026-10-25)

| ID | 요구사항 | 수용 상태 |
| --- | --- | --- |
| FR-P4-G5-01 | 격리 PROD Nginx 경유 Viewer·API·Health, App 직접 host publish 없는 Preview; 실제 운영 구성 변경 없음 | 구현 코드 작성, PR CI/현장 미확인 |
| FR-P4-G5-02 | DEV App direct Preview·PROD/DEV DB/CAD 볼륨·네트워크 독립 | 구현 코드 작성, PR CI/현장 미확인 |
| NFR-P4-G5-01 | 기존 Origin 정상 업로드/조회·원본 다운로드, 향후 G3 Cookie 정상 전달; 운영 API/Prisma/인증 미활성 유지 | 정상 경로 수동/후속 G3·G6 실증 필요 |
| NFR-P4-G5-02 | 내부 소수 사용자·외부망 인바운드 제한: 공격/탈취·침투 대응은 비범위(Owner R1). 운영 실제 적용은 G7 별도 승인 | OWNER_ACCEPTED_SCOPE, 운영 미승인 |

- 문서/구현·AC/TC 매핑: [Issue107](Issue107.md), [Architecture](Architecture.md), [TestPlan](TestPlan.md), [TestReport](TestReport.md). PR CI는 실제 사내 PC 2대·Host/WSL2 Port·업로드/Cookie를 대신하지 않는다.


### #82 M1과 #99 Main 동시 요구 보존 (2026-10-25)

- #82 Memo ADR-053은 Source Handle 0에도 자유 WCS 메모 생성 UI를 허용하면서 기존 Outline 도구를 fail-closed 유지한다. #99 ADR-052의 비공개 CAD/GPU P0/P5 Owner 판정·이행 게이트는 그대로, M1 공개 합성 E2E가 실도면 수용을 대체하지 않는다.
- #99 신규 `verify:outline-acceptance` 실행 명령/검증 코드는 통합하고 app/lock root를 0.41.0 유지. #83 영속 Memo Auth/DB/API는 운영 게이트 미승인으로 비활성.


### Issue #82 M1 요구 보완 — Stable Handle 없는 도면에서도 자유 WCS 메모 활성화

- FR-M1-01/05 세부 계약: 도면 Renderer가 DXF three-dxf-viewer ready이고 Version/SHA 식별자가 유효하면 메모는 **Source 선택 가능한 Entity 수 0/안정 Handle 0에도** 자유 WCS XY 배치 가능. 기존 U3/U5 Source/Generated Selection Tool과 Outline 생성은 별도 RenderCoverage·Handle gate에 의해 계속 차단된다.
- 공유 `viewer-tools-dock`의 존재 자체를 선택/외곽선 생성 활성화 판단으로 취급하지 않는다. `cad-object-selection-tools`/Outline panel/버튼 enabled 여부와 `cad-memo-status`를 독립 검사하고, 비지원 Renderer에서 Memo와 도크를 차단한다. TC-U1-E2E-001/002·TC-M1-E2E-006.
- 실제 업무/운영 메모 서버 저장·작성자·RBAC/감사/Prisma는 미변경(#83). Run 40198344153 기존 HEAD E2E 실패 이후 **요구/테스트만 보완**, 기능 런타임 확장 없음.


## Issue #102 G0 / ADR-051-R1 — Owner 경량 보안 범위 재정의 (2026-10-25)

| 요구 ID | 수용할 결정·기능 | 상태/후속 |
| --- | --- | --- |
| FR-P4-G0-R1-01 | 인바운드가 제한된 내부망 운영 사용자는 PROD Nginx 경유, 개발자는 별도 DEV App 직접 접속 | OWNER CONFIRMED, G5 접속 시험 |
| FR-P4-G0-R1-02 | 공격 대비·자격증명/세션 탈취 방어·TLS/MFA/SSO/침투·위조 공격시험은 비범위. HTTP 위험은 OWNER_ACCEPTED_SCOPE이지 보안 PASS 아님 | OWNER APPROVED SCOPE |
| FR-P4-G0-R1-03 | D1~D5 계정/세션/Role/Site/Audit·Admin 단발·365일 보존·실제 DB 원자성·기존 API/Viewer 무변경 | 필수, G1~G4/G6 |
| FR-P4-G0-R1-04 | 업무상 CAD 조회/등록/Current/삭제에 대한 Reader/Editor/Admin + Site Grant 전환 매트릭스는 별도 확정 | PROPOSED/PENDING, G7 |
| NFR-P4-G0-R1-01 | PROD/DEV 데이터 분리·정상 API 연결, 일관 DB/CAD/S3 backup/migration dry-run/restore, 정상 회귀. 적대적 공격 E2E는 별도 의무 아님 | G5/G6 |
| NFR-P4-G0-R1-02 | 운영 인증/관리/영속 API, DB/Prisma Migration, Nginx/Compose/.env 활성화는 G7 별도 Owner 승인까지 OFF | BLOCKED |

이 표는 이전 FR-P4-D1-06의 '보안 공격 차단/세부 CIDR·프록시 헤더 위조 실증'을 **필수 수용기준으로 요구하던 범위**를 대체한다. 기존 D1~D5의 비활성 기능 정책·테스트 및 기본 업무 권한 정합성은 유지한다. [Issue102](Issue102.md), [ADR-051-R1](Decisions.md), [Issue96](Issue96.md).


### Issue #82 / PR #111 — M1 도구 독점·미저장 초안 보존 추가 수용 계약

- FR-M1-05 보강: 새 메모 배치 뿐 아니라 기존 PIN **pointerdown 시점** 및 최근 메모 목록 클릭 모두 Outline/Generated 선택과 상호 배타적으로 전환하고 판정. 클릭이 완료될 때까지 다른 도구를 켜두는 구현 금지. TC-M1-E2E-004.
- FR-M1-03 보강: PIN Drag(5px 이상) 후 pointerup에 따라 발생할 수 있는 click이 같은 memo의 편집 폼 `title/content` 미저장 변경분을 절대 초기화하지 않음. 동일 memo 재선택도 단순 focus, 키보드 click 허용. TC-M1-E2E-005.
- CI 기록: 기존 HEAD ESLint 2 errors 실패, 수정 HEAD 실제 검증 전 수용 미완.


## Issue #82 / M1 v0.41.0 — WCS 메모 배치·편집(임시 세션) 요구사항

| ID | 요구사항 | 검증·후속 |
| --- | --- | --- |
| FR-M1-01 | 검증된 DXF+three-dxf-viewer ready, version UUIDv4 + SHA64 범위에서만 임시 메모 배치·조회·편집/삭제. 미지원 Renderer는 이유 포함 disabled | E2E-002/003, #83 |
| FR-M1-02 | WCS XY anchor 정본/label CSS offset 분리. 클릭·좌표 입력 후 확정. Zoom×2/Pan/Resize/CSS/native fullscreen에서 명시적 이동 없는 한 anchor 불변 | UNIT-001/002, E2E-001, 실제 native 실증 미완 |
| FR-M1-03 | 제목·다중행 본문 plain-text 수정을 수행해도 anchor 불변. 위치 이동은 별도 coordinate confirm 또는 5px 이상 pin drag pointerup만 적용 | UNIT-002/003, E2E-001/002 |
| FR-M1-04 | Esc/blur/scroll/wheel/Resize/view epoch/모드·Version/Renderer/reload 전환, invalid/stale/NaN/Infinity 좌표는 pending drag/draft 취소, 기존 정본 불변 | UNIT-003/004, E2E-002/003 |
| FR-M1-05 | 기존 DXF Source/Generated/Outline Tree·Layer·#40 Tool·#49 edit/Pan 이벤트와 격리. pin의 24px hit 외 text/leader pointer-through | E2E-003, Viewer 회귀 |
| FR-M1-06 | 최대 100메모; 제목 1~100, 본문 0~2000, NFC, 제어문자 거부, ±1e12 finite WCS. React escaped text only; 본문 Label은 160자 프리뷰 | UNIT-005/006, 100 memo performance |
| FR-M1-07 | M1은 인증된 작성자/수정자, 서버 Persistence/Scope/감사 아님. reload/renderer/version 변경 데이터 소멸·UI 명시, Version/SHA 교차표시 금지 | UNIT-001/004, E2E-002/003, #83 |

- **비범위:** #83 영속 UUID·작성자·API/DB, #84 Source/Generated target snap/relative transform, #85 메모 Tree/show-hide, #86 schedule/done, #88 memo link, #90 목록 전역 검색. #2 도면 설명 그대로. 원본 bytes/SHA/Current/Layer 및 Auth/Prisma/API 기능 활성화 없음.
- **실행 근거:** TC-M1-UNIT-001~006/E2E-001~003 작성 상태; CI/실 DXF/Native/GPU PASS 판단은 실제 실행 후 별도.


## Issue #99 — P0 정확도·P5 성능 현장 증거 요구 (2026-10-25)

| ID | 수용 전 필수 조건 | 검증 |
| --- | --- | --- |
| FR-P0P5-01 | 사내 승인 실 DXF 서로 다른 SHA 최소 3종, 1k·10k·100k 대표 supported Entity, 동일 SHA/byte source audit·Browser 결과, 5회 이상 반복 | TC-P0P5-001~004; 현장 샘플 |
| FR-P0P5-02 | 실제 CAD WCS XY·면적 상대 오차, Handle/instancePath/INSERT·BLOCK/OCS, 곡선/Polygon union/Holes, Source↔Render 1:N/N:1, 미지원 fail-closed 제외 건수+Matrix를 독립 검증 | TC-P0P5-006; Owner CAD 비교 |
| FR-P0P5-03 | 실제 Browser click/box/layer/zoom/pan/ESC/fullscreen/Worker 취소, 로드/선택·rAF frame p95, Browser heap·CPU parse/query, 장비 GPU 이용률·VRAM 외부 계측 | TC-P0P5-005/007; 사내 브라우저/계측 |
| FR-P0P5-04 | Owner가 모든 위치·면적 오차, CPU/browser/GPU·메모리 SLA를 사전 지정, 누락·초과는 BLOCKED. READY_FOR_OWNER_REVIEW는 최종 Owner 승인 아닌 입력 증거 충족 | TC-P0P5-002/005~008 |
| NFR-P0P5-01 | DXF/경로·Layer·Handle·장비 정보는 공개 Repo/Actions 제외, 격리된 DB·Storage에서만 비Current test upload. 원본 SHA/Current/Version/Viewer/API/Prisma/런타임 변경 금지 | 코드/문서 정적 검토 및 현장 감사 |

- **실제 측정과 승인 상태:** 현재 approved 실 DXF, CAD Reference, GPU 장치, Owner SLA 및 서명 입력 없음. 따라서 FR 모두 **FIELD BLOCKED**이며 synthetic CI가 통과하더라도 이를 완료로 변환하지 않는다. [Issue99](Issue99.md), [ADR-052](Decisions.md), [TestPlan](TestPlan.md).


## Issue #96 — P4-D1 승인 정책/비활성 요구 추적 (2026-10-25)

| ID | Owner 승인 요구 / 현재 범위 | Unit ID |
| --- | --- | --- |
| FR-P4-D1-01 | .env 최초 Admin 단발 bootstrap/복구, 기존 계정 재시작 자동 reset 금지, Secret 파일 경로만 설정(원문 미기록) | TC-P4-D1-005~007 |
| FR-P4-D1-02 | 계정 비밀번호 최소 8자, scrypt/Argon2id, 최초 변경·로그인 실패 제한 | TC-P4-D1-004,010,012 |
| FR-P4-D1-03 | Session 8h 절대/30m idle/동시 3개, 원시 token 저장 금지, 폐기·HttpOnly/SameSite | TC-P4-D1-008 |
| FR-P4-D1-04 | Reader/Editor/Admin 및 권위 Version→Site·명시적 SiteGrant, Admin만 Grant, audit:read/logs:read 별도 | TC-P4-D1-003/004 |
| FR-P4-D1-05 | 안전한 append-only Audit/365일 보존, Admin+별도 감사 권한, 원본 CAD/Geometry·Secret 미노출 | TC-P4-D1-011 |
| FR-P4-D1-06 | 지정 LAN CIDR·방화벽/프록시·HTTP 잔여 위험 수용, CSRF/Origin/로그인 시도 제한 | TC-P4-D1-009/010 |
| NFR-P4-D1-01 | 새 인증/관리자/영속 API, Prisma/DB/Migration, Docker/Compose **비활성**, 별도 Owner 운영 승인 게이트 | TC-P4-D1-013/014 |

- 위 작업은 순수 도메인·헬퍼/Unit만 구현하며 런타임 연동 없음. 정확한 CIDR/Secret 취급/원자 DB/감사/복구·백업/실제 LAN 보안 수용 미확정. #98 Version 삭제 FK, Memo Editor, 세션 Show/Hide reload 범위와 #99 실 DXF P5 수용은 후속. [Issue96](Issue96.md), [ADR-051](Decisions.md).



## Issue #97 / P4-D2 — 변형 가능한 외곽선의 서버 Canonical 검증 요구 (2026-10-25)

| ID | 승인 정책의 시험 가능 구현 | 검증 |
| --- | --- | --- |
| FR-P4-D2-01 | Immutable server DXF bytes+Version+SHA 및 $INSUNITS 검증, 고유 Stable root Handle·INSERT WCS의 실제 SourceRef만 허용. 유효하지 않은/중복 Handle, unsupported OCS/BLOCK, 발급 불가 child instancePath 거부 | TC-P4-D2-001~004 |
| FR-P4-D2-02 | CONVEX/PRECISE Canonical baseGeometry를 서버에서 독립 재계산; algorithmVersion(현 v1 명칭), 고정 0.02 Drawing Unit tolerance·Polygon/MultiPolygon/Hole 유지 | TC-P4-D2-001/003/006 |
| FR-P4-D2-03 | Translate/Rotate(+deg CCW; pivot; left-compose)만 명시적 순서로 재계산해 effectiveGeometry 반환. raw affine만/Scale/Shear/Reflect/Z, 비유한·허용범위 외·위조된 최종 Polygon을 거부 | TC-P4-D2-005~009 |
| FR-P4-D2-04 | 기존 browser JSON v1/v2는 canonical-only 방식으로 하위호환; 편집 확장은 명시적 operations와 untrusted base/final claims를 독립 비교. browser GeneratedDocument/Local ID를 인증된 서버 객체·DB UUID로 취급 금지 | TC-P4-D2-001/005/007 |
| NFR-P4-D2-01 | 순수 검증/오류 계약만 추가하며 신규 인증·서버 GET/Write API·Prisma·Migration·Current·DXF 원본·Viewer·GHCR 동작 변경 없음. 권한/Scope/CAS/Audit/운영 활성화는 #96/#98 승인 게이트, 실DXF 3종/GPU 성능은 #99 | TC-P4-D2-001~009 + 후속 통합 |

- [ADR-050](Decisions.md), [Issue97](Issue97.md), [TestPlan](TestPlan.md). Code 작성과 PR CI 시작은 실행 검증·현장 승인으로 기록하지 않는다. 기존 FR-P4-D0-04의 합의 범위를 변경하지 않는다.

## Issue #31 P4-D0 — Owner 결정 기반 경량 계정/영속화 요구사항 (2026-10-25)

> **D0 POLICY APPROVED / IMPLEMENTATION BLOCKED:** [ADR-048/049](Decisions.md), [Issue31](Issue31.md), [Database](Database.md), [Architecture](Architecture.md). 문서 계약 수립만 포함하며 Server Session/Prisma/API/운영 릴리스 구현 없음. 아래 확정 정책이 과거의 OIDC 추천·Scope TBD 예시보다 우선한다.

| ID | 승인 정책 및 시험 가능한 요구사항 |
| --- | --- |
| FR-P4-D0-01 | 외부 공개망 인바운드 제한 사내 LAN의 여러 클라이언트가 서버 IP의 **HTTP**로 사용; 앱 로컬 계정/서버 관리 세션. OIDC/SSO/MFA/HTTPS/TLS 구축 제외. 계정의 주요 목적은 담당 Scope 권한과 변경자·이력 추적. HTTP상 비밀번호/세션 노출 위험과 LAN 제약 명시 |
| FR-P4-D0-02 | Reader/Editor/Admin의 단일 서버 RBAC + 검증된 UserSiteGrant 및 CAD Version 실제 소속 Site 관계. 다른 Scope 거부/메타데이터 누수 방지. `OutlineType` 카탈로그는 전체 앱 **공통**이고 Site별 별도 타입 관리 금지 |
| FR-P4-D0-03 | 담당 Site/Version Scope 내 Editor 간 GENERATED 외곽선 **공동 수정·논리 삭제**. createdBy 불변, updatedBy/revision/감사 갱신. 다른 Editor 작성자라는 이유만으로 차단 금지; 메모 권한에 이 규칙 전파 금지 |
| FR-P4-D0-04 | 서버는 SOURCE Version/SHA/stable Handle/instancePath→WCS canonical baseGeometry를 독립 계산하고 허용 Translate/Rotate의 강체 Transform만 검증하여 최종 geometry를 재계산. 임의 client polygons/scale/shear/reflect/Z/edit JSON 바로 DB 저장 금지 |
| FR-P4-D0-05 | CadOutline 논리 삭제(status/deletedAt/deletedBy) 및 append-only audit; 물리 삭제/복구는 별도 정책 승인 전 금지. 서로 다른 Scope, stale revision, 미검증 source에서 전체 fail-closed |
| FR-P4-D0-06 | Show/Hide는 사용자 세션별 임시 UI 상태, 글로벌 DB 속성·다른 사용자 상태·CadOutline revision 불변. 새로고침/다중 탭 지속 여부는 미확정 |
| FR-P4-D0-07 | 영속 GENERATED 대상 삭제 시 Memo Anchor 마지막 정상 WCS 보존, target ref 해제·BROKEN_ANCHOR. 다른 객체 자동 연결 및 메모 자동 삭제 금지; #83/#84 연계 구현 후 단일 DB 트랜잭션 검증 |

- **불변:** 원본 DXF bytes/SHA/Version/Current 변경 금지; Source/Generated 이름공간 분리. `kind`(CONVEX/PRECISE)과 `outlineTypeId`(Global Catalog) 분리; JSON v1/v2/Session Undo 호환. D1 공통 Auth 후 D2 Server Geometry, D3 CadOutline 영속 CRUD/CAS, #65 Global Catalog, #71 typed confirm, #73 복원, #83/84 메모 연계. #60 로그/ #83 메모는 D1 공유 기반 이후 독립 착수 가능.
- **최소 보안 및 한계:** 서버 로그인 hash·랜덤 세션·HttpOnly/SameSite Cookie·CSRF/Origin·기본 rate limit·로그아웃 폐기·LAN 허용 범위 검토. 일반 HTTP 서버 IP에 Secure 쿠키/TLS 암호화가 있다고 주장하지 않는다.
- **미확정/게이트:** 최초 Admin/계정 복구, password/session 상세, Role 부여 책임, HTTP LAN 허용 대역/잔여 위험, audit 보존 기간/조회, Version 삭제 FK/restore/purge, legacy import 이관, Memo Editor policy, Show/Hide reload/tab lifetime, 실 DXF P0/P5 성능 기준. 관련 세부 결정을 요구하는 서버 API/DDL/운영 활성화는 승인·검증 전 차단.


## Issue #93 / v0.40.1 — 목록 기본 Current + 이전 Version 표시·검색 정책 복원 (2026-10-25)

- **FR-LIST-093-01 / AC1~3:** `/` 기본/초기화=Location별 명시 Current만. `현재 버전만 표시` 단일 토글 기본 ON, OFF는 과거·현재 **전체 Version**(Current 미지정 Location 포함)을 보여준다. 더 높은 Version 번호를 자동 Current로 해석/승격하지 않는다. 중복 Current 드롭다운은 재도입하지 않는다.
- **FR-LIST-093-02 / AC4:** OFF에서 파일명/도면명(현행 지원 검색 범위), 설명·사업부/제품/사업장·법인/동/층/형식/페이지당 표시 필터의 단독·AND 검색을 허용한다. 현재 목록/이력 목록 모두 올바른 서버 SQL 행 수 및 페이지 수와 빈 상태를 사용한다.
- **FR-LIST-093-03 / AC5:** ON/OFF 전환 시 기존 검색값·pageSize 보존 + page=1. 검색 제출·페이지 링크·URL 복사/새로고침·브라우저 뒤로/앞으로 이후에도 전체/Current 상태를 보존; 초기화는 Current로 복귀한다. `aria-pressed` 및 시각적 ON/OFF 안내를 제공한다.
- **FR-LIST-093-04 / AC6:** 홈 UI에서만 `versions=all`을 허용해 `current=''` 전체 조회로 매핑. 과거 홈페이지 `?current=false`는 전체로 정규화하되 **API `current=false`는 non-Current만** 조회한다. 이외 `versions` 값·중복·모드 충돌은 검증 오류로 처리.
- **FR-LIST-093-05 / AC7~8:** 이전 Version 행의 Viewer·상세·링크 복사·다운로드·Current 지정/변경/삭제를 재사용. Current 최대 1개/수동 지정·해제/삭제 후 재검색 정합성 보존; DB Schema/마이그레이션/원본 bytes·SHA/External API 변경 없음.
- **NFR-LIST-093-01 / AC9:** 기존 `listQuery`/Repo 구조 불변, URL 정규화·다중 GET form·ARIA/Unit/Integration/E2E 및 Workflow·Upload 회귀 검증. [Issue93](Issue93.md), ADR-034-R1, TC-LIST-093-001~003/E2E-001~002. PR CI 성공은 실제 Run 결과 확인 후만 기록한다.

> **우선 적용 정책:** 아래 #45 당시에 문서화된 '홈 목록 항상 Current-only' UX는 #93에 의해 대체됨. #45의 구현·검증 이력, `/api/cad-files`의 Current 조회 계약은 보존한다.


## Issue #54 / E4 v0.40.0 — 생성 개체 WCS 수치·그룹 드래그 이동 (2026-10-25)

- **FR-E4-01 / AC1:** DXF+three-dxf-viewer Generated 편집에서 선택한 하나/복수 확정 외곽선을 WCS XY `ΔX,ΔY`로 평행이동. 두 값 동일 적용으로 상대 위치 유지. `$INSUNITS` 코드 표기/0·미상 안내, 픽셀/수치 단위 혼동 금지.
- **FR-E4-02 / AC3/4:** 이미 선택한 GENERATED 개체 외곽 경계에서만 5 CSS px 이상 이동 시 Ghost 시작, 화면→WCS camera.unproject. 화면 Zoom/Space Pan/영역 선택/생성 ON/OFF/Fullscreen/터치 두 번째 포인터, ESC/포인터 취소·손실·blur/Renderer·Version·reload/Dispose에서 즉시 preview 취소. pointerup 전 Document/history 불변.
- **FR-E4-03 / AC1/2:** 최신 선택·UUID·Version/SHA·visible/Origin·다중 중복/누락을 UI/Adapter/E2 Document에서 재검증. SOURCE/혼합/NaN/Infinity/과도 Δ/overflow는 일괄 거부. 성공한 명령은 1 history step이고 Undo/Redo는 기준 Geometry 및 외곽선 metadata/provenance/UUID 불변으로 복원.
- **FR-E4-04 / AC2:** Polygon/MultiPolygon/Hole/모든 링·bbox·hit·Tree·Canvas·Fit·기존 임시 JSON을 Document projection 기준으로 일치시키고 Worker/source spatial index 새로 계산하지 않음; 변경된 GPU 그룹/ghost dispose.
- **NFR-E4-01 / AC3/4:** 원본 Source bytes/SHA/Layer/Current/Version, server API/DB/P4 보안 승인, 미지원 Renderer/DWG, E5 Rotate·E6 JSON Import 불변. 새 브라우저 Session에서 이동 사라짐. 자세한 기준 [Issue54](Issue54.md)/ADR-047/TC-E4.

## Issue #53 / E3 v0.39.0 — 선택 GENERATED 삭제·확인·Undo/Redo (2026-10-25)

- **FR-E3-01 / AC1/2:** DXF+three-dxf-viewer에서 현재 생성 외곽선 단일/복수 삭제를 편집 도구바, #43 Tree 행, 선택된 Canvas 개체의 우클릭 작업, Canvas 초점 Delete/Backspace에 동일한 E2 `Delete(ids)`로 제공. 이름·개수 확인, 취소하면 상태 및 이력 무변경.
- **FR-E3-02 / AC3:** SOURCE와 SOURCE+GENERATED 혼합, 누락·중복·숨김·다른 Version/SHA Ref, selection/모드 변경 요청을 UI·Manager/Adapter·GeneratedDocument 도메인에서 fail-closed. 트리 행 액션으로 혼합 선택의 SOURCE를 자동 제거하여 편집 가능하게 만드는 행위 금지.
- **FR-E3-03 / AC2/4:** 한 번의 atomic Delete=1 undo step, Undo/Redo로 기존 UUID/legacy local-N·기준 WCS Geometry/Transform/metadata/visibility·정렬 복구, 제거된 선택/트리 포커스 정리. 남은 Scene/Preview/Source/레이어 유지, 제거 GPU Geometry/Material dispose, 재생성 ID 충돌 금지.
- **FR-E3-04 / AC4:** 생성 Tool #40 OFF 기본 Pan 독립 정책 유지하되 생성 편집 모드 진입 시 삭제 가능. keyboard는 Canvas 실제 초점 + modifier 없는 Delete/Backspace만, textarea/input/searchbox/contenteditable 및 다른 UI native 입력 보호. ESC=삭제 확인창/컨텍스트→staged 취소→selection→fullscreen; Renderer/Version/reload/dispose 수명 종료.
- **NFR-E3-01 / AC3/5:** 원본 DXF bytes/SHA/Layer/Current, Source Geometry·Worker Preview, DB/Migration/Server API 및 P4 보안 정책 변경 없음. 기존 JSON v1/typed v2 export는 남은 Document 투영, JSON edit import는 #56. [Issue53](Issue53.md)/ADR-046/TC-E3 참조.


## Issue #52 / E2 v0.38.0 — 생성 개체 로컬 Document 및 명령 이력 (2026-10-25)

- **FR-E2-01 / AC1:** E1 불변 UUID/Version/SHA Generated Ref에 생성 시 기준 WCS XY Polygon/MultiPolygon/Hole, source Entity provenance/algorithm, name/type/kind/visibility, edited/dirty, 편집 affine 변환을 단일 브라우저 Document에서 관리한다. #43 Scene/Tree/Export는 파생 뷰이며 원본 DXF/Preview는 포함하지 않는다.
- **FR-E2-02 / AC2/5:** Delete/Translate/Rotate 명령 등록 기반. 동일 버전·SHA·GENERATED-only·고유 ID·정확한 선택 대상, 유한 좌표·Pivot·결과 Geometry를 전체 검증한 뒤 한 번에 적용한다. invalid·SOURCE·혼합은 부분 변경 없이 거부한다. 실제 삭제/이동/회전 조작 UI는 E3~E5 범위.
- **FR-E2-03 / AC1/3:** Undo/Redo 최대 100단계/예상 참조 history 16MiB 예산, 손실 없이 상태/순서 복원, 새 명령 시 redo 폐기. 포인터/확정은 한 단계, ESC·취소·Version 변경 시 미확정 작업 폐기. Ctrl/⌘+Z·Shift+Z·Ctrl+Y, native 폼 단축키와 충돌 금지.
- **FR-E2-04 / AC4:** Document 이벤트로 Overlay GPU 증분 갱신, 취소/Dispose 시 GPU/Worker 정리, Source index·DXF geometry Worker 불필요한 재계산 금지. Zoom/Pan/가시성은 Undo 기록 대상 아님. total 100k vertex/100 object 및 WCS 범위 상한.
- **NFR-E2-01 / AC4~5:** 로컬 세션만. 재로드/Renderer/Version 전환 시 소멸. 명시 JSON 복원은 E6 별도, 기존 #31 v1/typed v2 다운로드 하위호환 유지. 편집된 Geometry는 canonical attestation(#31 P4) 동일성 검증 우회 금지; 서버 DB/API/권한 추가 금지. [Issue52](Issue52.md), ADR-044 및 TC-E2-UNIT-001~004/E2E-001~002.


## Issue #51 / E1 v0.37.0 — SOURCE·GENERATED 통합 선택 (2026-10-25)

- **FR-E1-01 / AC1:** SOURCE(#31 검증된 WCS/Handle 참조)와 GENERATED(현재 브라우저에서 확정된 Overlay) 선택을 통합하되 Origin·Version·SHA·불변 UUID로 식별하고 선택/강조/개수와 Tree(#43)를 일치시킨다. 기존 local-N JSON v1/v2 식별자는 호환성 때문에 변경하지 않는다.
- **FR-E1-02 / AC2:** 원본 SOURCE와 혼합 선택은 전체 편집 거부/읽기 전용, GENERATED-only Ref만 `canEdit` (실제 Delete/Translate/Rotate/Undo는 E2~E5 이후). 중복·위조 ID/다른 버전은 fail-closed.
- **FR-E1-03 / AC3:** 원본 레이어/Geometry Index 정책을 보존하고 GENERATED는 보이는 Polygon/MultiPolygon/Hole의 WCS hit/영역 선택, Ctrl/⌘ 토글·드래그 방향·Space 임시 Pan/ESC를 지원. 숨김·삭제와 기존 선택을 동기화하며 Preview는 선택 불가.
- **FR-E1-04 / AC4~5:** Pan·일반 객체·생성 외곽선 Source·Generated 전용 모드 분리. Reload/Renderer/Version/dispose 폐기. Manager/Adapter 계약으로 E2~E6 재사용. DXF+three만 지원, DB/API/원본 파일/Current 수정 금지. 수용 추적 [Issue51](Issue51.md), TC-E1-UNIT-001~002/E2E-001~003.


## Issue #43 / U6 v0.36.0 — 외곽선 트리·Overlay 표시 (2026-10-25)

- **FR-U6-01/AC-U6-01:** 현재 Version의 SavedOutline만 ID 기반 업무 타입별 그룹(수량·이름·kind)으로 구성하고 기존 미분류 v1은 legacy group. 실 서버 scoped catalog(#65) 부재 시 가상 업무 타입을 임의로 만들지 않는다. 비활성/삭제 타입의 과거 표시용 이름 스냅샷 유지.
- **FR-U6-02/AC-U6-02:** 트리 외곽선 선택 시 독립 Overlay 하이라이트와 WCS Polygon/MultiPolygon Bounds focus; 퇴화·비유한 좌표 차단. Source DXF/Layer/Handle/Worker 불변.
- **FR-U6-03/AC-U6-03:** 개별·타입별 show/hide는 별도 Adapter saved Group.visible만 변경. 트리·데이터·JSON 유지, 생성 ON/OFF·실 CAD Layer visibility 독립. 도구 OFF 삭제 차단.
- **FR-U6-04~05:** 생성/삭제 동기 갱신, Renderer/Version/Reload 폐기, 320px compactPanel/ARIA tree/키보드/메뉴 focus/scroll, Canvas 재마운트·중복 Fetch/Worker 금지. SavedOutline 생성은 최대 100건.
- **FR-U6-06 BLOCKED:** 영속화는 #65/#31 P4 승인 후 인증·Scope·CAS·source 재검증·Audit/GET 계약 확정. 현재는 브라우저 메모리만. 검증/추적 [Issue43](Issue43.md).


## Issue #42 / U5 v0.35.0 — 외곽선 업무 타입 지정 (2026-10-25)

- **FR-U5-01**: 업무 타입 `outlineTypeId`는 ID 기준 1개, `kind`는 기존 `CONVEX|PRECISE`로 독립 유지. 타입만 바뀌어도 원본 SHA/Handle/geometry/Worker 결과 불변. `SavedOutline`과 브라우저 다운로드 DTO에 타입명 스냅샷·외곽선 이름 추가.
- **FR-U5-02**: 타입은 향후 #65에서 서버가 전달할 active/current version/scope의 읽기 전용 기준정보만 사용. 없거나 일치하지 않거나 비활성·다른 Scope이면 typed confirmation 차단. #41 브라우저 실험 타입은 금지. Owner 승인 전 실제 API/DB/영속 저장 미구현.
- **FR-U5-03**: 타입 확정 시 이름은 1~100자 trim/NFC/Cc·Cf·Cs 거부, 공백이면 `외곽선 N`, 중복 표시 이름 허용(Identity는 local-N). 다른 Version 자동 상속 없음.
- **FR-U5-04**: 기존 v1 import/export 및 Source/SHA 검증 유지, typed/mixed 결과는 v2. v2 null triple은 legacy 미분류만 의미하며 서버 쓰기 승인 불가. #43 Tree UI는 후속.
- **현행 수용 상태**: AC-U5-01/03 CODED, 02/04 PARTIAL, 05 Fail-closed Code Gate. #65 완료 이후 서버 기반 E2E/권한·원본 재검증·CAS를 추가해야 운영 수용 가능. [Issue42](Issue42.md).


### Issue #41 / PR #64 — U4 시안 실행 환경·검증 보완

- **FR-U4-05(보강):** 실제 Admin 기능/API/DB 미승인 차단을 유지하면서도 **비영속 프로토타입**은 `randomUUID`가 미제공되는 사내 HTTP host 접속에서도 CSPRNG 기반 임시 UUID 생성이 가능해야 한다. 안전한 난수 API가 모두 없으면 명확하게 거부하며 `Math.random` 또는 서버 영속 ID로 위장하지 않는다.
- **NFR-U4-02:** UI validation alert의 E2E는 Next 내장 route announcer와 혼동하지 않도록 prototype scope에서 검사. 최초 [CI 40153913566](https://github.com/planner77/layoutManager/actions/runs/40153913566) strict Locator 실패 및 [P2 리뷰](https://github.com/planner77/layoutManager/pull/64#discussion_r4369348797) 보완. 새 CI 결과 미검증.


## Issue #41 / U4 v0.34.0 — 최상위 외곽선 업무 타입 안전 선행 (2026-10-25)

- **FR-U4-01 (AC-U4-01/04):** 향후 Admin은 변경 불가 ID의 업무 타입을 생성·이름/설명/순서 수정·비활성·복구. 활성 타입만 새 외곽선 선택에서 사용, inactive도 기존 FK/트리 참조 유지. `OutlineKind` CONVEX/PRECISE와 분리.
- **FR-U4-02 (AC-U4-03):** 이름 trim→NFC(1~100)/제어·비표시 문자 거부, 설명 최대 500, 0~9999 정렬순서, 같은 scope의 대소문자 무시 중복 불가, inactive 이름 예약. ID/createdAt 불변·revision 충돌 반환. 실제 scope/DB collation 미승인.
- **FR-U4-03 (AC-U4-02/05):** 실 GET/POST/PATCH/비활성 Route/DB 및 상단 관리 메뉴 활성화는 Owner의 인증·Admin RBAC·scope·CSRF/Origin·감사 승인 **이전 금지**. 삭제용 비밀번호/임의 X-User/X-Role은 권한이 아니다.
- **FR-U4-04 (설계검증 전용):** `/lab/outline-types` 시안은 React 브라우저 메모리에서 추가·수정·비활성·복구 및 입력 오류를 재현하되 reload 때 삭제, 실제 데이터/외곽선/API와 단절. 운영 메뉴는 disabled 유지.
- **NFR-U4-01:** #31 P4 서버 인증·Storage source 무결성/Revision, #38/#39/#40 셸/도구, CadFileVersion/Prisma/원본은 불변. 설계 [Issue41](Issue41.md), ADR-037, TC-U4-UNIT-001~004 / E2E-PREVIEW-001 / E2E-GATE-002.


## Issue #40 / U3 — v0.33.0 상단 외곽선 생성 제어 (2026-10-25)

- **FR-U3-01 (AC-U3-01):** Viewer 외곽선 생성 메뉴의 초기 상태는 OFF. 매핑된 객체가 있는 DXF `three-dxf-viewer`에서만 ON 시 객체 선택(`select`) 및 기존 하단 도구로 전환하며 OFF 시 Pan으로 돌아간다. 앱 상태 토글과 실제 Overlay 표시·CAD 레이어 체크는 독립.
- **FR-U3-02 (AC-U3-02/03):** OFF 전환 시 진행 중 Worker/미리보기와 선택을 안전하게 무효화하고 사용자에게 비확정 취소를 안내. 반복 토글/늦은 Worker 완료에 의한 Preview 재노출·이벤트 핸들러 중복 금지. 임시 확정 Overlay와 브라우저 JSON 다운로드는 동일 Version/Renderer 세션의 OFF에서도 보존.
- **FR-U3-03 (AC-U3-04):** #31 다중선택(양방향 드래그/Mod/Space Pan), 레이어 숨김 선택 제거, Source↔Renderer fail-closed, ESC 선택→검색→native→CSS 우선순위, 기존 Renderer 전환/reload/dispose 시 메모리 정리 보존.
- **FR-U3-04 (AC-U3-05):** `dxf-viewer`/DWG, 로딩/오류/빈 Entity/검증 불가능 SHA 또는 mapped source 0개는 메뉴 disabled/사유 안내. Renderer·Version/reload 실패 시 강제 OFF 및 기존 임시 결과 수명 종료. 실제 SHA bytes 검증은 기존 업로드/조회 계약과 구분하고 Viewer에서는 64-hex metadata 가용성을 추가 확인.
- **NFR-U3-01:** 영구 저장/재조회 API, RBAC, 관리자 유형/트리, DB migration, CAD source 변경 없음. `out/Issue40.md` / ADR-036 / TC-U3-UNIT-001~003 / TC-U3-E2E-001~003로 추적.


## Issue #39 / U2 — v0.32.0 레이어 메뉴·패널 상태 일치 (2026-10-25)

- **FR-U2-01 (AC-U2-01):** 전체 화면에서 지원 Renderer(`three-dxf-viewer`, DXF, ready, 1+ layers)의 상단 레이어 메뉴로 좌측 도크를 닫고 다시 열 수 있고, 내부 접기 버튼과 `layerPanelOpen` 하나의 상태를 사용한다. 최초 로드/Renderer 재설정은 보이는 기본값.
- **FR-U2-02 (AC-U2-01/02):** CAD `selectedLayers` 체크와 패널 열림은 독립. 열기/닫기가 체크·Canvas/ViewerManager/Source/Zoom/Pan/Fit/Selection을 변경해서는 안 된다. 기존 checkbox·전체 선택/해제 콜백만 CAD layer visibility를 변경한다.
- **FR-U2-03 (AC-U2-03):** 사용 가능한 메뉴의 `aria-expanded`/`aria-pressed`는 실제 패널 표시와 일치, `aria-controls`는 닫힌 상태에도 존재하는 도크 host를 참조. 내부 접기 시 포커스는 메뉴로 복귀하고 Enter/Space 재열기가 된다. disabled 상태에서 유효하지 않은 controls 제거.
- **FR-U2-04 (AC-U2-04):** 일반 모드 기존 LayerDropdown 유지, 다른 Renderer·DWG·로딩/오류/0 레이어 disabled; 모바일 독립 레이아웃 및 native/CSS fullscreen/재로드 상태 오염·메모리 누수 금지. #40~#43 추가 기능이나 DB/API 변경 없음. [Issue39](Issue39.md), [ADR-035](Decisions.md).

## Issue #45 / v0.31.0 — 도면 목록은 항상 Current 전용 (2026-10-25)

- **FR-LIST-045-01 (AC1/AC3/AC4):** `/`의 모든 조회(최초/검색/초기화/페이지/새로고침/직접 URL)는 Location에 지정된 `Current Version`만 반환한다. 최신 Version을 자동 승격하지 않으며 Current 미지정 Location은 제외한다. 과거 `current=false`/누락 URL도 Current-only, 잘못된 입력은 기존 검증으로 거부.
- **FR-LIST-045-02 (AC2/AC5):** 목록의 ON/OFF 토글·전체 버전 모드를 제거한다. 파일명/설명/사업부→제품→사업장·법인→동→층/형식/pageSize를 Current와 AND 결합하고 총건수/페이지/빈 상태도 서버 Current 결과만 집계한다.
- **FR-LIST-045-03 (AC6/AC7):** Current 없는 층도 기준정보에서 `버전 이력` 링크로 Location 상세에 진입하여 이력 확인/Current 재지정/이전 버전 보기·다운로드/삭제를 계속할 수 있어야 한다. 재조회는 새로운 Current를 반영한다.
- **NFR-LIST-045-01 (AC8/AC9):** `/api/cad-files`의 `current=true|false` 계약, `CadListService`·DB Current 0~1개/FK/원본 불변. Schema/migration 없음. 요구사항·시험·문서 추적 유지. [Issue45](Issue45.md), [TestPlan](TestPlan.md), [Decisions](Decisions.md).


## Issue #38 / U1 — v0.30.0 Viewer 앱형 메뉴·도킹 계약 (2026-10-24)

- **FR-U1-01 (AC-U1-01):** #25 기본 CSS immersive 진입·직접 링크·새로고침·native 사용자 선택을 보존하면서 단일 앱 메뉴바/도킹 셸을 제공한다.
- **FR-U1-02 (AC-U1-02):** 기존 Renderer 전환/Zoom/fit/원본 다운로드/링크 복사/뒤로/종료/재시도/Version·설명/로딩·경고/레이어/검색/선택을 모두 유지하고 접근 가능하게 한다.
- **FR-U1-03 (AC-U1-03):** 레이어 도크 표시 상태와 개별 CAD 레이어 visibility는 서로 독립. 패널 열기·닫기로 ViewerManager/Adapter 생성·source 재요청·camera reset 금지.
- **FR-U1-04 (AC-U1-04):** 좌측 레이어·우측 트리 패널 호스트와 가운데 캔버스는 공간 분할 방식. 모바일(320px)/낮은 높이에서 단일 도크 전환과 viewport 크기 반영, Tab/focus/ESC 1회 한 계층 처리.
- **FR-U1-05 (AC-U1-05):** 두 DXF Renderer와 DWG Viewer 공통 셸 적용, unsupported 도구 비활성/사유 표시. `outlineToolEnabled=false`, `outlineTreeOpen=false` 초기 상태 및 U2/U3/U6 확장 가능한 독립 상태 계약.
- **범위 경계:** #40 생성 모드 토글, #41 관리자 타입 서버 API/DB(인증 RBAC 승인 전 차단), #42 메타데이터, #43 타입별 트리 기능은 U1에서 미구현/비활성. #31 임시 외곽선 기능 유지, 원본 CAD/Version/SHA/DB/API 변경 금지. 상세 [Issue38](Issue38.md).


## Issue #25 — 0.29.0 기본 immersive Viewer (PR CI 전)

- FR-VIEW-IMM-001: 도면 목록/상세/직접 링크(주소창·새 탭·새 Context)·브라우저 새로고침 등 동일 Viewer URL 진입 즉시 CSS fixed/100dvh 전체 뷰포트 레이아웃을 기본 제공한다. native Fullscreen API 자동 요청은 하지 않으며 기존 Version UUID·renderer query 호환을 보존한다.
- FR-VIEW-IMM-002: 명시적 **브라우저 전체 화면** 버튼만 native `requestFullscreen()`을 요청하고 거절·미지원에서도 CSS 모드를 유지한다. 브라우저 주소창 자동 숨김을 약속하지 않는다.
- FR-VIEW-IMM-003: immersive 안에서 도면 이름·Version·위치, Renderer, 줌/맞춤, 레이어(#17), 검색(#26), 외곽선(#31), 원본 다운로드·링크 복사·로딩 상태·오류/재시도·뒤로 가기를 제공한다.
- FR-VIEW-IMM-004: 명시적 종료/ESC/native 해제를 충돌 없이 분리하며 일반 Viewer 복귀·수동 재진입·브라우저 Back 및 포커스·스크롤 복원을 지원한다.
- FR-VIEW-IMM-005: mode 변경 자체는 ViewerManager/Adapter/Canvas를 재생성하지 않으며 100dvh 및 resize가 canvas backing size에 반영되고 기존 Renderer 전환·Version 교체의 lifecycle/cleanup과 전역 Spinner를 회귀시키지 않는다. DXF/dxf-viewer, DXF/three-dxf-viewer, DWG/libredwg-web에 공통 정책을 적용한다.
- 세부 AC/TC 및 한계: [Issue25](Issue25.md), [TestPlan](TestPlan.md). 실제 CI PASS/현장 수용은 **미확정**.



## Issue #31 후속 수용 변경점 0.28.3

- OUT-P0-FIDELITY: INSERT/BLOCK의 일부 Entity가 미지원이면 stable EntityRef 선택·저장 승인 금지. 원/호의 512 segment 한도 내 WCS chord error 목표 충족 불가능시 명시적 실패.
- OUT-P4-CANONICAL: Server-owned bytes sha256/Version/INSUNITS와 unique Handle을 검증한 후 양면 Polygon XOR에 의해 Client JSON 위변조 감지 및 서버 산출 Geometry만 사용. 이 안전 모듈은 실제 CRUD/Auth의 대체가 아니다.
- OUT-P5-ACCEPTANCE: synthetic 1k/10k/100k CPU/Heap 수치를 CI에서 재현하며 고객 real DXF의 선택·Load p50/p95·Viewer/GPU·WCS 일치 확인은 내부 전용 5회 Browser 재현 절차로 분리. 실제 DXF, IdP, 운영 수용 SLA가 없는 동안 미완료 상태 표기.
- OUT-P4-SECURITY: Owner 인증·인가 승인 없는 DB Migration/Write API 금지 유지. 로그와 외부 Git에 원본 도면/SHA 외 추가 개인정보를 저장하지 않음.


## Issue #31 추가 AC: Production Worker export·대형 도면 사전 검증 (0.28.2)

- OUT-BUILD-001: Webpack Worker import/export 미해결 오류를 감지하면 Next Build exit code 0이어도 CI/릴리스 실패. 배포 실패가 명확하게 보고되어야 한다.
- OUT-GEO-004: Production Worker의 PRECISE Polygon Union 결과를 임시 확정·JSON 다운로드 후 실제 WCS² 면적/닫힌 Ring/Version·SHA/EntityRef로 검증한다. UI의 정적 표시·TypeScript 검사만으로 성공 처리하지 않는다.
- OUT-PERF-002: PR CI에서 synthetic 1k benchmark smoke를 실행하고, 10k/100k 및 실제 승인된 CAD는 별도 CPU/Browser·Worker/GPU 실측 절차로 관리한다. 가공 Entity 성능 지표를 운영 SLA로 오인하지 않는다.
- OUT-DATA-004: P4 인증·인가 미확정 동안 DB/Server 영속 쓰기 API를 추가하지 않는다. 기존 도면 삭제 비밀번호는 편집권한으로 사용하지 않는다. 실 DXF에 대한 현장 검증과 분리한다.


## Issue #31 잔여 요구사항 명세 (0.28.1)

- P0-MAP: Source Handle만으로 Selection을 허용하지 않고 THREE `userData.entity`와 render Type/Layer/WCS XY Box 일치 여부 검사. 1:N 객체 Bounds 합산. 미일치 Entity는 선택 제외와 경고.
- P5-INDEX: 대형 도면 hit-test 범위 가속과 giant Entity cell 상한; 1k/10k/100k CPU synthetic 벤치 JSON 재현성, 실제 도면·Worker 전송/GPU/입력 latency 수용은 별개.
- P4-DRAFT: browser-export JSON의 Version·sourceSha256·고유 Handle·유효 Polygon을 확인하되 Client geometry를 인증된 기록으로 신뢰하지 않는다. Owner AuthN/AuthZ 결정 전 DB/Server Outline CRUD 미배포.
- 실제 도면 소·중·대형 sample 3종+CAD 수치 기준·환경·반복 측정이 없으면 P0/P5 운영 적합성을 확인할 수 없다. 이슈 종료는 전체 범위 수용 후만 가능. [Issue31](Issue31.md).


## GitHub Issue #26 — 도면 내부 텍스트 검색 (0.27.0)

- FR-TEXT-001: 현재 열린 DXF Version의 TEXT/MTEXT 표시 문자열만 별도 검색하며 Unicode NFC, MTEXT 서식/개행 정규화와 대소문자 무시 부분일치 제공.
- FR-TEXT-002: 문자열·Entity Type·layer·결과 개수/순번·이전/다음 및 결과 클릭 이동. 동일한 텍스트의 서로 다른 위치는 개별 결과.
- FR-TEXT-003: BLOCK/INSERT의 2D affine 변환을 처리하고 비지원 OCS/attribute/배열 INSERT는 표시된 제외 건수로 안내.
- FR-TEXT-004: dxf-viewer 원점 보정, three-dxf-viewer world camera target 설정으로 Pan/Zoom. 단순 zoomIn 반복 금지.
- FR-TEXT-005: 검색 패널이 Viewer shell의 일반/전체 화면에서 동작, 레이어 숨김 상태를 유지하며 보이지 않는 레이어는 검색 제외.
- FR-TEXT-006: 동일 원본 다운로드 공유, Version별 text index cache, 검색 Worker와 취소/timeout/20k 한도.
- FR-TEXT-007: DWG는 현재 텍스트 검색 **미지원**을 명시하고 실험 증거 없는 지원 선언 금지.
- FR-TEXT-008: HTML/스크립트 삽입 금지, CAD 텍스트는 브라우저 내부에서만 검색하고 외부 서비스에 전송 금지.

구현·정확 좌표의 제한 및 시험 상태는 Issue26.md를 기준으로 한다. 본 문서 작성 시 자동 검증과 실도면 수용은 대기 중.


## Issue #31 요구사항 (0.27.0 구현 브랜치·수용 전)

- SEL-001~006: three-dxf-viewer DXF에 한정해 탐색/선택 모드, 클릭·Mod+클릭·양방향 영역 선택, 숨김 레이어 제외/해제, 오버레이/Fullscreen/ESC·전환 cleanup. 다른 Viewer·DWG는 미지원.
- GEO-001~005: WCS 2D 직선/기본 폐곡선/원호 샘플링, 결정론적 Convex Hull, 실제 닫힌 geometry의 Polygon Union/MultiPolygon/hole, 열린/자기교차 경고, 취소 가능한 Worker. 추정 Concave Hull은 별도 수용·정확도 검증 전 비활성.
- ID-001~003: Version+SHA+고유 Handle EntityRef, 원본 2D 좌표/INSUNITS, 임시 참조의 저장 금지, 복합 OCS·BULGE/특수 Entity 미지원 명시.
- DATA-001~003: 원본 불변 독립 Overlay와 JSON 출력. 서버 영속 CRUD 및 수정/감사/동시성은 권한 정책 승인 전 BLOCKED.
- PERF-001: 성능·실제 도면 적합성 조건부 검증, 정량 SLA 미확정. 세부 요구/상태: [Issue31](Issue31.md).


## IMG-01~IMG-05 — Issue #28 (0.26.0)

- IMG-01: 동일 linux/amd64 조건에서 기준선/Phase1/Standalone 운영 이미지의 비압축/압축 프록시/레이어/절감률을 추적한다(30%는 soft target).
- IMG-02: Next Standalone, Prisma Client/SQLite native, DXF 2종, DWG ESM/WASM, 한국어 TTF/글꼴·license/static 제공을 보존한다.
- IMG-03: 기존·빈 볼륨 모두 migration→backfill 성공 후 서버를 열며 실패 시 차단한다. 재실행과 UID10001/health를 보장한다.
- IMG-04: 단일 SQLite와 원본 local/S3 locator, 버전·Current·hash/데이터, 비밀번호/삭제/조회·업로드 계약을 보존한다.
- IMG-05: credential/DB/CAD 제외, 개발 의존성 제거, app+migrator GHCR image tag/digest의 동일 버전 관리, 백업·롤백 절차를 갖춘다. 상세: `Issue28.md`.


기준일: 2026-09-07. 원본: 사용자 제공 「CAD Web Viewer P.O.C. — Coding Agent 통합 지시」 §0–102. 이 문서는 원문을 기능/품질/운영 요구로 재구성한 기준이며 변경은 원본 의도와 대조한다.

## 목표와 범위

공장·설비 DXF/DWG 도면의 서버 등록, 위치별 버전 정합성, 브라우저 렌더링 및 실제 도면 적용성을 검증한다. 결과는 세 Viewer의 장단점·Entity 충실도·성능·한계와 향후 시스템화 가치에 대한 근거를 제공해야 한다.

P0=필수, P1=가능한 범위 구현 또는 지원 여부 평가. `PLANNED`=미구현, `IN_PROGRESS`=진행 중, `VERIFIED`=관련 시험으로 확인, `BLOCKED`=외부 조건 대기. 아래 상태는 구현 근거에 따라 갱신한다. 최신 DWG 통합 근거는 U7B-20260908, DXF 회귀 근거는 TestReport의 U9A-20260908이며 과거 Unit별 결과도 보존한다. DWG 및 실도면 미검증 항목은 별도 상태로 유지한다. Test Case 상세의 기준은 [TestPlan](TestPlan.md)이다.

## 기능 요구사항

### GitHub 이슈 #7 — 상단 제목 (0.19.1)

- FR-UI-002 / VERIFIED (U-ISSUE7-20260911 bounded QA): 공통 header 좌측 홈 링크의 표시 이름을 `Layout Manager`로 한다. 해당 링크의 `CAD` 접두어와 `P.O.C.` 배지를 제거하며 홈 이동 기능과 아이콘을 유지한다. 본문 도면 목록 제목·브라우저 metadata·업무 기능은 요청 범위가 아니다.
- TC-TITLE-001: 목록과 등록 페이지의 공통 banner 홈 링크에서 정확한 이름과 제거된 문구 부재, 홈 이동을 확인한다. 기존 관련 Browser 회귀와 typecheck/lint/build를 실행한다. 단순 문구 변경으로 새 중복 자동 테스트는 만들지 않는다.

### GitHub 이슈 #6 — 도면 이름 (0.19.0)

- FR-CAD-008 / VERIFIED (U-ISSUE6-20260911): 등록 시 선택 입력 `drawingName`을 제공한다. 생략/공백이면 `[사업부][사업장][동][층]_V{실제 버전 정수}`를 표시하고 직접 입력하면 해당 이름을 우선한다. 대괄호는 실제 구분 문자이며 확장자를 붙이지 않는다. 등록 전에는 위치에 따른 기본 이름과 버전이 등록 시 확정됨을 안내한다.
- 사용자 이름은 trim/NFC 후 최대255 UTF-16 code units, 한 줄 일반 문자로 제한한다. 제어문자·잘못된 타입·초과를 서버에서 거부하고 HTML은 plain text로 표시한다. 원본 파일명·bytes·hash·locator·Current·버전 순번은 보존한다.
- 목록 및 Location 목록의 주요 제목, Viewer 제목, 삭제 확인에 같은 표시 이름을 사용한다. 원본 파일명은 보조 표시하며 기존 파일명 검색·다운로드를 유지한다. 이름 변경은 신규 등록 입력 범위이며 등록 후 편집 API는 추가하지 않는다.
- 기존 Version은 사용자 이름 없이 기본 이름으로 조회된다. Additive nullable column migration으로 기존 데이터를 보존한다. 추적: TC-NAME-001–004 → TestReport U-ISSUE6-20260911.

### GitHub 이슈 #5 — 레이어 다중 선택 드롭다운 (0.18.0)

- FR-VIEWER-009: three-dxf-viewer의 표시 가능한 레이어를 다중 선택 드롭다운으로 제공한다. 개별 체크 항목과 ‘전체 선택’/‘전체 해제’를 제공하고 선택 개수/전체 개수를 표시한다. 선택 변경은 즉시 해당 레이어의 표시/숨김에 반영하며 드롭다운은 연속 선택 중 유지된다.
- 최초 load와 다시 불러오기, Renderer/Version 전환 후 새로 로드된 레이어는 전체 선택으로 초기화한다. 로딩·오류·빈 도면 및 레이어 미지원 Renderer에는 조작 가능한 레이어 메뉴를 표시하지 않으며 이전 도면의 목록·선택을 노출하지 않는다.
- 키보드 열기·항목 이동·토글·Escape 닫기와 포커스 복귀를 지원한다. 긴 이름과 많은 레이어는 폭 제한·줄바꿈/스크롤로 메뉴 안에서 접근한다. 도면 원본 재다운로드나 Viewer 재생성 없이 표시만 변경한다.
- TC-LAYER-001–003 / VERIFIED. 원본/DB/API 변경 없이 기존 Manager/Adapter 계층을 사용하며 신규 일괄 조작 기능으로 MINOR 0.18.0을 적용한다. 독립 QA의 실제 검증 결과는 TestReport U-ISSUE5-20260911에 기록한다.

### GitHub 이슈 #4 — 삭제 대화창 레이아웃 (0.17.2)

- FR-DELETE-006: 목록과 Location 상세에서 삭제 대화창을 표의 줄바꿈·스크롤 스타일과 분리해 viewport 안에 표시한다. 긴 파일명·위치·Current 경고·오류·정리 대기 문구가 대화창 폭 안에서 줄바꿈되며 입력과 버튼이 겹치거나 잘리지 않는다. 좁은 화면/낮은 높이에서는 대화창 내부 스크롤로 모든 내용을 확인할 수 있다.
- 키보드 포커스는 열린 대화창 안에 유지하고 닫은 뒤 호출 버튼으로 복원한다. 취소/닫기 뒤 비밀번호를 비우고 처리 중 닫기로 결과가 유실되지 않도록 한다. 실제 삭제의 기존 명시 확인·비밀번호 검증·Current/원본 처리 규칙은 유지한다.
- TC-DELETE-LAYOUT-001–003 / VERIFIED (U-ISSUE4-20260911). 서버/API/DB 변경 없이 호환 UI 수정으로 0.17.2를 적용했다.

### GitHub 이슈 #2 / #3 조치

- #2: 기존 FR-CAD-006의 ‘도면 설명’을 등록 메모로 사용한다. Browser에서 여러 줄 메모를 입력해 등록하고 목록·Location·Viewer 및 새로고침 뒤 저장 내용을 확인한다.
- #3 / FR-CAD-007: 파일 선택 및 제출 직전에 `File.size > maxMb * 1024 * 1024`이면 전송을 차단하고 현재 최대 MiB를 즉시 안내한다. 초과 선택값을 비우고 정상 파일 재선택을 허용한다. 경계 이하 파일과 서버의 최종 413 검증은 유지한다. TC-PREFLIGHT-001–003 / VERIFIED (U-ISSUES-20260911).
- 기존 미게시 0.17.0 변경을 보존하며 이번 호환 수정의 목표 버전은 0.17.1이다. 이슈 댓글·종료는 실제 관련 테스트 통과 및 원격 소스 반영 후 수행한다.

### 2026-09-11 추가 요구 — Version 비밀번호와 삭제 (Unit DELETE)

사용자 요청은 신규 도면 등록 비밀번호, 해당 비밀번호 확인 후 해당 도면 삭제, 기존 등록 도면의 비밀번호 일괄 `1234` 설정이다. 도면 단위는 기존 업무 모델의 선택한 Version 1개로 해석한다. 신규 기능과 API 입력 변경을 포함하는 목표 버전은 0.17.0이다.

| ID | 요구사항 / Acceptance Criteria | TC | 상태 |
| --- | --- | --- | --- |
| FR-DELETE-001 | 신규 등록 시 삭제 비밀번호를 필수 입력한다. 4–128 UTF-16 code units, UTF-8 512 bytes 이하, 제어문자 금지, trim/Unicode 정규화 없이 입력 그대로 검증한다. 비밀번호 없는 신규 API 등록은 400이며 기존 비밀번호 `1234`로 자동 대체하지 않는다. | TC-DELETE-001 | VERIFIED (U-ISSUES의 시험 범위) |
| FR-DELETE-002 | 목록/Location 상세의 선택 Version에 삭제 동작을 제공한다. 파일명·Version·위치를 확인하고 비밀번호 입력 후 명시적인 삭제 버튼을 누르면 서버가 검증한다. 틀린/누락 비밀번호는 DB·Current·원본을 변경하지 않는다. | TC-DELETE-002/003 | VERIFIED (U-ISSUES의 시험 범위) |
| FR-DELETE-003 | 일치한 Version만 삭제하고 나머지 Version을 보존한다. 삭제 대상이 Current이면 같은 transaction에서 NULL로 해제하며 자동 승격하지 않는다. 마지막 Version 삭제 후 Location은 보존하고 재등록 순번을 재사용하지 않는다. | TC-DELETE-003/004 | VERIFIED (U-ISSUES의 시험 범위) |
| FR-DELETE-004 | 삭제 완료 Version은 목록·검색·Location·메타데이터·원본·직접 Viewer 링크와 Current 지정에서 조회/선택할 수 없다. local/S3 원본은 DB 삭제 확정 뒤 제거하며 실패 시 원본 정리 대기를 명시하고 영속 재시도 기록을 유지한다. | TC-DELETE-004/005 | VERIFIED (U-ISSUES의 시험 범위) |
| FR-DELETE-005 | 최초 적용 전 등록돼 있던 모든 Version을 `1234`로 검증 가능한 salt hash로 채운다. 재실행은 미설정 행만 처리하고 신규 비밀번호를 덮지 않는다. ID·위치·순번·Current·원본 bytes/locator·설명은 유지한다. | TC-DELETE-006 | VERIFIED (U-ISSUES 운영 적용 포함) |
| NFR-DELETE-001 | 비밀번호 평문·hash·salt는 응답/DTO/HTML/로그/진단/URL/브라우저 저장소에 포함하지 않는다. 서버에서 느린 salt KDF와 일정 시간 비교를 사용하고 요청 크기·시도율·동시 KDF 수를 제한한다. 기존 인증/사용자 관리 시스템은 추가하지 않는다. | TC-DELETE-001/007 | VERIFIED (U-ISSUES의 시험 범위) |
| NFR-DELETE-002 | migration·backfill·삭제 실패 보상·승인된 정리 작업의 운영 절차, schema, 회귀 시험을 문서와 버전에 일치시킨다. 이전 앱 실행으로 비밀번호 검증이 우회되지 않도록 업그레이드 순서를 정한다. | TC-DELETE-005/006/008 | VERIFIED (U-ISSUES 운영 적용 포함) |

기존 범위 제외 중 **Version 삭제**만 이 요청으로 확장한다. Location 일괄 삭제, 비밀번호 변경/재설정 UI, Viewer/다운로드 비밀번호 보호, 로그인·소유자 권한·관리자 우회, 휴지통/복원 UI는 포함하지 않는다. 비밀번호는 삭제 확인용이며 기존 열람 권한은 그대로다.

### 2026-09-09 추가 요구 — 업로드 오류 진단 (Unit OBS)

사용자는 폐쇄망 업로드 오류 진단에 관한 앞선 조사·제안의 구현, 버전·문서 관리 및 배포를 승인했다. 목표는 신규 기능 버전 0.16.0이다. 실제 폐쇄망 장애 원인은 미재현 상태이며 이 Unit은 진단 가능성을 개선한다.

| ID | 요구사항 및 Acceptance Criteria | 관련 TC | 구현 상태 |
| --- | --- | --- | --- |
| FR-OBS-001 | 실패 화면에 안전한 요약, 상세 펼치기, 시각·앱 버전·오류 코드·HTTP 상태·요청 ID·조치 안내를 제공한다. 전체 안전 진단을 선택/복사/JSON 저장할 수 있고 Clipboard 미지원·거부에도 저장과 직접 선택이 가능하다. | TC-OBS-001/002 | VERIFIED (U-OBS-20260909) |
| FR-OBS-002 | JSON 오류, HTML·빈 응답·잘못된 JSON, 413/502/504, fetch 연결 실패를 구분한다. 서버 ID가 없으면 이를 명시한다. 응답 유실/성공 응답 해석 실패는 결과 불확실로 안내하고 목록 확인을 권하며 자동 재업로드하지 않는다. | TC-OBS-003 | VERIFIED (U-OBS-20260909) |
| NFR-OBS-001 | 서버가 요청 시작에 생성한 ID로 업로드 수신·검증·저장·DB 등록·정리 및 결과를 연결한다. 실패 단계·시간·backend와 안전한 원인/cause/stack을 서버에 기록한다. S3/정리 오류가 최초 원인 또는 확정된 등록 성공을 덮지 않는다. | TC-OBS-004–006 | VERIFIED (U-OBS-20260909 재작업 재시험) |
| NFR-OBS-002 | 화면·저장·Console은 공개 가능한 고정 필드만 출력한다. 서버도 env/인증 헤더/credential URL/SQL 본문/도면 bytes·설명·파일명·원본 locator를 기록하지 않는다. 임의 객체 직렬화 대신 원인 깊이·문자열·스택을 제한/정제한다. | TC-OBS-007 | VERIFIED (U-OBS-20260909) |
| NFR-OBS-003 | 폐쇄망 내부 stdout/stderr 및 Docker 순환 로그로 수집할 수 있다. 수집·ID 검색·컨테이너 교체 전 보관 방법과 배포 이미지/시험 결과를 문서화한다. | TC-OBS-008, TC-REL-001 | VERIFIED (U-OBS-20260909; GHCR/Compose lifecycle) |

DB schema·Current 규칙·원본 보상 정책·Viewer 범위는 유지한다. 중앙 로그 서버, 외부 수집 서비스, 오류 조회 API, 자동 재시도는 추가하지 않는다.

| ID | 제목·설명 | 우선순위 | Acceptance Criteria | 관련 TC | 구현 예정 / 상태 |
| --- | --- | --- | --- | --- | --- |
| FR-CAD-001 | DXF/DWG 로컬 파일 업로드 | P0 | 선택한 한 파일의 bytes가 원본 그대로 저장되고 Version ID를 반환한다 | TC-UP-001 | features/cad-upload, U2 / VERIFIED |
| FR-CAD-002 | 파일 유효성 검증 | P0 | 파일 누락·빈 파일·미지원 확장자·최대 크기 초과를 거부하고 실패 이유를 표시한다 | TC-UP-002 | server/services/upload, U2 / VERIFIED |
| FR-CAD-003 | 메타데이터 등록 | P0 | 사업부·사업장·동·층·등록일·Current 지정 여부를 입력하고 서버에서 검증한다 | TC-UP-003 | domain/cad, U2 / VERIFIED |
| FR-CAD-006 | 도면 설명 등록·검색 | P0 | Version별 선택 설명2000 UTF-16 code units, 앞뒤공백제거/NFC/개행보존, 기존등록빈설명호환; 목록미리보기/Viewer본문과 별도 설명부분검색·기존조건AND | TC-DESC-001–005 | Unit DESC / VERIFIED (52 unit, 4 upload E2E, typecheck/lint/build) |
| FR-CAD-004 | 파일 식별·중복 확인 | P1 | SHA-256·크기·형식·원본명·내부 저장 위치를 기록하고 동일 hash를 식별한다 | TC-UP-004 | storage/repository, U2 / VERIFIED |
| FR-CAD-005 | 저장 실패 처리 | P0 | Upload/Storage/DB 실패 시 성공으로 표시하지 않고 기존 Current를 보존하며 잔여 파일을 정리 또는 복구 대상으로 식별한다 | TC-UP-005 | upload service, U2 / VERIFIED |
| FR-LOCATION-001 | Location 식별·중복 금지 | P0 | 정규화된 네 값 조합 Unique, 별도 내부 ID; 동시 동일 Location 생성도 중복되지 않는다 | TC-DB-001 | server/repositories/cad.ts, U1 / VERIFIED |
| FR-VERSION-001 | Location별 버전 생성 | P0 | 같은 Location에 여러 Version이 존재하고 순번 중복 및 존재하지 않는 Location 참조를 차단한다 | TC-DB-002 | server/repositories/cad.ts, U1 / VERIFIED |
| FR-VERSION-002 | Current 최대 하나 | P0 | DB·Service·API·UI 모두 Location당 Current가 0 또는 1임을 보장한다 | TC-DB-003, TC-API-004 | DB/repository/Current UI, U1/U3 / VERIFIED |
| FR-VERSION-003 | Current 원자적 교체 | P0 | 새 Version 지정 시 기존 Current가 해제되고 중간 실패는 이전 상태로 돌아간다 | TC-DB-004, TC-DB-005 | server/repositories/cad.ts, U1/U3 / VERIFIED |
| FR-VERSION-004 | Current 소속 일치 | P0 | 다른 Location의 Version을 Current로 지정하는 직접 SQL 및 API 요청이 거부된다 | TC-DB-006, TC-API-004 | DB/service VERIFIED (TC-DB-006); 타 Location HTTP 요청은 추가 검증 대상 |
| FR-LIST-001 | CAD 목록 | P0 | 네 위치 값·Version·파일명·DXF/DWG·등록일·Current를 표시하고 빈 결과도 처리하며 목록에서 이전 Version을 Current로 지정할 수 있다 | TC-LIST-001, TC-LIST-004 | features/cad-list, U3/현재 UI / VERIFIED |
| FR-LIST-002 | 검색·Filter | P0 | 파일명·사업부·사업장·동·층·형식·Current 단독/조합 필터가 SQLite query로 일치 결과를 반환한다 | TC-LIST-002 | server/repositories/cad-list.ts, U3-20260908 / VERIFIED |
| FR-LIST-003 | 위치 상세·Version 선택 | P0 | Location 상세에서 버전 목록·Current를 확인하고 선택한 Version의 Viewer로 이동한다 | TC-LIST-003 | app/features / VERIFIED (U9A DXF 및 U7B DWG Version 선택) |
| FR-LINK-001 | 도면 직접 열기 링크 | P0 | 목록·Location·Viewer에서 특정 Version 절대 URL 복사, 현재 DXF renderer 보존, Clipboard 실패 시 수동 복사/열기 제공, 새 context 직접 열기 및 Current 교체 후 대상 유지 | TC-LINK-001–003 | features/cad-link, viewers/core/link, U-LINK-20260908 / VERIFIED (U-LINK-20260908: LINK 재시험3개·DWG4개 PASS; 최초 bind/시험대상 오류와 재시험 이력은 TestReport) |
| FR-FILE-001 | ID 기반 원본 조회 | P0 | Version ID로 올바른 bytes를 반환하고 없는 DB 행/파일은 404, 경로 입력은 거부한다 | TC-API-003, TC-SEC-001 | content API/storage, U2 / VERIFIED |
| FR-VIEWER-001 | Adapter 분리·형식 라우팅 | P0 | 업무/UI가 외부 API에 직접 의존하지 않고 DXF/DWG에 허용된 Adapter만 선택한다 | TC-VIEW-001 | viewers/core/selection + Manager / VERIFIED (U7B DWG query 강제 선택/형식 경계) |
| FR-VIEWER-002 | dxf-viewer 표시 | P0 | 정상 DXF가 실제 canvas에 표시되고 손상 파일은 이해 가능한 실패 상태가 된다 | TC-DXF-001, TC-DXF-002 | viewers/dxf-viewer / VERIFIED (생성 LINE/CIRCLE, U4-20260908) |
| FR-VIEWER-003 | three-dxf-viewer 표시 | P0 | 동일 DXF로 실제 렌더링이 가능하고 메타데이터/상태와 연결된다 | TC-THREE-001 | viewers/three-dxf-viewer / VERIFIED (LINE/CIRCLE/한글 TEXT, U5-20260908) |
| FR-VIEWER-004 | DXF Viewer 전환 | P0 | 페이지 전체 reload 없이 같은 Version을 양방향 전환하고 이전 자원을 해제한다 | TC-SWITCH-001, TC-SWITCH-002 | viewers/core + cad-viewer / VERIFIED (U9A: 20회 전환, 자원 수 관찰) |
| FR-VIEWER-005 | DWG 전용 처리 | P0 | libredwg-web WASM으로 직접 DWG를 읽어 표시하고 DXF Viewer 선택 및 DXF 변환 경로가 없다 | TC-DWG-001, TC-DWG-002 | viewers/libredwg-web / IN_PROGRESS (U7B 등록 Viewer LINE 표시; 전체 Entity/실도면 후속) |
| FR-VIEWER-006 | 기본 탐색 기능 | P0 | 표시·Zoom ±·Pan·Fit·Resize·재초기화·Dispose 각각을 구현하거나 미지원 근거를 기록한다 | TC-VIEW-002, TC-VIEW-003 | adapters / VERIFIED (U9A DXF/U7B DWG LINE 기본 탐색; 실도면 충실도 별도) |
| FR-VIEWER-007 | 확장 기능 평가 | P1 | Layer 조회/On-Off·Hover·Select·Entity 정보·Snap을 Viewer별 실제 지원/부분/미지원/미검증으로 구분한다 | TC-CAP-001 | adapters, TestReport / IN_PROGRESS (three Layer 0 확인; Hover/Select/정보/Snap 미실행) |
| FR-VIEWER-008 | WASM 생명주기 | P0 | 초기화·반복 Load·재진입·Memory 해제·Dispose·Browser 호환성과 오류를 검증한다 | TC-DWG-003, TC-DWG-004 | libredwg adapter/worker / IN_PROGRESS (U7B 반복/재진입/취소; 업무 파일/장기 메모리 미검증) |
| FR-ERROR-001 | 사용자 오류 처리 | P0 | 미지원 파일, Upload/DB/Storage 실패, 파일 없음, Parse/초기화/WASM 실패, 손상 DXF/DWG, 미지원 Entity를 구분하고 stack trace를 노출하지 않는다 | TC-ERR-001 | app/features / IN_PROGRESS (관리/DXF U9A, DWG/WASM U7B; 전체 Entity/revision 후속) |
| FR-UI-001 | 업무용 데스크톱 UI | P0 | 목록·등록·위치 상세·Viewer 제공; 검색/Current 식별, Metadata sidebar, Viewer 선택, 상태/크기/시간 표시 | TC-UI-001, TC-E2E-001 | app/features / VERIFIED (DXF U9A/DWG 최소 지원 범위 U7B UI 흐름) |

## 비기능·평가·운영 요구사항

| ID | 제목·설명 | 우선순위 | Acceptance Criteria | 관련 TC | 구현 예정 / 상태 |
| --- | --- | --- | --- | --- | --- |
| NFR-ARCH-001 | 단순한 계층 구조 | P0 | Next.js→Service→Domain/Repository→SQLite와 Local Storage; 불필요한 별도 Backend/Search/Queue 없음 | TC-ARCH-001 | Architecture, src / VERIFIED (계층 review U9A, 기존 구조 유지) |
| NFR-ARCH-002 | Client/Server 분리 | P0 | Production Build에서 DOM/WebGL 실행 오류가 없고 server 모듈/Secret이 client bundle에 없다 | TC-BOOT-003, TC-SEC-002 | client boundary / PLANNED |
| NFR-DATA-001 | SQLite/Prisma Schema 관리 | P0 | Migration으로 재현되며 FK/Unique/Index/Null/Default가 Database.md와 일치한다 | TC-DB-007 | prisma / VERIFIED (TC-DB-007 및 Schema 대조 U9A) |
| NFR-SEC-001 | 파일 경로 보호 | P0 | traversal·경로 형태 ID·조작된 저장 키·저장 루트 밖 symlink를 차단한다 | TC-SEC-001 | storage / VERIFIED (TC-SEC-001 traversal/symlink 회귀 U9A) |
| NFR-SEC-002 | Secret·원본 비추적 | P0 | .env 및 Credential·업로드 CAD·Runtime DB·Build/cache가 commit/push 대상과 응답/log에서 제외된다 | TC-BOOT-002, TC-SEC-002 | ignore, tooling / IN_PROGRESS |
| NFR-CONFIG-001 | 환경 설정 | P0 | 기존 Git 변수명을 유지하고 DB/Storage/Upload 제한은 앱 전용 설정으로 분리한다 | TC-BOOT-004 | config / VERIFIED (TC-BOOT-004 회귀 U9A) |
| NFR-PERF-001 | Viewer 성능 측정 | P1 | 성공/실패·load/parse/최초 표시·size·entity·error·browser를 기록하고 측정 불가 값은 사유와 null로 표시한다 | TC-MET-001 | viewers/core/metrics + UI / VERIFIED (가능 지표, U8A-20260908) |
| NFR-PERF-002 | 대형 파일·자원 평가 | P1 | 동일 조건 반복 측정, console 오류·memory·zoom/pan 반응성·반복 전환 자원 추세를 정량/정성으로 구분한다 | TC-MET-002, TC-SWITCH-002 | TestReport / IN_PROGRESS (합성 LINE 비교, 실도면 미검증) |
| NFR-FIDELITY-001 | 실제 Entity 충실도 | P0 | 제공된 Sample의 대상 Entity별 비교 근거·문제·미검증 사유를 기록한다 | TC-CAD-001 | manual evaluation / PLANNED |
| NFR-EVAL-001 | 세 기술 최종 평가 | P0 | 장단점·성능·지원/문제 Entity·대형 파일·발견 문제를 평가하고 DXF 비교와 DWG 평가를 분리한다 | TC-EVAL-001 | TestReport / IN_PROGRESS (합성 LINE 비교, 실도면 미검증) |
| NFR-TEST-001 | 단위 개발·회귀 | P0 | DB 핵심 규칙/API/Adapter 자동화 및 최소 DXF E2E, 필요한 실도면 수동 확인; 실패 미해결 시 다음 Unit 금지 | TC-E2E-001, TC-E2E-002, TC-REL-001 | tests / IN_PROGRESS (DXF U9A/DWG 최소 지원 U7B 회귀 VERIFIED; 실도면 평가 미실행) |
| NFR-DEPLOY-001 | Docker 배포와 host IP 접속 | P0 | localhost와 접근 가능한 host IP에서 앱 접속, 이름/한국어 주석을 갖춘 Dockerfile·Compose, 영속 DB/CAD, readiness, Secret 없는 image, 지정 GitHub 소유자의 GHCR 게시 및 pull 안내 | TC-DEPLOY-001–005 | Unit DEPLOY / VERIFIED (U-DEPLOY-20260908, 최종2026-09-09; TC-DEPLOY-001–005) |
| GOV-BOOT-001 | 구현 전 Bootstrap | P0 | Workspace/Git/.env 안전 조사, AGENTS/README/8종 out 문서, Unit/AC/TC 작성 후 계획 확인 전 코드 미구현 | TC-BOOT-001 | docs / VERIFIED (BOOT-20260907-01; 2026-09-07 계획 실행 승인) |
| GOV-DOC-001 | 문서 최신성·추적 | P0 | Schema는 Database가 기준, 관련 변경마다 README/상세문서/Requirement→Implementation→TC→Result 갱신 | TC-DOC-001 | docs / IN_PROGRESS |
| GOV-GIT-001 | 지정 원격·안전한 형상관리 | P0 | .env와 remote 일치, 의미 있는 Conventional Commit, 사전 diff/보안 점검, 무단 history 변경·타 원격 전송 없음 | TC-GIT-001 | Git workflow / IN_PROGRESS |
| GOV-VER-001 | SemVer·Release | P0 | src/package.json 단일 기준, 기능 MINOR/수정 PATCH; Tag 전에 테스트·문서·버전·Commit 일치 | TC-REL-001 | package, ChangeLog / VERIFIED (U9A: 기능 변경 없이 0.8.0 유지; Tag는 별도 검토) |

## 범위 제외

DWG→DXF 변환 후 DXF Viewer 사용, Geometry 수정/Line 생성/Entity 삭제/CAD 저장/도면 편집 이력, AV/DLP, 별도 검색 엔진·메시지 큐·Microservices는 제외한다. Location 삭제·메타데이터 사후 편집·권한/로그인·인터넷 공개 운영·다중 서버 배포는 요청되지 않았으므로 추가하지 않는다. 파일의 선택 Version 삭제는 Unit DELETE로 승인 범위를 확장했다. P.O.C. 대상은 기본적으로 2D 공장 Layout이며 3D/외부 참조/복잡한 Sheet 지원은 검증 결과로만 기록한다.

## 해석·기본안·확인사항

| 항목 | 분석 및 제안 | 처리 |
| --- | --- | --- |
| Bootstrap에 Next.js가 포함되는 §54 vs 최초 구현 금지 §91/100 | Unit 0A=문서, Unit 0B=사용자 확인 후 실제 환경 초기화 | ADR-001 |
| libredwg-web을 Viewer로 지칭 | 공식 패키지는 파서이다. DWG를 직접 파싱한 객체를 Adapter 내부 Three.js 렌더링 계층에서 표시하는 안 | **중요 확인**, ADR-004 |
| Current가 반드시 존재하는지 | 명시된 '최대 하나'에 따라 0도 허용; Upload의 Current 체크 기본 true, false면 기존 pointer 유지 | ADR-005 |
| CAD Version 표현과 앱 SemVer 혼동 | CAD는 Location별 자동 정수 V1/V2…, 앱은 0.x.y | ADR-006 |
| 네 위치 값의 동일성 | 앞뒤 공백 제거+Unicode NFC, 대소문자/내부 공백은 보존; '2층'과 '2F' 자동 병합 안 함 | ADR-006 |
| 등록일 | 사용자 입력 달력 날짜, 기본 Asia/Seoul 오늘; 감사용 생성/수정 시각은 UTC | ADR-006 |
| 동일 bytes 재등록 | SHA-256 일치 알림/응답 정보 제공, 새 Version 등록 허용; 자동 덮어쓰기·중복 차단 안 함 | ADR-007 |
| 파일 크기·평가 자료 | 기본 제한 100 MiB 제안, 환경변수 조정; Sample/업무 성능 목표 미제공 | 초기 구현 비차단, 실도면 최종 평가 대기 |
| 인증/운영 환경 | 단일 Node 프로세스, 사용자 요청으로0.13부터 localhost/host IP 수신; 공개 인터넷 운영/인증은 별도 범위 | ADR-009, ADR-022 |

설계 기본안은 이 계획의 확인과 함께 채택한다. 실도면/업무 성능 기준이 없으면 기술적 시험은 진행할 수 있으나 업무 적용성을 검증 완료로 선언하지 않는다.

## 원본 요구사항 범위 대응

| 원본 절 | 관리 위치/요구 묶음 |
| --- | --- |
| §0–8, 90–94, 98–102 | GOV-BOOT-001, GOV-DOC-001; AGENTS, Decisions |
| §9–13, 63–68, 96 | GOV-GIT-001, NFR-SEC-002; Operation, TestReport |
| §14–17 | FR-CAD-001–005, FR-VIEWER-001 |
| §18–26 | FR-LOCATION-001, FR-VERSION-001–004, NFR-DATA-001; Database |
| §27–28 | FR-LIST-001–003 |
| §29–38 | FR-VIEWER-001–008, NFR-PERF-001–002, NFR-FIDELITY-001 |
| §39–47 | FR-UI-001, FR-ERROR-001, FR-FILE-001, NFR-ARCH-001–002, NFR-SEC-001 |
| §48–53 | GOV-DOC-001; README, Architecture, TestPlan, TestReport |
| §54–62 | NFR-TEST-001; TestPlan, TestReport |
| §69–74 | GOV-VER-001; Decisions, ChangeLog |
| §75–82 | NFR-ARCH-001–002, NFR-CONFIG-001, FR-VIEWER-008; Architecture, Operation |
| §83–89 | NFR-TEST-001, NFR-EVAL-001; TestPlan, TestReport |
| §95, 97 | AGENTS Workflow・禁止事項, GOV-GIT-001, NFR-TEST-001 |

## 최종 완료 판정

DXF 등록→Metadata→Current→목록→검색→선택→dxf-viewer→three-dxf-viewer 전환과 DWG 등록→동일 관리 흐름→libredwg-web 표시가 실제 동작해야 한다. DB부터 UI까지 Current 규칙이 일치하고 필수 테스트·실도면 평가·문서·Commit 등 DoD를 충족해야 한다. DXF 두 Viewer의 관리→표시→전환 자동화 흐름은 U9A에서 검증했다. DWG의 평면 LINE 등록→표시 흐름도 U7B에서 검증했지만 전체 Entity·실도면 평가가 남아 있어 전체 P.O.C. 완료로 판정하지 않는다.

## 2026-09-07 실행 순서 변경

사용자가 계획 실행을 승인했다. DXF 두 Viewer와 공통 관리 기능·계측·회귀를 먼저 구현하고, libredwg-web은 그 다음 MINOR 버전으로 진행한다. DWG 선행 실험은 DXF 구현의 조건에서 제외한다. 최신 단계/승인 상태는 Decisions의 ADR-011과 TestPlan을 따른다. 기존 미실행 기록은 당시 상태이며 실제 완료 후 갱신한다.

## 후속 요청

원격 이슈 #2: 도면 등록 시 메모 입력 요청(2026-09-08 확인). 현행 메타데이터에 없는 신규 항목이며 Unit 9A 회귀 범위에는 포함하지 않았다. 후속 구현에서 길이/선택 입력/표시 위치/DB migration 및 테스트를 먼저 정의한다. 이슈는 OPEN 상태로 유지한다.

## 2026-09-08 추가 요구 — S3 호환 object storage

사용자가 SeaweedFS와 같은 S3 호환 저장소 지원을 요청했다. Local Filesystem 기본값은 유지하고 선택적 S3를 허용한다.

| ID | 제목 | 우선순위 | 설명 / Acceptance Criteria | 관련 Test | 구현 상태 |
| --- | --- | --- | --- | --- | --- |
| FR-STORAGE-001 | S3 backend 선택 | P0 | 환경변수로 endpoint/bucket/region/path-style/credentials 설정, 기존 API로 DXF/DWG 원본 저장/조회 | TC-S3-001/003 | VERIFIED / ConfiguredCadStorage/S3ObjectStorage; TestReport U-S3-20260908 |
| FR-STORAGE-002 | 기존 데이터 호환 | P0 | 새 backend 적용 후에도 기존 local/S3 locator별 조회, 자동 데이터 이동 없음 | TC-S3-001 | VERIFIED / locator routing; TestReport U-S3-20260908 |
| FR-STORAGE-003 | 원격 실패 정합성 | P0 | PUT은 DB transaction 전, overwrite 차단, DB 실패 보상 삭제, 불확실한 PUT/COMMIT 보존, 안전한 오류 | TC-S3-002 | VERIFIED / upload service/S3 adapter; TestReport U-S3-20260908 |

자동 local/S3 migration, 여러 endpoint 동시 registry, browser 직접/presigned upload, bucket 관리 UI, SQLite 자체 S3 저장은 이번 추가 요구 범위에 포함하지 않는다.


## GitHub #24 — FR-MASTER-001~007

승인 범위는 다섯 단계 기준정보 CRUD/비활성화, ID 기반 등록, 제품을 포함한 조회, 층별 Current, legacy 이관·재분류이다. 기존 네 문자열 Location 계약은 이 단위부터 ID 계층 계약으로 대체한다. 요구·수용 기준은 [Issue24](Issue24.md), schema는 [Database](Database.md)를 따른다. 구현 상태: 독립 QA 검증 완료 (root Manager의 commit/push/운영 DB 적용 전).

| 요구사항 | 내용 | 구현 | 검증 | 결과 |
| --- | --- | --- | --- | --- |
| FR-MASTER-001 | 5단계 기준정보 생성·조회·편집·비활성/재활성·안전 삭제 | MasterRepository, `/api/masters`, `/masters` | TC-MASTER-001 | PASS / 독립 QA |
| FR-MASTER-002 | 같은 활성 ID chain으로만 등록하고 변조·비활성 chain 거부 | registration domain, CadRepository transaction 검증 | TC-MASTER-002 | PASS / 독립 QA |
| FR-MASTER-003 | 층별 순번·Current 단일성·경쟁·rollback | nextVersion 및 Current 복합 FK/transaction | TC-MASTER-003 | PASS / 독립 QA |
| FR-MASTER-004 | 제품·사업장 종류 표시와 기존 이름/검색 호환, 비활성 이력 조회 | list/detail/viewer DTO와 master join | TC-MASTER-004 | PASS / 독립 QA |
| FR-MASTER-005 | legacy dedup, 미분류 생성, UUID·metadata·hash·bytes 보존과 전체 이력 재분류 | `202610150001_master_hierarchy`, reclassify transaction | TC-MASTER-005 | PASS / 독립 QA |
| FR-MASTER-006 | 부모/미분류 불변, 참조 삭제·재분류 충돌·혼합 ID 차단 | Domain/Repository 및 DB FK/Unique | TC-MASTER-006 | PASS / 독립 QA |
| FR-MASTER-007 | 관리·등록·Current·재분류 전 Browser 흐름과 기존 회귀 | master/upload UI, 별도 legacy migration E2E | TC-MASTER-007 | PASS / 독립 QA |

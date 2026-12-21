# #288 오프라인 배포 묶음 설계와 인수 기준

2026-12-21 · **호스트 계약 v1** · [이슈](https://github.com/planner77/layoutManager/issues/288) · [상위 #285](https://github.com/planner77/layoutManager/issues/285) · [운영자 절차와 호환성 표](Issue288Operator.md) · [로컬 검증 계획](Issue288Verification.md) · [준비 증거](IssueEvidence/288.md)

목표는 개발망에서 승인된 세 이미지와 호스트 도구를 한 번에 준비하고, 운영자가 외부 연결 없이 역할별로 확인한 뒤 별도로 반입하고 G7 계획을 검토할 수 있게 하는 것이다. 이 문서는 실행 승인이나 배포 완료 기록으로 사용할 수 없다.

## 1. 분석 기준과 재사용 범위

- [main 879dd247](https://github.com/planner77/layoutManager/commit/879dd247f42e6f819d6f06b95e2eba51f039f8be)과 [0.64.5 출고 소스 54311c3](https://github.com/planner77/layoutManager/commit/54311c3cd9cb3ce91a13f5b83bd7a387c35c00f9)를 구별한다. 후속 문서·호스트 도구의 커밋을 이미지 revision에 쓰지 않는다. [#287 기록](IssueEvidence/287.md)은 비교 기준이며 실제 #282 비공개 입력 존재 여부는 개발 호스트에서 다시 확인한다.
- [#282](Issue282.md)의 `release_local.py`에서 `build`는 역할별 Docker tar와 OCI layout, build.json을 만든다. `load_build`는 해당 디렉터리와 빌드 태그의 실제 이미지까지 요구한다. `publish_stage`의 final.receipt.json에는 원격 readback이 들어간다. `release_local_registry.py:graph_readback`은 역할별 최상위 digest만 반환한다. 영수증만으로 config와 레이어를 복원할 수 없다.
- `release_local_oci.py:docker_archive_to_oci`는 레이어를 재압축한다. 임의로 다시 만든 tar의 해시를 원격 digest와 비교하지 않는다. `validate_layout`은 `src/tests/oci/candidate_registry.py`에 의존한다. 배포 도구에서 출고 모듈 전체를 import하지 말고 로컬 바이트 검사만 분리해 양쪽 회귀를 돌린다.
- [#287](Issue287.md)의 `g7-upgrade.py:pinned`는 RepoDigests와 canonical 참조의 실제 ID를 대조한다. `release`는 Worker 참조 형식도 별도로 검사한다. `observe`는 설치·직전 버전·실제 컨테이너를 비교한다. `g7-deploy.py`는 helper를 파일 경로로 로드하고 `build_plan`, `apply`와 사후 관측에 사용한다. [#211](Issue211.md)의 승인 계획 및 #209 엔진이 이관을 결정한다.
- [#283](Issue283.md)의 `recovery-local.mjs`와 `recovery-local-volume.mjs`는 현재 호스트의 캡처와 새 볼륨 복원을 담당한다. 반입 명세서로 실제 복구점 판정을 대신하지 않는다. #229 자동 게시 HOLD, #231 보호, #279 PR·Actions 0회를 유지한다.

## 2. 설계안과 데이터 계약

### WP1 · 출고 증거를 검증해 개발망에서 묶기

신규 `src/scripts/offline_bundle.py`와 공통 로컬 검사 모듈 offline_oci.py를 사용한다. Python 표준 라이브러리를 우선한다. 호스트 CLI 명령은 운영자 안내를 따른다. 게시, 레지스트리 인증, 자동 pull/build 및 운영 DB 접근 경로를 두지 않는다.

1. `pack`은 시험용 TEST와 정식 RELEASE를 구분한다. RELEASE는 독립적으로 보관한 #282 계획·Owner 승인·후보 및 정식 영수증·저널·빌드 증거와 세 이미지 바이트를 검증한다. 최종 상태 COMPLETE, 최종 VERIFIED 행, 중단 없음, 기록 해시와 역할별 정식 refs/readback, 동일 version·source·tree·플랫폼을 대조한다. 최신 main을 요구하거나 출고를 재호출하지 않는다. 이전 발행분은 당시 승인된 기준을 적용한다.
2. 보존한 OCI layout의 실제 index → 단일 linux/amd64 manifest → config와 순서가 있는 레이어를 다시 읽는다. 원격 topDigest와 바이트·크기·하위 descriptor·config.rootfs.diff_ids를 확인한다. 이전 자료가 부족하면 RELEASE 생성을 중단하고 누락된 근거와 역할을 알린다. 별도로 승인된 개발망 재확보 이후 재검증한다. TEST는 격리된 합성 자료로만 시험하며 운영 경로에서 거절한다.
3. 제안 형식은 단일 비압축 tar다. `manifest.json`, 세 역할의 OCI 원본(공유 blob은 digest로 중복 제거 가능), 검증된 Compose와 실행 도구, 버전별 의존성 목록, 값 없는 설정 변경 예시, 절차서 및 호환성 표만 포함한다. 명시한 파일만 새 비공개 디렉터리에서 조립한다. 프로젝트 전체 복사, 실제 설정·.env·DB·도면·Scene·로그·키·토큰·원본 승인 기록·Docker 자격 정보 반입을 금지한다. 도구의 동적 import, 상대경로, 필요한 실행 파일과 버전을 빈 호스트에서 검사한다.

| 명세서 항목 | 형식과 검증 |
| --- | --- |
| format, kind, version, sourceCommit, sourceTree | 버전이 있는 schema, TEST 또는 RELEASE, 정확한 출고 버전·Git SHA. 필수 누락, 중복 키, 알 수 없는 버전과 예상 외 필드 거절 |
| platform, roles | linux/amd64 한 종류. app, migrator, cpu-worker가 각각 한 번. Compose 서비스 migrate는 migrator로 명시 매핑 |
| 역할별 신원 | 정식 repository 및 고정 ref, topDigest, manifestDigest, configDigest, 빌드 imageId, 실제 역할·revision·version·실행 사용자와 레이어 순서. digest는 sha256 접두사와 소문자 64자리 검증 |
| files | 명세서 자신을 제외한 모든 파일의 상대 경로, 바이트 길이, SHA-256. 명세서 원문과 전체 tar 해시는 외부에서 고정해 순환 참조 방지 |
| tools, compatibility | 호스트 도구의 별도 source·버전과 파일 해시, Python·Docker·Compose 등 요구 버전, 지원 플랫폼, 승인된 출발 버전과 registry 경로. 실제 대상 엔진 결과와 재대조 |
| releaseEvidence | 공개 가능한 계획·최종 영수증 해시와 승인 식별자만. 외부 승인본은 정식 출고 신원, 세 topDigest, 도구·명세서·묶음 해시 및 용도를 결합 |

외부 승인본은 묶음과 분리한 신뢰 경로에서 운영자가 확보한다. 묶음 내부 파일 두 개를 함께 변경해도 승인되지 않아야 한다. 검증기는 사전 배포된 신뢰본 또는 독립 해시 확인을 마친 도구를 쓴다. 검증 전 묶음 안의 Python, Compose, 설정, 경로를 실행하거나 import하지 않는다. 승인 근거가 없으면 TEST로 자동 강등하지 않는다.

### WP2 · 읽기 전용 점검과 반입 계획

- `verify`는 파일과 외부 승인본만 읽는 검사와 대상 Docker의 읽기 전용 검사를 구별한다. 검증 중 대상에 load/tag/run/create, Compose up, 볼륨 마운트, 쓰기, 외부 조회를 하지 않는다. 로컬 소켓과 대상 daemon을 명시하고 원격 context·서버 전환을 거절한다. 기존 G7 status/plan은 helper 컨테이너를 사용할 수 있어 이 단계에서 호출하지 않는다.
- 외부 해시 검증 → tar 구조 및 파일 목록 대조 → 내부 OCI 그래프 → 승인된 호스트 도구 → 세 참조 충돌·여유 공간·플랫폼 확인 순으로 진행한다. 절대 경로, 상위 이탈, 역슬래시, 링크·특수 파일, 중복 및 정규화 충돌, 추가 멤버, 비정상 헤더·끝 잘림·후행 데이터·개수/크기/해제량 한도를 검사한다. 무제한 해제와 extractall을 쓰지 않는다. 상한은 #282의 기존 제한과 대표 묶음 실측을 근거로 문서화하고 경계값을 시험한다.
- 결과는 단계, 역할, 허용 코드, 기대/관측 식별값의 안전한 요약, 조치, 변경 여부로 제한한다. 실제 설치 버전·권한을 읽지 않은 단계에서 설치 가능을 확언하지 않는다. 반입 계획 ID는 외부 승인 해시, 묶음, 세 역할, daemon, 플랫폼, 참조·충돌 관측에 결합한다. 변경 후 이전 ID를 거절한다.

### WP3 · 명시적 반입과 부분 실패

- `import`에만 승인한 반입 계획 ID를 요구한다. 독점 작업 창과 잠금 확보 후 승인본·파일·daemon·세 참조를 다시 읽는다. 안전한 동일 파일 핸들이나 검증된 사설 복사본으로 교체 경합을 차단한다. 기존 이름은 같은 ID라도 덮어쓰지 않는다. 일치하는 세 역할과 기존 완료 기록은 읽기 전용으로만 재확인한다.
- Docker load는 태그도 복원한다. 원본의 임의 RepoTags나 OCI ref annotation을 그대로 전달하지 않는다. 검증한 config와 순서·diff ID가 일치하는 레이어로 **태그 없는** 단일 역할 입력을 만들어 실제 호환성을 먼저 시험한다. 지원하지 않는 엔진은 반입 전에 차단한다. 세 ID를 확인한 후 승인된 빈 로컬 참조만 생성한다. 대상 daemon의 외부 변경 통제가 불가능하면 중단한다. 기존 태그, 특히 latest에 재지정하지 않는다.
- 역할별 변경 의도와 관측 결과를 비공개 저널에 순서대로 남긴다. 하나라도 실패하거나 응답이 유실되면 PARTIAL 또는 UNKNOWN으로 멈춘다. 자동 재시도·일괄 삭제·기존 참조 복구 시도 없이 `reconcile`로 재조회한다. 쓰기 재개에는 잔여 역할을 재산정한 새 계획·별도 승인이 필요하다.
- 완료 기록에는 daemon 식별, 승인본·명세서·도구 해시, 각 정식 digest와 실제 ID·로컬 참조, 작업 결과가 필요하다. 디렉터리 소유자와 실경로, 0700/0600 권한, 배타적 신규 생성, 내구성 저장을 검증한다. 완료 기록 하나만으로 신뢰하지 않는다.

### WP4 · 배포 CLI 연결

1. 기존 온라인 경로의 `pinned`와 모든 거절 조건을 유지한다. 별도 오프라인 모드에서만 외부 승인·반입 완료 기록·현재 daemon·실제 세 역할을 다시 대조한다. 비어 있는 RepoDigests를 자동 전환 신호로 쓰지 않는다. 충돌하는 digest 또는 역할은 항상 거절한다.
2. 출고 topDigest, 플랫폼 manifest, config, 실행 ID를 각각 검증한다. 지원 대상은 #282의 `imageId == configDigest`가 실측되는 조합으로 제한한다. `RepoDigests`가 사라져도 승인된 전체 연결이 유효할 때만 로컬 실행 참조를 허용한다. 기존 역할 태그 형식과 G7 identity를 유지하고 Worker의 전용 digest 검사도 동일하게 분기한다. Worker 비활성이어도 반입 묶음은 항상 세 개다.
3. `g7-deploy.py`와 독립 호출되는 `g7-upgrade.py`에서 동일한 판정을 사용한다. 현재 설치와 목표의 승인 근거를 따로 조회하고 온라인→오프라인, 오프라인→다음 버전, 동일 버전 재기동을 검증한다. 기존 설치 identity나 DB를 참조 이름에 맞춰 고치지 않는다. 동일 버전 참조가 달라졌다면 설치를 중단한다.
4. 외부 승인, 도구, 실제 ID, 설치·직전 이력, 설정과 마운트의 지문을 관측 및 계획에 결합한다. 계획 후, 정지 직전·직후, 적용 및 기동 직전에 재확인한다. 변경·불명 writer·이전 세대 잔존·profile 불일치·HOLD 시 중단한다. 승인한 ID로 실행되고 사후 컨테이너 ID도 동일한지 확인한다. #209의 enginePlanId 및 이관 권한, #287의 별도 start와 Worker 수동 승인을 유지한다.
5. #283의 실제 복구점·새 볼륨 격리 복원 판정과 연결한다. 기존 승인된 반입 기록, 도구, 호환 이미지도 별도 보존 대상으로 명시한다. 호스트 설정은 운영자가 관리한다. #288에서 복구 도구를 재구현하거나 자동 적용하지 않는다.

## 3. 작업 순서와 종료 기준

먼저 WP1의 최소 표본으로 태그 없는 입력과 G7 참조 호환성을 격리 Docker에서 실증한다. 실패하면 원인을 원장에 남기고 지원 범위를 명시한다. 안전한 참조 보존을 입증하지 못한 조합은 지원하지 않는다. WP2~4와 함께 [WP5 검증기 등록 및 인수](Issue288Verification.md)를 구현한다. 정책·배포 방식 변경이 필요한 경우 그 결정만 Owner에게 상신한다.

앱 코드·스키마 변경 없는 호스트 도구 작업은 앱 버전 0.64.5를 유지한다. 구현 시점에 main이 바뀌면 해당 버전에 맞춰 재검토한다. 문서 및 예제 명령은 실제 help와 대조하고 #285 진행 체크는 구현 인수 후에만 변경한다. 정식 출고, 실제 반입, 운영 전환 및 현장 수용은 각각 별도 결정이다.

**기술 근거** · [Docker image load](https://docs.docker.com/reference/cli/docker/image/load/) · [Docker image save](https://docs.docker.com/reference/cli/docker/image/save/) · [OCI manifest](https://github.com/opencontainers/image-spec/blob/main/manifest.md) · [OCI config](https://github.com/opencontainers/image-spec/blob/main/config.md). Docker의 태그 복원 동작을 고려한다. OCI 규격이 모든 구현의 ImageID 생성 방식을 보장한다고 가정하지 않는다.

## 구현 결정 · LM288-1

- 개발망 전용 offline_evidence.py가 #282의 승인 문구와 이름 함수를 재사용한다. 보존된 당시 계획 해시를 독립 입력으로 고정해 당시 baseline을 대조한다. 원격 요청이나 현재 main 일치를 요구하지 않는다. 실제 OCI 원본만 전송하며 보존 Docker tar와 source.tar는 개발망에서 해시만 대조한다. offline_oci.py의 바이트 판정은 release_local_oci.py의 기존 그래프 검증과 함께 적용한다.
- 수신 측은 사전 설치한 도구 6개와 파일 해시를 대조한다. 신뢰 기준은 별도 경로의 승인 원문 SHA-256이다. 승인 초안 자체의 진위 판정은 승인 담당자에게 있다. 1 MiB 명세서, 8 MiB OCI 메타데이터, 1,024개 USTAR 일반 파일, 각 2 GiB와 전체 본문 8 GiB, 역할별 200층과 해제량 8 GiB가 상한이다. #282의 객체·총량 기준을 적용하며 0.64.5에서 가장 큰 Worker의 Docker tar는 약 1.31 GiB다. 전용 정규 헤더와 0 패딩, 종단 두 블록을 사용한다. 모든 외부 입력은 비공개 임시 사본으로 고정한다.
- check는 TEST도 허용하고 대상 단계는 RELEASE만 허용한다. approved digest와 daemon 및 저널·관측이 planId를 결정한다. classic overlay2의 검증된 조합만 사용한다. 독점 창 확인은 운영자가 맡는다. 도구 잠금만으로 타 Docker 클라이언트를 차단할 수 없다. 의도와 실제 재조회 사이에서 종료되면 PARTIAL로 분류하고 읽기 전용 확인과 새 승인을 요구한다.
- 두 G7 진입점은 LM_OFFLINE_STATE 및 LM_OFFLINE_PINS를 명시한 경우에만 완료 이력을 사용한다. 대상과 이전 버전을 구분해 각각 세 참조와 config ID를 비교한다. 기존 온라인 설치는 해당 버전의 오프라인 핀이 없으면 기존 온라인 판정을 유지한다. 호환성은 현재 내장 registry 순서의 제한된 표이며 이관 권한은 실제 #209 엔진에 있다. 기존 #283 복원·현장 검증과 운영자 독점 작업 창은 별도 선행조건이다. 자동 복구·전환·Worker 활성화는 없다.
- 출고 계획에 당시 검증 실행·복구·도구 해시와 호환 결과가 있어야 한다. 로컬 Git tree와 source.tar의 커밋 표시도 대조한다. 매 역할 최종 참조 PUT 의도와 응답을 두 단계 저널에서 확인한다. 원본 승인 담당자의 진위 확인은 필수다.
- 저널은 같은 디렉터리의 임시 파일에 fsync 후 Linux renameat2(RENAME_NOREPLACE)로 게시한다. 공간 부족 또는 손상된 이력은 reconcile에서 실제 역할별 상태와 차단 사유만 반환하고 새 계획을 발행하지 않는다. 완료한 계획의 동일 재호출은 재조회만 한다.
- 오프라인 fresh 및 start는 승인된 App·Migrator ID를 Compose 추가 입력으로 고정한다. G7 설치 기록의 원래 이름은 유지한다. 독립 helper plan과 배포 측이 각각 경로를 재검사한다.
- #282의 appHealth는 PASS, appRead는 당시 검사가 허용한 PASS 또는 AUTH_BOUNDARY만 인정한다. AUTH_BOUNDARY는 비로그인 요청이 인증 경계에 도달했다는 의미다. 로그인 후 업무 수용을 증명하지 않는다. 보존본은 branch 이름 대신 당시 정확한 commit·tree와 main 일치 기록을 대조한다.
- 독립 오프라인 helper의 읽기 전용 plan은 기존 볼륨에 안전한 빈 db와 cad 디렉터리만 있을 때 엔진의 FRESH_INSTALL을 확인할 수 있다. 설치 이력·출발 버전·계획 ID·경로는 비어 있고 목표가 승인 버전이어야 한다. 배포와 쓰기 작업의 기존 볼륨 인수 금지 규칙은 유지한다.

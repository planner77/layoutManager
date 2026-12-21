## 폐쇄망 반입 · #288 호스트 도구

[운영자 체크리스트와 호환성 표](Issue288Operator.md)에서 개발망 준비물, 외부 승인본, 이미지 반입과 배포의 승인 구분, 부분 실패 대응을 확인한다. 0.64.5는 기존 [#287 절차](Issue287Operator.md)를 사용한다. 반입 후 승인 digest가 확인되지 않으면 작업을 중단한다. 새 CLI는 독립적으로 검증한 호스트에서만 사용한다. 운영자 안내의 pack → check → verify → 승인 후 import → reconcile 순서와 설정을 따른다.

## G7 호스트 배포와 CPU Worker · #287

### 현재 로컬 운영 · 0.64.5 · 2026-12-21

[도면 목록](http://localhost:18300/)과 [로그인](http://localhost:18300/g7-runtime)을 사용한다. GHCR 세 이미지와 App latest, 로컬 적용은 [0.64.5 출고 기록](IssueEvidence/287.md)을 따른다. 운영은 digest로 고정했다. 호스트 포트와 두 서비스의 origin은 18300을 유지한다. App의 0.0.0.0 바인딩을 고려해 승인된 내부망과 방화벽 범위를 유지한다.

이 PC에서는 아래 전용 운영 디렉터리에서 조회한다. 운영 Compose는 기존 고정 이름과 충돌하지 않도록 프로젝트·App·네트워크 이름을 분리하고 복원한 새 볼륨을 external로 연결했다. 배포 당시 두 CLI와 저장소 파일의 해시를 대조했다. 저장소 기본 Compose와 과거 운영 설정을 섞지 않는다.

```bash
cd "$HOME/.local/share/layoutmanager/production-0645" || exit 1
python3 -B src/scripts/g7-deploy.py production.env status --json
docker compose --env-file production.env -f src/docker-compose.yml --profile scene-cpu-worker ps --all
```

- 현재 G7은 ACTIVE, App과 Worker는 각각 하나다. 동일 버전 기동·Worker 중지·재기동은 [운영자 절차](Issue287Operator.md)의 작업별 명령에서 위 디렉터리와 `production.env`를 사용한다. 계획 변경 시 승인을 갱신한다.
- 이전 0.64.3의 두 컨테이너와 원본 볼륨은 정지 상태로 보존했다. 복구 시 새 쓰기를 중지하고 양쪽 데이터와 복구점을 보존한다. 전환 뒤 쓰기 여부가 불명확하면 원본 재개를 금지하고 데이터 조정 결정을 받는다. 이전 이미지로 새 볼륨을 열거나 복원본을 원본에 덮어쓰지 않는다. [복구 절차](Issue283.md)를 따른다.
- 조회 결과와 업무 수용은 구별한다. 실계정 로그인, 담당 Site 권한과 도면 열람은 별도 확인한다.

아래 0.64.4 계획과 0.64.3 명령은 과거 기록이다.

## 0.64.4 로컬 운영 전환 방안

[정식 이미지 0.64.4](IssueEvidence/286.md)는 게시되었으며 현재 0.64.3 서비스를 유지한다. 새 버전 게시만으로 운영 컨테이너나 데이터를 바꾸지 않는다. 실제 전환은 별도 승인 후 다음 순서로 진행한다.

1. [출고 기록](IssueEvidence/286.md)의 정식 App·Migrator·CPU Worker 세 digest를 원격과 대조하고 모두 정확한 digest로 고정한다. latest는 운영 설정에 쓰지 않는다. 현행 설정을 별도로 보존하고 새 환경 파일에 아래 18300 포트와 두 origin을 함께 적용한다.
2. 쓰기 중단과 모든 writer 확인 후 [복구 절차](Issue283.md)에 따라 동일 시점 DB·CAD·Scene·G7·설정·이미지를 암호화해 보존한다. 격리된 새 볼륨에서 DB 무결성·FK·파일 해시와 0.64.3 → 0.64.4 단일 호환 단계를 확인한다. 스키마 변경이 요구되면 중단한다.
3. 기존 writer를 중지한 상태에서 복원본만 연결한다. 단일 App과 Worker의 상태, Windows에서 health·로그인·목록·도면 열기와 Scene 상태를 확인한 뒤 쓰기를 재개한다. 전환 실패 시 새 writer를 중지하고 원래 digest와 보존한 원본 볼륨 조합으로 복귀한다. 새 쓰기가 있었다면 양쪽을 보존하고 데이터 조정 승인을 받는다. 다운그레이드나 덮어쓰기를 실행하지 않는다.

## 로컬 운영 · 0.64.3 · 2026-12-20

이 PC의 Windows 호스트에서는 [도면 목록](http://localhost:18300/)과 [로그인](http://localhost:18300/g7-runtime)을 사용한다. 8300은 최초 출고 시점의 주소다. Windows에서 TCP 8299~8398이 제외 범위에 들어 접속 포트를 18300으로 변경했다. 이 설정은 해당 PC에만 적용한다.

- 다시 기동할 때는 로컬 운영용 별도 환경 파일 `production-0643-port18300.env`를 사용한다. `CAD_HOST_PORT=18300`, App과 CPU Worker의 `G7_RUNTIME_ORIGIN=http://localhost:18300`을 함께 유지한다. 컨테이너 내부 포트는 3000이다. 인증 요청에는 브라우저 주소와 같은 origin이 필요하다.
- WSL2에서는 응답하지만 Windows에서 연결되지 않으면 Windows PowerShell에서 `curl.exe --noproxy "*" http://localhost:18300/api/health`와 `Get-NetTCPConnection -State Listen -LocalPort 18300`을 확인한다. `netsh interface ipv4 show excludedportrange protocol=tcp`와 IPv6의 같은 명령으로 예약 구간을 확인한다. 제외 범위를 삭제하거나 방화벽을 해제하지 않는다. [재현과 조치](IssueEvidence/286.md)를 참조한다.

[정식 태그와 세 digest](IssueEvidence/286.md)를 기준으로 App·Migrator·CPU Worker를 같은 출고본에 고정한다. GHCR App `latest`는 이번에만 0.60.0에서 0.64.3으로 이동했다. 이후 출고는 이 digest를 불변 기준으로 검사한다. `BASELINE_DRIFT` 발생 시 게시를 멈추고 기존 태그와 게시 영수증을 읽기 전용으로 대조한다. 불일치를 없애기 위해 태그를 덮어쓰지 않는다.

- [localhost:18300/api/health](http://localhost:18300/api/health)에서 HTTP 200을 확인한다. G7 상태 ACTIVE, 익명 세션 401, Worker tick과 재시작 횟수도 확인한다. 실제 운영 버전은 실행 중인 이미지의 digest 및 버전·소스 라벨로 판정한다.
- 0.64.2와 스키마가 같아도 적용 전 암호화 복구점과 격리 복원·전환 검증이 필요하다. writer나 동결 데이터의 변경을 발견하면 적용을 멈추고 새 복구점부터 확인한다. 복구 시 원본 볼륨에 덮어쓰거나 이전 이미지를 직접 연결하지 않는다.
- [#286 검증기](Issue286.md)는 해당 소스가 포함된 개발 작업 트리에서 실행한다.

## 자동 Scene 목록과 지원 범위

목록에서 자동 Scene 상태를 확인한다. 원본 등록 후 자동 생성이 지원되지 않는 DXF는 원본 Viewer에서 계속 열 수 있다. 단일 Worker의 입출력 제한과 배포 전 검증은 [#218 수용 기준](Issue218.md#issue-218-종료-준비--2026-11-29)을 따른다.

## Codex 개발 워크플로

개발 환경의 계측·Task Context·실패 검색·개발 중 검사와 승인형 후보 라우팅은 [CodexWorkflow](CodexWorkflow.md)를 따른다. 이 개발 도구와 아래 #282/#283 운영 경계는 각자의 수용 근거로 판단한다.

## GHCR 0.63.0 게시 — Issue #201 (2026-11-28)

정식 App, Migrator, CPU Worker 태그는 각각 `0.63.0`, `0.63.0-migrate`, `0.63.0-cpu-worker`다. 이미지 source는 `652db4eaf849c48017c9d3fe317c8aa0a28e1461`이다. 0.62.0 격리 복구점과 전방 migration 시험, 정확 digest 및 실제 게시 영수증은 [#201 증거](IssueEvidence/201.md#2026-11-28--실제-owner-승인과-0630-게시)를 참조한다. 운영 전환에는 실제 운영 볼륨의 새로운 복구점과 별도 배포 승인이 필요하다.

## 이전 로컬 운영 — 0.64.1, Windows localhost:8300 (2026-11-28)

Windows의 [운영 앱](http://localhost:8300/g7-runtime)에서 App/Worker가 각각 1개 실행된다. 이미지 소스는 `02bf5bd4f9f7bcefdd365106cbb47a799c7ab6dc`이고 설정은 private `data/issue206/operation0641/production-0641.env`를 사용한다. 운영 볼륨의 두 CAD 원본과 기존 DB 행을 대조했고 Windows HTTP 200, G7 ACTIVE, Worker IDLE을 확인했다.

운영 DXF 두 버전의 복제본을 격리 G7에서 저장하고 다시 연 뒤 원본과 대조했다. 운영 전환 시점에 READY Scene은 0건이었다. 새 한도로 저장한 파일의 복구에는 이 버전과 호환되는 이미지 및 검증된 복구점을 사용한다. [전환 근거](IssueEvidence/206.md#2026-11-28--0641-실도면-scene-저장과-운영-전환)

## 이전 로컬 운영 — 0.64.0, Windows localhost:8300 (2026-11-28)

Windows에서 [운영 앱](http://localhost:8300/g7-runtime)을 열 수 있다. 소스는 `42263ffd11b1d2195040561085370404f2f6d447`이다. 운영 Compose는 변경 작업공간의 private `data/issue206/operation064/production-064.env`와 기존 `cad-layout-viewer-g7` 볼륨을 사용한다. App과 네트워크가 차단된 CPU Worker가 각각 1개 실행 중이다. Worker의 내부 origin은 이전 3000에서 App과 같은 8300으로 맞췄다. App 상태 API 200, G7 ACTIVE·익명 세션 401, Worker 첫 회차 IDLE을 확인했다.

0.62.0의 암호화 복구 사본으로 후보의 Tree 이관을 검증한 뒤 운영 볼륨을 같은 경로로 이관했다. 원본 2건의 해시와 기존 업무 DB 행을 확인했다. 운영의 READY Scene은 0건이다. 0.64.0 이미지는 이 Docker 호스트에서 빌드하고 사용했다. 기존 0.62.0 환경 파일과 암호화 복구점은 별도로 보관한다. [전환 증거](IssueEvidence/206.md#2026-11-28--0640-원본-dxf-색상-대조와-로컬-운영)

## 이전 운영 상태 — 0.62.0, Windows localhost:8300 (2026-11-15)

당시 접속 주소는 `http://localhost:8300/g7-runtime`이며 active private Compose 환경 파일은 `data/release-proof/0.62.0-20261115/production-port8300.env`다. 과거 deployment record의 hash-bound 입력인 `production.env`는 덮어쓰지 않고 보존한다. 0.62.0 App만 같은 image로 재생성했고 기존 `cad-layout-viewer-g7` volume을 사용한다. Worker는 재생성하지 않았다.

Windows port3000은 관측된 IPv4/IPv6 excluded range 2979–3078에 있고 loopback bind가 error10013으로 실패했다. 예약 owner/cause는 확인되지 않았다. 이전 static portproxy 시도는 실패·rollback으로 보존한다. Windows IPv4 localhost/127.0.0.1은 port8300에서 통과했고 explicit `::1`은 아직 연결되지 않는다. 실제 user login 및 browser navigation은 미검증이다. 새 QA/운영 증거와 한계는 [TestReport](TestReport.md#u-windows-port8300-20261115--actual-app-only-host-port-change)에 기록했다. Default/소스 버전은 바뀌지 않았고 excluded range, service 또는 firewall은 변경하지 않았다.

## #201 로컬 검증·출고 준비 (2026-11-13)

#201 분류나 감사 기록 때문에 Version 삭제가409(`CAD_TREE_DATA_EXISTS`)이면 원본/분류/감사 기록을 유지한다. 폴더를 숨김 삭제해도 감사 보존이 계속 적용된다. 부분 Tree schema503(`CAD_TREE_SCHEMA_DRIFT`)은 등록 migration/schema를 확인하며 직접 테이블 삭제나 cascade로 우회하지 않는다.

0.63.0 Tree 기능은 신규 등록 스키마이며 기존0.62 CPU schema와 같은-schema COMPATIBLE로 취급하지 않는다. [Issue201](Issue201.md) ADR-T201-10의 새 nonce-owned 격리 복원 사본에서만 exact planId를 승인하여 후보 upgrade·기존행/CAD 보존·세 역할 이미지를 검증한다. 운영 volume 자동 변경이나 배포 승인은 아니다.

신규 모듈의 영향 시험은 `verify:local --unit tests/integration/unified-tree.test.ts` 등 현재 repository에 존재하는 bounded test 경로를 명시한다. `--unit`/`--e2e` 선택은 start/end의 `selected_tests`에 동일하게 기록되고 출고 readback이 같은 선택과 추론된 필수 gate로 manifest를 재생성한다. 선택/argv/로그/source가 다르면 차단하며 base 범위를 줄여 회피하지 않는다. Greenfield 별도 Browser 시험과 전체 Unit 등 manifest 밖 시험은 정확 소스와 별도 결과를 남긴다. 최종 명령·PASS/FAIL·한계는 [IssueEvidence/201](IssueEvidence/201.md) 및 TestReport를 따른다.

0.63.0에서 이전 source의 Candidate 태그만 조회되면 해당 journal의 VERIFIED와 영수증을 확인한다. HALT의 태그를 재개하거나 덮어쓰지 않는다. 이후 source의 preflight는 본인의 exact Main과 별도 Candidate refs를 읽기 확인하고, 봉인한 이전 버전 복구점과 현재 세 역할 digest를 결합한다. 이슈의 signed Greenfield와 전체 Vitest는 release manifest의 선택 시험과 함께 별도로 기록한다. [#201 결과](IssueEvidence/201.md)

## 현재 출고 상태 — 0.61.1 COMPLETE (2026-11-11)

이미지 source `a53921a180d77861b232fb98aa6989b678aca8ac`의 App/Migrator/CPU Worker를 실제 Owner GO에 따라 candidate→final로 게시하고 raw OCI graph/readback·digest pull/격리 실행·기존0.61.0 three-role/latest 불변을 확인했다. [정확 refs·receipt·Owner/시험 증거](IssueEvidence/282.md)를 사용한다. final refs는 `ghcr.io/planner77/layoutmanager:0.61.1`, `:0.61.1-migrate`, `:0.61.1-cpu-worker`다.

Repository Actions/workflows15개 disabled, Main PR/check 제거·force/delete 및 v*Tag 보호 유지, PR/Actions0·비강제 Main push를 실증했다. 첫5ec HALT·config blob 및 새source 보완/Go·성공 원장은 보존한다. 이미 존재하는0.61.1을 다시 게시하지 않는다. 이 공개 후속 문서 commit과 이미지 source를 구분한다.

운영 배포·원본 volume/DB/CAD·flags 변경은 수행하지 않았다. 기존0.61.0 Worker1개 실행/App 컨테이너 부재 관측을 유지했고 격리 clone App을 검증했다. 실제 사용자 로그인/외부 backup·key custody NOT RUN, host writer 부재 NOT PROVEN, READY Scene0 NOT_EXERCISED다. 운영 전환/DR 수용은 별도이며 Root의 이미지 게시 성공을 그 승인으로 사용하지 않는다.

## #283 복구 체계 전환 작업 (2026-11-11, 로컬 QA·실제 로컬 복원 통과)

요구·실행 경계는 [Issue283](Issue283.md), 실제 단계별 증거는 [IssueEvidence/283](IssueEvidence/283.md)를 정본으로 사용한다. 현재 읽기 전용 관측은 Worker1개 실행/App 컨테이너 없음이다. 아래 과거 App-running 기록은 당시 실행 상태이며 이번 작업의 재시작 근거가 아니다. 정확 inventory와 계획을 확인하고 도구 검증/Manager·QA 후 root가 실제 capture를 수행한다. 최초 running writer만 일시 정지·동일 ID 재개하며 missing/stopped App을 자동 시작하지 않는다. 실제 운영0.61.0의 암호화 capture·격리 restore/verify·App/Worker probe와 설정 roundtrip을 통과했다. 보존 위치는 private 운영 proof에 기록했으며 외부 보관/auth/host writer 한계는 IssueEvidence/283을 따른다.

DB와 WAL/SHM·CAD·Scene·G7 및 private 설정을 한 복구점에 결합하고, 원본 read-only 캡처와 새 소유 volume의 복원 검증을 구분한다. 설정/원본은 private 암호화 보관하고 공개 원장에 내용·계정·키·개별 CAD 지문을 넣지 않는다. 실제 운영 rollback/배포·원본 덮어쓰기·보관 삭제·자동 스케줄은 별도다. 외부 보관 경로 지정 전에는 로컬 복원과 외부 장애 도메인 수용을 구분한다. #282 이미지 출고 전에는 검증된 로컬 baseline과 후보 image 호환성 시험을 연결한다.

### 복구 CLI 실행

프로젝트 Root에서 `npm --prefix src run recovery:local -- <action>`을 사용한다. `inventory`/`plan`에는 `--volume`, private0600 `--config`, `--compose`, 각 `--image app=<immutable-ref>`/`migrator=...`/`worker=...`, 각 `--writer app=<name>`/`migrator=...`/`worker=...`를 전달한다. missing 역할도 실제 Compose 이름을 지정한다. `plan`은 새 `--plan <file>`과 `--max-seconds 180`으로 정확 관측·소스·시간 예산을 결합한다. plan부터 capture까지 소스/설정/이미지·컨테이너 상태를 변경하지 않는다.

`capture --plan <file> --out <new-directory> --key-dir <separate-new-directory> --execute`는 원래 실행 Writer만 중지·재개한다. 모든 출력 부모는 실제 소유자의0700 directory여야 하고 symlink·기존 대상은 거부한다. local backend만 지원하며 S3 backend/원격 DB locator를 거부한다. 실제 CAD/Scene 참조의 파일 크기·SHA와 SQLite/G7 검사를 disposable copy에서 수행한다.

복원은 `restore --plan <file> --out <backup-directory> --key <key-file> --destination <fresh-owned-volume> --execute`, 원본 동등성은 같은 입력의 `verify`, 앱/Worker 실행은 이후 `probe ... --execute`다. probe는 동등성 검사 뒤 격리 복제본만 변경한다. `settings ... --destination-dir <fresh-private-directory> --execute`는 승인 설정·Compose·container runtime을 private0600 파일로 추출한다. 출력/키·개별 데이터 지문은 Git에 넣지 않는다. 실제 로그인은 승인 credential 없으면 NOT RUN, READY 자료가 없으면 NOT_EXERCISED다. host writer 부재는 Docker inventory만으로 증명하지 않으며 외부 보관도 별도 미완료다.

## #282 0.62.0 게시 이후 운영 상태 (2026-11-15)

이미지 source `41bd54d41fb56ceaaa1ebd4874052dc602b6287c`의 GHCR final 세 역할을 게시하고 기존 `cad-layout-viewer-g7` volume에0.62.0을 배포했다. Root/Manager가 권위 있는 `deploy.complete.json`·terminal VERIFIED journal, 운영 App1/Worker1·health200·G7 ACTIVE와 업무/CAD 보존을 확인했다. `deploy.receipt.unsealed.json`의 `SEAL_PENDING` 단독은 완료 근거가 아니다. 독립 실제 배포 QA가 완료 마커·journal·업무 보존 근거를 수용했다(비공개 QA SHA256 `e5dcd5a8912f6d65fecde05b8f53e77f1ba9baa1dbb5806ef04bd1dee3280a4b`).

배포는 승인된 source/plan·최종 출고 QA·실제 복구점·Worker/volume 단일 소유·사전 게이트를 확인한 별도 작업공간에서 수행한다. 자동 재시도·rollback은 없으며 실패 attempt는 보존한다. attempt1 사전 HALT와 후속 read-only 표현 검사, attempt2 완료의 정확한 범위·해시·잔여 한계는 [Issue282 증거](IssueEvidence/282.md#u282-publish-20261115--actual-0620-ghcr-publication)를 따른다. Secret·CAD/DB 원본은 Git에 넣지 않는다.

## #282 로컬 수동 3-role 출고

요구·AC는 [Issue282](Issue282.md), 실제 상태는 [IssueEvidence/282](IssueEvidence/282.md)를 따른다. `npm --prefix src run release:local -- plan`이 읽기 전용 dry-run이다. dirty/unpublished 개발본은 미충족 조건과 예상 refs를 보여주며 출고 준비 성공으로 간주하지 않는다. 검증 대상은 로컬 branch 이름이 아니라 정확 source SHA/tree/version 및 fresh remote Main과의 일치다.

`build --output-dir <fresh-private-directory>`는 정확 git archive에서 linux/amd64 App/Migrator/CPU Worker를 만들고 UID/native SQLite·OCI 원본 바이트를 검증한다. runtime 데이터와 비밀을 build context에 넣지 않는다. 결과 `build.json`의 Docker image ID와 OCI config digest가 같아야 하며, 최종 승인 digest는 OCI top descriptor다. 내부 platform manifest/config digest도 별도로 보존한다.

Git archive와 출고 로그를 접근 제한된 작업 폴더에 둔다. #201에서는 추출 프로세스의 umask 077이 이미지의 Prisma 디렉터리를 0700으로 만들어 UID 10001의 legacy deploy가 실패했다. 재시험은 비공개 상위 폴더를 유지하고 archive 추출을 umask 022로 실행했다. 이전 빌드의 디렉터리 mode가 재사용되면 관련 BuildKit stage만 새로 빌드한다. 새 이미지에서 UID 10001의 migration 읽기와 fresh legacy deploy/backfill, G7 clone 이관을 각각 확인한다. [원인과 재시험](IssueEvidence/201.md#첫-정확-후보-release-manifest-실패)

정확 source를 동결한 뒤 로컬 검증기를 `--issue 282 --profile release --recovery-input <private283proof> --private-run-dir <absolute-ignored-data-directory>`로 실행한다. `--base`에는 최초 분석 기준 SHA를 지정한다. 구현 인수는 작업 이슈 번호로 실행한다. 출고 전용 영수증에는 `--issue 282`가 필요하다. 다른 번호로 실행해 `VERIFY_RUN_STATUS`가 발생하면 올바른 번호로 다시 실행한다. 변경 영향에 따라 `--risk db --risk auth --risk scene --risk worker` 등을 추가한다. 이 모드는 실제 실행 로그와 hash가 있는 private JSON을 만들고 tracked MD는 쓰지 않는다. 공개 요약은 게시 source와 혼동하지 않도록 후속 문서 기록으로 분리한다.

출고 사전 검사에는 검증 시작 전에 별도 기록한 40자리 기준 SHA를 `--base "$base"`로 전달한다. 후보 HEAD나 영수증에서 역으로 가져온 값으로 대체하지 않는다. 검증기가 생성한 파일명과 실행별 로그 디렉터리를 유지한다. `VERIFY_RUN_SOURCE`면 최초 기준과 변경 경로를, `VERIFY_RUN_ID` 또는 `VERIFY_LOG_PATH`면 원래 파일명과 실행별 로그 위치를 확인한다. 출처가 불분명하면 전체 검증을 다시 수행한다. 이전 사전 검사에 기준 SHA가 없으면 새 사전 검사가 필요하다. 실행별 로그의 `receipt.sha256`은 비공개 출고 영수증 원본 전체를 대조하는 값이다. `VERIFY_RUN_DIGEST`가 나오면 JSON을 재저장하거나 해시 파일을 다시 만들어 맞추지 않는다. 원래 실행 디렉터리와 원본 파일을 확인하고 증거가 불완전하면 새 release 검증을 수행한다.

`preflight --base "$base" --build-record <build.json> --verify-run <private-run.json> --recovery-input <private283proof> --output-dir <fresh-private-directory>`는 현재 source의 필수 시험/로그, 원래 봉인 archive의 실제 복원, 현재 후보의 등록 G7 호환 edge·업무/파일 보존·App/Worker 실행, package 연결/visibility와 실제 baseline/신규 ref 부재를 검증한다. 이전 PASS JSON이나 caller status를 새 실행으로 승계하지 않는다. 필요한 token은 로컬 비밀 저장소에서 해당 게시 프로세스의 `RELEASE282_GHCR_TOKEN` 환경으로만 전달한다. 명령 인자·로그·앱/빌드 환경에 값이 들어가서는 안 된다.

이 검증 후 정확 version/source SHA/세 OCI digest/candidate·final refs/baseline/증거 hash를 Owner에게 제시한다. 실제 대화의 승인을 Root가 private audit record로 기록한다. 필드는 `format=RELEASE282-OWNER-GO-V1`, `conversationRef`, 실제 `recordedBy`, `verbatimOwnerReply`, `presentedPlanSha256`, `sourceCommit`, `version`, `roleDigests`, `candidateRefs`, `finalRefs`다. 이는 운영자가 기록한 실제 대화 추적이며 암호학적 신원·서명 증명으로 표시하지 않는다. 일반 준비 요청·자작 approved flag·checksum은 출고 GO가 아니다.

승인된 동일 계획에서 `candidate --preflight-record <preflight.json> --owner-record <private-owner-go.json> --execute` 후 세 remote graph/readback·pull smoke·baseline 불변을 확인하고, 같은 입력으로 `final ... --execute`를 실행한다. 두 단계 모두 공유 publisher lock과 새 durable journal을 사용한다. 기존 ref·attempt/journal·PARTIAL/UNKNOWN/HALT는 자동 이어쓰기/재시도·overwrite·delete로 처리하지 않는다. `reconcile --preflight-record <preflight.json>`만으로 실제 원격 상태를 읽고 다음 판단을 별도로 한다. 첫 성공도 immutable receipt와 최종 baseline 확인 전 완료가 아니다. 기존 0.61.0 세 태그·0.64.3 기준 latest와 Git v* 태그는 변경하지 않으며 실제 운영 배포/rollback은 별도다.

## 현재 운영 정책: #279 / #281 로컬 검증 (2026-11-11)

신규 변경의 검증은 [Issue281](Issue281.md)의 단일 로컬 CLI로 수행한다. 실행 방법·위험별 필수 시나리오·실패/NOT RUN 중단·비밀 마스킹·로그와 MD/JSON 출력·회귀 조회는 그 문서를 정본으로 사용한다. 아래 PR/Main CI와 Finalizer 운영 방법은 이전 정책의 역사 참고이며 새 변경에서 실행하지 않는다.

직접 Main push 전 관련 CI/Release Actions가 비활성이고 PR/required status 규칙이 제거되었는지 실제 API/UI로 확인한다. 착수 시 설정은 [Issue 281 증거](IssueEvidence/281.md), 후속 전환·출고의 실제 상태는 [Issue282 증거](IssueEvidence/282.md) 및 private readback receipt에 기록한다. 설정 미전환 시 push를 중단하며 PR 생성/CI dispatch로 대체하지 않는다. 비 fast-forward와 branch/tag 삭제 보호는 유지한다. GHCR 게시의 정본은 후속 #282이며 로컬 검증 성공만으로 기존 image/tag/latest 또는 운영 DB/CAD/Scene/Volume을 변경하지 않는다. #283 일관 복구점·격리 복원은 별도 조건이다.

### 로컬 실행 예시

**변경 영향 확인** · [#286 자동 판정표와 일반 UI·Viewer·Scene·G7 예시](Issue286.md)를 따른다. 첫 변경 전 SHA를 `base`에 저장한다. G7 배포 스크립트만 변경했다면 deploy가 자동 선택된다.

```bash
args=(--issue 287 --base "$base" --profile high-risk)
python3 src/scripts/verify_local.py plan "${args[@]}"
# deploy, 두 G7 정책, affected-browser, oci-negative, docker-roles 및 필수 누락 없음 확인 후
python3 src/scripts/verify_local.py run "${args[@]}" --failure-summary
```

지정 시험의 파일별 결과는 실행별 임시 JSON으로 대조한 뒤 정리한다. 종료값 0과 함께 `no passing test reported for`가 보이면 해당 파일의 SKIP·필터·보고서 생성을 점검한다. [결과별 조치](Issue286.md)를 따라 검증 중 바뀐 경로까지 확인하고 같은 base로 다시 실행한다.

계획 종료값 0이어도 `missing`이 있으면 실행 준비를 보완한다. 이 명령은 개발용 검사만 수행한다.

로컬 검증은 Python 3.12와 Node 22.14 이상 23 미만, npm lockfile 의존성, Docker Engine/Compose를 사용한다. 실제 시험 환경은 Python 3.12.3 / Node 22.14.0 / Docker 29.8.0 / Compose 5.5.1이며 실행별 관측 버전은 증거 JSON에 기록한다.

프로젝트 Root에서 base에는 분석 기준의 실제 commit SHA를 넣는다. `plan`은 선택 게이트/필수 여부를 출력하고, `run`은 실행·마스킹 로그·Issue 증거를 저장한다. 자동 감지된 위험은 낮은 profile로 제거할 수 없다.

```bash
npm --prefix src run verify:local -- plan --issue 281 --profile high-risk --base 3d4d64d6e211c9ab20e40e604541a9ddfa96abef
npm --prefix src run verify:local -- run --issue 281 --profile high-risk --base 3d4d64d6e211c9ab20e40e604541a9ddfa96abef
npm --prefix src run verify:local -- lookup --query 281
```

`--unit tests/unit/<name>.test.ts` / `--e2e tests/e2e/<name>.spec.ts`로 실제 변경의 회귀를 지정한다. UI는 두 옵션 중 하나라도 없으면 `affected-review`가 필수 NOT RUN으로 차단한다. 경로는 src 기준이다. 문서 검토는 `--docs-review "root: 링크와 요구·정책 정합성 검토 완료"`처럼 실제 검토자와 결론을 기록한다(사람/에이전트 구분 유지, Owner 예외 승인이나 서명으로 해석하지 않음). `--risk db`, `--risk auth`, `--risk scene`, `--risk worker` 등은 위험을 추가한다. 문서만 바뀌면 `--profile docs`, 일반 변경은 `standard`, 고위험은 `high-risk`, 출고 준비 검사에는 `release`를 사용한다. 앱 빌드와 Browser에는 Node 의존성/Prisma Client와 설치된 Playwright Chromium이 필요하다. 필요할 때 `PLAYWRIGHT_CHROMIUM_EXECUTABLE`로 로컬 실행 파일을 지정한다. 실데이터/운영 환경변수는 전달하지 않는다. 로그는 `data/verify-local`에 보존하며 그 자체를 Git에 넣지 않는다. Issue별 정본은 `out/IssueEvidence/<번호>.md`다. 종료0과 시나리오 PASS는 해당 로컬 범위에만 적용한다. 미실행/실패 시 로그·원인·보완 commit·재시험 run을 후속 append로 연결한다.


실행 JSON은 `data/verify-local/<run-id>.json`, 마스킹 로그는 같은 경로 아래 실행별 디렉터리에 저장하고 MD에는 경로와 SHA256를 남긴다. 원본 실행은 수정하지 않고 `annotate`로 원인·보완·추가 회귀·실제 PASS 재시험을 연결한다. 예를 들어 `npm --prefix src run verify:local -- annotate --issue 281 --run-id <실패-run-id> --cause "확인한 원인" --fix "보완 commit 또는 pending + fingerprint" --regression "추가한 회귀" --retest <PASS-run-id>`를 사용한다. 미해결이면 `--retest pending`을 기록한다. SHA/checksum과 검토자 문자열은 Owner 서명이나 출고 승인 증거가 아니다.

Host wall clock 역행을 실제 관측한 개발 환경에서는 `verify:local`의 `--synthetic-auth-clock monotonic`으로 **G7 runtime의 합성 browser 한 항목만** 기존 owned-fixture 시계로 실행할 수 있다. 기본값은 `native`다. 실행 start/end의 mode와 실제 고정 argv가 JSON에 기록되며 release verifier가 동일 manifest를 재계산한다. 임의 G7 환경 통과, 운영 시계/인증 보호 규칙 변경, 다른 Greenfield flag 혼용은 허용하지 않는다. 최초 native 실패·clock 근거·controlled 후속 결과를 구분하고 정상 host clock을 증명한 것으로 표시하지 않는다.

`release` 프로파일의 외부 이전 버전 baseline/복원 게이트는 #283 증거가 준비되기 전 필수 NOT RUN으로 차단된다. 현재 프로파일 실행만으로 #282 수동 게시 준비 완료나 실제 출고 성공을 주장하지 않는다.

### #215/#206 복구 Docker 검증의 현재 이미지 선행 조건

`recovery-docker`는 같은 `verify:local` 실행의 `docker-roles`가 만든 app/migrator/cpu-worker 세 이미지를 사용한다. recovery 위험만 선택해도 `docker-roles`가 먼저 한 번 실행되며, 실패 또는 Docker 부재 시 복구 시험은 필수 NOT RUN이다. 과거 run 이미지나 버전 alias를 재사용하지 않는다. 세 이미지의 역할·현재 package 버전·Git HEAD·저장소 source·source fingerprint·amd64를 검사한 뒤 image ID를 고정한다. 직접 `npm --prefix src run test:recovery-local:docker`를 실행하려면 현재 소스의 `plan`에서 읽은 정확한 fingerprint와 같은 run ID로 먼저 Docker builder를 실행해야 한다. 예:

```bash
export VERIFY_LOCAL_RUN_ID="manual-recovery-$(date -u +%Y%m%dT%H%M%S)"
export VERIFY_LOCAL_SOURCE_FINGERPRINT="$(python3 src/scripts/verify_local.py plan --issue 215 --profile high-risk --base 51689d7 | python3 -c 'import json,sys; print(json.load(sys.stdin)["source"]["fingerprint"])')"
python3 src/scripts/verify_local_docker.py --mode worktree
npm --prefix src run test:recovery-local:docker
```

이 직접 경로도 소스 변경 후에는 다시 plan→builder→test를 수행한다. 공식 동결 증거는 `verify:local run --issue 215 --profile high-risk --base 51689d7`의 단일 실행과 끝 fingerprint 비교로 남긴다. 직접 시험은 그 실행의 PASS 증거를 대신하지 않는다.


## #273 RF-01/RF-04 요청 nonce 재발행·복원 운영 규칙 보완 (2026-11-09)

원격 checkpoint `requestNonceSha256`는 각 Owner packet의 **원래 요청 nonce를 직접 해시**한 값이다. `stage_nonce`와 `packetSha256`는 서로 다른 필드이며 하나로 대체할 수 없다. 같은 Owner run/packet에서 Candidate/Promotion/CLOSE_INTENT처럼 여러 stage를 작성할 때에만 같은 request nonce 해시가 허용된다. 타임스탬프·공백·정렬만 변경하여 같은 nonce를 재발행하면 거부한다. 비종료 단계 실패 후 재개는 매번 **새 nonce**·완전한 신규 Owner packet·정확 predecessor checkpoint SHA + 재검증된 Owner 보호 승인을 사용한다. 모호한 GitHub POST/PATCH 및 CLOSE_INTENT 재발행은 계속 금지한다. 이 값은 Owner 승인 증명이 아닌 재사용 차단용 결합 증거다.

---

## #273 RF01 durable checkpoint and RF04 AC close operator procedure (2026-11-09)

**Preflight (no writes):** from exact Main with verified PR/Main required CI create fresh `RELEASE_FINALIZER_REQUEST_V1` (Owner intent integrate/release/closeIssue true, exact Issue, PR, Source SHA/tree, version, every AC ID, unique 32-hex nonce, 24h expiry), canonical JSON+SHA256. Owner dispatch `release-finalizer-finish.yml` `mode=plan` (default; GET only). Record actual previous checkpoint SHA if any. A new request source/version or nonce never auto-authorizes release.

**Record Main:** after correct Main CI/HOLD, Owner dispatch `mode=record-main` with exact request packet/SHA and blank predecessor only if none exists. A separately reviewed protected `issue225-candidate-publish` environment job appends one `MAIN_VERIFIED` SHA-bound comment and GET readback. No GHCR tag or deployment occurs.

**Release proofs then Close:** First complete actual RF03 Candidate and Promotion through their **separate** Owner protected manual workflows with signed Candidate artifact and Promotion operation receipt (not this Finalizer). Mark every Issue AC `[x]` only after inspecting evidence. Create a fresh (not reused) RF01 request packet and `RF04_EXACT_CLOSE_INPUT_V1` bundle with `handoff`, `originalPlan`, canonical `promotionPacket`, `promotionPacketSha256`, SHA256 of exact current Issue body, and `ownerIssueClose=true`; SHA-bind bundle and supply exact last checkpoint hash. Run `mode=close`, requiring **third fresh Owner protected approval**. This job downloads the genuine original Candidate+Promotion artifacts, rechecks GitHub run/approval history, SHA256/Sigstore certificate/OCI 3-role, final GHCR tags and historical0.61.0/latest unchanged, then verifies all AC IDs and latest Issue body before appending `CANDIDATE_VERIFIED`, `PROMOTION_VERIFIED`, `CLOSE_INTENT` and issuing ONE Issue state=closed PATCH+readback.

**Recovery/limits:** If a nonterminal checkpoint was durably written before a failure, inspect last comment/digest and read-only report; after independent evidence review issue a **new** fresh packet/nonce binding the previous hash, and resume only the next stage. If `CLOSE_INTENT` exists, if GitHub POST/PATCH is uncertain, or if Issue already closed, **STOP**; compare actual issue state and evidence manually, never automatically retry. GitHub Issue comments are hash-linked but not tamper-proof against repo admins. Existing #229 HOLD, 0.61.0 three role digests/latest, App/Worker/DB/CAD/Volumes/.env/backups and deployment state remain unchanged. PR CI success only proves code, not completed live release/Issue closure.

---

## #273 — RF-03 Promotion 결과 모순 방지 및 장애 복구 절차 (2026-11-09)

- Owner protected Promotion 중 세 final digest가 정상 게시되었거나 이미 존재하더라도, **마지막 historical 0.61.0 three-role/latest baseline 재검증** 또는 `operation-receipt.json` 무결성/영속화가 실패하면 release를 `COMPLETE`/`NO_OP`으로 간주하지 않는다. Journal `HALT` 또는 receipt 미확인 기반의 sanitized progress `PARTIAL_RELEASE/UNCERTAIN/HALT`는 공개 성공 증거가 아니다.
- 운영자는 원본 Private journal/Runner 증거를 무리하게 재사용하거나 자동 재배포하지 말고, 별도 승인된 read-only GHCR 세 final refs·historical tags·last `latest` digest를 실제 registry에서 개별 확인하여 exact packet/run/nonce와 대조한다. 최종 단일 성공 Operation Receipt와 두 별도 Owner 보호 승인 없이 GHCR 게시 성공, 최신 tag 이동, Issue #273 완료 또는 운영 rollout을 선언하지 않는다.
- 정책 불변: #229 HOLD, 세 역할 역사적0.61.0 digest, 사용자 App/Worker/DB/CAD/Volume/.env/backup 및 기존 Worker 설정 보존. Unknown/partial 작업은 retry/delete/overwrite/rollback 없이 중단해 원인 분석 및 별도 Owner 판단을 요구한다.

---

## #273 — RF-03 protected exact-version release operator flow (2026-11-09)

**Before dispatch:** require PR #277's *final exact HEAD* PR CI and accepted normal merge/Main HOLD CI; new workflows must actually exist on verified Main. Confirm `#229 HOLD_MAIN/G7_RELEASE_HOLD_TAG_BLOCKED` remains unchanged and original v0.61.0 three role digests+prior `latest` digest are known from authentic GHCR readback. Confirm no competing/unknown writers, actual existing Owner protected `issue225-candidate-publish` environment, admin bypass disabled using documented Owner UI evidence if API omits it, and fixed exact Main version/source/tree, CI run/attempt, private package ID, rollback and unique nonce. No actual GHCR release GO derives from PR success.
 
**Candidate:** Owner manually dispatches `release-finalizer-rf03-candidate.yml`, first `mode=plan` (read-only), then a **fresh reviewed** `mode=publish` with exact `version`, candidate packet bytes/SHA256, UI observation as required; separate protected environment approval (not merely `workflow_dispatch`). New source/3-role/clean archive RR1/RR2/RR3 proof and real GHCR candidate digest runtime plus attested Artifact must succeed. On any missing/failure/unknown candidate tag or cleanup, **STOP** and reconcile by exact run/nonce without retry/overwrite.
 
**Promotion:** On a new protected Main code source B, build `RF03_EXACT_DIGEST_RELEASE_PACKET_V1` with exact Candidate run/Artifact original ZIP SHA and 4 file hashes, 3 candidate digests and final refs for current Main version, 0.61.0 baseline digests (including CPU Worker) and previous `latestDigest` (or explicit null when authentically absent), controls, nonce and fresh Main/required CI. Owner manually dispatches `release-finalizer-rf03-promote.yml` `mode=plan`; only after independent review dispatch `mode=publish` and **a different actual protected Owner approval**. Promotion re-reads candidate GitHub metadata, original GitHub ZIP with no CDN token forwarding, Sigstore + GHCR OCI, independent current review, historical/alias immutable refs, then serializes exactly three final raw manifest PUTs. Missing existing baseline/Owner/CI/source/registry or partial/unknown response = HALT, no automatic retry, rollback, delete or unapproved `latest` change.
 
**Post:** After distinct Candidate and Promotion actual attempt1 successful Runs, use `release-finalizer-rf03-readback.yml` `stage=all` read-only handoff to independently reconcile source A vs B, two actual Owner approvals, signed Candidate/OCI and immutable new final registry three-digest proof. Archive local sanitized receipt, TestReport/FailureLedger and rollback evidence. Only separately approved RF-04 acceptance can close Issue #273; operational deployment is a different Owner GO. Existing operating App/Worker/DB/CAD/Volume/.env and 0.61.0 digests/tag/latest remain unchanged by code/CI alone.

---

## #273 — RF-03 evidence chain design boundary (2026-11-09)

After prior PR CI #733 SUCCESS at `2b39cc872c33d476355b5dd62adc110de4fe4afb`, add a **read-only Candidate-first gate** reusing existing GitHub GET run/Owner review/artifact metadata validators without requiring Promotion completion; full post-Promotion `audit` remains unchanged. GitHub readback Owner workflow explicitly selects `candidate` or existing `all`, both GET only. Original GitHub ZIP content SHA256+size is validated before bounded four-name extraction; downloaded JSON claims/receipt cannot substitute an actual Sigstore/OCI proof. Only after real candidate metadata, raw ZIP, authenticated three-role registry GET and pinned gh candidate signatures match may a Stage-A **checksum** be emitted; stage remains blocked until independent protected Promotion Owner approval, immutable final registry readback, durable nonce and RF-04 AC. Synthetic evidence always blocked with `SYNTHETIC_NOT_LIVE`. No release writer, env/permissions, GHCR/Tag/latest or production App/Worker/DB/CAD changes. New exact HEAD CI needed.

---

## #273 / PR #277 — CI #732 successful; RF-03 signed Candidate subject readback unit (2026-11-09)

- **Prerequisite:** [PR CI #732/run42528404780](https://github.com/planner77/layoutManager/actions/runs/42528404780) for exact previous HEAD `62107e83e0a5caf9d4b960ff4c288f625f6fa99d`: completed SUCCESS, 8 applicable successful jobs and 1 #218 scoped SKIP; unresolved review threads0, Draft/open and mergeable at check. This success cannot be reused as new-code CI evidence.
- **New read-only module:** `src/tests/oci/rf03_signed_candidate.py` reuses `rf03_material_preflight.check`, RF03 strict release handoff and existing #225 `candidate_policy.certificate` signer/SLSA mapping, and requires top Manifest raw bytes from `rf03_oci_readback.check`'s private workspace. It checks candidate receipt Source/Tree/Workflow/run attempt1/version/role/config/OCI subject mapping independently, including all three Manifest subjects plus the receipt. Artifact JSON/verification claims alone never count as signature or Owner authorization.
- **Pinned verifier:** explicit caller-supplied `gh v2.103.3` binary and downloaded tar archive must match historical pinned `GH_ARCHIVE_SHA` and actual archive member bytes. Manual run uses **only** explicitly supplied `GH_TOKEN`, no host/ambient credentials, fixed signer workflow/ref/digest/source/attempt1, `--deny-self-hosted-runners` and 4 subjects × 2 (online and bundle) successful fresh `gh attestation verify` outputs. Reuses the legacy validated certificate identity (repo ID/Owner ID, OIDC issuer, GitHub-hosted runner, SLSA predicate and run URI). Rehashes all subjects, bundle and binary on each step. No GHCR PUT, alias, tag, protected approval, Issue close or deploy route.
- **CI:** `test_rf03_signed_candidate.py` includes synthetic 3-image/index bytes, material tampering, receipt source/version/run/role drift, signer/issuer/attempt identity, malformed and duplicate CLI JSON, exact CLI arguments and negative altered gh archive/member checks. Add py_compile + test to existing required PR scope. **Synthetic tests cannot prove an actual signature.** Neither an authorized version-generic Publisher nor a live Candidate Artifact verification has been run by this code change.
- **Boundary:** `audit()` returns `BLOCKED_INDEPENDENT_OWNER_PROMOTION_AND_REGISTRY_PROOF` even after actual signature verification, and `ownerAuthority=NOT_VERIFIED`, `registryPublication=NOT_RUN`, `externalWrites=0`. Current hosted/live status of new signer and Candidate for 0.61.1+ remains `NOT_VERIFIED`; actual Owner protected Candidate/Promotion separate approvals, artifact provenance-to-run binding and immutable final GHCR 3-role/rollback readback are still required. RF-01 durable nonce/checkpoint and RF-04 AC-gated closure stay separate.
- Preserve #229 HOLD_MAIN/G7_RELEASE_HOLD_TAG_BLOCKED, historical immutable 0.61.0 three-role GHCR tags/digests/latest and operating App/Worker/DB/CAD/Volumes/.env/backups. PR #277 **Draft**, Issue #273 **OPEN**, no release GO or GHCR write. New exact-head PR CI required.

---

## #273 RF-03 OCI read-only unit after CI #730 (2026-11-09)

The exact previous PR #277 HEAD `b7116c6c889d291b0222a618b85ca11fe38026c1` passed [PR CI #730/run42525255763](https://github.com/planner77/layoutManager/actions/runs/42525255763) (8 applicable SUCCESS, 1 #218 scope SKIPPED). Next implementation reuses `candidate_registry.collect_graph` in `rf03_oci_readback.py` for exact three-role OCI candidate digest/media/size/config/platform/source/version readbacks. A keyword-only version override does not change the legacy default `0.61.0` pinned by #225. ReadOnlyGHCR requests a GHCR **pull-only token**, permits only GET/HEAD, and has no release/tag/Issue writer. Synthetic tests cover OCI manifest/index and fail-closed mismatches. No actual version-generic Candidate/Promotion executed, no real newer-version signer/Owner approvals/OCI live readback, no protected final tag. All verification remains NOT_RELEASE_GO and `externalWrites=0`; #229 HOLD and historical images/operations remain unchanged. PR Draft/Issue OPEN, new exact HEAD CI still required.

---

## #273 RF-03 Owner-only read-only evidence readback 운영 가이드 (2026-11-09)

새 `.github/workflows/release-finalizer-rf03-readback.yml`은 Owner `workflow_dispatch`에 정확 `RF03_RELEASE_HANDOFF_V1` packet JSON/SHA256 및 선행 `RF03_EXACT_VERSION_PLAN_V1` JSON/SHA256을 제출하여 GitHub API의 Candidate/Promotion별 fresh run/job/review history, artifact metadata, code/source/Main을 **GET only**로 대조한다. JSON에는 credential/토큰/개인 데이터/운영 환경 값 금지. Job token 권한 `contents:read/actions:read/pull-requests:read`, GHCR 권한 없음. `rf03_readback.py`에서 승인 받은 Owner/attempt1, `GITHUB_SHA=promotionSourceCommit`와 workflow SHA, 고정 Repo GET path만 허용하고 redirect를 거부한다. 기존 Candidate/Promotion live run이 실제 없으면 정상적으로 HALT. GitHub API admin bypass 설정이 노출되지 않아 false로 검증할 수 없다면 `RF03_ENV_ADMIN_BYPASS_UNKNOWN`로 차단하고 추후 Owner UI 증빙 검토 필요. 이는 실제 환경에 조작을 하거나 승인을 생성하지 않는다.

Readback 결과가 메타데이터 일치이더라도 반드시 `BLOCKED_CRYPTOGRAPHIC_OCI_AND_REGISTRY_PROOF_REQUIRED` 상태. OIDC 서명진위·3-role config/manifest/digest/legacy Tag/Registry live readback은 여전히 미검증이며 GHCR 출고/Issue Close/운영 배포 절대 실행 불가. 기존 `0.61.0` publisher pinned, #229 HOLD 및 운영 App/Worker/DB/CAD/Volume/.env/복구점 불변. Source PLAN도 외부 입력이므로 원래 PR/Main 증거의 라이브 독립 재대조는 후속 안전 필수 Gate.

---

## #273 RF-03 handoff packet 사전 확인(실제 게시 권한 없음) (2026-11-09)

신규 `RF03_RELEASE_HANDOFF_V1`은 release source/PR 및 Main first-attempt CI, Candidate run/packet/environment·review job·candidate artifact, Promotion 별도 run/packet/environment·review job 및 **서로 다른 proof SHA**를 바인딩한다. 각 role Candidate `:candidate-<source>-<run>-1-<role>` 및 실제 `:<version>`, `:<version>-migrate`, `:<version>-cpu-worker`는 엄격히 분리되며 `releaseTarget=:v<version>`은 RF-01 요청 레이블일 뿐이다. old0.61.0 3role digest baseline 및 no automatic rollback 필요. 이 모듈은 구조 확인만 지원하며 Owner가 화면에서 승인하거나 새 GitHub Actions를 실행한 것으로 간주하면 안 된다. 서명/Owner/UI 검증·GHCR registry readback은 추가 live verifier가 담당해야 한다. 현재 `BLOCKED_LIVE_OWNER_CRYPTO_REGISTRY_PROOF_REQUIRED`·externalWrites0가 정상 상태이며 이 값의 변화 없이 출고를 시작해서는 안 된다. 기존 `release-candidate.yml`/`release-promote.yml`는 여전히 0.61.0 고정, 임의 개조/구 릴리스 재실행 금지. 제품/운영 DB/CAD/Volume/.env·GHCR/Tag/latest 및 #229 HOLD 불변.

---

## #273 RF-03 version contract 읽기 전용 운영 절차 (2026-11-09)

RF-02 Main `bd03e6fb601c02e5d2f74dd2d97f0c850b3b695f` [HOLD CI 42515467033](https://github.com/planner77/layoutManager/actions/runs/42515467033) first-attempt SUCCESS 이후에도, RF-03 게시 권한은 별도로 승인되지 않았다. 신규 `.github/workflows/release-finalizer-rf03-plan.yml`은 Owner `workflow_dispatch` + SHA256-bound RF-01 Packet만 받아 GitHub read-only Main/PR/CI evidence를 검증하고 실제 version/tag schema를 출력한다. 민감한 비밀번호·GHCR token·실 CAD/환경 값을 Packet에 넣지 말 것. 결과 `BLOCKED_LEGACY_WRITER_VERSION_PIN`은 기존 Candidate/Promotion 버전0.61.0 고정에 의한 설계상 차단이며 runtime 실패·게시 준비 완료를 뜻하지 않음. GHCR/Issue write 권한0.

실제 GHCR release 승격은 `:0.61.1`, `:0.61.1-migrate`, `:0.61.1-cpu-worker` 세 role의 immutable Main source/OCI digest, signatures/OIDC, 두 분리 Owner Environment 승인 및 `latest`/기존0.61.0 보존을 검증하는 후속 구현/수동 승인 후에만 허용한다. RF-01 `releaseTarget=:v0.61.1`은 승인 요청 범위, **실 final tag가 아님**. 등록된 GitHub PR 연동으로 Issue가 예상 밖 CLOSED 될 수 있으니 RF-04 전체 AC 완료 전에는 다시 OPEN 확인. 운영 0.61.0 Worker/App·Volume/DB/CAD/.env·복구점 불변.

---

## #273 RF-02 GitHub_TOKEN merge 이후 Main HOLD 수동 dispatch 계약 (2026-11-09)

`integrate`는 Owner 수동 실행+정확 CI/Ruleset/Review/Base CAS 검증 후 Github Merge API 1회(작업 job contents:write). `GITHUB_TOKEN`으로 머지된 push 이벤트가 Main workflow를 다시 호출하지 않으므로 merge 결과 SHA/tree/parent readback+Main ref CAS 후 **고정된** `.github/workflows/main-hold.yml`에 `workflow_dispatch` 1회(`ref=main`, `rf02_merge_sha`, `rf02_packet_sha256`)를 호출한다(actions:write). 204 성공은 실행 요청 수용만 의미하며 Main CI 성공이 아니다. timeout/401/403/unknown은 중단·자동 재시도/롤백 금지, 외부 상태는 READBACK으로 조사한다.

`readback`은 Main hold exact source/packet run-name/first attempt/HOLD required job SUCCESS를 독립 확인한 뒤만 MAIN_VERIFIED. Pending은 MERGED_WAITING_MAIN_CI, failure/cancel/attempt2는 거부. 기존 main push event 근거도 같은 SHA일 때만 재사용. 기존 0.61.0 출고 이미지, 3digest/Tag/latest, DB/CAD/Worker/Volume/.env/복구점과 GHCR HOLD, RF03/04 승인 경계는 유지. 새 Hosted CI 성공 전 운영에서 RF02 integrate 금지.

---

## #273 RF-02 protected integration 운영 절차 (2026-11-08)

`.github/workflows/release-finalizer-integrate.yml`은 Main 적용/PR CI 검증 후에만 사용한다. Owner가 reviewed `RELEASE_FINALIZER_REQUEST_V1` packet 원문 JSON 및 exact SHA256을 생성하고 **같은 packet**으로 `mode=plan` 실행해 목표 PR/Issue/source tree/base SHA/CI Job/thread/Ruleset을 확인한다. 통합 의도 승인 후 `mode=integrate` 수동 dispatch; Owner actor/sender/repository/ref/runAttempt1 필수. Normal GitHub squash API에 정확 HEAD만 전달; policy drift, Ready 해제, 취소/failed CI, unresolved review, source SHA drift, GitHub merge 거부면 STOP. 자동 bypass/재시도 없음.

합병 자체 성공 후 Main `main-hold.yml` push CI는 **기존 GitHub 흐름에 의해 시작**된다. Pending이면 `MERGED_WAITING_MAIN_CI` receipt이며 Main 성공/출고/이슈 종료로 해석하지 않는다. Owner는 완료된 Main run을 확인한 뒤 새 유효 packet의 `readback`으로 exact SHA/Job Success를 별도 검증한다. `readback`과 `plan`은 GET + GraphQL read-only이고 GitHub mutation0. `integrate` 작업만 `pull-requests:write` token, 컨텐츠 권한 read; GHCR/Issue write 불가. 장애 후 POST/PUT 불확실 시 자동 재시도하지 말고 remote PR/Main SHA 확인 및 readback. 미승인 RF-03 Candidate/Promotion publish는 별도의 두 실제 보호 환경 Owner 승인 필수. 0.61.0 운영/Tags/digests 및 #229 HOLD 불변.

---

## #273 RF-01 Packet V1 필수 추가 입력 (2026-11-08)

기존 Packet 외 `releaseTarget`(exact `ghcr.io/planner77/layoutmanager:v<version>`), `acceptanceIds`(고유 AC ID 배열), `ownerIntent`(`integrate`, `release`, `closeIssue` Boolean), `issuedAtEpoch`/`expiresAtEpoch`(UTC Unix seconds, 최대24h)를 넣고 원문 JSON bytes를 SHA256 하여 `packet_sha256`을 입력한다. `closeIssue=true`라면 AC ID가 최소 1개 필요하다. 읽기 전용 워크플로는 Owner actor/repo ID와 Main ref를 확인한 뒤 GET/PLAN만 한다. intent/hash는 Owner/Environment 승인 증명이 아니다. 만료되거나 CI attempt>1인 경우 HALT. 자동 merge·3-image publish·Issue Close 및 0.61.1 운영 배포는 후속 보호된 별도 구현/승인이 없으면 불가. #229 HOLD 불변.

---

## #273 — Release Finalizer RF-01 사용 범위 및 운영 보호 (2026-11-08)

`.github/workflows/release-finalizer.yml`은 **workflow_dispatch PLAN 전용**이다. 입력 `packet_json`은 `RELEASE_FINALIZER_REQUEST_V1`의 닫힌 구조이며 owner/repo id, 실제 PR head SHA/tree/base, Issue, version, 고정 `[app,migrator,cpu-worker]`, nonce, stopPolicy를 포함한다. `packet_sha256`은 전송한 정확 UTF-8 JSON bytes에 대한 해시이며 승인 서명이 아니다. 민감한 token/password/환경/실 CAD 데이터는 Packet에 넣지 않는다.

작업은 main 고정 읽기 전용 GET으로 PR/CI/Issue/Source/Main readback 결과만 PLAN 상태로 보고한다. `WAITING_EXACT_PR_CI`, `WAITING_READY_CI`, `AWAITING_REVIEW_AND_PROTECTED_MERGE`, `WAITING_EXACT_MAIN_CI`, `AWAITING_PROTECTED_THREE_ROLE_RELEASE`, `AWAITING_INDEPENDENT_ISSUE_ACCEPTANCE`는 모두 **문서화·계획 상태**이며 자동 변이 이벤트가 아니다. `externalWrites=0`, `releaseAuthorization=NOT_VERIFIED`, `issueAcceptance=NOT_VERIFIED`가 항상 유지된다. 실패 시 무분별한 새 실행/자동 재시도 하지 않으며 source/packet drift를 다시 검토한다.

정식 0.61.1 GHCR release, GHCR tag/latest 이동, Docker 배포/flags 변경, Issue 종료는 **이번 Workflow 실행 범위 아님**. 별도 RF-03/04 구현과 보호 환경·Owner 승인 필요. 기존 #229 `HOLD_MAIN` 및 Tag 차단은 비활성화하지 않는다. 기존0.61.0/Worker1/DB/CAD·복구점/사용자 dirty config는 유지한다.

---

## #218 L-05 — 목록 Scene 상태 수동 복구 (2026-11-08)

상태 조회 통신 실패는 원본 등록 실패나 Scene Job 실패를 뜻하지 않는다. 목록은 기존 상태와 갱신 지연을 구분하고 상태 갱신 동작으로 현재 권한/서버 상태를 다시 확인한다. pending만 자동 조회하며 연속 오류 budget이 소진되면 수동 갱신한다. 상태 갱신은 읽기 요청이며 Scene 재시도 POST와 구별한다. 실제 지원/시험 범위는 Issue218 및 TestReport L05를 따른다.

개발 소스는0.61.1 PATCH, 현재 승인된 운영은 아래0.61.0/flags ON·단일 Worker다. 새 버전 배포/자동 publisher·GHCR·tag/latest 또는 기존 복구점을 변경하지 않는다.0.61.1의 같은 schema 호환 등록은 실제 이미지 출고·업그레이드 실행 증거가 아니다.

---

## #225 — 승인된0.61 파일럿의 현재 실행·복구 (2026-11-08)

Owner가 PR270의 계획에 **“운영 전환·Worker 활성화 승인”**으로 답한 뒤 Root가 실제 전환했다. 현재 기존 `cad-layout-viewer-g7` volume과3000 port/Origin/인증·권한을 유지한0.61.0 App 및 CPU Worker1개다. App/Worker의 두 Scene flags는 ON, 기존 Version backfill은0이다. 지원 범위는 검증된 LINE subset이며 전체 실제 도면/BLOCK/INSERT 지원을 확대하지 않았다. 실제 receipt/시간/독립 QA는 TestReport **U-225-G3-20261108**을 따른다. 아래 G3 승인 전 계획은 역사적 기록이다.

**실행 설정 정본:** 기존 사용자 `.env`와 dirty `src/docker-compose.yml`/`src/next-env.d.ts`를 덮어쓰지 않았다. 실제 Compose는 `/home/planner/Dev/layoutManager-issue225-completion/src/docker-compose.yml`, private server-only 설정은 기존 root의 `data/release-proof/issue225-completion-20261108/target-0.61-pilot.env`다. 두 경로는 운영 재기동 전에 확인하고 유지한다. Git credential을 App/Worker에 전달하지 않는다. 소스/설정 이동이 필요하면 같은 이미지·volume·port·Origin·flags를 검사해 운영 설정을 인계한다.

이번에는 `g7-deploy.py`의 fresh plan→정확 plan 승인 execute→별도 start plan/start로0.58→0.61을 적용했고, flags OFF에서 health/ACTIVE/기존 CAD SHA를 확인한 후 **같은 검증된0.61 release**에 한해 private pilot 설정과 Compose `--profile scene-cpu-worker up -d --no-deps --no-build --pull never app cpu-worker`로 승인된 flags를 적용했다. 해당 명령은 다음 버전 upgrade용 명령이 아니다. 재기동 전 Compose project/service 기준 Worker가1개인지, 현재0.61 schema/설치 및 App/Migrator/Worker3digest가 TestReport REGISTRY와 같은지 확인한다. 운영 Worker는 UID10001/CPU1/RAM768MiB/PID64/network none/read-only root/NNP/cap-drop ALL/tmpfs96MiB다.

**보존 복구점:** private evidence root는 `data/release-proof/issue225-completion-20261108/`, fresh0.58 archive/packet/authority/restore/startup receipt는 하위 `g3-fresh-or58/029010effd0c11e52251cb4f2797e330/`다. archive SHA256 `39b4fee737c493a54f3364a696bd51f27b9ae341095ead310380a29b0c403978`와 검증된 old0.58 복원 volume `or58-029010effd0c11e52251cb4f2797e330`을 보존했다. 별도 no-app/nonroot/network-none/read-only volume lease는24시간 후 종료하며 재시작/감시하지 않는다. Docker 외부 private archive가 지속 복구 기준이다. 전환용 임시 이미지 lease5개와 소유 복원 clone/network는 제거했다. 원래0.58 설정/이미지와 교체 전 로그는 private 보존했고 공식 upgrade recovery set도 운영 volume에 남아 있다. archive/설정은0700 root/0600 파일로 보관하고 CAD·DB를 Git/이미지에 포함하지 않는다.

장애 시 App/Worker 쓰기를 정지하고 현재 설치/스키마와 새 성공 쓰기를 먼저 판별한다. 신규 성공 데이터가 있거나 불명확하면 현재 DB/WAL/CAD/Scene/감사를 먼저 별도 일관 보존한다. 검증된0.58 복구점을 **새 목적지**에 복원·검사한 뒤 정확 old App/설정으로 복귀한다. 현재0.61 DB에0.58 App을 붙이거나 snapshot으로 새 데이터를 덮어쓰지 않는다. old0.58 manifest의 literal image pair/빈 historical sourceCommit을 임의로 고치지 않는다. 이번 실제 전환은 정상 완료했으므로 production rollback은 미실행이다. 수치 SLA 없이 실제 복구점·복구 시간을 보고한다.

현재 운영의 신규 정상 사용자 로그인/Scene 업로드 시험은 NOT RUN이다. 계정/세션을 변경하거나 임의로 추출하지 않았으며 출고된 동일3digest의 signed HTTP→Worker→fresh Viewer 검증 근거를 별도로 재사용했다. 실제 Worker는 큐0/IDLE이며 기존 원본 SHA/업무 보존이 확인됐다. 자동 publisher HOLD·Git tag/latest는 유지한다.

---

## #225 G2 완료 후 G3 제한 파일럿 전환 계획 (2026-11-08, 승인 전)

실제0.58 archive의 새 격리 복제본에서 정식0.61 migration·기존 데이터/CAD 보존·새 App 기동/공개 원본 SHA 조회와, 이후 별도 새 볼륨의0.58 교체 복구를 검증했다. 실제 TC/시간/첫 실패·수리·정리는 TestReport G2와 FailureLedger를 따른다. 이 결과는 운영 전환 자체나 실제 clone의 signed login을 수행했다는 뜻이 아니다. 동일 정식3digest의 signed HTTP/CPU/Viewer 근거는 기존 REGISTRY candidate와 RR2/RR3로 구분해 재사용한다.

소규모 내부 운영에 수치 RPO/RTO SLA는 두지 않는다(사용자 답변). 실제 복구점·복구 시간을 기록하며, 백업 시점 데이터 보존과 전환 중 accepted write0을 확인한다. 새 성공 데이터가 있는 상태에서 snapshot을 덮어써 rollback하지 않는다. 필요하면 새 상태의 DB/CAD/감사를 먼저 별도 보존한 뒤 구버전 복구·재조정 범위를 결정한다.

**G3 실행 범위:** TestReport REGISTRY의 불변 App/Migrator/CPU Worker3digest와 공통 source33f377을 사용한다. 같은 기존 운영 volume·port·Origin·G7 인증/권한을 유지하며 검증된 DXF subset의 신규 업로드에만 단일 Worker를 허용한다. 기존 도면 backfill/원본 수정·계정/권한 변경·추가 registry 게시/태그/latest 이동은 포함하지 않는다. 기존 미지원 실제 도면을 CPU READY로 간주하지 않는다.

1. exact source/필수 CI·검토·3image identity 및 현 운영0.58 상태를 재확인하고 구체 유지보수/GO를 Owner에게 제시한다. 별도 승인 전 운영0.58·Scene flags OFF를 유지한다.
2. 승인된 quiet window에서 사용자/외부 writer를 중단하고, Docker writer0·원래 App/volume identity·DB/WAL/CAD/필수 복원 설정을 확인한다. 기존 OR58 도구의 fresh read-only plan/capture와 정식 upgrade의 recovery set을 구별해 기록하고 검증한다. 중간 실패는 원래 release/schema 상태를 판별해 재개/중단하며 추측으로 서비스를 기동하지 않는다.
3. 운영 `.env`/사용자 dirty Compose를 덮어쓰지 않고 검토된 최신 Compose와 별도 private server-only 설정을 사용한다. 원래 설정/이미지/복구점을 보존하고, 공식 `g7-deploy.py`/`g7-upgrade.py`의 현재 계획 지문으로0.58→0.61을 적용한다. migration 전/후 기존 업무 행·원본/Scene SHA·Schema/history/Current를 확인하며 구버전 App을 새 schema에 붙이지 않는다.
4. 먼저 flags OFF인0.61 App의 health/G7/기존 조회를 확인한다. 승인한 범위에서만 `SCENE_AUTO_BUILD_ENABLED=true`, `SCENE_CPU_WORKER_ENABLED=true`와 Worker profile을 적용한다. Worker는1개, UID10001·CPU1·RAM768MiB·PID64·read-only root·network none이며 같은 검증된 volume에 연결한다.
5. 실제 설정·App/Worker 실행·지원 subset의 기능/오류 경계와 롤백 경로를 readback한다. 승인 범위 밖 상태나 원본/기존 READY 손상은 HALT한다. 신규 성공 쓰기 전 장애는 검증된 복구점을 새 목적지로 복원해 old0.58 App으로 돌아가며, 신규 쓰기가 있으면 먼저 해당 상태를 보존한다.
6. 실제 결과/복구·Owner 판정을 문서와 receipt에 남긴 뒤에만 #225 종료를 판정한다. 상위 #218과 #268은 독립 AC로 유지한다. source0.61.0·자동 publisher HOLD 및 Git tag/latest 불변이다.

Root의 별도 private target 설정은 현재 flags OFF의 읽기 전용 공식 plan에서0.58→0.61 경로(호환2+MIGRATION2), blockers0을 확인했다. plan ID는 DB/설정 상태에 종속되므로 실제 실행 직전 새 계획을 확인하고 stale ID를 재생하지 않는다. 준비된 파일이나 READINESS_ONLY packet은 운영 실행 승인이 아니다.

---

## #225 G1 — OR58 exact schema 검사 경계 (2026-11-08)

`or58-proof.py`는 private disposable extraction에서 readonly SQLite bridge로 source-registered 0.58 release/schema validator를 호출한다. 실제 archive는 읽기 전용이며 WAL은 추출 복사본에서만 처리한다. bridge 부재/오류/timeout/비정상 출력은 실패 처리한다. Root의 historical immutable archive offline 재검사는 PASS했으나 새 운영 capture/restore/live start는 없었다. 기존 OR58-ACTUAL/FUP1 복원 및 old App/인증 조회 evidence는 기존 TestReport 결과를 따른다. 이 schema 확인은 host-writer 독립 배제나 합의 RPO/RTO를 증명하지 않으며 GO-PILOT NO-GO를 유지한다. FUP5/#268 별도다.

검사 호스트에는 프로젝트가 지원하는 Node.js와 `npm --prefix src ci`로 설치한 `tsx`·`better-sqlite3`가 필요하다. 의존성이나 bridge가 없으면 restore preflight는 차단되며 별도 검사 없이 진행하지 않는다. Root에서 `PYTHONDONTWRITEBYTECODE=1 python3 src/tests/oci/test_or58_schema.py`로 Docker 없는 전체 schema archive 회귀를 실행한다. 기존 `test_or58_proof.py`의 mock 제어 시험은 npm 설치 전 CI scope에서도 실행되며, 실제 bridge 회귀는 설치 후 별도 필수 단계다.

---

## FUP3 offline layer/style 후보 검증 (2026-11-08)

FUP3는 `src/tests/oci/offline-cpu-styled-primitives*.mjs`의 test-only 도구다. resource/Browser proof 입력은 synthetic 전용이며, 실제 DXF는 별도 bounded replay에서 전체 거부와 hash 보존만 확인한다. 기존 앱 경로·계정 인증·도면 등록/READY에 연결하지 않는다. `src/`에서 focused Node 시험은 `node --test tests/oci/offline-cpu-styled-primitives.test.mjs`, Docker 없는 resource controller guard는 `PYTHONDONTWRITEBYTECODE=1 python3 tests/oci/test_offline_cpu_styled_primitives_resource.py`, 새 제품 admission 거부와 FUP2 회귀는 `npx vitest run tests/unit/offline-cpu-styled-primitives-admission.test.ts tests/unit/offline-cpu-primitives-admission.test.ts`로 실행한다.

실제 isolated resource 증명은 source 파일을 freeze한 뒤 새 private0700 evidence directory에서 `python3 tests/oci/offline-cpu-styled-primitives-resource-proof.py normal --evidence <private-dir>`와 `stall`을 각 한 번 실행한다. 고정 image의 Node 실행 harness만 사용하며 network/port/App/Worker/운영·restore volume은 전달하지 않는다. 실행 전후 image·source hashes·nonce/CID·read-only bind/tmpfs/cgroup을 확인하고 owner 자원만 정리한다. Stall은 120초 이후 kill overhead가 더해질 수 있으며 exit137만으로 OOM을 주장하지 않는다. 입력은 synthetic fixture이고 actual DXF 검사는 immutable backup 사본 전체 거부만 수행한다. Root 실제 browser/watchdog·전체 앱 검사와 independent QA 실행은 TestReport FUP3에서 구별한다. Manager 수용은 offline 검증 범위로 한정하며 exact-head PR CI와 Root 통합은 별도 gate다. 이 수용을 공개 제품 지원이나 pilot GO로 확대하지 않는다.

---

## FUP2 offline 후보 검증 도구 (2026-11-08)

새 도구는 `src/tests/oci/offline-cpu-primitives*.mjs` 및 `offline-cpu-primitives-resource-proof.py`이며 제품 upload/Worker/Scene 경로에서 호출하지 않는다. Node focused 시험은 `node --test src/tests/oci/offline-cpu-primitives.test.mjs`, resource controller의 Docker 없는 guard 시험은 `PYTHONDONTWRITEBYTECODE=1 python3 src/tests/oci/test_offline_cpu_primitives_resource.py`다. 생산 경로 admission regression은 기존 Vitest suite에 포함된다.

실제 resource proof는 별도 private0700 evidence에서 `normal`/`stall`을 각각 한 번 실행하고120초 watchdog을 관측한다. exact local image는 Node harness이며 App을 시작하거나 live env/DB/volume/socket/port를 전달하지 않는다. source4개를 freeze하고 digest·nonce/CID·mount/cgroup·receipt를 확인한다. image VOLUME/data는 empty readonly tmpfs로 덮어 anonymous volume을 만들지 않는다. timeout은120초 trigger와 bounded Docker kill overhead를 구별하며137만으로 OOM을 주장하지 않는다. owned container만 정리한다.

`offline-cpu-primitives-browser-server.mjs --evidence <private-directory>`는 설치된 dev dependency(esbuild)를 사용해 공개 synthetic fixture의 저장 후보와 세 고정 GET 파일만 localhost 임의 port에 제공한다. private 디렉터리는 새로 준비하고 Source DXF를 제공하지 않는다. fresh Playwright CLI context로 `window.offlinePrimitiveProof.restore`를 검사한 뒤 context·정확 server PID/loopback listener를 닫는다. 인증·계정 복구·원래 browser storage 재사용은 필요하지 않다. 실제 도면은 backup 사본의 전체 거부만 시험하며 변환된 CAD artifact/스크린샷을 만들지 않는다. 실제 결과/한계는 TestReport를 따른다.

---

## FUP1 격리 복원본 검증·보관 (2026-11-08)

기존 immutable archive에서 새 nonce-owned volume을 복원해 exact0.58 App/internal network/host port0으로 검증했다. fresh browser에만 singleton localhost SOCKS를 적용하고 실제 사용자 직접 로그인으로 source와 분리된 clone Session/업무 읽기를 확인했다. bridge는 HTTP header/body를 파싱·로깅하지 않으며 다른 목적지·source cookie 재사용을 허용하지 않는다. 브라우저 요청은 같은 origin의 GET와 정상 login/logout POST만 허용했다. 해당 origin을 일반 운영 App 접속으로 오해하지 않도록 검증 창에 임시 식별 안내를 표시했다.

현재 dedicated browser/bridge/clone App/network는 닫고 새 restore volume은 detached private 보관했다. 정상 UI logout은 완료되지 않아 clone DB 세션 폐기를 주장하지 않는다. 운영 브라우저·원래 App·기존 restore/backup은 유지했다. 재개는 보존 archive/hash·새 목적·소유 자원을 다시 검토하고 정상 계정 경로를 사용한다. 상세 결과·선택-column 비교와 초기 보완은 TestReport/FailureLedger를 따른다. CPU inventory CLI/시험은 test-only이며 production Worker/Builder/Schema 변경이나 배포·flags 승인이 아니다.

---

## ARV 검증 완료·재개 경계 (2026-11-08)

실도면 CPU eligibility와 정상 사용자 로그인 후 운영0.58 조회 결과는 TestReport ARV를 따른다. 사용자가 직접 로그인한 기존 browser context로 공개 CAD 목록·Location/Current·원본 일치·명시적 `renderer=dxf-viewer`의 표시 완료를 확인했다. 비밀번호/쿠키/session/setup code·credential header/body를 수집하지 않는다. Scene save/build/retry/edit는 실행하지 않았다. 운영0.58·기존 private backup과 detached restore volume을 보존한다. 원래 운영 서비스의 로그인 후 읽기 성공을 격리 restore clone의 인증 UI 성공으로 확대하지 않는다. CPU 지원 확대/READY 생성·0.61 배포·flags 변경은 별도 설계와 검증 대상이며 파일럿 NO-GO를 유지한다.

---

## OR58 실제 실행·보관 상태 (2026-11-08)

사용자의 실제 유지보수 응답 후 source0.58을 readonly 캡처하고 같은 App을8.545초에 healthy로 재개했다. 격리 restore/정확oldimage 내부 HTTP·시작 후 보존과 지원 cleanup을 수행했다. private recovery set은 source Docker volume 밖에 보관하며 원본으로 자동 복원하지 않는다. archive SHA256/시각/관측 제한은 TestReport U-225-OR58-ACTUAL-20261108을 정본으로 한다. backup/DB/CAD/authority/row 자료는 private0700/0600·Git/응답/CI artifact 제외를 유지한다. 검증된 detached restore volume과 private archive는 보존한다. archive/필요 receipt의 SHA 검증 사본은 원래 프로젝트의 ignored private data recovery 디렉터리에도 저장하여 feature worktree 정리와 분리했다.

이 snapshot 이후의 운영 변경을 backup 동등성 실패나 미래 RPO0으로 해석하지 않는다. 복구 시 해당 historical image pair·빈 source identity·schema/전체 hash와 새 목적지를 다시 검토한다. 이번 검증은 원본 덮어쓰기/0.61 upgrade/자동 rollback/flags 활성화 승인이 아니다. 독립 actual QA의 관측 범위 수용과 잔여 host-writer/업무 HTTP/READY/Owner 파일럿 판정은 분리한다.

---

## OR58 — 운영 0.58 동일 스냅샷과 격리 복원 계획 (2026-11-08, 실행 전 이력)

이 블록은 실행 전 작성한 계획의 이력이며, 현재 실제 실행·보관 상태는 맨 위 OR58 실제 실행 절과 TestReport ACTUAL 기록을 따른다. 준비 당시에는 stop/start 및 운영 데이터 변경을 수행하지 않았다. 당시 정의한 실행 packet의 실제 image/container/volume/install/schema·owned destinations·시간 상한·같은 원래 서비스 재개 결합 기준은 유지한다.

기존 helper 검토: `g7-upgrade.py`에는 backup-only action이 없다. auto/apply/restore는 실제 Compose App stop과 모든 running volume mount 검사를 수행한다. upgrade engine은 live DB 디렉터리에 hold/lock/journal/backup을 기록하고 대상에 따라 SQL/manifest를 바꾼다. `createRecoverySet`의 SQLite backup은 CAD/manifest와의 live atomic snapshot을 제공하지 않는다. `g7-deploy.py`의 same-release 실행은 NOOP/restart이며 독립 backup이 아니다. 따라서 이번 작업을 위해 upgrade/apply 또는 live restore helper를 호출하지 않는다.

최소 절차는 (1) 정확 inventory/공간/비공개 evidence와 독립 resource 계획 검토 (2) 짧은 maintenance에서 기존 App graceful stop, 다른 source-volume writer 없음과 host writer 경계 확인 (3) readonly source mount로 DB/WAL/SHM+CAD/Scene+설치 identity를 private 외부 capture에 보존·전후 hash 비교 (4) 정확 같은 original container 즉시 재시작·healthy 확인 (5) 새로운 빈 owned volume에서 capture 복원 및 DB/파일 비교 (6) 정확 old image ID를 새 namespace/internal network에서 host port 공개 없이 시작하고 허용된 readonly HTTP 비교 (7) QA/Manager 수용이다. snapshot copy/recovery는 original volume에서 수행하지 않으며 old App/new schema 혼용0이다.

`src/tests/oci/or58-proof.py`는 이 운영 대상에 한정한 시험 도구다. 기본 `plan`은 읽기 전용 helper로 현재 설치를 검사하고 private `packet.json`과 hash를 만든다. App stop20초/capture30초/healthy 확인60초, 전체120초 예산 중 재시작70초를 우선 확보한다. 정상 실행 예산이며 Docker daemon/호스트 장애에도 가용성을 보장한다는 뜻이 아니다. `capture`는 해당 packet hash·별도 Root maintenance authorization·host writer attestation을 모두 요구하고 한 번만 시도한다. 성공·실패 모두 같은 original container 재개를 우선하며, 복원은 서비스가 healthy인 뒤 별도 action으로 수행한다. 재개 확인 실패 시 실제 상태를 보고하고 임의 교체·자동 원본 복원은 하지 않는다.

이후 `restore`→`startup`→`cleanup`은 같은 packet에 결합한다. fresh volume은 nocopy/명시적 UID10001로 초기화하며, captured historical App/Migrator tag 쌍과 빈 sourceCommit을 검증해 old App에 전달한다. helper/부분 startup 자원은 CID·nonce journal을 근거로 정리하고 외부 자원을 추정 이름으로 삭제하지 않는다. cleanup은 검증 clone/network를 제거하고 private backup과 restored volume은 독립 검토를 위해 보존한다. 인증된 업무 조회 및 startup 후 logical readback은 별도 결과로 기록한다. 시험은 `python3 src/tests/oci/test_or58_proof.py`이며 fake-only 결과를 실제 Docker/운영 결과로 대체하지 않는다.

OR58 startup의 호스트 loopback publish 가정은 실제 임시 시험에서 실패했다: 요청한 HostConfig.PortBindings는 있었으나 NetworkSettings.Ports는 null이었다. 이 결과를 HALT로 보존하고 외부 연결 차단을 완화하지 않는다. startup은 internal network·host port 공개0을 검증한 후 정확 clone CID에서 비루트 `docker exec node`로 `127.0.0.1:3000/api/health`와 `/api/g7-runtime/status`를 요청한다. 이는 컨테이너 내부 HTTP 시험이며 호스트 경유 접근이나 인증된 업무 조회 성공을 뜻하지 않는다. [Docker exec](https://docs.docker.com/reference/cli/docker/container/exec/)와 [internal network](https://docs.docker.com/reference/cli/docker/network/create/)의 공식 계약을 참고하며, 특정 daemon의 port 동작은 이번 관측 범위로만 기록한다.

일관성은 writer0 epoch와 전체 capture 동등성으로 입증한다. 정지 상태 raw DB/WAL/SHM을 함께 보존한 뒤 disposable copy에서 SQLite recovery/backup을 수행할 수 있지만 live source checkpoint나 파일 정리로 대체하지 않는다. 중간 실패 때 불완전 capture는 미수용으로 남기고 원래 서비스 재개를 우선한다. 예기치 않은 writer/설치·이미지 변화/부족한 공간/원래 restart 실패는 HALT 및 실제 상태 보고이며 임의 수정·자동 upgrade·원본 restore0이다.

도구의 합성 actual happy path와 두 실패 주입은 수용됐으며 실제 운영 snapshot을 대신하지 않는다. 검증된 restore1개/private 증거를 보존하고 임시 실행 자원은 exact ID/nonce로 정리했다.

계획 당시에는 정지 시간/구체 capture packet이 미정이었다. 이후 실행 가능한 packet·독립 검증·정상 소스 통합을 완료하고 사용자에게 중지 구간을 확인했으며, 실제 `진행하세요` 응답 뒤 한 번 실행했다. 이 과거 승인 대기를 현재 미정 상태로 읽거나 같은 실행에 중복 승인을 요구하지 않는다. 후속 별도 운영 변경은 그때의 범위/시점을 검토하며 TC와 RPO 표현 기준은 TestPlan OR58을 따른다.

---

## #225 검증된 이미지 조회 및 운영 HOLD (2026-11-08)

비공개 `ghcr.io/planner77/layoutmanager`의 `0.61.0`/`0.61.0-migrate`/`0.61.0-cpu-worker`를 실제 게시·승격했다. source A와 code B는33f377이며 정확 immutable digest는 TestReport U-225-REGISTRY-20261108의 단일 표를 기준으로 한다. 후보의 원문 graph/서명/digest runtime을 검증했고 version3개는 같은 raw manifest bytes를 가리킨다. 최신 source 문서 commit과 이미지 source commit을 혼동하지 않는다.

기존0.60/latest 및 자동 publisher HOLD/보호 정책/legacy disable을 유지한다. 현재 이미지 출고는 운영 배포·flags 활성화·Git tag/latest 교체·rollback 실행 승인이 아니다. 다음 최소 단계는 운영0.58의 동일 스냅샷 backup/schema/RPO/restore/old App start 근거 확보와 파일럿 재판정이다. 현재 GO-PILOT NO-GO·운영 DB/CAD/Volume/.env 변경0/두 이슈 OPEN을 유지한다. 기존 실패 후보나 소진된 두 진단 packet은 재생하지 않는다.

---

## #225 DOT — 구조 진단 완료 후 실행 경계 (2026-11-08)

새 taxonomy diagnostic42392837552/packet97218a2d는 실제 환경 review 후 POST1회·202·정제 artifact를 남겼다. singular prefix의 opaque ID에서 dot 분류를 관측했지만 URI 원문·식별자 의미/점 위치/개수는 미확인이다. 이 budget과 이전7f는 소진됐으며 follow/PUT/cancel/delete/retry0을 유지한다. 추가 진단 POST는 필요하지 않다.

수리는 singular ID의 bounded 문자 허용만 보완한다. 새 source QA/필수 CI/정상 Main 뒤 새 candidate packet과 별도 실제 protected 환경 review로 게시를 검증한다. 실패70c2/fdfd의 재생·승격0, 자동 latest/Git tag·운영 배포/rollback0. 기존0.60/latest 불변 및 정식3태그 부재를 진단 후 pull-only로 재확인했다. 정확 근거는 TestReport, DOT AC는 TestPlan을 따른다.

---

## #225 TAX 실행 경계 — 새 후보2도 실패 (2026-11-08)

candidate42388044377/packetfdfd9020은 CA_UPLOAD_LOCATION_REFUSED로 실패해 재생·승격 입력으로 사용하지 않는다. 실제 후보/정식 태그 부재 및 기존0.60/latest 불변을 재조회했지만 원202 upload session의 상태는 unknown이며 삭제·재시도하지 않았다. 이전 diagnostic7f의 단일 budget도 소진됐다.

후속 taxonomy는 새 source/독립 QA/필수 CI/Main/구체 packet/별도 실제 환경 review를 요구하는 새 진단이다. 같은 고정 endpoint의 빈 POST1회만 허용하며 PUT/follow/tag/delete/retry0, opaque 값 비저장을 유지한다. 지금은 코드 준비이며 추가 요청은 미실행이다. TestPlan의 TAX AC와 TestReport 실제 근거를 따른다. 운영 변경과 파일럿은 계속 보류다.

---

## #225 FS — URI 보존과 descriptor에 묶인 업로드 (2026-11-08)

기존 단일 진단 packet7f/run42383905261은 소진됐고 재실행하지 않는다. 관측과 공개 GHCR route 근거를 구별해 최소 호환 수리 후 전체 CI/Main을 다시 검증한다. 발급된 raw URL은 메모리에서만 한 blob과 결합해 한 번 소비하며 `_state` 등을 decode→encode로 바꾸지 않는다. fragment/userinfo/다른 origin·repo·manifest/모호한 query와 재생은 거부한다. 새 후보는 실패한70c2와 별개의 nonce/packet/source/run **attempt1**로 검토한다. 기존0.60/latest와 정식3 ref를 사전·사후 재조회하고, 부분/불확실 결과는 원장 보존 후 HALT한다. 운영 배포/자동 rollback의 권한이 아니다.

---

## #225 UL — 업로드 Location 거부 후의 진단 경계 (2026-11-07)

실패한 candidate42378293644와 packet70c2를 재사용하지 않는다. 먼저 derived candidate3와 final3의 실제 ref 및 기존0.60/latest를 pull-only로 확인한다. Root가 관측한 기존 OAuth는 조회 권한만 있어 local POST를 수행하지 않았다. 새 protected Main 진단은 같은 환경의 실제 run/job/packet review 후 고정 blob-init POST를 한 번만 전송하고 원본 주소를 따라가지 않는다. 원본 Location/opaque path/query 값/인증은 기록하지 않으며 정제 metadata 한 파일만 검토한다. 이 자료는 후보 artifact·서명·이미지 출고의 대체물이 아니다. 목적·AC는 TestPlan, 실제 실패/관측은 FailureLedger/TestReport를 따른다. 정식 manifest·별칭·운영 데이터 변경은 이 진단 범위가 아니다. 기본 `registry_upload_diagnostic.py plan`은 전달된 packet의 로컬 검증만 수행하며 credential/HTTP0이다. workflow의 diagnose 실행에는 새 exact Main/full CI packet 및 해당 run의 별도 실제 환경 review가 필요하다. artifact의 RESPONSE_OBSERVED/PASS는 구조 관측 성공이며 실제 upload-valid/publish 판정이 아니다.

---

## #225 P1-D — 실패 직후의 bounded 진단 (2026-11-07)

PR CI-owned App에서 시험이 실패하면 정리 전에 `P1D_DIAG:APP_STATE`의 고정 status/running/OOM/restart/exit와 health HTTP 상태를 확인한다. inspect와 health는 각2초로 제한하며 임의 필드·env·본문·log dump를 출력하지 않는다. Admin Site revoke 실패 시 `P1D_DIAG:ADMIN_SITE_REVOKE_FAILED`에는 고정 route와 UTC 시작/실패 시각만 남고 기존 오류·POST 횟수·보안/수용 assertion은 유지한다. 진단 실패가 정리를 막지 않는다. CI678 원인 UNKNOWN과 로컬 미재현의 실제 근거는 [FailureLedger](FailureLedger.md), 검증 결과는 [TestReport](TestReport.md)를 따른다.

---

## #225 — 실제 통제 검증 완료 범위와 게시 전 호환성 수리 (2026-11-07)

Work1–3의 실제 결과·원장·26건의 조회 전용 감사 수용 한계는 [TestReport](TestReport.md)의 U-225-CONTROLS-20261107이 정본이다. Main `62dcd3b5`에서 Owner/Actions 기본 권한12건과 실제 거부14건을 관측했고, 같은 Ruleset ID의 최종 Main/v* 보호 및 소유 fixture 정리를 완료했다. strict helper PENDING을 PASS로 바꾸지 않는다. 이후 source에서 CP helper/정책 byte 동일성과 live final policy를 확인하며 이미 수행한 변경 요청을 재실행하지 않는다.

- 패키지 UI의 Actions Admin/상속/members 없음은 Owner 보고이고 API 응답과 구별한다. 기존 publisher disabled/고정 inventory 및 accepted diagnostic witness를 유지한다.
- 후보와 승격은 서로 다른 fresh attempt1 run/packet/job/source/Environment review를 실제 API로 연결해야 한다. 기존 Work1–4 승인 아래 concrete packet 검토 후 Root가 Owner credential로 플랫폼 review를 수행할 수 있지만 **Owner 위임 agent action**으로 기록하며 새 인간 클릭이나 독립2인 승인이라고 부르지 않는다. 후보 review를 승격에 재사용하지 않는다.
- GHCR root의 정확 placeholder challenge를 허용해도 실제 token URL/realm/service/요청 package pull,push scope는 고정한다. 임의 challenge-derived URL/scope, header 전달·credential fallback을 허용하지 않는다.
- 0.60 App/Migrator 실제 registry readback과 historical signed loopback recovery는 **registry-only** 출고 중단 기준 자료다. 운영0.58의 실제 동일 snapshot 복구 증거가 아니며, candidate/final manifest 게시를 운영 deployment/rollback 또는 GO-PILOT으로 대체하지 않는다. 부분/불확실 결과에는 자동 retry/delete/overwrite/rollback을 하지 않는다. 현재 정식0.61 3태그는 부재, 후보 게시0.

---

## #225 MS — PR 병합 거부의 server proposal 검증 경계 (2026-11-07)

Squash merge 거부의 Rule Suite after-SHA는 요청한 PR head가 아니라 GitHub가 만든 후보 commit일 수 있다. 실제 PR249 실패 Suite/후보 Git commit readback을 FailureLedger/TestReport에 보존했다. merge case에서만 정확 live PR id/number/base/head·원래 actor/ref/before/time/active expected-rule/context·suite PR metadata를 먼저 확인하고, 해당 관측 후보 SHA의 고정 repository GET을 좁게 허용한다. 후보 returned SHA/단일 before-parent/exact head tree를 검증하며, 일반 Ref 작업의 exact after-SHA 규칙은 그대로다. 알 수 없는 후보/부모/내용/PR 연결이나 모호한 여러 Suite는 PASS로 만들지 않는다. 이전 source CI674 성공과 새 변경 source의 required CI를 구별한다.

---

## #225 — 인증 복구 후 실제 실행 상태와 API 계약 보완 (2026-11-07)

기존 Owner 로그인과 package read scope가 복구됐고 독립 Rule Suite reader는 실제 list/detail을 통과했다. Environment `issue225-candidate-publish`(26560473351)는 기존 제안의 설정을 적용해 실제 Owner 단독 승인/Main branch 전용/관리자 우회 금지로 구성됐다. 생성된 설정은 같은-run 실제 review를 대신하지 않는다. 패키지14938097은 private이며 metadata GET은 writer/다른 repo Actions grants 전체 목록을 제공하지 않는다. Owner의 화면 확인 보고에는 Manage Actions access `layoutManager=Admin`, source repository inheritance checked, Inherit Access members empty가 포함된다. REST의 repository collaborator Owner1/teams0/default workflow read와 이 UI 보고를 구별해 writer inventory에 결합한다. Owner 관리자 재활성화 권한·독립 두 번째 사람 부재는 유지되는 한계다.

Legacy publisher355693716은 실제 `disabled_manually`로 전환됐다. 과거 Main160 run42075718479만 대상으로 한 첫403 probe의 사유는 미보존/UNKNOWN이고, 별도 단일 진단은403 `Unable to retry disabled workflow`와 unchanged attempt1/source/inventory를 보존했다. 변경 전 helper는 둘 다 미분류 실패다. 새 exact-message classifier를 검증·통합한 뒤 저장된 두 번째 진단만 별도 수용 receipt로 대조한다. 세 번째 probe/자동 retry/re-enable/cancel은 수행하지 않는다. read-only `main-hold.yml`은 유지되며 legacy publisher가 disabled이므로 해당 publisher Main workflow의 새 실행을 기대하지 않는다. 새 PR required CI 및 별도 Main HOLD 결과를 구분한다.

Rule Suite의 최상위 `result`가 active suite 판정이며 `evaluation_result`는 별도 선택 필드다. 실제 active failed Suite에는 후자가 없을 수 있다. 이번 보완은 exact fail/기존 actor·ref·SHA·time·expected active rule·live Ruleset을 모두 유지하고 선택 필드의 absence만 허용하며, present conflict/unknown/list-detail mismatch는 계속 실패한다. full controlled-ref proof는 새 source의 QA·required CI/Main 통합 후 fixture/packet/source/policy/ref/readiness를 다시 고정한 뒤 진행한다. 과거 e723의 child commit/26-case staging은 미래 Main의 실행 자료로 재사용하지 않는다. 상세 실제 근거/문제는 TestReport/FailureLedger를 따른다.

---

## #225 — 승인된 Work 1–4 실행 재개와 실제 인증 장애 (2026-11-07)

사용자가 Work 1–4 진행을 승인했다. 현재 실행 기준은 Main `e723d98905953298a9cb5b080a9081b72d963f87` / tree `e0b4375bf2ea317a56092adc369e25b6cc598a79`이며, TC/완료 경계는 TestPlan `TP-225-AUTHORIZED-EXECUTION`을 따른다. 실제 관측은 TestReport와 FailureLedger가 정본이다. 과거의 포괄적인 실행 미승인 문구를 반복 승인 사유로 사용하지 않는다. 아직 없는 exact candidate digest, signed packet 또는 플랫폼의 실제 Environment review를 승인된 것으로 만들지 않는다.

실행 환경에서 기존 `.env`와 Git credential helper의 인증은 GitHub REST에서 각각 HTTP401이었다. `gh`의 Owner 로그인과 `CP_READ_TOKEN`은 없었고, 연결 앱의 Rule Suite GET은 HTTP403이었다. 연결 앱은 Environment 및 Workflow metadata endpoint를 지원하지 않았다. 이 결과는 보호 규칙에 의한 Ref 거부나 GHCR 권한 검증 결과가 아니다. 인증정보 원문·header·credential URL은 출력하거나 보관하지 않았다.

재개에는 **기존 Owner 인증**이 필요하다. 이 환경을 사용할 경우 Owner가 `gh auth login --hostname github.com --git-protocol https --web`으로 로그인한 뒤 실제 repository identity 및 Rule Suite list/detail을 확인한다. 토큰을 채팅·명령 인수·문서에 넣지 않고, 이미 권한 있는 credential만 secured process의 `CP_READ_TOKEN`으로 전달한다. 로그인 성공만으로 Administration:read 또는 package/Actions/Environment 권한 성공을 주장하지 않는다. Owner 로컬 PC에서 수행할 경우에도 packet의 정확 clean source와 네 policy hash를 먼저 검증한다.

Root는 원래 작업 폴더의 미커밋 변경을 보존하고 별도 documentation worktree 및 정확 Main의 clean source worktree를 만들었다. 무비밀 packet/GET 증거/검증 영수증은 원래 저장소의 Git 제외 `data/release-proof/issue225-execution-20261107/`에 보관한다. 이 자료는 draft/로컬 준비이며 full control proof 또는 release packet이 아니다. required-CI denial의 실제 PR 번호, fresh legacy inventory, 실제 Environment ID/설정·writer inventory·candidate receipt/digest 등 미관측 값은 PENDING으로 남긴다.

인증 복구 후에는 현재 Main·policy snapshot·owned ref 부재를 다시 GET하고 packet을 재검증한다. 성공적인 independent reader 이후에만 capability→controlled denial→같은 Ruleset의 final 복원·정리를 수행한다. 그 다음 legacy publisher/권한/Environment 검증, candidate 및 별도 exact-digest promotion/run review를 순서대로 진행한다. 실제 출고 수용 전 제품 Scene flags OFF, >=0.61 GHCR HOLD와 GO-PILOT BLOCKED를 유지한다. 운영 upgrade/start는 이 로컬 준비의 결과로 실행하지 않는다.

---

## #248 / #231 — Controlled-ref independent Rule Suite reader preflight (2026-11-07)

Before an Owner-approved controlled-ref mutation, a **local Owner outside Actions** with an existing GitHub credential that can read repository Rule Suites executes the separate GET-only preflight. It uses `CP_READ_TOKEN` only in the Owner's secured shell, not a Workflow secret, artifact, code, public log or the Actions `GITHUB_TOKEN`. `CP_READ_TOKEN` may be an already-authorized credential; do not create or paste a new PAT by default. The packet must first be finalized/reviewed with actual source/tree/initial/final policy SHA and approved exact ref names.

```bash
# From a clean checkout at the packet's exact, approved source commit.
# Set CP_READ_TOKEN securely in the local environment without echoing it.
python3 src/tests/oci/cp-control-proof.py \
  --packet /secure/issue225-control-packet.json \
  --packet-sha256 '<exact-packet-sha256>' \
  --actor owner --phase capability \
  --output /secure/issue225-control-readiness.json --readiness-check
```

This request uses only bounded GET of repository identity and Rule Suite first page+exact sample detail. It must report `CP_INDEPENDENT_READER_PREFLIGHT_PASS`; a 401/403, empty/incomplete list, missing detail, local source drift, wrong repo/Owner or absent token fails without any Ref write. Sanitize before retaining only `packetSha256`, `sourceCommit`, sample suite ID and `READ_ONLY_READINESS_NOT_OWNER_APPROVAL`. This is *reader capability*, never Owner approval, rule-denial PASS, or permission to alter current Rulesets.

The local Owner `--execute` path repeats independent readback before its first write. **Actions proof workflow does not receive this privileged reader token**; its separate Owner predispatch check/receipt and exact external approval are mandatory operational gates. Inability to obtain independent Admin:read evidence means keep Actions dispatch **HALTED**; do not work around via higher write permissions on `GITHUB_TOKEN`. Actual Rule Suite list/detail/ref actor/time/rule evaluation and unchanged Ref remain required after any independently approved denial attempt. The current GitHub connector has returned 403 and cannot complete this step; obtain read access via existing authorized Owner local CLI or approved narrowly scoped integration permission first.

The API may reorder rules; exact unique `type` rather than list position is compared. GitHub branch PR GET must explicitly prove `required_reviewers=[]` and extra unattributed approval false; Tag update's omitted branch-only upstream property is permitted but its type/target and any extra parameters are not presumed safe. Unknowns still HALT. No Ruleset/initial-prefix edits, test refs, GHCR/Tag/legacy/Environment/publish/Owner GO are performed by this source repair; #231/#225/#218 remain OPEN, Scene flags OFF and v0.61+ HOLD.

---

## #231 current GitHub protection state and protected-Main smoke (2026-11-07)

The current API readback supersedes older historical paragraphs below that said the Ruleset payloads had not been applied. [Main Ruleset #26731716](https://github.com/planner77/layoutManager/rules/26731716) and [Tag Ruleset #26731135](https://github.com/planner77/layoutManager/rules/26731135) are now both **ACTIVE**, with exact `main` and `v*` target patterns, no configured bypass actors, and branch `protected=true`. The exact live Main required status is `Typecheck, lint, test, build, E2E` (GitHub Actions App 15368, strict up-to-date), PR conversation resolution and squash merge, force-push/deletion restrictions. Actual readback, including both live rule IDs and scope, is documented in [TestReport](TestReport.md).

Before treating #231 as complete: require a minimal documentation-only PR with actual hosted CI, live Squash Merge under the newly ACTIVE Main rule, Main CI plus GHCR HOLD skip, and separate Owner-approved isolated control-ref denial evidence for protected tags/Main operations. Existing final JSON excludes the `issue225-control-*` fixture prefix; to test denial there, obtain a *new* explicit Owner approval for a controlled initial-prefix ruleset update and subsequent exact final-pattern restoration. Never mutate real `main` or release `v*` refs as test probes. Exact ruleset readback alone, 403, or a local mock is not a denial proof.

Existing package/Actions writer inventory, legacy Workflow disable/rerun-denial, candidate Environment effective approval and release GO remain separate and **UNVERIFIED**. No automatic change to GitHub policies, GHCR, tags, feature flags or operation data is authorized by this docs-only smoke. Keep #225/#218/#231 OPEN, GO-PILOT BLOCKED, both product Scene flags OFF and v0.61+ GHCR HOLD.

---

## #225 LI — LP inventory 고정30 pagination·bounded read 유지 (2026-11-06)

기존 LP helper의 실제 GET-only inventory 준비는 Main11532/helperc849에서 page100 응답이1MiB를 넘어 packet 작성/disable/probe 전 `LP_RESPONSE_TOO_LARGE`로 중단됐다. Root의 별도 안전 측정은 total164/page100=1,267,824B, page30=379,253B를 관측했으며 **전체 actual inventory는 완료하지 않았다**. 새 source는 workflow-run/job 목록 모두 정확 `?per_page=30&page=N`으로 나누며 client의1,048,576B cap·`read(1_048_577)`·timeout30s·redirect 거부와 route/Owner/source·두 fixed mutation 경계를 유지한다.

page별≤30 rows/안정 total_count·실제 합계/최종 short page를 모두 확인한다. 정확30 배수는 다음 빈 page까지 읽고, 기존100-page bound에서 끝나지 않으면 INCOMPLETE다(3000 rows가 정확 full100 pages여도 추가 exhaustion을 관측하지 못했으므로 FAIL). page30도 cap을 넘거나 total 변경/truncation/duplicate/active·unknown/safe-run 누락이 있으면 inventory/Owner-control PASS를 만들지 않는다. cap 증가·자동 page fallback/retry·disable/probe/추가 credential 설정은 없다.

로컬 synthetic client regression은 실제 `GitHub.request`의 cap/decoder를 그대로 통과하지만 live GitHub inventory나 Owner approval의 증거가 아니다. 후속 Root의 repaired GET-only inventory는 별도 Manager 승인/readback이며 packet 승인/disable/probe와 분리한다. Root proof4의 source11532는 고정돼 있고 미래 수정 LP helper를 attestation한 것으로 재표시하지 않는다. 후속 Owner packet은 실제 사용 helper/source/hash와 변경하지 않은 proof dependency의 lineage를 구별하고 정상 code/QA/CI/Main gate를 따른다. 실제 controls/Actions grants·환경/GHCR·Owner release GO는 계속 별도다.

---

## #225 PN — 실제 opaque stderr의 정확 framing 보존 (2026-11-06)

실제 proof3 실패와 Root의 별도 read-only failure control은 구별한다. run42114901223은4-subject signing 뒤 wrong-workflow negative에서 실패했고 full6 negative/최종 verification metadata는 미완료다. Root는 exact6-file ZIP/hash를 확인한 뒤 실제 project4 same-bundle positives와 app before/after, ONE wrong-workflow의 exit1/빈 stdout을 독립 관측했다. 전체 proof/출고 GO는 아니다.

확인된 전체 stderr는 정확45 bytes `b'\nError: verifying with issuer "sigstore.dev"\n'`, SHA-256 `486941643d59bcaec905305a9ad2843539956d60f735745f77a05db562cfda19`다. public upstream 원본도 byte-identical이며 issuer 차이 가설은 반증됐다. Root의 safe-line 전달과 Manager의 splitlines/strip 비교가 leading LF를 버렸고 이전 독립 fixture도 실제 전체 stderr 대신 한 줄만 보존했다. 진단 요약을 actual full-byte 계약으로 간주하지 않는다. 원 raw material/CLI output은 ignored private 경로에 유지하고 공개 문서에는 이 알려진 안전 frame·길이/hash·제한만 남긴다.

verifier는 기존 bare/단일 trailing LF 형식과 **leading1 LF+quoted wrapper+trailing1 LF**의 세 유한 exact형식만 받는다. strip/lstrip/rstrip·정규식 whitespace 정규화/임의 issuer/generic nonzero fallback은 없다. 두 고정 signer·certificate/4-subject·binary/bundle/original/probe·intended argv/mismatch·전후 positive gate는 그대로다. 실제 source 수리의 local fake PASS 뒤 Manager/독립 QA/새 combined CI/Main 및 별도 proof GO가 필요하며 동일146 source의 blind 재dispatch·재서명은 이번 범위에 없다.

---

## #225 RF-C — exact-digest packet·승격·부분 상태 대응 (준비, 실제 실행 미승인)

로컬 `python3 src/tests/oci/release_promote.py`는 credential/HTTP0의 NOT_READY plan이다. `template`은 unknown slot을 포함한 검토용 JSON을 출력한다. `build --input <explicit-local-preparation.json>`은 명시한 candidate artifactDirectory의4개 file SHA/receipt와 별도 artifactMetadata·roles·promotion·environment·controls·rollbackBaseline·nonce에서 packet을 만든다. `plan --input <explicit-local-packet.json>`의 REVIEWABLE_PACKET_ONLY도 Owner GO가 아니다. 실제 candidate/controls/환경/CI/rollback 값이 없으면 NOT_READY로 남기며 future promotion runId를 꾸미지 않는다.

실행 전 별도 Owner packet에는 candidate source/tree/workflow A와 성공 attempt1 run/artifact ID·server digest·정확4 files SHA,3-role top media/size/raw digest/config/platform digest, promotion Main/source/tree/workflow B/full CI·same-tree archive 관계, 기존 환경 ID/config/API-vs-UI bypass evidence와 controls/rollback baseline을 넣는다. package inheritance YES/no explicit users는 사용자 정보이며 Actions grants UNKNOWN은 readiness blocker다. controls hash/`INCLUDED_IN_OWNER_REVIEWED_WRITER_INVENTORY`는 **외부 자료를 Owner가 검토할 연결 상태**이지 helper의 live policy/모든 writer 검증이 아니다. 실제 legacy ID355693716 disabled_manually와 모든 보존 run completed는 별도로 GET한다. 새 PAT/principal·환경/정책 설정을 자동 요구/변경하지 않는다.

나중의 승인된 dispatcher는 POST 전에 실제 existing protected environment GET를 확인해야 한다. workflow는 별도 readonly 환경 preread job과 각 job의 독립 init 뒤 기존 `issue225-candidate-publish`를 **새 promotion run의 Owner review**에 사용한다. contents:read/actions:read/packages:write만 두며 id-token/attestations write는 없다. exact artifact ID/run/repository를 pinned download-artifact로 private 경로에 받고 네 파일 allowlist/hash·고정 candidate crypto/VN와 GHCR config/layer/raw SHA graph를 다시 확인한다. ZIP server digest는 API 값과 packet의 일치를 검증하며 다운로드 SDK 경고만을 cryptographic proof로 취급하지 않는다. 개별 파일 SHA+진짜 서명 검증이 별도로 필요하다. 실제 필드가 미노출/다르면 FAIL/PENDING이다. 기존 pinned gh archive/checksum을 사용하며 builtin token은 지정 API/registry/CLI 단계와 isolated GH_TOKEN 경로에만 전달한다.

final App0.61.0/Migrator0.61.0-migrate/Worker0.61.0-cpu-worker만 대상이다. all absent는 graph/crypto 이후 새 exclusive/fsync attempt로 raw bytes/Content-Type을 복사하고 all exact는 검증과 최종3-ref readback 뒤 NO_OP다. partial/unknown/rewrite/ambiguous PUT/readback/journal 실패는 후속 PUT 없이 HALT/PARTIAL/UNCERTAIN으로 남긴다. source/digest 재빌드, blob upload/by-digest manifest PUT·delete/overwrite/retry/alias/Git tag/deploy/자동 rollback은 없다. 순차 관측은 CAS가 아니며 외부 writer 경쟁은 별도 통제다.

실패 후 always artifact의 `progress.json`에는 packetSHA/actual promotion run, A/B source, expected final refs/digests 및 journal의 attempted/confirmed만 남긴다. 이는 새 registry readback이 아니며 private journal을 외부 영구 ledger라고 부르지 않는다. operation receipt는 성공/NO_OP 때만 closed schema로 추가한다. partial이면 기존0.60/운영/alias·HOLD를 그대로 유지하고 **정확3 final을 읽기 전용으로 재조회**하여 packet/보존 progress와 대조한다. 자동 누락 채우기/삭제/되돌리기를 실행하지 않는다. runner-local journal 유실·writer/권한·rollback baseline 미확정이면 복구 승인도 보류하고 새 변경은 별도 Owner 승인으로 분리한다. job가 강제 종료되면 always artifact 보존도 보장할 수 없으므로 Owner의 원 packet과 기존 baseline을 별도로 보관해야 한다.

이번 검증은 local fake/static뿐이다. 실제 candidate receipt/환경 review·GHCR/정식 승격·복구/Owner GO는 이후 Manager→독립 QA→fresh CI/Main 및 별도 exact packet 승인 전 NOT RUN이다.

---

## #225 VN — 두 고정 verifier의 negative evidence 운영 경계 (2026-11-06)

RP/candidate는 기존 고정 signer/source/Owner/role guard와 pinned gh2.103.3 검증을 유지한다. 각 negative 직전·직후 원본을 같은 bundle로 실제 CLI 검증하고 certificate의 immutable IDs/source/workflow/ref/run/attempt/github-hosted·정확4-subject map을 다시 확인한다. binary/bundle/original/probe SHA와 정확 argv 차이를 결합하고 마지막 metadata 전 전체 원본 subject bytes도 다시 확인한다. 성공 receipt/predicate/boolean은 signature witness나 Owner 승인이 아니다. 별도 genuine positive가 실패하거나 material이 달라지면 verification metadata를 새로 만들지 않는다.

공개 `negativeEvidence`는 `cliRejectionBoundary`와 `cliInternalCause`, `ownPolicyMismatch`를 분리한다. 정확 issuer-only wrapper의 workflow/tampered-manifest/tampered-receipt 거부는 `OPAQUE_ISSUER_WRAPPER_REJECTION`/`UNOBSERVABLE`이며, 고정 cert signer 또는 signed subject SHA에서 계산한 자체 정책 불일치만 별도로 설명한다. source/signer-digest/ref는 specific causal diagnostic을 요구한다. raw CLI JSON/stderr·원본 registry config/layer·private bundle control material은 private 경로에만 두고 공개 allowlist를 유지한다. 진단 강화 목적으로 debug/신뢰완화 flag·credential 전달 범위를 넓히지 않는다.

새 combined source의 로컬 fake/static PASS 뒤 Manager→독립 QA→fresh required CI→정상 Main 통합이 필요하다. 이후 별도 승인된 단일 project proof에서 genuine OIDC/전후 CLI 검증과 **job 종료 뒤** actual artifact inventory를 확인해야 한다. upstream control은 project proof가 아니며 environment/Owner review·legacy disable·candidate push·최종 version 승격 GO도 각각 별도다.

---

## #225 RF-A/B candidate publisher — code-only 검토 경로 (2026-11-06)

현재 이 경로의 실제 환경 설정·Owner review·candidate dispatch/GHCR/OIDC는 **NOT RUN**이다. `python3 src/tests/oci/candidate_publish.py`의 기본 동작은 HTTP/credential/mutation 0인 plan이다. explicit `--packet <local JSON> --packet-sha256 <hash>`는 입력 계약만 검사한다. 실행 flag, packet hash, UI 관측 JSON 자체는 Owner 승인이나 인증 증거가 아니다. [RA01–10](TestPlan.md)의 Manager/독립 QA/필수 CI 수용과 별도 구체적인 Owner 승인 전 publish 모드를 실행하지 않는다.

후속 승인 packet은 정확 Main source/tree/workflow, nonce, 완료된 full PR CI run/attempt/head/archive/tree, package14938097/private, roles3개, source와 **실제 dispatch run ID에서 해석할** `candidate-{sourceCommit}-{runId}-1-{role}` template, 환경 ID/config hash, 정책·writer inventory·LP·rollback evidence hash 및 중단 절차를 결합한다. 제출 시점에는 새 run ID가 없으므로 이를 packet에 미리 만들지 않는다. plan과 publish run title은 다르며 publish packet SHA를 run title과 job name에 고정한다. 같은 packet을 사용한 다른 publish dispatch가 있거나 재실행 attempt>1이면 거부한다. PR head/archive와 squash Main source가 달라도 Git tree 및 archive→head 관계가 검증되면 각각의 실제 ID를 구별해 기록한다. 짧은 Main HOLD 성공은 full PR CI의 8개 required job 성공을 대신하지 않는다.

환경 설정 검토안은 [issue225-candidate-environment.review.json](../src/deploy/release-control/issue225-candidate-environment.review.json)이다. 자동 적용 경로는 없다. Owner가 후속 별도 승인 범위에서 `issue225-candidate-publish`의 Owner reviewer45478892, `prevent_self_review=false`, admin bypass 불허와 exact Main custom branch policy를 실제로 설정·조회해야 한다. **후속 승인된 dispatch POST 전에 실제 기존 environment GET/config 확인을 먼저 완료**한다. Owner-only이므로 독립적인 두 번째 사람 승인을 주장하지 않는다. 선행 read-only job은 환경 보호의 사전 조건이며, 실제 플랫폼의 environment 생성 시점은 관측하지 않았으므로 auto-create 차단을 보증하지 않는다. publish job 진입 뒤 실제 같은-run approved review history·Owner actor·attempt1·source·job/title packet SHA를 다시 검사한다. API에 없는 approval timestamp나 inputs를 만들어 비교하지 않는다.

`can_admins_bypass`는 현재 공개 OpenAPI schema에는 없지만 pinned [go-github](https://github.com/google/go-github/blob/8faf3710aca87baf2d3e2d86733b829b9cf5b75a/github/repos_environments.go)와 [Terraform provider](https://github.com/integrations/terraform-provider-github/blob/1b9c5c13eb840a72c99d088f3bf3b5e00b950c04/github/resource_github_repository_environment.go)가 read/write를 구현한다. 실제 GET boolean false를 우선 사용하고 true는 UI record로 덮어쓰지 못한다. 미노출/비boolean이면 Owner가 실제 [environment UI](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)를 관측한 별도 record의 repo/environment ID·이름, false 값, Owner observer, 시각·named UI source와 bytes SHA를 packet에 결합해야 한다. 이 record는 24시간 내 관측을 요구하며 API 확인값과 별도 origin으로 기록한다. 실제 UI 관측이 없으면 PENDING이다. record 자체의 schema/hash는 서명·승인이 아니며 실제 환경 review history가 계속 필요하다.

동일 hosted run의 clean Git archive3-build→RR1 raw graph/digest runtime→old0.60/RR2·RR3 8단계→private raw graph export→소유 정리를 모두 검증한 bytes만 사용한다. 원격 client 생성 전 정리가 실패하면 push0이다. token은 인증을 수행하는 정확 step의 builtin token만 쓰며 App/Worker proof 자식 환경에서는 registry/OIDC token을 제거한다. Docker 인증은 RUNNER_TEMP 아래 소유 config에만 저장하고 cleanup에서 제거한다. blob은 descriptor당 최대1GiB·총 unique8GiB 내에서 stream/hash·deduplicate하며 archive/layer/config/DB/CAD·raw receipt는 공개하지 않는다.

registry origin/realm/scope와 package는 고정하며 parent/child manifest는 동일 raw bytes/Content-Type으로만 쓴다. [GitHub runner 문서](https://docs.github.com/en/actions/reference/runners/github-hosted-runners#communication-requirements-for-github-hosted-runners)가 container CDN host `pkg-containers.githubusercontent.com`을 열거하고 [Distribution API](https://distribution.github.io/distribution/spec/api/)가 blob GET302/307을 정의한다. 허용한 예외는 인증된 fixed GHCR blob GET 뒤 이 **정확 HTTPS host/default443로 단 한 번 GET**하는 경우뿐이다. userinfo/fragment/control chars·다른 host/port·두 번째 redirect를 거부하고 모든 credential header를 제거한다. signed Location/query는 로그·journal·artifact에 저장하지 않으며 실제 stream SHA/size를 descriptor와 비교한다. token/manifest/upload/write redirect는 거부한다. 실제 GHCR 응답 형식·CDN 동작은 아직 미검증이다.

private journal을 fsync한 뒤에만 각 upload/manifest 요청을 전송한다. unknown/auth404, partial 후보 set, rewrite, ambiguous timeout, supplement digest pull/runtime·소유 cleanup 실패는 HALT/PARTIAL이며 후속 write/sign·자동 retry/delete/overwrite/rollback 0이다. 소유 local proof 실패 정리와 원격 candidate 보존을 구별한다. verified GHCR raw subjects와 새로운 candidate receipt만 `release-candidate.yml` 고정 signer로 OIDC 서명하며 pinned CLI의 online/bundle4 subjects 및 causal negative6을 요구한다. 공개 artifact는 성공 검증된 정제 receipt/checksum/bundle/metadata뿐이며 실패 시 업로드하지 않는다. RP signer/loopback receipt의 relabel 경로는 없다. 이 후보 허용은 exact-digest release GO·최종 version/latest/Git tag 변경·운영 upgrade/start를 승인하지 않는다. 외부 writer 배제·multi-tag 원자성, 실제 운영0.58 복구는 별도이다.

Candidate job의 `DOCKER_BUILD_RECORD_UPLOAD='false'`는3 build에 상속되며 step/runtime override·새 implicit artifact producer를 회귀로 거부한다. 이는 static 계약이며 실제 허용된 job의 모든 post action 종료 뒤 Root/독립 QA가 API artifact inventory를 확인하기 전 artifact0를 주장하지 않는다. cleanup completion marker는 build input/RR1/RR2/old receipt의 정확4-path/hash 집합과 소유 RR2 receipt hash·source/run/owned set을 재검증한다. 반복 cleanup은 삭제 없이 registry CID와 name, 원래 network/volume/digest refs/tag refs의 명시 absence를 모두 확인한다. 빈/추가/변경 receipt나 foreign name replacement는 후속 client/write 없이 PENDING이다. all-existing NO_OP도 각 remote proof 후 전체3-ref digest를 다시 읽고 changed/missing/unknown이면 write0/HALT한다. 이 sequential 관측은 CAS·원자성·외부 writer 배제를 보증하지 않는다.

---

## #225 LP — legacy publisher 차단의 준비 경계 (2026-11-06)

새 `.github/workflows/main-hold.yml`은 기존 `issue229_release_hold.py`를 재사용하는 contents:read 전용 Main 관측이다. 기존 `docker-publish.yml`이나 server workflow state를 코드 작성만으로 변경하지 않는다. 실제 운영 절차는 LP01–06의 별도 Owner 승인 후에만 실행한다. 현재 legacy355693716은 마지막 읽기 관측에서 active였으며 disable/rerun은 NOT RUN이다.

`src/deploy/release-control/legacy-publisher-control.py`의 기본 `plan`은 토큰/HTTP를 사용하지 않는다. packet은 정확 repo/Owner ID, code source/tree/helper·replacement workflow hash, 새 read-only HOLD 성공 run/workflow ID, 검토한 inventory SHA, 기존 legacy ID/path와 safe Main160 run42075718479/source476b/attempt 및 기존 Owner credential 경로를 고정한다. 초기 readonly observe의 inventory hash를 최종 승인 packet에 결합하고 source/active runs가 바뀌면 재검토한다. `--execute`는 실행 요청이며 Owner 승인의 증거가 아니다. credential은 Operator 환경변수 LP_GITHUB_TOKEN으로만 제공하고 CI/App·로그·packet에 넣지 않는다. 신규 PAT/ACL을 기본 요구하지 않는다.

실행 전·후 모든 legacy run 페이지와 total_count를 검증하고 completed 외 waiting/requested/pending/queued/in_progress/unknown은 모두 중단한다. 현재 Main/source·Owner identity와 기존 safe run의 실제 GHCR skip, 새 read-only replacement 성공을 재확인한다. 허용 쓰기는 정확 legacy355693716 disable 및 safe160 rerun endpoint뿐이다. disable은 같은 ID의 disabled_manually와 inventory 불변을 읽어 확인한다. probe는 explicit workflow-disabled 원인·disabled state·safe source/attempt·새 실행 부재가 모두 있어야 수용한다. generic/auth/network/미확인 거부는 FAIL/PENDING이다. 예상 외 accepted는 새 attempt를 읽고 HALT하며 자동 cancel/re-enable/delete를 하지 않는다. 응답이 불확실하면 재시도하지 말고 같은 ID/attempt를 읽기 전용 확인한다.

코드/mock PASS와 실제 서버 차단을 구분한다. unsafe 과거0.60 등의 게시 run은 재실행하지 않으며, Owner/admin의 재활성화 능력·기타 package writer 미확인은 별도다. 동일 workflow ID의 비활성화가 rerun을 막는다는 [공식 문서](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs)와 실제 승인 후 응답을 TestReport에 따로 기록한다.

---

## #225 RP timeout fixture readiness·build-record 경계 (2026-11-06)

`rr2-timeout-probe.py`는 소유 disposable child의 CID/name/engine/nonce/labels·readonly volume·running과 fixed fixture marker를 먼저 확인한다. startup/readiness는 기본30s의 별도 유한 gate이며 execution timeout4s는 성공적인 readiness 뒤에만 arm한다. `RR2_PROBE_STARTUP_DEADLINE`, `RR2_PROBE_EARLY_EXIT`, `RR2_PROBE_READINESS_MISSING`, `RR2_PROBE_STARTUP_OBSERVATION_DEADLINE`, inspect/readiness unavailable과 실제 execution timeout을 구별한다. 관측 deadline은 실제 wrapped `subprocess.TimeoutExpired` 원인과 공유한 원래 monotonic startup 기한 소진이 함께 확인될 때만 분류한다. 기한 내 timeout·auth/명령 nonzero·비정상 응답은 unavailable로 유지하며 기한을 늘리거나 readiness/실행 PASS로 승격하지 않는다. 이 분류 보완은 과거 실제 실패의 내부 원인을 소급 증명하지 않는다. phase/elapsed/exit class·boolean만 남기며 원본 child stdout/env는 출력하지 않는다. `--startup-delay-seconds`/`--startup-seconds`는 새로 만든 fixture의 음성시험용으로만 쓰며 일반 journey direct120s/host600s를 바꾸지 않는다. 실제 timeout PASS에는 observed running/readiness·executionArmed·exact-owned cleanup이 모두 필요하다.

`--host-helper`는 이제 byte-identical `src/scripts/g7-deploy.py` 복사본의 `command()`에 exact dummy Docker argv만 전달한다. deployment main, .env, upgrade/start는 호출하지 않는다. host process group TERM/wait/KILL/reap와 receipt child cleanup을 확인한다. 입력 CPU image의 원래 source/version/role·classic config 또는 검증된 typed descriptor를 유지하며 harness commit과 image source가 다르면 별도 기록한다. 기존 retained R1 registry나 운영/다른 R2 namespace를 cleanup input으로 삼지 않는다.

docker/build-push-action v7의 [공식 README](https://github.com/docker/build-push-action/blob/c3c9e263c25d99ce0380d002d59b67737d91b0dc/README.md#environment-variables)는 build-record artifact upload가 기본 true이며 `DOCKER_BUILD_RECORD_UPLOAD=false`로 꺼진다고 설명한다. proof job은 이 값을 문자열 false로 고정하고 3 build 및 override/새 implicit producer를 regression으로 검사한다. build summary on/off는 별도 설정이다. explicit public directory 검사나 정상 step의 allowlist만으로 이후 post action artifact가 없다고 판단하지 않는다. 다음 approved actual run이 **완전히 종료된 뒤** Root/독립 QA가 API artifact inventory로 허용된 sanitized proof artifact만 존재하는지(실패 전 subject 미생성이면 artifact0)를 확인해야 한다. 기존 RP2의 `.dockerbuild`3개는 metadata만 보존하며 자동 삭제·내용 다운로드·유출 단정은 하지 않는다. 실제 실패/unknown cause·새 local probe 범위는 [TestReport](TestReport.md)에 둔다.

---

## #225 실제 배포·복구 및 릴리스 통제 준비 (2026-11-05)

현재 RR1–RR5의 정본은 [TestPlan](TestPlan.md)의 TP-225-RELEASE-RECOVERY다. 새 후보는 고정 Git commit/tree의 archive로 세 OCI target을 빌드하고, 소유 loopback registry의 manifest/config/layer raw bytes를 검증한 digest ref로만 실행한다. 같은 소유 registry receipt는 실제 게시된 GHCR0.60 pair로 시작하는 업그레이드·원래 이미지 롤백 시험에 전달한다. 이 receipt는 로컬 실행 근거이며 독립 서명 provenance나 GHCR 출고 승인이 아니다. 실제 실행 상태·hash는 [TestReport](TestReport.md)에만 기록한다.

RP proof-only 초안 `.github/workflows/release-proof.yml`은 수동 `workflow_dispatch`의 `source_commit`과 `expected_tree`를 정확 Main run의 source/workflow commit 및 Git tree와 비교한다. 실제 trusted dispatch는 RR2 통합·독립 QA·필수 CI 뒤 Root가 수행한다. 동일 run의 RR1 raw registry graph와 RR2/RR3 전체 실제 journey 및 소유 정리가 모두 성공한 경우에만 raw manifest 3개와 정제 receipt 1개를 서명한다. 소유 registry는 raw manifest 추출 뒤 정리하고, **정리 성공을 확인한 다음** 서명한다. `actions/attest`는 registry push와 storage record 생성을 끈다. `gh` 2.103.3을 공식 tar SHA256로 확인하여 각 subject를 online 검증하고 인증서의 고정 저장소/소유자 ID와 source/workflow SHA·Main ref를 대조한다. 공개 artifact 경로는 manifest 3개, 정제 receipt, checksum, Sigstore bundle, 최소 검증 metadata만 허용한다. 실패 시에도 이 allowlist 밖의 archive·layer/config 원본·DB/CAD·백업·인증 상태를 올리지 않는다. 이 초안의 실제 OIDC 서명·hosted 검증은 아직 **NOT RUN**이다. 검증이 성공하더라도 loopback 후보 proof이며 정식 GHCR 3-role 출고, #231 정책, Owner GO는 별도다.

외부 적용 전 검토할 payload는 `src/deploy/release-control/issue231-tag-hold.ruleset.json`과 `issue225-main-source.ruleset.json`이다. **파일 작성만 했으며 서버에 적용하지 않았다.** Tag HOLD는 `v*`와 전용 `issue225-control-*` Tag의 생성·갱신·삭제를 bypass 없이 제한한다. 기존 release tag를 이동/삭제하지 않지만, 새 정상 release tag도 별도 승인 publisher 정책을 정하기 전 생성할 수 없다. Main 정책은 Main 및 전용 control branch의 삭제/비 fast-forward를 제한하고, PR·미해결 대화 해소·GitHub Actions(App15368)의 실제 aggregate check `Typecheck, lint, test, build, E2E`와 최신 Main 기준 검증을 요구한다. formal GitHub reviewer 수는 0이며 현재 Manager/QA 내부 검토를 GitHub 사람 승인으로 위장하지 않는다.

정책 적용은 현재 설정·bypass readback 저장 → 초기/최종 두 payload hash와 전체 절차에 대한 Owner 승인 → 고유 control ref만 준비 → 초기 정책 적용/readback → 일반 사용자 및 Actions actor의 전용 ref 거절 증거 → 같은 ruleset ID에 최종 정책 적용/readback → 정확한 소유 control ref 정리 순서다. production Main 또는 기존 `v*` tag를 고의로 수정해 시험하지 않는다. 거절 HTTP 상태만으로 PASS 처리하지 않고 실제 Rule violation·변하지 않은 ref·가능한 rule suite 평가를 확인한다. 실패 시 source/기존 tag 불변을 먼저 확인하며 정책을 자동 disabled/delete하지 않는다. 승인된 이전 JSON 복구도 별도 Owner 조치다. bypass 목록이 응답에서 생략되면 빈 배열로 간주하지 않는다.

초기 JSON의 `issue225-control-*` include는 실제 거절 시험을 위한 범위다. 정리용 최종 검토안은 같은 디렉터리의 `issue225-main-source.final.ruleset.json`과 `issue231-tag-hold.final.ruleset.json`이다. 두 단계 사이 허용한 변경은 **control-prefix include 제거만**이며 Main/`v*` 범위·모든 rule/parameter·active enforcement·빈 bypass는 동일하다. 두 payload 모두 미적용이며 source SHA와 내용 hash를 승인 packet에 고정한다. 최종 readback에서 이 차이만 확인한 뒤 기록한 정확 ref와 예상 SHA를 다시 대조해 그 ref만 삭제한다. prefix 일괄 삭제, 기존 Main/`v*` 수정, 정책 disabled/delete 또는 Owner bypass 추가는 하지 않는다. 최종 update/readback/identity 검증이나 삭제가 실패하면 기존 정책을 유지하고 inert fixture를 남겨 `cleanup PENDING`으로 보고한다.

현재 workflow 기본 token이 read인 것만으로 명시적인 과거 workflow의 `packages:write`를 차단했다고 주장하지 않는다. GHCR package의 상속/Manage Actions access·일반 token writer·승인 publisher identity와 protected release environment는 실제 권한 readback/격리된 거부·허용 증거가 필요하다. 현재 package visibility를 바꾸거나 기존 credential을 회수/재발급하지 않는다. `>=0.61` GHCR HOLD와 제품 두 Scene flag OFF를 유지한다.

정책 schema·권한·bypass 해석은 [GitHub Rules REST](https://docs.github.com/en/rest/repos/rules), package 역할/Actions access는 [GitHub Packages access control](https://docs.github.com/en/packages/learn-github-packages/configuring-a-packages-access-control-and-visibility), 서명된 provenance와 로컬 receipt의 구별은 [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations)를 근거로 한다. 이 링크의 지원 설명을 실제 적용 PASS로 옮기지 않는다.

---

## #225 converter 장애 시험의 실행·증거 경계 (2026-11-05)

기존 필수 PR Docker 단계의 `src/tests/oci/scene-cpu-worker-proof.sh`가 시험 소유 volume에서 정상 Worker·claim-only 중단·권한/SHA 거부에 이어 converter 내부 KILL과 주입 cgroup OOM을 실행한다. `scene-cpu-converter-inspector.mjs`는 해당 컨테이너에만 읽기 전용 mount되며 컨테이너 내부의 별도 controller process와 loopback inspector로 실제 parser의 반환 직전 실행 위치(완료 LINE 확인, DTO 생성 전)를 확인한다. host inspector port나 제품 fault hook은 추가하지 않는다. 소스 anchor/실행 위치가 달라지면 시험은 실패해야 한다.

KILL은 정확히 생성한 CID에만 수행하고 wait/inspect exit137 및 OOMKilled=false를 요구한다. OOM은 같은 RAM768MiB/CPU1/PIDs64·비루트/network-none/read-only 제한에서 paused converter process에 debugger 평가로 주입한 한정된 메모리 압력으로 유발하며 exit137과 OOMKilled=true를 모두 요구한다. 정상 parser의 자연 메모리 요구량 시험이 아니다. stale/retry 시간 가속은 해당 임시 DB에만 적용한다. 실패·종료 cleanup도 해당 CID/volume으로 한정한다. 운영 Worker나 DB/CAD/.env·기존 이미지·태그에 이 명령을 적용하지 않는다.

로컬 세 이미지의 source/role/version/ID 비교는 registry manifest digest·attestation·과거 OCI rollback 검증을 대신하지 않는다. #231의 실제 Ruleset/쓰기 권한 및 정식 출고·Owner 수용은 [TestReport](TestReport.md)와 별도 Gate를 따른다. 제품 flags OFF, >=0.61 GHCR HOLD 및 GO-PILOT BLOCKED를 유지한다.

---

## #225 — 합성 G7 업그레이드·복구 시험 (2026-11-05)

`npm --prefix src test -- tests/integration/g7-scene-worker-upgrade-recovery.test.ts`는 테스트가 생성한 고유 임시 root 안에서만 등록된 0.60 baseline의 Browser Job/유효 Scene과 원본을 준비하고, 기존 업그레이드 엔진의 정확 plan 승인·복구 세트 검증·새 CPU 자식 프로세스·빈 격리 디렉터리 복구를 연결한다. 운영 `.env`나 서비스 DB/CAD/Volume을 입력으로 받지 않는다. 실제 0.60 OCI 설치·이미지 출처·운영자 승인·기존 이미지로 rollback/start를 검증하는 명령이 아니다. 실제 결과와 적용 한계는 [TestReport](TestReport.md), AC는 [TestPlan](TestPlan.md)의 TP-225-UPGRADE-RECOVERY를 따른다.

제품 기능 플래그 OFF, >=0.61 GHCR HOLD 및 GO-PILOT BLOCKED는 유지한다. 시험 완료만으로 기존 운영 업그레이드/복구 절차를 실행하거나 보류를 해제하지 않는다.

---

## #225/P1-D CI #626 — CPU Viewer 제한 표시 경고의 운영 해석 (2026-11-05)

실제 HTTP Editor 로그인·원본 SHA/Scene READY·새 브라우저 저장 Asset 복원 후 **`도면 일부 표시 완료`**가 나타나더라도 별도 `Scene Status=READY`와 `ViewerSource`의 무결성/DTO/형상 검증이 통과했다면 Renderer 자체 오류로 단정하지 않는다. 좁은 CPU LINE Builder에는 `sourceIndex:UNAVAILABLE/INDEX_ABSENT`가 저장되어 있어 원본 Handle/정밀 선택·원본 정밀 외곽선은 제공되지 않으며, 현재 Viewer는 `render:FULL_V2`라도 그 제한을 **부분 표시 경고**로 노출한다. 이 경고를 무조건 `도면 표시 완료`로 치환하거나 자동 DXF GET/재변환하여 숨기지 않는다. P1-D 합성 도면의 Scene READY/캔버스 렌더 성공과 원본 정밀 매핑 미제공을 사용자·운영자가 구별하도록 유지한다. 실제 현장 도면/지원 외 Entity의 완전 렌더링 수용은 별도 검증.

CI #624/#625/#626 실패 원인은 각각 초기 로그인 경합 추정·CPU Builder 호환 코드 경계·expected FULL vs actual partial warning으로 구분한다. 요구된 부정 경로(권한회수, SHA 변조, CIRCLE 실패 및 이전 READY 보존)는 #626에서 **NOT RUN**, 새 정확 HEAD CI 결과에 따라 별도로 판정. 기존 production 두 Scene flag OFF, GHCR >=0.61 HOLD, #225/#218/#231 OPEN/GO-PILOT BLOCKED 및 운영 DB/CAD/Volume/.env 불변.

---

## #225/P1-D 폐기 가능한 Docker App/Worker/Playwright 운영 수칙 (2026-11-05)

`scene-p1d-journey.sh`는 `GITHUB_ACTIONS=true`, PR Event, 정확 `planner77/layoutManager` Repository만 허용하며 로컬 image role/revision을 비교하고 **기존 같은 이름의 Volume/CID가 있으면 거부**한다. 새 run/attempt별 Volume에 G7 0.61 초기 설치 후 최초 관리자 코드를 CI 소유 Volume에서만 읽어 Playwright 환경에 전달하고 로그에 공개하지 않는다. App 포트는 `127.0.0.1`로 제한, Worker/DB Probe는 동일 소유 Volume을 `--network none --user 10001:10001 --read-only --cap-drop ALL --pids-limit 64 --memory 768m --cpus 1`로 실행하며 Docker 소켓을 mount하지 않는다. `scene-p1d-probe.mjs`는 소유 marker와 Version DB authoritative 원본 locator를 검사한 뒤에만 테스트 파일 변조가 가능하다. `trap EXIT`에서 정확히 본 Run이 소유한 App Container 및 Volume만 제거한다.

제품 기본 `SCENE_AUTO_BUILD_ENABLED=OFF`, `SCENE_CPU_WORKER_ENABLED=OFF` 및 운영 `.env`/실 DB/CAD/Volume/이미지/tag 변경 금지. P1-D 합성 작은 LINE 도면의 통과 결과는 실 운영 환경 배포·중간 OOM/kill·정식 업그레이드/backup·rollback/3-image digest 인증까지 보증하지 않는다. 새 CI 미확인 → GO-PILOT BLOCKED, #225/#218/#231 OPEN, #229 GHCR HOLD.

---

## #225 / PR #234 — OCI SIGKILL 실패 조사 시 안전 경계 (2026-11-05)

CI #614에서 불투명했던 내부 self-SIGKILL 결과를 제거하고, **테스트 전용 CID를 호스트가 명시적으로 KILL**한다. `claim-wait`는 유일한 test-owned Volume에 claim 완료 마커를 남긴 후 대기하며 별도 probe가 실제 DB RUNNING 상태를 확인한다. `docker kill --signal=KILL` 호출과 `docker wait`/inspect exit 137 검증 전에는 stale 복구를 실행하지 않는다. kill 대상은 정확히 해당 PR CI가 만든 컨테이너이고 비밀이나 내부 runtime 경로 로그는 출력하지 않는다; 예외 시에도 cleanup은 해당 CID와 이번 Run+Attempt 볼륨만 삭제한다. 운영 Worker/호스트, 서비스, 실 .env, 기존 GHCR 및 release tag는 절대 변경하지 않는다.

---

## #225 GO-PILOT 준비: OCI CI/운영 격리 (2026-11-05)

- **실제 이미지 기동:** OCI 증거는 `docker create/start/stop/start`로 제품 CPU Worker의 기본 loop entrypoint를 실행한다. 첫 READY를 test-owned DB로 검증하고 같은 container의 stop/start 후에도 데이터·포인터 불변을 확인한다. 이후 실패/권한/복구 시나리오만 한 번 실행하는 `--once` 진단 진입점을 사용한다. Container inspect로 실제 security 옵션을 검사하고 전체 테스트 종료 시 소유 컨테이너·볼륨만 제거한다. 결과는 GitHub Actions 정확 신규 HEAD CI 성공 전 NOT VERIFIED.

CI OCI proof는 `src/tests/oci/scene-cpu-worker-proof.sh`가 **새로 생성하는 정확 볼륨만** 소유하며 `docker run --network none --read-only --user 10001:10001 --cap-drop ALL --security-opt no-new-privileges --pids-limit 64 --memory 768m --cpus 1 --tmpfs /tmp...`로 실행한다. Container image는 PR exact source의 로컬 `ci-migrate`/`ci-cpu-worker`이며 GHCR 게시가 아니다. synthetic G7 입력·SHA·Actor/Site 권한 및 Scene 파일은 고유 volume 안에 한정. SIGKILL도 해당 proof 자식 컨테이너에만 적용. 실제 운영 Compose/profile/host cgroup/제품 `.env`/기존 Named Volume 수정 금지. 실패해도 기존 제품 volume을 삭제하지 않음.

여기에서 `SCENE_AUTO_BUILD_ENABLED=true`·`SCENE_CPU_WORKER_ENABLED=true`는 이 고립된 CI run의 Node proof 안에서만 사용한다. **운영·소스 기본 OFF**, #229 GHCR HOLD, #231 Tag Ruleset OPEN, GO-PILOT BLOCKED. 계측 실패·OCI 시작 실패·복원 실패는 실제 CI Job 실패로 기록하고 PASS로 추측하지 않는다.

---

## #225 Pilot 검증 운영 분리 — 폐기 가능한 자원만 사용 (2026-11-05)

`tests/integration/scene-cpu-worker-real-g7.test.ts`는 임시 디렉터리·0.61 G7 synthetic DB를 생성/삭제한다. 실제 사용자 세션/실 CAD/운영 `.env`·Named Volume을 참조하지 않는다. 별도 Node 프로세스 SIGKILL은 테스트 소유 자식 프로세스에만 적용하고, 180초 Stale/30초 Retry 대기는 임시 SQLite의 시각 필드 조작으로 가속한다. 실제 Docker/Compose의 한도나 운영 재시작 안전성을 입증하는 시험으로 해석하지 않는다. Chromium 시험은 synthetic CPU LINE DTO의 Blob readback·새 브라우저 Session만 측정하며 정식 API 로그인/Viewer 복원을 대신하지 않는다.

실제 GO-PILOT 실증은 **별도 승인 후** 격리된 Docker/Volume과 허용된 임시 G7 승인·백업 복원으로 수행한다. 사전 조건: 비루트 UID, network none, read-only root, tmpfs, CPU1/RAM768MiB/PIDs64/120s timeout, image role/source/digest 확인, 단일 Worker, 원본·기존 READY·Audit 보존, 정상 업로드→READY 및 SIGKILL/OOM/restart 검증. 명시적 Owner GO 전 제품 `.env` 플래그를 활성화하지 않는다. Test scope is disposable, source-only until exact-HEAD CI. Production flags SCENE_AUTO_BUILD_ENABLED=OFF / SCENE_CPU_WORKER_ENABLED=OFF; #229 >=0.61 GHCR HOLD, #231 Tag Ruleset OPEN, #225/#218 OPEN, GO-PILOT BLOCKED. No production DB/CAD/Volume/.env, GHCR or tag writes.

---

## #225 B3 운영 경계 — 출고 및 활성화 금지 (2026-11-04 Draft)

새 화면/API 코드는 Main에 미병합 상태이다. `SCENE_AUTO_BUILD_ENABLED=OFF`, `SCENE_CPU_WORKER_ENABLED=OFF` 유지하고 G7 0.61+ GHCR 자동 게시 금지(#229), 관리자 Tag Ruleset/#231 및 App/Migrator/Worker source/digest 승인 전 버전 태그/운영 설치/업그레이드 금지. 조회는 G7 ACTIVE의 signed Site Reader, 수동 Retry는 Editor/Admin+CSRF 및 시도1~2 transient FAILED만 허용. 무권한 Job 정보/내부 파일경로/토큰을 로그/응답에 노출하지 않는다. 401/403/503이나 Blob 조회 실패를 실제 Job FAILED로 오인하지 않는다. 실 OCI 재시작/백업/복구와 Chromium 신규 세션 Scene 재접속이 GO-PILOT 사전 요건이다.

---

## #229 — v0.61.0 이상 영속 릴리스 HOLD (2026-11-04)

Main의 package.json 버전이 0.61.0 이상이면 runtime 변경에도 CI는 수행하되 GHCR publish는 시작하지 않는다. 후속 0.61.1/0.62.0 변경도 동일하며 guarded tag push는 명시 차단한다. 기존 #216 source-pinned 불변 복구 및 0.60.0 이하 릴리스는 원래 정책을 유지한다.

향후 정식 릴리스에는 별도 검토 PR, App/Migrator/CPU Worker 3-role OCI 버전·revision·digest·amd64 검증, 보존/복구 계획 및 Owner Release GO가 필요하다. GitHub 태그 Ruleset과 GHCR 쓰기 권한 제약은 별도 관리자 작업이며 과거 커밋에서 실행하는 태그 워크플로에 새 Gate가 소급 적용되지는 않는다. 실 운영 DB/CAD/Volume/.env 및 기존 GHCR 이미지·태그 수정 금지.

구체적 정책·검증: [Issue229](Issue229.md), [Decisions](Decisions.md), [TestPlan](TestPlan.md). PR #228 GO-INTEGRATE HOLD·GO-PILOT BLOCKED, CI 결과는 새 HEAD에서 별도 확인.

---

## #225 / 0.61.0 CPU Worker 배포 후보 — DO NOT ACTIVATE (2026-11-04)

현재 0.60.0 App/Migrator 태그·digest, DB/CAD/Volume/.env는 변경하지 않는다. 새 `cpu-worker` Docker 타깃과 `scene-cpu-worker` opt-in Compose profile은 아직 CI·GHCR 검증/게시 전이다. `SCENE_AUTO_BUILD_ENABLED`와 `SCENE_CPU_WORKER_ENABLED` 모두 기본 **false**. 운영 배포/프로필 실행 금지.

향후 GO-PILOT 전 필수: 0.61 App/Migrator/Worker image role/source/version/arch/digest 검증, 승인된 G7 0.60→0.61 계획·백업·격리복구·서명/권한 재검증, 비루트/CPU·RAM·PID·시간·네트워크/파일 격리와 kill/restart, 실제 신규 DXF→Job→verified READY 및 브라우저 재접속·이전 READY/원본 보존 실증. 복구 준비 전 flag 활성화나 수동 DB 변조 금지.

## #225 CPU Queue 및 retry — 운영 금지 경계 (2026-11-04)

v0.60.0은 CPU flag만 켜도 CPU Queue를 실행하지 않는다. AUTO_BUILD+CPU_WORKER flag 동시 설정 시 기존 G7에서는 업로드를 거절한다. 신규 승인 G7 릴리스와 안전한 별도 Worker 프로세스/OCI가 준비되기 전 feature flag를 활성화하지 않는다. 일시 실패는 30/60초 backoff 후 다음 tick에서만 처리한다. Worker OCI/리소스 격리/운영 migration 미구현.

---

## #225 B2-B CPU Worker 운영 차단·후속 릴리스 체크리스트 (2026-11-04)

**현재 사용 금지:** v0.60.0은 Job 기본 Builder가 Browser이고 G7 스키마 `G7-GREENFIELD-SCENE-JOBS-20261104-1`이다. 새 CPU Worker 경로가 요구하는 `G7-GREENFIELD-CPU-WORKER-20261104-1`은 **미등록**이므로 `SCENE_AUTO_BUILD_ENABLED`, `SCENE_CPU_WORKER_ENABLED`을 `true`로 임의 변경하지 않는다. 이번 소스의 `runOneCpuSceneJob`은 호출 가능한 내부 함수일 뿐 OCI 실행기/안전한 별도 프로세스/Restart controller/서비스로 등록되어 있지 않다. 이 함수 호출을 앱 request/background timer에 직접 연결하거나 수동으로 운영 DB에서 READY를 갱신하는 것은 금지. 기존 `v0.60.0` App/Migrator image/digest와 Runtime trust/approval, .env, CAD/DB/Volume은 유지한다.

**향후 배포 GO 전에 필요한 작업:** (1) 새 immutable SemVer 및 G7 schema/forward Migration·History·hash/rollback(기존 0.60.0 불변), App/Migrator pair Git source/digest/amd64 검증, 새 CPU Job Builder 사용 Enqueue 연결 (2) 별도 Worker 이미지의 비루트 UID/읽기전용 루트/격리된 승인 원본·Scene 스토리지/Network 차단·cgroup CPU2/RAM/PID/시간/작업 1개 보호 및 실제 SIGKILL·OOM/restart 상태 확인 (3) Actor/Site/Role/Writer 변경, Original SHA·Blob 실패/Orphan cleanup, CurrentScene 기존 READY 불변, Audit·Atomic CAS 실제 DB 회귀 (4) LINE 외 지원 DXF Entity·한글 텍스트·중첩 Block과 sourceIndex 정확도, 브라우저 새로운 세션의 Scene read/render/restore (5) 목록 pending/실패 사유·Editor/Admin retry/B3. 신규 릴리스 승인/백업·복구와 GO-PILOT을 각각 별도 검증한다. 단순 소스 병합·CI 성공만으로 운영 자동 Scene 생성을 선언하지 않는다.

---

## #218 경량 운영·단일 Worker 단계별 도입 정책 (2026-11-04)

[현행 Owner GO 정본](Issue218LeanPolicy.md). **GO-DEV는 단일 CPU Worker 구현 착수 허용**, GO-PILOT은 실제 자동 등록→영속 CPU DTO→검증 저장→지원 브라우저 복원 및 G7·기존 READY/원본 불변·재시작 smoke 후 별도 승인한다. 초기 Worker=1, 내부 인가된 DXF/지원 2D 중심. Docker 실행은 비루트/격리·bounded CPU/RAM/PID·time, 불필요 네트워크·자격증명·호스트 권한 금지. 엄격 Headless 서버에서 WebGL Viewer 생성이 실패해도 DTO 생성 자체 성공과 분리한다. 다중 Worker·대형 실 CAD·3종 현장·2PC는 후속 GO-EXPAND. 기존 v0.58.1 대비 v0.59.0 DTO v2 역호환 미지원이므로 버전 변경/rollback 때 백업·Scene 읽기 가능 여부를 확인한다. 현재 운영 Worker나 GHCR 신규 게시가 완료된 것으로 기록하지 않는다.

---

## #218 FX — v2 호환성과 격리 검증 운영 경계

0.59.0 Writer의 CUSTOM_DTO v2는 이전0.58.1 Reader가 지원하지 않는다. 기존 v1은 읽기 호환되지만 fidelity UNKNOWN이며 원본 재빌드로 v2를 생성한다. 기존 Scene bytes를 자동 변환하거나 원본/Current를 교체하지 않는다. G7 forward COMPATIBLE은 DB baseline 유지의 의미이고 임의 앱 downgrade 허용이 아니다. 기존 백업·복구 세트 절차를 적용한다.

[Sandbox 연구](Issue218Sandbox.md)의 profile/namespace 시험은 시험 이미지에 한정한다. runtime host sysctl·권한·운영 Compose를 변경하지 않으며 sandbox launch·parser 성공을 Worker 운영 승인으로 사용하지 않는다. 판정은 [TestReport](TestReport.md)에 기록한다.

---

## #218 A2 후속 검증 실행 — 운영과 분리

`src/tests/a2/Dockerfile`은 동일0.58.1 기반의 시험 전용 이미지다. root에서 `docker build -f src/tests/a2/Dockerfile -t layoutmanager-a2-proof:local .` 후 동일 원래 resource/security flags로 기존5+4와 `tests/a2/parity.playwright.config.ts`를 각각 새 컨테이너에서 실행한다. Discovery는 root의 `node src/tests/a2/check-discovery.mjs --check` 및 `node src/tests/a2/check-parity-discovery.mjs --check`; process unit은 `node --test src/tests/a2/process-safety.test.mjs`다.

프로세스 검증은 src cwd에서 `A2_PROOF_IMAGE=layoutmanager-a2-proof:local A2_PROCESS_REPORT_DIR=/tmp/a2-process-safety node tests/a2/process-safety.mjs`. 외부 Node/Docker supervisor가 원래 제한의 fault6+fresh recovery6 및 sandbox capability 컨테이너를 소유·inspect·정리한다. `A2_PROCESS_RUN_ID`는 CI run/attempt label에 사용하며 취소 시 workflow가 그 정확 label만 정리한다. Docker socket/호스트 디렉터리/운영 DB/실 CAD·자격증명을 컨테이너에 전달하지 않는다. 보고서는 안전한 숫자/phase/분류만 보관한다.

strict sandbox launch 거절은 BLOCKED로 남기고 host user namespace/권한/보안 설정을 자동 변경하지 않는다. 이 검증은 production Worker 재시작/lease·운영 sandbox 승인 절차가 아니다. 실 결과·PARTIAL은 [TestReport](TestReport.md), AC는 [Issue218](Issue218.md)를 따른다.

---

## #218 A2 local proof prerequisites and memory boundary (2026-11-03)

For A2 discovery or resource regressions, follow [Issue218 R09/R10](Issue218.md) and the [FailureLedger](FailureLedger.md) before rerunning CI. The proof Dockerfile prepares the full Korean typeface during build using existing `scripts/fonts.mjs`; rootfs stays read-only at runtime. For a standalone local proof, run from `src`: `node --input-type=module -e "import {prepareFonts} from './scripts/fonts.mjs'; prepareFonts();"` (ordinary production build also prepares it), then use `tests/a2/playwright.config.ts`. Generated JSON remains Git-excluded. Discovery validation needs npm dependencies only and never launches Chromium: `node src/tests/a2/check-discovery.mjs --check` from root.

Node font preparation peak RSS was~941MiB; keep that build-time cost separate from the bounded runtime proof. Runtime reads the exact generated full font, transports whole packets as strings and compares every coordinate without creating per-coordinate Playwright report steps. Original security/cgroup/timeout controls and required Verify remain. Record operator-terminated diagnostics as such; do not classify exit137 alone as OOM.

---

## #218 P0 — CPU-only diagnostic container post-mortem (2026-11-03)

CI #538 reference scene builder initialization worked, but browser target crashed while a single evaluate operation mixed WebGL2 initialization and DXF produce. The a2-cpu-probe job now starts its isolated Docker container detached WITHOUT immediate --rm, waits up to 15m, samples docker stats every ~2s and attempts /sys/fs/cgroup/memory.events, and records State.OOMKilled/ExitCode/Status after exit. Only after recording those is the exact run-named container removed by the existing cleanup step. A synthetic-only artifact is kept for seven days; no real CAD, G7 tokens, operational database or volumes are mounted. CPU2/RAM1536MiB, SHM256MiB, UID10001, read-only rootfs, network none, pids256 and no privileges remain.

Do not infer an actual OOM from Playwright Target crashed unless container/cgroup evidence supports it. P0-5 page.close abort is not kill-9, job recovery, lease or operational restart; these and the production sandbox/real customer DXFs remain blocked gates.

---

## #218 P1-A2 — CPU-only reference Scene PoC 복수 프로세스 검증 (2026-11-03)

- [CI #525](https://github.com/planner77/layoutManager/actions/runs/41567538237)에서 맞춘 Chromium153로도 중복 A2 Browser entrypoint의 `SYNTAX_INVALID_REGEXP`이 재현됨. 임의 Browser 버전 변경/Regex 예외 무시로 해결하지 않고, 통상 General Chromium E2E에서 검증된 `tests/e2e/scene-poc-browser.ts`를 독립 CPU proof에서 실제 DXF를 변환하는 공통 엔트리로 사용한다.
- `src/tests/a2/Dockerfile`의 Playwright Chromium 설치 및 `--network none --read-only --user 10001:10001 --cpus 2 --memory 1536m` 등을 유지한다. A2 가상 route는 `http://localhost/__scene-poc`, font은 source NanumGothic TTF에서 변환한 typeface. 실제 CAD·G7 Session/DB/Volume을 컨테이너에 주입하지 않음.
- 성공 기준은 호스트 `CUSTOM_DTO` full validator, manifest/sha256, temp-file 저장·회수, fresh Browser에 같은 파일 restore(WCS/Layer/ID/Geometry)까지 완료하고 오류/timeout0이므로 테스트 경로를 우회하지 않는다. 새 CI가 통과하지 못하면 정확 마지막 phase와 실제 오류만 기록; #218 A2 GO 판정은 현장/운영 추가 Gate 전 보류.

---

## #218 P1-A2 — CI #514 이후 CPU-only Browser 검증 이미지 운영 경계 (2026-11-03)

- test-only Dockerfile은 `node:22.14.0-bookworm-slim` + npm lockfile의 Playwright Chromium을 이미지 **빌드 단계에만 다운로드**하여 `/opt/ms-playwright`에 저장한다. 실행 시 `PLAYWRIGHT_BROWSERS_PATH`와 `A2_BROWSER_EXPECTED_MAJOR=153`을 검사. 재현 실험에서 외부 패키지/Chromium apt 156 혼용은 버전 드리프트이므로 차단.
- PR CI에 이미 정의된 `docker run --network none --read-only --user 10001:10001 --cpus 2 --memory 1536m --pids-limit 256 --tmpfs /tmp ...`는 유지하고 환경변수·CAD/DB/운영 Volume·G7 Session을 마운트하지 않는다. `playwright install --with-deps`은 **빌드 네트워크 필요**하며 완전 폐쇄망 *이미지 빌드*가 검증됐다고 주장하면 안 된다. 운영 폐쇄망에서는 신뢰된 사전 빌드 digest/SBOM/라이선스·패치 관리 필수.
- Chromium153는 기존 `scene-poc.spec.ts`에서 성공한 버전이라 테스트 경로 차이를 줄이지만, 소프트웨어 WebGL sandbox 취약점·실 원본 고객 DXF/2PC/G7 인증 게시 GO로 승격하지 않는다. [FailureLedger](FailureLedger.md), [TestPlan](TestPlan.md).

---

## #218 P1-A2 — CI #495 CPU-only 시험 PageError/localhost 진단 재실행 안내 (2026-11-03)

- [PR CI #495](https://github.com/planner77/layoutManager/actions/runs/41558698574): 기존 검증은 전부 성공, CPU Headless synthetic page에서 PAGEERROR_OTHER/HARNESS_READY 20s Timeout. 번들·TTF·Chromium 실행은 성공, DXF parser 미호출. 이는 실제 도면 변환·영속 Worker 게시의 성공 또는 실패를 확정하지 않음.
- 이후 synthetic page는 루프백 `http://localhost/__a2` virtual Playwright route로 응답하므로 실제 웹서버 기동/네트워크/운영 세션이 필요하지 않다. Docker `--network none`, UID10001, read-only rootfs/cgroup/15m timeout 유지. 외부 접속 혹은 public OAuth/G7 Mock 사용 금지.
- HARNESS_SCRIPT_REQUESTED, HARNESS_SECURE_CONTEXT_VERIFIED, HARNESS_READY와 오류 발생 시 `A2_HARNESS_PAGEERROR:<safe-code>` 및 기존 단계별 DXF/DTO 검증을 구분한다. ERROR와 새 timeout은 전부 CI FAIL; 내용 확인 후 원장에 정확 Run/HEAD/Job만 추가. 고객 데이터, 운영 .env/DB/Volume/immutable GHCR tag/digest 불변.
- Chromium secure origin 선택은 아직 PAGEERROR_OTHER의 실제 원인으로 확정된 것이 아니며, untrusted DXF 처리시 SwiftShader sandbox 위험·OOM/kill/restart는 본 실험 성공 후에도 별도 차단 Gate이다.

---

## #218 P1-A2 — CPU-only Proof 180s timeout의 안전 재실행 기준 (2026-11-03)

- [CI #485 Run41555129727](https://github.com/planner77/layoutManager/actions/runs/41555129727)에서 Debian 컨테이너/UID10001과 전체 일반 CI는 성공했으나 전용 A2 DXF→Scene 시험이 180초 초과로 실패했다. 정확 hang phase는 로그 부족으로 미정이며 Chromium/Font/WebGL/Converter/OOM을 원인으로 단정 금지.
- A2 합성 실험에만 SOURCE/WEBGL/DXF/DTO/VALIDATOR/RESTORE allowlisted 단계 로그와 launch(25s)/navigate(20s)/evaluate(60s) deadline을 도입했다. timeout, 페이지 오류, 리소스 실패는 fail-closed; 기존 Playwright 180s·컨테이너 15m, read-only/UID10001/Network none/CPU·RAM·pids 상한 유지.
- 재실행 시 마지막 `A2_HOST_PHASE` 및 `A2_PHASE`를 확인해 실제 실패 지점과 리소스/비동기 원인을 분리한다. 합성 컨테이너 운영 데이터 마운트·GHCR 게시·실 DB/Volume/Registry/G7 복구 금지; #218 OPEN 및 P1-B/C/D 차단 유지. 상세 [TestPlan](TestPlan.md), [FailureLedger](FailureLedger.md).

---

## #218 P1-A2 — 실험 CPU-only Debian 컨테이너 실행(운영 배포 아님) (2026-11-03)

1. CI 전용: repository root에서 `docker build --platform linux/amd64 -f src/tests/a2/Dockerfile -t layoutmanager-a2-proof:ci .`. Debian/Chromium/npm 의존성은 CI 빌드 때 외부 패키지 저장소를 통해 설치하고, 실행 시에는 `--network none`을 적용한다. **이 구성이 완전한 사내망 오프라인 이미지 build 실증은 아님**. 글꼴 재배포 라이선스/apt 패키지 SBOM/production sandbox는 별도 검증.
2. P1-A2 PR CI의 `a2-cpu-probe`가 UID10001, 무볼륨/무비밀/무Network·read-only·cap-drop·no-new-privileges, CPU2/RAM1536MiB/512MiB tmpfs/256 pids/15m timeout 조건으로 `playwright test --config tests/a2/playwright.config.ts`를 실행하도록 추가. 동일 synthetic source와 Browser 비교, DTO manifest/SHA/full validator/temporary persistence/restore 실패시 CI 실패.
3. `chromiumSandbox:false`를 쓰는 합성 검증 단계는 **운영용 Worker 보안 격리 수용이 아니다**. OOM/kill/restart/host resource exhaustion·real DXF/2PC·브라우저 실 #212 Adapter semantic 비교, closed-network OCI/Worker source revision이 남아 있으므로 P1-A2 GO 불가. 브라우저 탭/유저 로그인/G7 Mock으로 worker를 대체하지 않는다.
4. 실험 이미지는 GHCR/App/Migrator 태그로 게시하지 않고 운영 `.env`, `CAD_DATA_VOLUME_NAME`, Prisma/Schema, 현장 DB/CAD를 변경하지 않는다. #216 immutable release 복구와 #218 새 Worker 운영 release는 별도 SemVer/G7 승인 후에만 허용.

시험 스크립트와 Gate: [Issue218](Issue218.md), [TestPlan](TestPlan.md), [TestReport](TestReport.md).

---

## #216 GHCR 0.58.1 실패 복구 Runbook (2026-11-03)

1. [Main CI #138](https://github.com/planner77/layoutManager/actions/runs/41539913477)에서는 `G7_RELEASE_REGISTRY_CHECK_FAILED`로 App/Migrator 후보 Build/Promotion 이전 차단. 기존 `v0.58.1` 태그가 `934e...` source commit에 정합하며 태그 이동·강제 재지정/수동 latest 업데이트를 해서는 안 된다.
2. Recovery PR CI 전체 성공 및 정확한 Owner 승인 Squash title/allowlisted paths만 Main에 병합한다. GitHub Actions가 기존 tagged commit/tree SHA를 확인하고 `934e...` 원본을 checkout하여 빌드한다. manifest 조회 결과가 불명확하거나 이미지가 한 개만 존재하면 자동 복구가 중단되며 운영자가 인증·네트워크·정확 ref 상태를 조사한다.
3. GHCR에서 `0.58.1` App와 `0.58.1-migrate` Migrator의 실제 digest/role/version/revision/linux/amd64를 둘 다 확인하고 `v0.58.0` 기존 태그/digest 불변을 확인한 후에만 Issue #216 완료 표시. Main job success만으로 확인 불가.
4. 운영 환경 적용은 별도 승인: `.env` 수동 수정, 같은 `CAD_DATA_VOLUME_NAME`, 신뢰하는 OCI image pull/source check, `g7-deploy.py status/plan --json`의 정확 지문, maintenance/Writer0·백업·격리 복원·별도 start. 현장 DXF·2PC·GPU 및 #218 자동 Worker 미구현은 별도.

---

## #216 — 0.58.1 신규 불변 App/Migrator 릴리스 운영 경계 (2026-11-03)

- **전제:** #212 및 #208 P1-A Main 코드 병합 후 기존 0.58.0 GHCR 이미지쌍 중복으로 실제 Scene 보완 코드가 게시되지 않았다. 이전 v0.58.0 tag/digest 보존, 신규 0.58.1의 App/Migrator 두 이미지가 모두 빌드·게시되고 정확한 source/version/role/linux-amd64/digest를 확인하기 전 운영 배포를 진행하지 않는다.
- **호스트 절차:** 운영자가 검증한 0.58.1 App 및 0.58.1-migrate를 수동 pull한 후 기존 CAD_DATA_VOLUME_NAME을 유지하고 사설 .env에 GHCR_IMAGE/GHCR_MIGRATION_IMAGE/G7_RELEASE_SOURCE_COMMIT을 수동 변경한다. 최신 태그만 단독 사용하지 않는다.
- python3 src/scripts/g7-deploy.py .env status --json → python3 src/scripts/g7-deploy.py .env plan --json. installed/target/registryChain/실제 64hex planId, 기존 source bytes/Schema·baseline·checksum, 충분한 backup 및 복구 준비, App 정지/Writer0 확인.
- python3 src/scripts/g7-deploy.py .env execute --approve-plan <실제-planId> --json. Upgrade 성공 후에도 App STOPPED; plan --operation start로 새 지문을 확인해 별도 start 승인. lock/hold/restore required·부분 GHCR pair·불일치 이미지·미등록 경로는 HALT하며 수동 manifest/DB/볼륨 편집·강제 초기화 금지.
- 실제 로그인/RBAC/CAD/Scene/Memo/Zone/Outline/Audit/Current/원본과 업무 화면은 별도 현장 수용. 이 PR은 CI/실 OCI 게시/현장 수용이 완료되지 않은 배포 전 후보. Worker/Queue는 #218로 구분. [runbook](../src/deploy/g7-greenfield/README.md), [design](Issue216.md).

---

## #208 CI #457 — 직접 Node Scene converter NO-GO 운영 가이드 (2026-11-03)

이 PR의 Node direct PoC는 임의 신규 DXF 업로드를 자동 Scene 변환하지 않는다. [CI #457](https://github.com/planner77/layoutManager/actions/runs/41520729471)에서 source/font 검증 후 `three-dxf-viewer@1.0.44`가 Node에 없는 `window`를 비동기적으로 참조하여 4 unhandled rejections 발생. 기존 Vitest assertions 962 PASS에도 **Unit Job/CI 실패**. 이를 서버 CPU-only Scene 생성 완료로 표시하거나 Worker를 켜서는 안 된다.

수정된 테스트 PoC는 Node에서 `DXF_PARSE/SCENE_CONVERTER_UNAVAILABLE`로 파생 Asset 게시 전 거부한다. 일부 Object3D/DTO 존재, Viewer fallback 성공, 자체 생성 테스트 Group은 진짜 DXF 작업 READY가 아니다. 운영자는 기존 승인된 브라우저 수동 `Scene 생성/재생성 → 영속 저장` 절차와 `CurrentScene` 실제 검증 READY만 사용한다. 임의 `window` mock, unhandled rejection 무시, CI test skip, 기존 READY/Current 포인터 삭제·원본 재등록, G7 Auth/Writer 강제 활성화 및 볼륨 초기화로 해결하지 않는다.

후속 서버 독립 headless/지원되는 순수 파서 실제 GO 실증·자원/시간 제한·Worker/Job/Audit·재시작/장애 복구 Runbook 준비 전에는 앱/Migrator/Worker 릴리스를 승인하지 않는다. 자세한 NO-GO 기술 판정 [Issue208](Issue208.md); 실제 CI 현황 [TestReport](TestReport.md)/[FailureLedger](FailureLedger.md). 현장 #113/#193 별도 미수용.

---

## #208 P1-A 운영 금지선 — Node converter 실험과 자동 생성 구별 (2026-11-03)

`src/server/scene/node-converter-poc.ts`는 테스트 전용이며 App API/Worker/Compose/환경변수/Volume/DB schema에 연결되지 않았다. 최초 DXF 업로드 후 서버 Scene 자동 생성, 목록 job status/재시도는 **아직 사용할 수 없다**. 수동 Scene 생성·저장 및 서버 READY 검증은 #212 기존 절차대로 수행한다. P1-A Node/font/encoding/geometry/round-trip 합성 CI 성공·CPU-only OCI·현장 20MiB DXF 모두 별도 확인이 필요하고, 미확인 시 AUTO WORKER 설정/이미지 enable 금지. G7 active/Editor/Site·source hash/버전/Current/기존 READY/영속 메모·외곽선/Zone 보존, #209 등록 업그레이드와 실제 Volume 이관 금지 정책을 계속 따른다. 후속 Queue·Lease/OOM/timeout/Recovery Runbook은 [Issue208](Issue208.md).

---

## #212 — 수동 DXF Scene 재생성 실패 시 운영 절차 (2026-11-02)

1. Viewer의 `도면 > 원본 DXF로 Scene 생성/재생성`을 **명시적으로** 실행한다. 생성 완료 여부는 `도면 표시 완료`가 아니라 `THREE_SCENE_ARTIFACT_READY` 상태와 **Scene Asset 저장** 명령의 활성화로 확인한다. 저장 후에는 서버 `READY` 응답과 재접속 시 `READY_SCENE` 복원을 별도로 확인한다. 저장 전 브라우저 후보는 서버에 영속화되지 않는다.
2. `FALLBACK_DXF_DISPLAYED_SCENE_FAILED`가 나오면 레거시 `dxf-viewer`는 도면만 표시한 것이다. Scene 생성·저장 성공이 아니며 저장 버튼을 사용할 수 없다. 재시도 전에 Stage/Code와 비민감 통계를 보존하고 글꼴 배포/지원 DXF 버전/리소스·속성 cap을 점검한다. `SCENE_CONVERTER_UNAVAILABLE`은 font vs parser 미확정, `SCENE_TEXT_INDEX_FAILED`는 Unicode/코드페이지·BLOCK 텍스트 검색 경로, `SCENE_UNSUPPORTED_GEOMETRY`는 typed attribute/도형 비지원, `SCENE_ASSET_TOO_LARGE`는 기존 schema limits 확인. 코드가 UNKNOWN이면 정확한 재현 없이 특정 원인 확정 금지.
3. 브라우저 metric의 `sceneBuild.steps`는 각 단계의 outcome/elapsedMs, `stats`는 원본 bytes/기하 객체 수/속성 scalar/직렬화 byte 등 숫자다. 이 값만 공유하고 원본 DXF·메모/문자 내용·Handle·SHA/내부 파일 경로·원본 Exception/DevTools Stack·계정/토큰·고객 CAD 화면 캡처를 공개 GitHub/CI에 첨부하지 않는다. 실제 현장 재현은 사내 안전한 경로에서 관리한다.
4. 기존 서버 READY/Version/Current, APP_CREATED/Memo/Zone/Outline는 실패 시 그대로이다. 원본 삭제·재등록/볼륨 초기화·Auth/Writer 강제 활성화·Scene 크기 한도 확장을 해결법으로 사용하지 않는다. 서버 저장 시 401/403/409/503은 별도 G7 인가·CAS/Storage 수리이며 Browser 단계 READY와 무관하다.
5. 최초 업로드 직후 서버 백그라운드 자동 Scene·상태 조회/재시도는 [#208](https://github.com/planner77/layoutManager/issues/208) 미구현 범위, 현장 실 DXF/GPU/2PC는 #113/#193 수용 필요. [설계](Issue212.md), [TC](TestPlan.md), [실제 결과](TestReport.md).

---

## #211 PR #213 — 배포 계획에 Registry Chain 표시 확인 (2026-11-02)

`g7-deploy.py .env plan --json`의 `registryChain`은 #209에 등록된 forward edge 종류(`COMPATIBLE`, `MIGRATION`)를 실제 순서로 표시한다. 예: 기존 설치가 0.56.0에서 0.58.0으로 이동하는 등록 경로는 `["COMPATIBLE","COMPATIBLE"]`로 보여야 한다. 과거 host helper 필터가 이 배열을 제거하여 잘못 `[]`로 표시하는 문제가 PR #213 리뷰에서 확인되었다. 보완 후에는 정상 Upgrade chain이 누락/비어 있거나 계획/결정과 맞지 않으면 `G7_DEPLOY_UPGRADE_CHAIN_INVALID`로 승인 전 BLOCKED 처리한다. 무시하고 `--yes`/수동 marker 편집/직접 SQL로 우회하지 않고 설치 소스/이미지·registry chain·로그와 보존된 복구 Runbook을 확인한다. 비밀/SQL/원본 payload를 표시에 포함하지 않는다. [설계](Issue211.md) [검증](TestPlan.md).

---

## Issue #211 — 신규·재시작·보존 업그레이드 공통 운영 명령 (2026-11-02)

**권장 명령:** `python3 src/scripts/g7-deploy.py .env status --json` → `plan --json` → 검토한 64자리 `planId`로 `execute --approve-plan <계획지문> --json`. 성공한 Upgrade는 App 정지 유지: `plan --operation start --json` → 새 계획지문으로 `start --approve-plan <start-planId> --json` → `status`. 기존 설치 Volume 이름 유지. 이전에 신뢰하는 이미지 쌍을 수동 pull 후 `.env`의 `GHCR_IMAGE/GHCR_MIGRATION_IMAGE/G7_RELEASE_SOURCE_COMMIT`을 운영자가 직접 변경한다. Source는 이미지 revision과 같은 40 소문자 hex, OCI label은 서명 아님. 복구 필요·중간 실패는 자동 재시작/lock 삭제/manifest 조작 금지, 기존 `g7-upgrade.py restore`의 새 격리 Volume 경로만 별도 운영 승인. manifest=target이 health·업무 데이터 수용 PASS가 아니다. [Issue211](Issue211.md) / [Runbook](../src/deploy/g7-greenfield/README.md).

---

## PR #210 P2 — readonly WAL 검사

호스트 preflight/plan/status는 source volume readonly를 유지한다. WAL/SHM/journal이 없는 안정된 WAL main DB만 CLI의 private detached read copy에서 확인하고 원본 identity/hash·sidecar 부재를 전후 검증한다. 실제 WAL이 존재하면 기존 SQLite snapshot을 사용하며 WAL을 무시해 성공시키지 않는다. 임시 copy는 자동 정리하고 durable SQLite/CAD 복구 세트와 구별한다. source가 검사 중 변하면 fail-closed이며 writer 정지 후 새 계획을 확인한다. 별도 설정/우회 플래그는 없다.

---

## #209 — 기존 Greenfield 업그레이드 운영

빈 볼륨 최초 설치와 기존 설치의 릴리스 업그레이드는 [Greenfield Runbook](../src/deploy/g7-greenfield/README.md)의 각각 별도 절을 따른다. 기존 Greenfield의 볼륨명을 유지하고 `python3 src/scripts/g7-upgrade.py .env preflight`, `plan`, `auto`(호환 Schema) 또는 `apply --approve-plan <SHA>`(등록된 Schema 변경)를 사용한다. Python3/Docker Compose v2가 필요하며 이미 신뢰 검증하여 pull한 App/Migrator 쌍의 OCI version/source/role/architecture를 호스트에서 확인한다. `G7_RELEASE_SOURCE_COMMIT`은 목표 이미지 revision과 같은40hex로 설정한다.

변경 명령은 App 정지·동일 볼륨의 다른 실행 컨테이너0을 검사한다. 성공해도 App은 정지 상태로 두며 결과/업무 복구 세트를 확인한 뒤 matching App을 기동해 Health·로그인/인가·CRUD를 수용한다. Docker 외 host writer는 운영자가 정지해야 한다. 복구 세트는 DB/CAD 비밀정보를 포함하므로 private 저장·별도 암호화/오프호스트 보관 정책을 적용하고 Git/Actions artifact/공개 로그로 반출하지 않는다. 같은 디스크의 자동 세트는 디스크 자체 고장 대비 외부 백업의 대체가 아니다.

진단은 code/stage/retry/action만 읽는다. lock/hold 또는 RESTORE_REQUIRED에서 marker를 편집하거나 강제로 잠금을 지우지 않는다. 검증된 세트를 새 빈 복구 볼륨에 복원하고 이전 이미지 contract·업무 검증을 통과한 경우에만 명시적으로 서비스 대상으로 채택한다. 상세 명령·오류 대응은 위 Runbook이 정본이다. 이번 구현/CI 작업은 실 운영 DB·볼륨 수정 승인이 아니다.

---

## PR #200 — 구역 조회 재시도·Renderer 전환 수리 (0.56.0 후보 유지)

G7 OFF는 public status로 확인해 구역 API의 불필요한 503 조회를 생략한다. 구역 조회의 일시적 오류·권한 변경 시 기존 보호 정보는 지워지고 오류 패널/다시 조회 경로가 남는다. 운영 상태나 권한을 복구한 뒤 구역 목록의 새로고침을 사용하며 서버 재인가를 통과해야 한다. 원본 재로드나 임시 CAD 작업 폐기를 재시도 조건으로 요구하지 않는다.

같은 Version에서 로딩 중 Viewer를 바꿔도 원본 다운로드는 공유한다. 실제 원본 통신 실패의 다시 불러오기와 다른 Version 전환은 기존 경로를 사용한다. 실패 Run과 실제 수리 검증은 FailureLedger/TestReport를 따른다. 환경 변수·DB/Volume·Auth/Writer 설정을 변경하는 수리가 아니다.

---

## #196 구역 저장·버전 정합성 운영 (0.56.0 후보)

- 구역 API는 Version으로 실제 층/Site를 해석하며 서명된 G7 ACTIVE·세션·Site Grant를 요청마다 검사한다. Reader 조회, Editor/Admin 공동 수정, 작성자 또는 해당 Site Admin 논리 삭제, Site Admin 카테고리 관리다. G7 OFF·Writer OFF·구역 Schema 부재에서는 쓰기를 활성화하지 않는다.
- 새 빈 Greenfield baseline에만 구역 테이블을 설치한다. 기존 DB/Volume에 DDL을 자동 적용하지 않는다. 과거 baseline 조회 호환성을 구역 쓰기 지원으로 해석하지 않는다. 운영 이전·백업/복구 수용은 별도 승인 절차다.
- 409는 최신 revision/부모/Scene 변경을 확인하고 명시적으로 재적용한다. 네트워크 결과 불확실 시 신규 생성은 같은 Idempotency-Key/정규화 payload로 재시도하며 현재 인가를 다시 통과해야 한다. 신규 버전은 경계 미매핑, Scene Reset은 구역 정보·이력을 보존하고 해당 버전 경계를 재연결 필요로 전환한다.
- 참조는 plain text와 인증정보·query·fragment 없는 HTTP/HTTPS 링크다. 서버는 URL을 fetch하지 않는다. 원본/설명/참조 전문과 credential을 진단 로그에 복제하지 않는다. 설계 정본은 [Issue196](Issue196.md), DB는 [Database](Database.md), 실제 검증/실패는 TestReport/FailureLedger다.

---

## 0.55.2 PR #192 — 병합·게시/현장 경계 (2026-11-01)

- 정확 HEAD [PR CI 41281582636](https://github.com/planner77/layoutManager/actions/runs/41281582636) Verify/Docker 성공 후 Main Squash `b3fcf3eda19177f52e00c0191d5ffb9f333bb0e8`. [Main CI 41283558627](https://github.com/planner77/layoutManager/actions/runs/41283558627) 시작 확인했으며 GHCR 0.55.2 App·0.55.2-migrate 쌍의 완료/digest **NOT VERIFIED**. 최초 태그 존재·충돌 검증 외 재태그/수동 게시 없음.
- #81/#160 `closed/completed`는 코드·합성 CI 수용이며, #193 S7 통합 현장 및 #96/#113/#190 업무/보안/성능 수용을 통과한 것이 아니다. 현장에 승인 없이 Compose 재시작/기존 데이터 마이그레이션/Writer·Auth 활성화 금지. 최초 설치는 빈 Greenfield + DXF 수동 재등록 정책 유지. 민감 DXF 원본·SHA·로그/실 자료는 GitHub 반출 금지.
- 이 문서-only 원장 기록은 런타임 코드나 이전 OCI pair를 수정하지 않는다; `docker-publish.yml` release-scope docs-only skip 조건을 유지한다.

---

## Epic #81/#160 — 중복 Scene Target 및 Reset 불일치 대응 (2026-11-01)

- Viewer Memo 스냅 대상 Origin/ID 중복 시 임의 Target을 강제로 선택하지 않는다. 마지막 WCS/BROKEN 표시를 유지하며, 재조회/유일 ID 확인 후 사용자가 명시 재시도한다. FREE WCS 배치는 유지하고 관계를 무단 서버 저장하지 않는다.
- S6 reset 요청/DB Snapshot이 다르면 409 전체 거절·최신 상태 재조회가 원칙이다. 복수 행/누락/충돌 시 원본 DXF/READY SceneAsset 및 업무 데이터의 부분 수정은 수행하지 않는다.
- **운영:** 기존 SQLite/Volume Migration·CAD 반출·Auth/Writer 강제 ON/게시된 이미지 덮어쓰기 금지. #96/#113/#190 현장 2PC/GPU/백업·복구 및 #160 S7 Owner Managed 수용은 별도. [세부](Epics81-160.md).

---

## 2026-11-01 v0.55.1 병합/게시·현장 인수 분리

- #189 코드/합성 PR CI 성공, Main Squash `19167bc3274ac7955ecb2935602f0404cd0a82bf`, Main CI [41280051780](https://github.com/planner77/layoutManager/actions/runs/41280051780) 시작. GHCR 게시 완료/OCI App+Migrator Digest는 **Main CI 최종 확인 전 미검증**이며 사용자 지시로 모니터링하지 않는다. 정식 운영 Compose의 0.55.1 쌍 사용은 양쪽 digest 확인 후 별도 결정.
- #186은 Owner Managed 코드·합성 행정 종료, 실 DXF/GPU frame/Heap·2PC 및 Backup/Restore Owner 수용은 후속 **#190 OPEN/BLOCKED**로 이관. #96/#113 추가 현장 AC 유지. 승인 전 기존 DB·Volume/Migration/Auth/Writer·기밀 DXF를 변경하지 않는다.
- 아래 #186 OPEN/필드 수용 문장은 이관 시점 이전의 구현 지침이며, 실 현장 미수용 추적은 현재 #190에서 수행한다.

---

## #186 / PR-C — Memo 10k/Heap 격리 측정·현장 인수 (0.55.1 후보, 2026-11-01)

- 운영 측정과 CI는 분리한다. CI의 1k/10k `LINE` 합성·100핀/0핀/100핀 CSS hide 측정은 CPU/Browser/Javascript 경향 확인일 뿐, 실제 CAD·GPU/VRAM 현장 합격이 아니다.
- 도입 시 `src/tests/e2e/issue174-memo-performance.spec.ts`의 30 rAF frame p50/p95/max·16.7ms 초과 건수와 1/2/3회 종료 GC used Heap/DOM count/Worker/listener를 **같은 버전·조건·워밍업**에서 재측정한다. 첫 실행/카메라 이동/React paint/Next route cache/CDP inspector의 영향은 각각 기록한다. CDN/로그인·계정/도면 경로·원본 해시 등 현장 식별 정보는 공개 파일에 기록하지 않는다.
- App-local 성능과 시스템 GPU 성능은 다르다. 사내 Owner가 1k/10k/100k 실제 DXF·Memo/Target 혼합 부하 및 PC CPU/GPU/Browser/driver 조건, WCS/최대 오차, frame p95/최대·Heap 반복 허용치/VRAM SLA를 **사전 승인**한 후 #113/#186 필드 Gate를 진행한다. 도면 원본/리포트/환경 상세는 사내 비공개 저장소에 보존한다.
- 사용자 기능: 동일 Site Editor 공동 수정(#172), 삭제는 Memo 작성자 또는 Site Admin, Version/Scope/Session/CAS/Audit. 렌더 batch 최적화는 좌표·핀 레이블·drag/ESC·스냅 후보·서버 Memo/Scene 데이터를 변경하지 않는다.
- 신규 빈 Greenfield 2PC·백업/Restore 및 실제 GPU/사용자 동의는 #96/#113/#186에서 별도 Owner Managed 판정한다. 설치 Auth Writer 강제 활성화·기존 DB/Volume migration/DRM 우회는 금지.

---

## #172 / PR-B — 메모 공동 수정 운영·권한 수용 (0.55.0 후보, 2026-11-01)

1. **권한 표:** 같은 Site Grant의 Editor는 작성자와 무관하게 Memo 제목/본문·WCS·일정/완료·Visibility/Group·Anchor를 수정한다. **삭제**는 해당 Memo의 원 작성자 또는 Site Grant 가진 Admin만. Reader는 읽기만, Admin이라도 Site Grant가 없으면 Memo 변경/삭제 불허. 원본 작성자·생성시각은 고정, 수정자는 서버 감사에 남는다.
2. Viewer의 메모 삭제 버튼은 권한 없는 다른 Editor에서 disabled지만 권한 판단은 최종 서버 요청의 signed G7 Session·Site·Role·Version/CAS/CSRF·Audit로 수행한다. 로그인·Grant가 변경됐으면 새로고침/목록 재조회 후 다시 시도한다. Error 401/403/409는 무단 재시도·데이터 삭제 없이 알려야 한다.
3. SOURCE_ONLY는 타 작성자 Memo의 SOURCE 연계를 마지막 WCS의 BROKEN으로 바꾸되 메모를 보존. ALL은 실제 soft delete이므로 다른 작성자 Memo를 가진 Editor는 전체 거절; Site Admin만 혼합 작성자 일괄 삭제 가능. 변경 전 영향/대상 개수와 리비전을 확인한다.
4. Group 생성/수정/삭제는 생성자 전용(기존 정책)이나 소유 Group 제거 시 포함된 메모는 미분류로 이동, 메모 자체 삭제하지 않음. 파일·SceneAsset/Current/Version 원본 및 감사 원장은 보존한다.
5. 신규 설치 현장 2 PC에서 Author A/Editor B/Admin C/Reader 및 다른 Site Grant 회수·로그아웃·세션 만료·동시 CAS·Undo/Anchor/재접속·백업·Restore를 비공개 증거로 수용(#96/#113). 사용자 본인의 현장 GO 전 Docker Compose/Auth Writer/배포·GHCR는 변경하지 않는다.

---

## GLB / glTF 내보내기 — 0.54.0 후보

1. 준비된 DXF를 `three-dxf-viewer`로 열고 `도면 → GLB / glTF 내보내기`를 선택한다.
2. DXF 전체 또는 렌더 레이어를 고른다. 화면의 숨김 상태와 내보내기 포함은 별개다. DXF의 임시 이동·회전은 적용하지 않고 원래 렌더 배치를 사용한다.
3. 필요하면 확정된 브라우저 외곽선을 포함한다. 서버 외곽선은 조회 옵션을 직접 선택하며 로그인·해당 도면 읽기 권한이 필요하다. 서버 조회 거부는 해당 그룹의 사유로 표시한다. 공개 DXF/브라우저 개체만 내보내는 데 그 권한을 요구하지 않는다.
4. 형식·파일 이름·원본 단위·원점을 정하고 포함 범위를 확인한다. INSUNITS1/2/4/5/6은 inch/international foot/mm/cm/m로 자동 환산한다.0·미상·21을 포함한 그 외 값은 허용 단위 중 명시 선택해야 한다. 원점은 원본 WCS 기준이며 결과는 미터의 glTF XZ 평면이다.
5. 제외 사유·스타일 손실·원본 Entity coverage 확인 불가 안내를 읽고 필요한 부분 산출 동의 후 다운로드한다. 옵션/도면/개체/계정이 바뀌면 다시 확인해야 한다. 서버 내용·권한 변경은 파일 전송 전에 재검사하며 불일치면 결과를 버린다.

지원 상한은 렌더 drawable20,000개, 확장 정점250,000개, index750,000개, local/server 외곽선 각각100개, 추정 decoded64MiB, 결과32MiB다. 개별 지원 객체도 선택 조합이 상한을 넘으면 준비 단계에서 거절될 수 있다. 범위를 줄여 다시 시도한다. Float32 추가 오차가0.1mm를 넘으면 원점을 조정하거나 범위를 줄인다. 이미 Renderer가 잃은 원본 좌표 정밀도를 복구하지는 않는다.

지원 범위는 평면 render Line/LineLoop/LineSegments/Mesh/Points 및 검증된 Polygon/MultiPolygon/Hole이다. merged BLOCK 내부 Layer와 원본 Entity의 정확한 일대일 분할은 보장하지 않으며 현재 표시 렌더 레이어를 사용한다. 점선·선 굵기·점 크기는 교환 시 손실될 수 있다. Sprite·지원하지 않는 재질/texture·비평면·잘못된 기하 등은 이유와 함께 제외한다. Memo는 아래 별도 계약으로 지원한다. DWG·dxf-viewer 내보내기는 지원하지 않는다.

취소 또는 창 닫기는 결과 전송을 막는다. 직렬화가 시작된 구간은 즉시 CPU 중단이 불가능할 수 있어 정리가 끝날 때까지 새 내보내기를 막는다. 다운로드 시작과 브라우저 파일 저장 완료는 구분한다. 실제 검증 상태는 [TestReport](TestReport.md)를 따른다. 원본 파일·Current·DB·영속 Scene을 내보내기로 수정하지 않는다.

### 메모 포함과 글자 높이

메모 포함은 기본 OFF다. 전체 또는 명시 선택을 사용하고 서버 메모는 별도의 조회 옵션으로 불러온다. 숨긴 메모의 명시 포함은 Viewer 표시·선택·Undo를 바꾸지 않는다. 서버 권한이 거부되면 해당 private 목록과 선택을 제거하며 남은 local 선택으로 범위를 다시 확인한다. 메모 제목/본문은 bundled NanumGothic으로 그리며 원본·일정·완료의 필요한 값만 파일에 담는다. 연결이 끊긴 메모는 마지막 WCS와 경고를 사용하며 부분 동의를 요구한다. 오래된 SESSION projection은 현재 row로 다시 조회해야 한다.

글자 높이는0.001~10m다. 초기 AUTO0.1m는 잠정값이며 포함 범위 확인 시 선택 DXF/외곽선의 미터 extent/60을0.01~1m로 제한해 계산한다. Memo-only는0.1m다. 정확한 높이는 확인 결과에 표시한다. 직접 편집한 MANUAL 값은 선택을 바꿔도 유지하며 `글자 높이 자동`으로 되돌릴 수 있다. 화면 CSS label 간격은 교환 파일에 적용하지 않는다.

총 Memo100개, 제목100자·본문2000자, 개별 texture2048²·누적8,388,608pixels 및 기존 decoded64MiB/파일32MiB를 넘으면 범위를 줄인다. 전체 문자를 보존하며 예산 초과·지원하지 않는 glyph·글꼴404/invalid/15초 timeout·Canvas/PNG 실패는 명시 오류로 처리한다. 문자를 자르거나 다른 글꼴로 조용히 바꿔 성공시키지 않는다. emoji 등 번들 글꼴에 없는 문자는 수정 후 다시 시도한다.

FontFace 준비 취소는 대기를 끝내고 늦은 등록·전송을 막지만 native load Promise 자체의 종료를 기다리는 보장은 없다. PNG/GLTF 인코더의 비중단 구간은 실제 완료·owned 정리까지 새 job mutex를 유지한다. Browser 시험은 등록 FontFace·canvas 크기·Blob URL과10회 결과/heap을 관측했으며 직접 GPU texture/material/geometry 해제 횟수 또는 장기 leak-free를 입증하지 않는다. 정확 결과와 계측 범위는 TestReport를 따른다.

## 0.52.0 후보 — #174 메모 스냅과 위치 이동

메모 추가에서 화면 위치를 선택하거나 WCS를 입력해 `좌표로 배치`를 누른다. 후보 목록에서 다른 객체/점을 고르거나 `스냅 안 함 · 입력한 WCS 사용`을 선택한 뒤 저장한다. 후보 개수/검사 상한 안내가 나오면 확대하거나 위치를 바꿔 다시 찾는다. 좌표를 편집했거나 계정·카메라·대상이 바뀌면 후보를 다시 조회한다. 이전 조회가 늦게 끝나도 새 좌표나 취소한 입력을 복원하지 않는다.

기존 메모의 `위치 이동 시 연결`에서 기존 연결 유지, 연결 해제, 스냅 후보 선택을 고른 뒤 위치 적용 또는 핀 드래그로 확정한다. 여러 후보가 있는 이동은 후보를 선택하거나 해제한 뒤 적용한다. 객체가 사라진 BROKEN 연결은 마지막 WCS를 유지하며 유지 이동을 거절하므로 연결을 해제하거나 대상을 다시 선택한다. Viewer의 임시 연결은 서버에 객체 참조로 저장하지 않으며 새로고침/Renderer·Version 전환 때 사라진다. 영속 연결은 메모 작성자에게만 변경을 허용하고 현재 Memo/Scene/대상 revision 충돌 시 다시 조회해야 한다.

서버 WCS 저장은 성공했으나 대상 변경으로 임시 연결을 적용하지 못했다는 안내가 나오면 저장된 WCS를 확인한 뒤 후보를 다시 선택한다. 이 경우 연결 유지나 rollback이 성공했다고 간주하지 않는다. 응답 불확실·저장 실패에는 기존 관계를 임의로 삭제하지 않는다. 실제 설치/운영 승인과 검증 범위는 [TestReport](TestReport.md)를 따른다. 이번 후보에는 Schema 변경·기존 볼륨 자동 migration·권한 정책 변경이 없다.

### 합성 Auth Browser의 시계 통제

Host wall clock 역행이 확인된 개발 환경의 양성 Auth E2E만 `G7_RUNTIME_E2E_MONOTONIC_CLOCK=true`로 `playwright.g7-runtime.config.ts`를 실행할 수 있다. Config가 만든 owned disposable fixture와 정확 경로/권한을 확인한 별도 preload가 사용되며 기본 startup/운영 환경에는 적용하지 않는다. Greenfield의 별도 flag와 혼용하지 않는다. 제품 rollback 거부 시험을 유지하고 native 실패와 controlled 재시험을 TestReport에 구분한다.

## 0.51.0 후보 — #71/#73 저장 외곽선 사용과 설치 경계

G7 활성 로그인과 해당 Version의 Site 권한이 있으면 `작업 → 외곽선 목록`에서 서버 저장 항목과 전역 활성 타입을 조회한다. Reader는 조회만, Editor 이상은 타입을 지정한 저장·수정·논리 삭제를 사용할 수 있다. 수정·삭제 409 충돌 시 목록을 다시 읽고 작업을 재검토한다. 저장 응답이 유실되어 결과가 불확실하면 **같은 사용자·Version·Idempotency-Key와 같은 본문**으로만 재시도한다. 다른 내용에 같은 키를 재사용하면 409, 이미 삭제된 결과의 재시도는 410이다. 브라우저 Undo는 서버 저장 작업을 되돌리지 않는다.

트리 항목은 서버 Snapshot을 다시 조회해 표시하며 Scene pointer가 바뀌어도 기존 기록과 연결 메모의 마지막 WCS를 보존한다. 원본 기반 서버 행은 Source-v2 JSON, APP_CREATED 업무 WCS 행은 APPGenerated-v2 JSON으로 따로 내보낸다. 이 서버 Snapshot 가져오기는 새 브라우저 UUID를 사용하며 저장 항목이나 원본 인증을 복원하지 않는다. 일반 Generated-v2 파일의 기존 UUID 복원은 유지한다. 모바일에서는 `작업`의 간결한 도구 패널에서 접근한다.

신규 Schema marker `202611010001`은 **새 빈 Greenfield**에만 설치한다. 기존 DB/볼륨을 자동 migration하지 않는다. 구 Schema에서 영속 조회가 503을 반환하면 설치 marker와 App/Migrator 버전 정합성을 확인한다. G7 승인 만료·변경 역시 안전한 503으로 차단한다. 운영 전 백업·별도 승인 및 실제 검증 결과는 [Database](Database.md), [TestReport](TestReport.md)를 따른다.

## 0.50.0 기록 — #65 전역 타입 사용과 설치 경계

활성 서버 인증의 Admin은 Viewer에서 `작업 → 외곽선 타입 관리`를 연다. 타입 이름·설명·정렬 순서를 입력해 등록하고, 목록 행에서 수정·비활성화·복구한다. 검색은 이름 일부를 사용하며 페이지는 50개씩 표시한다. 비활성 타입도 이름을 예약한다. 수정 충돌(409)이면 목록을 다시 조회하고 변경 내용을 확인해 다시 저장한다. 권한 회수·로그아웃·지원하지 않는 Schema에서는 조회 데이터와 쓰기 동작을 차단한다.

타입 관리에는 사업장 Grant를 추가로 요구하지 않는다. 이 전역 목록 권한이 도면·메모의 사업장 접근권을 부여하지는 않는다. Reader/Editor는 활성 타입을 읽을 수 있고 관리 메뉴는 비활성이다. 타입 삭제 대신 비활성화를 사용하므로 기존 외곽선 참조가 남는다. 당시 후속이던 타입 확정 UI와 영속 트리 연결은 위 0.51.0 후보를 참조한다.

최신 빈 Greenfield 설치만 새 타입 Schema를 생성한다. 기존 DB/볼륨을 최신 release marker로 바꾸거나 ALTER를 수동 적용하지 않는다. 기존 Schema에서 API503이 발생하면 설치·release 정합성을 확인한다. 이전 Schema의 검증 호환이 새 release의 운영 승인을 뜻하지 않는다. 정확한 DDL과 격리 백업/복원 시험은 Database/TestReport를 따른다.

## 0.49.0 후보 운영 로그 조회 — #60/#61/#62

기존 최초 관리자/서버 세션 절차를 사용한다. 관리자는 계정/권한 관리에서 조회할 Admin에게 `logs:read` 특별 Grant를 명시적으로 부여한다. Admin 역할만으로는 로그를 볼 수 없으며 Site Grant나 도면 삭제 비밀번호는 로그 권한이 아니다. 권한 회수·로그아웃·만료 이후 API와 직접 화면 URL은 차단한다. 화면 진입도 Node Proxy에서 같은 인가로 401/403/429/503을 반환하며 CAD 경로에는 적용하지 않는다. 운영 활성화를 위해 G7 검증을 우회하거나 기존 볼륨을 새 설치로 취급하지 않는다.

`LOG_STORE_ENABLED`와 private `/data/logs`의 기존 보관 절차는 아래 #58/#59 운영 지침을 따른다. 이 기능을 추가하는 것만으로 설정을 활성화하거나 디렉터리를 생성·삭제하지 않는다. 웹 화면의 출처는 정제된 app/maintenance만이며 Next/컨테이너/Nginx는 기존 운영 CLI를 사용한다. UI/권한/오류 및 조회 상한은 Logging과 Architecture의 R1 절을 따른다. 안전한 로그 DTO만 표시하며 전체 로그 파일 다운로드는 없다.

읽기 API 장애나 410 페이지 만료 때 조건을 좁혀 재검색한다. 로그 IO 장애를 해결하려고 CAD/DB 볼륨을 삭제하거나 권한을 0777로 완화하지 않는다. 새 코드·합성 시험과 실제 현장/게시/배포 수용은 TestReport에서 분리한다.

## PR #179 — 신규 Observability 정식 GHCR release v0.48.1 준비 (2026-10-31)

- v0.48.0 릴리스 태그는 기존 Main 소스를 가리키므로 절대 이동/재사용하지 않는다. 새 JSONL/phase instrumentation release 후보 버전은 `0.48.1` (App), `0.48.1-migrate` (Migrator). package + lock을 일치시켜 PR CI가 새 정확 HEAD에서 성공한 경우에만 squash merge와 Main CI GHCR 게시 경로를 사용한다.
- `v0.48.1` tag는 사전 조회 시 미존재, 실제 Git tag/App+Migrator GHCR Digest 생성은 Main CI가 실행 완료하기 전에는 확정하지 않는다. 이미 성공한 v0.48.0 / 배포 중인 볼륨/DB/개인 로그를 덮어쓰거나 삭제하지 않는다. 기존 Main tag/Registry를 건드리는 강제 재게시 금지.

---

## PR #179 — 영속 Logger Migrator 패키징 회귀 수정 (2026-10-31)

- Run 41202514157은 Migrator `ERR_MODULE_NOT_FOUND server/logging/store`로 Docker 검사 실패. Logger의 직접 import 파일을 Migrator Image에도 명시적으로 COPY하고 Docker build 자체에서 `test -f`와 `node --import tsx` 검사를 유지한다. CI 기준 이미지 비교는 Main Dockerfile 원본을 유지하되 동일 최신 소스의 새로운 로거 파일 한 건만 CI 임시 Dockerfile에 추가한다. PR CI 통과와 실제 운영 볼륨 수용은 별도로 판단해야 한다.
- 실제 `/data/db`, `/data/cad`, `/data/logs`, 운영 Auth/G7 상태, 기존 GHCR 이미지는 변경하지 않았다. 변경은 소스/CI 구성과 합성 시험에 한정.

---

## #58/#59 operational logging (2026-10-31)

Compose defaults LOG_STORE_ENABLED=true with private /data/logs under the same existing volume, separate from Docker local logs. Set LOG_RETENTION_DAYS=7 (1..30), LOG_MAX_FILE_MB=4 (1..8) and LOG_MAX_TOTAL_MB=64 (4..256) as bounded choices. UID10001 creates private 0700 directory and 0600 files. Keep using docker compose logs to inspect stdout, but never mount /data/logs into the web UI, expose it via an API or use Docker socket. Only server-internal getLogStoreStatus provides error/drop counters. Check backup space and permissions on an isolated volume before rollout. Old image rollback ignores the directory; do not use down -v. Live field volume/backup/recovery test NOT RUN. See [Issues58-59](Issues58-59.md).

---

## v0.47.5 Viewer 후보 사용/현장 검증 안내 (2026-10-31)

- Viewer 상단 첫 목록 아이콘은 전체 도면 목록(/)으로 이동. 도면 > 버전 목록은 해당 도면 위치의 버전 목록을 열며 별개. 임시 선택·작업 이력이 있으면 목록 이동 전에 경고하고 취소 시 Viewer 유지.
- 레이어, 외곽선 트리, 도구, TEXT 검색 창의 제목 핸들을 데스크톱에서 드래그하거나 방향키로 이동. 위치 초기화로 원래 edge 복원, 창 닫기는 현재 보조 창만 닫음. 모바일 320/375px은 단일 Drawer, 검색 query/레이어/Canvas 상태 보존.
- ANSI_949 표시가 남은 R2007+ UTF8 도면은 읽기 전용 TEXT 색인에서 호환 해석; 원본 파일은 변환·재저장하지 않음. 비반출 사내 현장에서 실제 DXF 버전·문자 검색/Focus를 검증할 것. 인가/DB/Compose/GHCR 운영 변경 없음.

---

## #88/#90 Memo 공유·도면 전체 검색 사용/보안 (2026-10-31)

- 영속 메모 공유: 도면 Viewer에서 대상 메모 선택 → `작업 > 선택 메모 링크 복사` 또는 메모 트리 행 `링크` → 현재 도면 Version 고정 URL. 클립보드 미지원 시 표시되는 읽기 전용 주소를 복사하거나 새 창으로 열기. 브라우저 임시 메모는 링크 공유 불가.
- 도면 전체 메모 검색: 홈 `/` → `메모 검색 (전체 도면)` → 제목/내용/그룹 검색어 입력. 기본 Current만, 과거 메모를 찾을 때에만 `이전 버전 포함`. 위치/작성자/완료/마감일 필터로 좁히고 `메모 위치로 이동` 클릭. 기존 도면 검색 결과와 혼합되지 않는다.
- G7 로그인·Reader 이상과 허가된 Site가 필요하고 Revocation은 매 조회 반영된다. 링크를 복사해도 제3자에게 권한이 생기지 않는다. 대상 메모가 삭제되거나 연결 앵커가 깨졌거나 Renderer가 호환되지 않으면 안전한 오류 및 재시도/일반 보기만 제공한다.
- 검색 단어는 URL/브라우저 기록에 남을 수 있으므로 비밀번호·비밀 문서 전문/기밀 공정 문구를 입력하지 않는다. 응답 캐시는 private no-store; 원문 Search query를 구조화 로그나 외부 통계로 보내지 않는다.
- M6/M7은 Greenfield DB를 변경하지 않는다. 기존 volume에 schema를 자동 도입하거나 운영 Authority/Storage/GHCR를 활성화하지 않는다. 현장 실측/PR CI 합격 전 운영 수용을 주장하지 않는다. [Spec](Issues88-90.md).

---

## v0.47.3 (#85/#86) Main/GHCR handoff — Owner Managed (2026-10-31)

- [PR #175](https://github.com/planner77/layoutManager/pull/175) exact green CI HEAD `a6d3bdef1cc3e8a12ca95e918b5a2d49fad83d50` Squash Main `c3e55a95ed2c7a61413e5b0577004252994fe988`. [Main CI 41145893248](https://github.com/planner77/layoutManager/actions/runs/41145893248) was started for v0.47.3 paired GHCR App/Migrator publish (release outcome **PENDING/NOT VERIFIED**; no image digest recorded).
- Source app/migrator tags after **verified successful publication only**: `ghcr.io/planner77/layoutmanager:0.47.3`, `ghcr.io/planner77/layoutmanager:0.47.3-migrate`. Do not deploy `:latest` alone without checking pair/version and digest, do not treat automatic CI initiation as actual GHCR publication.
- v0.47.3 M4/M5 persistence is a **fresh EMPTY Greenfield install only**, *not* a migration path from deployed v0.47.2 data. Earlier installed schema retains read support but metadata/group writes are unavailable. No operating volume/DB/CAD/S3 restore/migration or Auth/Writer runtime enablement was authorized by GHCR release or code Issue closure. 2-PC real DXF/Renderer/GPU acceptance remains separate.

---

## #85/#86 Greenfield operational boundary (2026-10-31)

New Memo M4/M5 tables are provisioned only on explicitly fresh empty G7 installations with version-matched App/Migrator. Prior installed volume retains M2 read, but persisted M4/M5 mutations fail closed 503. Do not upgrade existing DB/volume, activate Writer, publish GHCR, merge Main or claim field acceptance as part of this PR CI-only request. [Spec](Issues85-86.md).

---

## v0.47.2 공식 App/Migrator paired release — 신규 Greenfield 전용 (2026-10-31)

- 확인된 GHCR Version tag: `ghcr.io/planner77/layoutmanager:0.47.2` App sha256:45d6df2cdb2100d2cf6b20264f0a39bc407938902b1490492c4c5a29036a5c06; `ghcr.io/planner77/layoutmanager:0.47.2-migrate` Migrator sha256:77841b57e0e44b80b914beacedb02e4ce81bef2d0acb4524c545a19d6e47d6ad; `v0.47.2` Git tag와 검증된 Main `59068a62ad8bb4e90b9d016ed0ddc0e6ae639ab7` 일치. [Main CI #95](https://github.com/planner77/layoutManager/actions/runs/41131717206) SUCCESS.
- 신규 `G7-GREENFIELD-ANCHOR-20261031-1` 스키마에만 CadMemoAnchor 포함. **기존 v0.47.1 운영 SQLite/CAD/Volume을 자동 adopt·ALTER·삭제하지 말 것**. 새 빈 설치·Owner 승인·Site 권한·실 사용자 수용 전에는 앱 이미지 교체 또는 Auth/Writer 자동 활성화 금지.
- 메모 세션 GENERATED/RENDER auto-snap은 영속 관계가 아니며 새로고침 시 소실될 수 있고 영속 Marker는 권한/CAS/Source Canonical 검증 요구. S6 ALL Reset은 사용자가 명시 확인한 Version 데이터에 soft delete/Audit를 수행하므로 운영 초기화 전 백업·권한·실 장비 수용 별도 점검. 이번 ChatGPT 작업에서는 실제 운영 DB/CAD/S3/Compose 접근·개입 없음.
- v0.47.2 GHCR 게시 성공과 실제 사내 운영 배포/2PC 합격은 별개의 사건. 후속 #174/#172/#96/#113/#160 S7을 참조.

---

## #84/#167 v0.47.2 후보 — 신규 설치와 Reset 운영 경계 (2026-10-31)

- 최신 기능은 신규 EMPTY Greenfield `202610310001_greenfield_anchor_baseline`에만 `CadMemoAnchor` 관계를 생성한다. 기존 v0.47.1 DB·CAD/Volume/HOLD를 자동 채택/ALTER/삭제하지 않는다. 운영자가 신규 볼륨을 명시하고 App/Migrator 동일 검증 릴리스 쌍으로 설치해야 한다.
- Source-only는 승인된 로그인/Scope의 SOURCE 연결 메모만 BROKEN_ANCHOR/마지막 WCS 유지 후 브라우저 DXF_IMPORTED 작업을 초기화한다. ALL은 현재 Version 전체 live IDs+revisions/Scene Revision을 확인하고 한 거래에서 Memo/Outline soft delete 및 Audit. 작성자가 다른 Memo가 있으면 전체 거절(#172 Owner 결정 대기).
- 무단 원본 DXF/immutable Scene Asset/Current Version 변경 불가; 실패한 서버 요청 시 브라우저 작업 상태 유지 및 사용자가 재조회·확인 후 재시도. 브라우저 재시작/서버 권한 인증이 완료되기 전 자동 재시도 금지.
- 본 PR 단계에서는 현장 Compose 실행/DB 마이그레이션/DRM 진단/GHCR·이슈 종료 미실행. [전체 설계](Issues84-167.md), [FailureLedger](FailureLedger.md) 참조.

---

## #98/#83 — 외곽선·메모 신규 서버 영속 기능 운영 경계 (2026-10-30 PR 후보)

- 이 변경은 **신규 빈 Greenfield 설치에서만** 비즈니스 테이블 3개를 생성합니다. 기존 운영 DB/볼륨은 자동 Migration·수정·삭제하지 않습니다. 기존 Volume에서 새 업무 API는 의도적으로 503을 반환하며 수동 SQL로 보완하지 않습니다. 정확한 설치 및 수용은 [통합 설계](Issues98-83.md) 참조.
- G7 ACTIVE + 로그인/해당 Site Grant + Editor 이상에서 Memo/Outline 등록이 가능합니다. Reader는 해당 Site의 업무 목록만 읽습니다. Memo는 최초 작성자만 수정·논리 삭제 가능합니다. 다른 Editor에게도 Memo 수정권을 주는 정책은 추후 Owner 결정 사항입니다.
- 메모는 WCS 자유 좌표로 생성 후 서버 저장 및 다시 불러오기가 가능하며, 본문 수정은 좌표를 변경하지 않고 별도의 위치 이동 작업만 좌표를 변경합니다. OFF의 기존 M1 임시 메모는 유지하며 ACTIVE 실패 시 익명 임시 저장으로 우회하지 않습니다.
- 외곽선은 먼저 DXF Scene READY를 확인하고 Viewer에서 임시 확정한 뒤 **영속 외곽선 패널 → 서버 저장**을 명시적으로 실행합니다. 서버 저장 후 별도 WCS 오버레이에서 다시 열며 이름 변경·Translate/Rotate·논리 삭제를 수행합니다. Show/Hide는 세션 전용입니다. Scene revision을 변경하면 과거 앵커는 자동 재배치하지 않고 변경은 거절합니다.
- DXF 원본 Entity에 의존하는 SOURCE_CANONICAL 저장은 서버 소유 원본 바이트 SHA/Handle/canonical 검증을 통과해야 합니다. APP_CREATED 일반 WCS 계산을 원본 CAD 정밀 인증으로 표현하지 않습니다. 비승인 OutlineType(#65), 연결 Memo(#84), 구 볼륨 이관/보존, 물리 삭제와 실제 현장 검증은 별도.
- 본 후보는 PR CI 시작까지만 허용. 실제 운영 볼륨/OCI/GHCR/배포/Auth 활성화/Main CI/이슈 종료는 수행하지 않습니다.

---

## #166 S5 — 세션 Scene 작업 사용과 진단 (0.47.0 후보)

- 정상 READY Scene은 원본 GET/재파싱 없이 일반 객체 작업을 사용한다. `작업 → 외곽선 생성`의 **렌더 WCS 2D**가 기본이며 `기하 기준 → 정밀 원본`은 실제 원본 index·Handle 매핑이 있는 경우에만 선택 가능하다. 원본 Worker 실패/매핑 0건의 안내는 렌더 작업 및 외곽선 목록·독립 WCS 메모를 차단하지 않는다.
- `작업 → 선택·편집 도구`에서 일반 렌더·생성 선택 또는 생성 객체만 선택한다. Ctrl/⌘ toggle·방향별 Box·Space Pan·ESC 및 기존 레이어 메뉴를 사용한다. 병합 렌더 객체는 전체 Object3D 단위다. 렌더 차분 이동·회전 후 정밀 원본 index가 화면 상태와 불일치할 때 정밀 모드를 거절한다.
- **DXF_IMPORTED · 세션 작업 차분**에서 WCS 수치를 입력해 이동·회전하거나 선택 렌더 숨김/숨긴 렌더 복원·전용 Undo/Redo를 실행한다. APP_CREATED의 기존 명령 이력과 분리된다. 혼합 Origin은 전체 거절된다. Layer visibility와 작업 visibility는 서로 덮어쓰지 않는다.
- 브라우저 Reload/Renderer/Version 변경 시 모든 임시 결과·차분·메모가 소실된다. 저장된 Scene Asset을 재작성하거나 원본 DXF를 수정하지 않으며 새 서버 쓰기 API/Schema가 없다. 자유 WCS 메모는 객체 변형을 자동 추적하지 않는다. #84 연결 앵커/영속화 수용은 후속이다.
- 렌더에서 생성한 외곽선의 JSON은 `APP_CREATED` 및 렌더 기하 기준을 명시한다. 원본 Handle 증명이나 서버 저장 입력으로 사용하지 않는다. 기존 원본 검증 parser/canonical 경로의 거절을 완화하지 않는다. 실 CAD/GPU·2PC·외부 업무 영속 수용은 별도이며 공개 시험에는 합성 자료만 사용한다.

---

## #164/#165 Scene Asset 사용·운영 경계 (0.46.0 후보, 2026-10-30)

새 Scene Schema의 three-dxf-viewer 정상 조회는 서버 Scene 상태를 먼저 확인합니다. READY이면 immutable Scene bytes/manifest를 검증하여 복원하고 원본 DXF는 요청하지 않습니다. MISSING은 아직 게시된 Scene 없음, REBUILD_REQUIRED는 호환성/무결성 확인 필요, UNAVAILABLE은 접근/전송 장애입니다. 어떤 상태도 사용자 동의 없이 원본을 자동 재파싱하지 않습니다. 기존 Schema의 LEGACY_DISABLED는 별도 레거시 원본 조회 호환 경로입니다.

1. 최초 DXF 등록 후 또는 **도면 → 원본 DXF로 Scene 생성/재생성**에서 원본을 명시적으로 변환합니다. 생성만으로 기존 READY가 바뀌지는 않습니다.
2. **도면 → Scene Asset 저장**을 선택합니다. 기존 G7 활성 gate와 로그인·Editor 이상·해당 사업장 권한·Origin/CSRF가 필요합니다. 비활성 gate에서 신규 Scene 쓰기를 허용하지 않습니다.
3. 저장 성공 뒤 재접속/다시 불러오기는 READY를 복원합니다. 동시 변경으로 409가 발생하면 기존 Scene을 유지하며 최신 상태를 다시 조회합니다. 불확실 저장 응답을 이유로 원본/업무자료를 지우지 않습니다.

APP_CREATED 생성 외곽선/메모는 현재 기존 세션 정책을 따르며 #98/#83 독립 서버 영속 연계는 미구현입니다. Scene 저장 성공은 이 업무 객체 저장을 뜻하지 않습니다. 사용자 명시 dxf-viewer 전환은 원본 GET/파싱을 사용하는 레거시 조회입니다. 정확한 원본 추적/서버 canonical attestation은 Scene geometry만으로 승인하지 않습니다.

Scene 최대 bytes는 32 MiB이며 base64 요청과 manifest를 별도 제한·검증합니다. Local은 CAD 저장 루트 아래 `scenes/<server-asset-id>.json`, S3는 서버 설정의 별도 `scene/<server-asset-id>.json` namespace를 사용합니다. Browser는 ID-only API만 사용하고 locator/credential을 받지 않습니다. PUT/readback 후 DB pointer·Audit CAS를 확정하며 불확실 후보는 SceneOrphanJob에 남깁니다. 자동 sweep/실제 S3 정리는 이번 작업에서 실행하지 않습니다.

Schema 정본과 격리 migration 경로는 [Database](Database.md)를 따릅니다. 기존 운영 DB/marker/볼륨을 자동 adopt/migrate하지 않으며 신규 설치 후보의 실제 배포는 이번 범위가 아닙니다. 합성 검증은 임시 SQLite/Local/Mock S3와 독립 BrowserContext를 사용하고, 실 DXF·사내 S3·2대 PC는 #113 후속입니다. 아래 #161~#163 S2-only 설명은 당시 실험 기록으로 보존합니다.

---

## #161–#163 Scene 합성 실험 실행 (0.45.0 후보, 2026-10-30)

기존 Viewer를 그대로 실행하면 `three-dxf-viewer`의 변환 결과에 Origin/앱 ID가 붙으며 생성 외곽선의 기존 사용법은 같습니다. Scene Asset 저장/재접속/reset API나 메뉴는 아직 없습니다. 업로드 원본·운영 DB·S3 저장소를 별도 생성/이동하지 않습니다.

합성 실험만 단독 실행하려면 의존성 설치 후 프로젝트 Root에서 아래 명령을 사용합니다. Chromium이 필요하며 기존 설치는 `PLAYWRIGHT_CHROMIUM_EXECUTABLE`로 지정합니다. 별도 config는 실제 서버/DB 없이 localhost URL을 Playwright route로 가로채서 테스트 전용 HTML/JS/font를 제공합니다.

```bash
cd src
npx vitest run tests/unit/cad-scene.test.ts tests/unit/generated-document.test.ts tests/unit/canvas-object-selection.test.ts tests/unit/cad-memo.test.ts
npx playwright test --config playwright.scene-poc.config.ts --output="/tmp/cad-scene-poc-$(date +%Y%m%d-%H%M%S)-$$"
```

Vitest 명령은 도메인 회귀이며 Browser PoC는 `SCENE_POC` 계측/손실/음성시험 결과를 출력합니다. 동일 `scene-poc.spec.ts`는 기본 `npm run test:e2e`에도 포함돼 PR CI에서 자동 실행됩니다. 합성 fixture의 공개 가능한 좌표/해시만 사용하며 사내 원본·Handle·해시를 넣지 않습니다. 시험 글꼴은 설치된 Helvetica typeface이며 실제 앱의 한글 typeface 품질 수용을 대신하지 않습니다. 실제 소스 SHA는 정규화 전 DXF bytes이고 `explicitElevation`은 builder의 derivative input입니다. derivative byte SHA는 다른 identity입니다. 병렬 Playwright 실행은 각기 다른 `--output` 경로를 사용해야 하며 공유 기본 디렉터리 정리로 trace ENOENT가 발생한 이력을 [FailureLedger](FailureLedger.md)에 보존합니다. 라이브러리 `getFromPath` 계측에는 font·fetch·scene 생성이 포함되므로 순수 parser 시간으로 해석하지 않습니다.

검증된 bytes/manifest의 `READY`는 PoC의 생성 완료 상태입니다. 서버 저장·Auth/Site/Audit·CAS를 통과한 게시 상태가 아니며 운영 cache로 직접 반입하지 않습니다. 다음 S3는 요청별 권한과 크기/schema/builder/frame/source binding을 검증한 뒤 immutable bytes와 manifest pointer를 원자 게시해야 합니다. 구 asset의 TTL·재생성은 APP_CREATED/메모 삭제 사유가 아닙니다. 실제 포맷 제한·CPU 실험과 성능 예산은 [TestReport](TestReport.md)/[Decisions](Decisions.md)를 참조합니다.

---

## #109 표준 신규 설치 운영 절차 (2026-10-30, 0.44.2 PR 후보)

최신 일반 Compose 설치는 `src/deploy/g7-greenfield/README.md` **최상단의 Issue #109 절차**가 정본이다. #153의 `docker-compose.greenfield.yml`/포트 3001/서명 Owner·Site Seed 단계는 과거 Expert 설치 자료이며 현행 기본 `docker-compose.yml`/포트 3000에 적용하지 않는다.

1. 같은 0.44.2 App/Migrator GHCR image pair(가능하면 OCI digest pin)와 정확 `G7_RUNTIME_ORIGIN`, 새 `CAD_DATA_VOLUME_NAME`을 `.env`에 설정하고 현장 LAN/HTTPS 접근을 통제한다. 기존 Docker 볼륨·DB·CAD는 선택하지 않는다.
2. `docker compose --env-file .env -f src/docker-compose.yml up -d --pull always` 한 번으로 one-shot migrator 신규 DB final baseline, 0600 code/marker를 작성하고 App 기동. 기존/부분설치/Schema drift·릴리스 불일치 시 fail-closed. Migration replays 및 자동 데이터 삭제/이관 금지.
3. `/g7-runtime/setup`에 Docker 호스트에서만 확인 가능한 `/data/db/first-admin.code`(최초 발급 1h, 256-bit)을 입력해 User+Role+Audit 최초 1회 생성. 암호·코드를 GHCR/GitHub/로그/브라우저 API에 반환하지 않는다. 유실 시 User0 조건에서만 `docker compose --env-file .env -f src/docker-compose.yml run --rm migrate setup-renew`으로 명시 코드 재발급.
4. G3 초기 비밀번호 변경 후 로그인. Site0에서 Admin은 사업부→제품→사업장을 생성하고 사용자/권한 관리에서 자신에게 해당 Site Grant를 명시 부여한 뒤 동→층을 생성하고 DXF를 신규 등록한다. Admin Role만으로 Site CAD 쓰기 허용하지 않는다. 일반 운영에 매일 Owner 서명 갱신은 필요 없다.
5. 같은 Image ref/Version/Schema+볼륨 재시작 시 DB/CAD/Audit 보존. 업데이트로 marker가 변경되면 자동 upgrade가 아니라 차단이며, 별도 Owner 변경/백업/검증 및 릴리스 절차가 필요하다. 현장 실제 2PC·DXF·OCI 이미지 진위 수용은 **NOT VERIFIED**.

본 PR은 실제 운영 Compose/.env/Volume/Writer/배포 데이터를 변경하거나 GHCR 게시를 수행하지 않는다. 설정상 HTTP 허용은 내부 방화벽이 강제된 LAN에 한정하고 TLS 가능 시 HTTPS로 전환한다.

---

## #153 Greenfield 설치 운영 절차 (2026-10-29, 최신)

[Greenfield Runbook](../src/deploy/g7-greenfield/README.md)에 따라 새 볼륨 → 빈 DB Schema → 최초 Site seed → Owner 신규 이미지/Origin/Site/Auth/CAD Write 서명 → 최초 Admin → 비밀번호 변경 및 Site Grant → App 가동 → DXF 수동 등록 → LAN 2PC 권한/Audit/Viewer 시험. 이전 DB/HOLD/Snapshot/데이터 복구·rollback image 요구는 전부 제외. 구 환경과의 호환성 검증도 하지 않는다. 기존 운영 데이터에 대한 변경이나 삭제는 수행하지 않는다. 본 문서는 실행 가이드이며 실제 배포 완료를 뜻하지 않는다.

# 운영·환경설정 초안

## #153 — 실제 Runtime 운영 연결 및 별도 전환 절차 (2026-10-29)

후보 버전은 0.44.0이다. `/g7-runtime`의 로그인·계정/권한/세션 회수·감사 화면과 `/api/g7-runtime/**`를 기존 G2/G3/G4 서비스에 연결한다. 기존 Preview/Staging 경로는 비운영 상태로 분리하며 그 쿠키로 운영 권한을 얻을 수 없다. 현재 작업에서는 실제 운영 설정/데이터/이미지를 변경하지 않는다.

### Runtime 신뢰 구성

기본 `G7_AUTH_ENABLED`와 `G7_CAD_WRITE_CUTOVER_ENABLED`는 OFF다. 단순 true는 활성화 근거가 아니다. 현장 Owner가 실제 고정 App/Migrator 및 rollback pair·Source/Schema/Capability·백업/복구를 확인하고, 앱 UID 소유 private 디렉터리(0700)에 별도 Trust/승인 JSON 두 개(0600, regular single-link, symlink/FIFO 불허)를 배치해야 한다. 정확 형식은 `runtime-gate.ts`의 `G7RuntimeTrust`/`G7RuntimeApproval`, 서명 바이트는 `g7RuntimeApprovalSigningBytes`를 따른다. 키는 승인 Packet에서 신뢰하지 않으며, 독립 Trust의 Owner Ed25519 키로만 검사한다. 실제 키·서명·경로·Digest·현장 증거는 외부에 제출하지 않는다.

- `G7_RUNTIME_TRUST_PATH`, `G7_RUNTIME_APPROVAL_PATH`: 독립 로컬 Trust와 서명된 승인. Release 4 digest·source/rollback source·버전·Schema, 공개 origin·DB/CAD 경로·정렬된 Site 목록을 정확히 바인딩한다.
- `G7_RELEASE_CAPABILITY`, `G7_RELEASE_SCHEMA_ID`, `G7_RELEASE_SOURCE_COMMIT`, `G7_RELEASE_VERSION`, `G7_RELEASE_APP_DIGEST`, `G7_RELEASE_MIGRATOR_DIGEST`: 설치 버전 및 별도 검증 Release와 일치해야 한다. 이 값의 자기기입은 OCI 출처 증명이 아니다. 현재 코드가 실제 실행 중인 OCI digest를 독립 조회하는 기능은 없다.
- 서명 Scope는 `AUTH`와 선택적 `CAD_WRITE`, 별도 operator `MIGRATION`이다. 승인 UTC는 밀리초 ISO, 발급 시각부터 최대 24시간이며 종료 시각은 미포함이다. 승인 취소/만료/위조/릴리스·Schema·경로·Site 불일치는 BLOCKED다.
- HTTPS Cookie는 HttpOnly/SameSite/Path=/ 및 Secure, 내부 HTTP는 별도 `G7_RUNTIME_ALLOW_HTTP=true`와 승인된 HTTP origin이 필요하다. 프록시 Host는 정확한 승인 공개 authority여야 하며 내부 Next bind URL과 동일할 필요는 없다. 사용자/역할/Forwarded 헤더는 권한 근거가 아니다.
- `G7_RUNTIME_RECOVERY_MODE=true` 또는 DB 옆 `g7-runtime-hold.json`은 쓰기를 차단한다. 장애 복구 시 권한 설정을 지워 익명 쓰기로 되돌리지 않고 HOLD를 유지한다. HOLD 삭제는 복원/정합성 검사 성공 후 해당 도구가 처리하며 임의 삭제로 우회하지 않는다.

### 계정과 CAD 업무

최초 관리자는 앱 시작/HTTP에서 자동 생성하지 않는다. 승인된 7-Migration DB에서 기존 G2 Secret-file 정책과 ADMIN_BOOTSTRAP_* 또는 ADMIN_RECOVERY_* 설정을 별도 단발 operator 환경에 주입하고 `node --import tsx scripts/g7-runtime-admin.ts --ack-runtime-admin`를 명시 실행한다. Migrator 이미지에 이 CLI를 포함하되 기본 CMD는 여전히 기존 CAD 6개만 적용한다. 최초 로그인 전에 초기 비밀번호를 변경하고, Admin도 담당 Site를 명시 부여받아야 CAD를 변경한다. Secret/nonce는 출력하지 않는다. 계정 비활성화·Session 회수 및 권한 회수는 즉시 서버 DB에서 반영한다. 현재 Schema에 계정 재활성화 action이 없으므로 enable API는 제공하지 않는다.

CAD 등록/Current는 Editor/Admin+담당 Site+Runtime Write Scope, DELETE는 이에 기존 삭제 비밀번호도 요구한다. 기준정보 변경과 층 재분류도 Admin 및 영향받는 모든 Site를 검증한다. 새 Site 생성은 서명 Scope 확장 없이 허용하지 않으며 사전 구성·Scope 갱신이 필요하다. 익명 CAD GET/Viewer/원본 다운로드는 유지한다. 업무 변경과 Audit가 함께 commit되고 실패/거부도 민감정보 없이 기록한다. Audit는 append-only·365일 보존하며 물리 purge는 별도 SOP 이전 계속 비노출이다.

승인된 Site를 기준정보에서 비활성화해도 로그인·계정/권한/감사 관리와 다른 활성 승인 Site 업무는 계속 동작한다. 비활성 Site의 CAD 등록·Current 변경·삭제는 거부하며 Admin이 기존 기준정보 경로에서 재활성화할 수 있다. 누락된 승인 Site나 미승인 Site는 여전히 차단한다.

### Migration·Restore 및 실제 전환 선행조건

[격리/승인 실행 Runbook](../src/deploy/g7-runtime/README.md)은 실제 실행 코드의 명령·ACK·대상 검증·Snapshot/HOLD와 복구를 설명한다. 기존 자동 운영 이력은 6개로 유지하며 별도 signed MIGRATION Scope의 guarded entrypoint만 정확한 7번째 SQL을 적용할 수 있다. 이번 개발 검증은 합성 임시 Clone에서만 실행한다. Runtime은 이력/checksum/전체 Schema/FK/승인 Site를 확인한 후 7개가 완전할 때만 열린다.

실제 운영 전환에는 검증된 immutable App/Migrator+rollback pair, 실제 동일 SQLite/Local CAD/versioned S3 Snapshot 및 복원 리허설, 운영 Writer 차단·권한/복구 책임자와 현장 수용이 필요하다. 현재 시험은 로컬 S3-export 바이트를 사용하며 실제 Registry 출처·원격 S3 Version 복원·이전 OCI 이미지 쌍 실행·현장 LAN 수용은 대체하지 않는다. 정식 GHCR/Tag·Compose/Nginx/.env·운영 Migration/활성화·병합·서비스 전환은 이번 작업에서 하지 않는다.

## #154 S3-5-R0 — Owner Managed 현장 수용 완료 보고 이후 릴리스별 GO 사전검증 (2026-10-28)

- **현장 상태 보고:** Owner는 B2/C 수용 완료를 보고. 외부 원본 검증 불가이므로 공식 공개 기록은 `OWNER_ATTESTED_FIELD_ACCEPTANCE_COMPLETE`/외부 `NOT_EXTERNALLY_VERIFIED`만. 사이트 원본·서명·OCI/DB/CAD/S3 바이트·Hash/EV/QA/SNAP·Trust Keys/실 내부 경로·신원은 GitHub/CI/Chat 반출 금지.
- **S3-5-R0 오프라인 준비:** 현장에서 승인된 별도 Owner/QA Public Keys 및 권한 통제된 Release Identity와 Scope를 코드 외부의 사내 신뢰 저장소에서 주입. C0 17개 Receipt signed packet/S3-5 Release Owner 서명을 SHA-256+Ed25519로 교차검증, App/Migrator/Rollback 4 immutable Digests, Source/Schema/SNAP/Epoch/CR/Version 및 구분된 작업자·롤백 작업자, 승인 시각/운영 Window<=24h를 확인한다. 이 코드의 결과는 운영 GO를 반환하지 않고 파일·네트워크/Registry/DB/API를 열지 않는다.
- **실 운영 승인·실행 별도:** Issue #153에 특정 Release Owner GO/NO_GO·정확 Scope/Window/Recovery·Rollback Operator 내부 서명 없으면 Auth/CAD Write OFF, 정식 Prisma Migration/OCI 이미지 게시/배포·Proxy/Compose/Nginx 변경 금지. R0 합성 Unit PASS/Owner field acceptance 보고/사전 `GO` 형식 검증 어느 것도 Runtime activation을 자동 시작하지 못함. [Runbook](../src/deploy/g7-s3/S3-5.md) 필수.

## #151 / #126 E2E CI 보완의 운영 경계 (2026-10-28)

- S3-4-C0 준비용 PR #152의 E2E `TC-126-RECOVERY`는 DXF 브라우저 수동 Renderer 전환 중 **요청 시작 2회**를 측정해 실패했다. 신규 회귀는 원본 완료 GET 1개와 브라우저 취소 1개를 구분하며 두 번의 성공 다운로드를 허용하지 않는다. 실패는 시험 계측 문제의 유력 후보지만 실제 2건 완료는 증거 부족으로 미확정. 운영 Renderer/SourceCache·CAD bytes/DB·API·Prisma/Dockerfile 변경 0.
- Owner Managed 위험 수용에 따라 이번 테스트 파일 하나만 16-path 정확 GHCR 미게시 경계에 추가, 기타 Release/Prod/정식 운영 모듈 또는 Private Evidence 파일 반입 불가. CI 재실행 전 성공 주장 금지, 사내 실제 현장 B2/S3-4-C/S3-5 확인/운영 활성화와 무관.

## #151 S3-4-C Owner Managed 비반출 현장 수용 절차 (2026-10-28)

- **현장 격리/반입만 허용:** 승인된 순수 Module, Runbook, 합성 Template·테스트만 현장 내부로 반입한다. 실제 DB/CAD/S3·OCI Raw/Manifest/Signer Key·Root, Source/SNAP/EV/QA/CR 상세 ID, Digest/Hash/Version/복구 Logs/원본은 현장 밖 GitHub/CI/외부 Chat/첨부로 반출하지 않는다. 출력은 공개해도 무해한 `BLOCKED/PENDING/LOCAL_SIGNED_RECEIPTS_CONSISTENT_NOT_SITE_GO` 및 고정 Reason 정도만; 상세 증거에 대한 원본 승인/보존/접근 통제/폐기/인증은 Owner의 **사내** 관리 책임.
- **검증 순서:** Owner의 사내 Change 승인→OCI Registry 실 출처/4 immutable App·Migrator 및 rollback pair 확인(현재 Dockerfile G7 provenance label 부재는 미해결)→기록된 Writer Zero/SNAP Epoch·WAL-consistent SQLite+Local CAD+Versioned S3 단일 Snapshot→승인된 격리 Clone에 CAD 6+Auth 후보 7 Migration/FK·Audit/무결성/실패주입→**동일 SNAP 실제 Restore 및 이전 쌍 물리 Rollback**/RTO·RPO 측정→17개 현장 내부 EV/QA/SNAP 증거 Owner Managed 검토→별도 local trust roots로 SHA+Owner/QA Ed25519 receipts 서명/검증. **실제 증거 접근은 사내 담당자가 수행해야 하며 이 외부 개발 PR이 대신하지 않는다.**
- **Trust limit:** `s34CSigningBytes`는 사내 영수증 서명 문장을 만들며 `assessS34COwnerManagedBinding`은 Caller 메모리의 Bytes/SHA·신뢰 PublicKey에 대한 서명 일치만 검증; 키가 실제 승인된 것인지/사람이 독립 검토했는지/실 OCI registry 또는 DB/CAD/S3가 일치했는지는 외부에서 결정 불가. 만료/키 교환/손상/실패/미실시/보안 경계 위반 시 HOLD, 운영 활성화 금지. 내부 기록이 없어 외부에서 검증 불가능하면 `NOT_VERIFIED`.
- **운영 NO-GO:** #151 C0 코드 성공은 실제 S3-4-C Trusted Release binding이나 S3-5 GO가 아님. 실 운영 시스템 Writer Stop, Prisma migration, Auth/CAD Write ON, Docker pull/Push/GHCR, Compose/Nginx 변경/배포·실 Backup/Restore 수행하지 않는다. #142/#109/#96 OPEN/BLOCKED 유지. Runbook `src/deploy/g7-s3/S3-4-C.md` 및 Issue #151 필수.

## #142 B2-5 — 합성 Private Evidence 참조 검증 Runbook 및 운영 NO-GO (2026-10-28)

- src/deploy/g7-s3/S3-4-B2-5.md 필수: 17 S3-4-A 필수 체크마다 입력 QA Ledger의 EV/QA/SNAP·UTC·Source/Schema/4 OCI 역할 참조를 fail-closed 대조한다. 모든 참조는 미신뢰, 검증 성공조차 실제 Reviewer 인증·Registry 서명·Site Restore가 아니다. 사이트 원본/인증정보는 공개 Git/CI에 올리지 않는다.
- 현장 수용은 별도 변경 승인 후 독립 QA·Owner 감독 아래 실제 Writer zero, WAL-consistent SQLite backup, Local CAD/S3 Versioned GET, 7 Migration 사본 적용, 물리 Restore/Rollback 및 RTO/RPO 측정과 비공개 EV/QA/SNAP 증거 제출 필요. 이번 코드·PR CI로 수행할 수 없다.
- B2-4 Main CI 40610619799 성공과 GHCR SKIPPED 확인. 운영 Auth/CAD Write OFF, #142/#109/#96 OPEN/BLOCKED.

## #142 B2-4 — 합성 Replay/실 운영 Restore 구분 (2026-10-28)

- 오프라인 `inspectS34B24DisposableReplay`는 호출자가 제공한 세 SQLite Buffer, Local/S3 export Buffer, S3 Marker, OCI manifest/config Buffer만 읽고 SHA/Byte/DB 스키마/Version/Current/FK·Audit 불변성·Rollback 바이트를 대조한다. 이 함수는 Source Filesystem Path·SQLite 운영 DB·S3/OCI 네트워크 요청/Writer freeze·Prisma CLI/Container 실행/복원 출력 파일을 만들지 않는다. 입력 Path를 통한 I/O 요청은 허용되지 않으며 Blob/Key/Secret 값은 결과에 출력하지 않는다.
- 진짜 B2-4는 Source SNAP을 Owner 승인 아래 현장 zero-writer Epoch·WAL-consistent SQLite·Local CAD·Versioned S3로 **독립 증명**한 후 내부 격리 0700/0600 복제 환경과 4개 OCI 이미지(승인된 Registry Signature/Source/Version)로 실제 복원과 이전 쌍 Rollback을 관측·기록해야 한다. Rollback 전용 Img Manifest가 같아도 실행 가능·호환성을 자동 입증하는 것은 아니다. 승인 전 RTO/RPO 생성/추정 불가. 현 단계는 합성 결과 `DISPOSABLE_REPLAY_MATCH_NOT_SITE_PROOF`만 가능, #142/#109/#96 및 운영 Auth/CAD Write 계속 BLOCKED.

## #142 B2-3 P2 — 합성 Audit 검증 운영 경계 (2026-10-28)

- Audit UPDATE/DELETE Probes는 제공된 SQLite Bytes에서 독립 복제한 **메모리 DB에서만** 실행, 원본 Snapshot Buffer/실 DB/실 서비스에는 쓰지 않는다. 첫 합성 Row INSERT 후 전체 `AuditEvent` Table Snapshot을 보유하고 UPDATE 예외 + 동일 Row 여부, DELETE 예외 + 동일 Row 여부를 검사한다. `AFTER ... RAISE(FAIL)`로 예외가 발생해도 DB 변경이 남으면 `AUDIT_NOT_APPEND_ONLY`로 차단한다.
- 실제 Writer 동결·현장 Audit/SQLite/Local CAD/S3 원본 수집, 활성 Prisma Migration, Auth/Write·GHCR/Nginx/Compose/G7 Owner GO는 승인 전 수행하지 않는다. GitHub/CI에는 안전 사유코드만 기록, 원본 행/경로·Secret은 출력하지 않는다.

## #142 B2-3 CI 실패 대응·Local 경로 검증 한계 (2026-10-27)

- 최초 [PR CI #40511480917](https://github.com/planner77/layoutManager/actions/runs/40511480917)의 Verify Typecheck 및 Docker baseline Build는 새 오프라인 검증기의 nullable `unknown` TypeScript 문제로 함께 실패; 운영 Dockerfile 자체 변경/빌드 이슈가 아님. 새 HEAD에서 Typecheck 및 전체 CI 재검증 필요, 실패 이후 SKIPPED 단계는 PASS로 기록 금지.
- G7-S3 B2-3은 격리 합성 SQLite 안의 Local CAD 경로가 DB Location/Version ID에 연결되는지 판정하는 코드만 보완. 실제 Local 원본 Path read, DB/Prisma CLI 운영 접근, S3 API, 네트워크, Writer Stop 등 I/O 추가하지 않음. 불변식 위반 시 `LOCAL_LOCATOR_OWNER_INVALID`만 반환. 실 Site 기능/Owner GO false.

## #142 B2-3 — Disposable G7 Prisma 실행 SOP (2026-10-27)

- 일회용 테스트는 UID-owned `/tmp/cad-g7-s3-*` (0700) 안에 `fixture.sqlite`·`s3-disposable.json` (0600), `G7_S3_MIGRATION_TEST_ONLY=true`·정확 DB URL 두 변수·`G7_AUTH_ENABLED=false`/`G7_CAD_WRITE_CUTOVER_ENABLED=false`를 설정한다. 기존 `requireG7S3DisposableTarget`이 Root/Owner/권한/Marker/환경을 사전 검사하므로 운영 경로에 자동 fallback 없다. CLI는 검증된 `src/deploy/g7-s3/prisma.config.ts`로만 호출하고 단일 합성 fixture만 변경한다.
- 별도 seeded before/after SQL 검증기는 이미 전달된 인메모리 SQLite·Local/S3-export Buffer만 조사하며 Audit UPDATE/DELETE 거부 Probe도 복제된 메모리 DB 안에서만 실행한다. 실제 Site Writer Freeze/DB online Backup/CAD/S3 GET·Auth/CAD Write/활성 Prisma Migration/Nginx/Compose/GHCR/실 Restore는 금지. 사내 원본·Credential·객체 Key/내부 파일 경로 GitHub/Actions/Chat 반출 금지.
- 예외/장애주입은 합성 DB에서만 수행, 테스트 Root 임시 파일 삭제. [B2-3 Runbook](../src/deploy/g7-s3/S3-4-B2-3.md).

## #142 B2-2B P2 — 합성 S3 Locator 중복 오탐/위양성 운영 경계 (2026-10-27)

- B2-2B 메모리 패킷 verifier는 DB Version UUID와 독립된 S3 Object UUID를 허용하되, 서로 다른 Version들이 동일한 객체 Locator를 재사용하면 `DUPLICATE_S3_LOCATOR`만 안전하게 기록하고 값을 출력하지 않는다. DB가 `uq_storage_path`를 강제하지 못하는 비표준 합성/손상 복제본도 거부한다.
- 현장 원본 객체 VersionId/실 writer zero 조건·온라인 백업/정식 스키마·증거 서명과 무관한 비운영 검증이다. 현장 Change/Owner 승인 전 writer 정지, 외부 S3 API 및 운영 DB/CAD 접근 없음. 실 Bucket/Key/해시/바이트는 공개 저장소/CI/Chat 반출 금지.

## #142 B2-2B P2 — 오프라인 S3 Object Locator 입력·기밀 경계 (2026-10-27)

- S3 export `ObservedObject.s3ObjectLocator`는 B2-2B **합성 격리 입력**의 정규화 S3 저장 위치 주장이며, DB Version UUID와 별개로 생성되는 객체 UUID·Bucket을 나타낸다. 메모리 SQLite의 `CadFileVersion.storage_path`와만 비교하며 외부 S3 API에 전달하거나 네트워크/Filesystem Path로 열지 않는다.
- 사내 실제 객체명·Bucket·UUID/VersionId/파일 이름·경로, 자격증명은 공개 Git/Issues/Actions/로그/채팅 반출 금지. 결과에는 오류 reason code만 유지. 실제 출처 검증·Writer 정지/온라인 백업은 별도 Owner 승인 후 사내 비공개 SOP 진행.

## #142 B2-2B — 합성 Byte verifier 운영 격리·비반출 정책 (2026-10-27)

- `inspectS34B22BDisposableBytes(packet,bundle)`는 테스트용 메모리 SQLite·Local CAD/S3 export·Snapshot marker Buffers만 직접 읽는다. 임의 경로/원격 S3/자격증명/서비스 Writer 중지/영속 API·자동 Scheduler 연결은 존재하지 않는다. Return에는 값·경로·개인 식별/원본 바이트 대신 안전한 reason code와 건수·항상 false인 운영 GO flags만 포함한다.
- 실제 현장 시험은 사내 CR/Owner·독립 QA, 0-writer 관측, SQLite online backup/WAL, Versioned S3 authoritative HEAD/GET/marker, 재개/ABORT/rollback 계획을 **비공개** SOP로 승인 후만 실시한다. 원본 CAD/SQLite/S3/Secret은 Git/CI/Chat에 업로드 금지. [B2-2B Runbook](../src/deploy/g7-s3/S3-4-B2-2B.md).

## #142 B2-2A — Snapshot 주장 패킷 사내 검토 가이드 (2026-10-27)

- 신청된 작업번호 `CR-*`, 운영자 식별 `OP-*`, 장벽 `BAR-*`, 원본 Epoch `E-*`, 단일 `SNAP-*`과 writer=0/쓰기변경 0 주장, DB backup/Local/S3 캡처시간·S3 marker VersionId, opaque 파일 Version Key에 대해 `assessS34B22CapturePacket` 검사. 양성도 실제 Writer 중단/SQL Quick Check/원본 byte 검증 아닌 자료형식 완결만 확인.
- 실운영 freeze/원본 DB/CAD/S3/Versioned S3/지연작업 차단은 별도 사내 변경승인·현장 독립 검증 후 진행해야 하며, 이 PR은 그런 동작을 수행하지 않음. Secret/원본 도면/객체키·실 사용자ID GitHub 반출 금지. [B2-2 Runbook](../src/deploy/g7-s3/S3-4-B2-2.md) 참고.

## #142 S3-4-B2-1 — OCI 원본 검증 준비 절차 (2026-10-27)

- 운영자가 승인된 **사내 전용 경로**에 저장해 둔 4개 OCI manifest/config 원본을 외부 반출하지 않고 사내 오프라인 테스트 환경에서 Byte Buffer로 제공하면 순수 `inspectS34B2OfflinePair`가 digest/config Label의 로컬 일치성을 점검한다. 이번 PR은 실제 Registry API/Docker 접근·Publish·Credential 수집 명령 없음.
- 전부 일치해도 `LOCAL_DIGESTS_MATCH_NOT_REGISTRY_PROOF`이며 **운영 GO가 아니다**. Registry 원본 진위·CA/서명·실 OCI 이미지의 G7 라벨/빌드 출처, rollback pair 실제 호환은 별도 B2 증빙 요구. 소스 Dockerfile은 변경하지 않으며 공개 Git/Actions에는 합성 fixture만.
- 자세한 정합성 기준/실증 게이트: [S3-4-B2 Runbook](../src/deploy/g7-s3/S3-4-B2.md). #109/#96 운영 NO-GO 지속.

## #109 PR #141 — Unit 실패 및 P1/P2 보완 (2026-10-27)

- [PR CI #40444154044](https://github.com/planner77/layoutManager/actions/runs/40444154044), HEAD `b5f340e69bd28aed939bb1c443df355c1652f5bf`: Unit/Integration 404 중 5 실패, Typecheck/ESLint·Docker PASS, Build/E2E SKIPPED. 5개 공통 직접 원인: 정상 Manifest Sorted Key 기대 순서 오타→`SNAPSHOT_MANIFEST_MISMATCH`.
- [Codex P1 #4384813274](https://github.com/planner77/layoutManager/pull/141#discussion_r4384813274) key order 수정. [P2 #4384813277](https://github.com/planner77/layoutManager/pull/141#discussion_r4384813277) SQLite source path 재오픈 TOCTOU를 검증 Buffer→메모리 DB로 교정, [P2 #4384813278](https://github.com/planner77/layoutManager/pull/141#discussion_r4384813278) 8개 Auth table 완전/완전부재 검사로 수정. 관련 회귀 테스트·B1 Runbook 추가. **신규 HEAD CI 전 PASS 미확인**.
- S3-4-B1은 격리 readonly/합성 clone 무결성 검사 준비이며 실제 운영 Snapshot 동시성·실 Registry OCI·실 Migration/Restore/rollback은 NOT RUN. Auth/Write/운영 SQL·Compose/Nginx·GHCR·실 DB/CAD/S3·Issue 종료 금지.


## #109 S3-4-B1 격리 복원 검증 운영 경계 (2026-10-27)

- 독립 Linux 사내 시험 환경에서만 UID-owned `/tmp/cad-g7-s3-b-*` root(0700), `snapshot.sqlite`·`snapshot.json`·local CAD/S3-export 파일(0600), 중간 디렉터리(0700)를 구성해 `inspectS34B1Clone(root,{snapshotId,schema})` 실행. `ISOLATED_INTEGRITY_ONLY`도 운영 GO가 아니라 클론 무결성 확인에 불과하다.
- 실 OCI Registry/digest·원본 writer freeze/동일 Snapshot 캡처·실 DB/CAD/S3 Restore·실 rollback·Auth/Write cutover 금지. 상세 [B1 Runbook](../src/deploy/g7-s3/S3-4-B.md).


## #109 S3-4-A private 증거 CLI P2 보안 강화 (2026-10-27)

- 사내 비공개 0600 JSON 파일은 경로 검사만으로 신뢰하지 않는다. `O_NOFOLLOW|O_NONBLOCK` FD open, `fstat`(소유자/regular/0600/size/dev+ino), **동일 fd 읽기** 및 `finally` close로 경로 교체·FIFO·symlink 노출 차단. 잘못된 파일은 민감 경로·내용을 출력하지 않고 `G7_S3_4_PRIVATE_PACKET_REJECTED`로 fail closed.
- Check `status`는 JSON 문자열 이외 값을 즉시 `INVALID_CHECK/BLOCKED`로 처리. 증거 구조 결과는 실제 OCI/복구 완료 및 운영 GO가 아님.


## #109 S3-4-A — 사내 오프라인 릴리스 증거 평가 절차 (2026-10-27)

- 사내 Linux/WSL2에서만 사유 코드로 평가: `cd src && npx tsx scripts/g7-s3-4-readiness.ts /absolute/private/s3-4-attestation.json`. 파일은 repo 외 UID 소유 mode 0600, canonical absolute/non-symlink. 결과는 `BLOCKED`(exit 2), `PENDING`(exit 3), `EVIDENCE_PACKET_COMPLETE_NOT_GO`(exit 0). **어느 경우든 operating GO=false, runtimeActivated=false.**
- 패킷의 레지스트리 digest/OCI version/source, DB/CAD/S3 Snapshot 및 rollback 체크는 운영자가 **사내 별도 실제 실증** 후 기록하는 증빙 포인터일 뿐, CLI는 단순 검증이며 registry/Docker/Prisma/S3에 접속하지 않는다. 실제 운영 DB 경로/Secret를 CLI에 전달하지 않는다.
- S3-4-B: immutable OCI App+Migrator / rollback digest 실조회·동일 Snapshot(쓰기 정지 포함) 백업→복제 7 Migration→실 Restore·Rollback을 사내에서 수행·검증. C: trust binding 후 S3-5 Owner GO 필요. 운영 Auth/Write·SQL/Compose/.env/GHCR 영향 없음. [Runbook](../src/deploy/g7-s3/S3-4.md).


## #109 S3-3 P2: 격리 CAD 저장소·기존 Content/Viewer 동일 root 강제 (2026-10-27)

- S3-3 프리뷰는 `CAD_STORAGE_PATH`가 정확한 `$G7_S3_TEST_ROOT/cad`이고 backend가 local(`CAD_STORAGE_BACKEND=local`), `CAD_S3_*` 환경변수가 전부 unset일 때만 허용. 익명 `/api/cad-files/[versionId]/content`은 `context().storage`를 사용하므로 같은 경로가 아니면 쓰기 자체를 먼저 차단한다. 운영 경로/S3/기존 익명 GET 코드는 변경하지 않는다.
- `context().storage` 캐시 경계 때문에 전용 loopback disposable 프로세스에서만 시작해야 하며 운영 인스턴스의 env를 수정해 시험하지 않는다. `NODE_ENV=production`은 강제 OFF. Main `dc82e670` 정렬 이후 최신 PR CI는 재검증 필요.


## Issue #109 S3-3 — CAD API 권한·Audit 원자성 준비, 운영 OFF (2026-10-27)

- **기능:** 기존 CAD Multipart POST·Current PUT·Version DELETE에서 서버 DB의 최신 Session/Role/Site를 같은 Prisma Transaction 안에 재조회하고 승인된 Editor/Admin+Site만 쓰기 허용한다. DELETE는 기존 삭제 비밀번호도 요구하며, CAD DB 변경과 CAD_UPLOADED/CAD_CURRENT_CHANGED/CAD_VERSION_DELETED Audit INSERT 중 하나라도 실패하면 DB를 롤백한다. 기존 업로드 보상·삭제 Job, 익명 GET/Viewer·CAD 데이터 규약은 유지한다.
- **운영 차단:** `NODE_ENV=production`에서는 S3-3 프리뷰 활성화 불가. 정확한 S3-2 disposable DB/marker/7 migration, loopback origin, `G7_S3_AUTH_API_PREVIEW_ONLY=true`, `G7_S3_CAD_PREVIEW_ONLY=true`, `G7_AUTH_ENABLED=false`, `G7_CAD_WRITE_CUTOVER_ENABLED=false` 조건만 격리 시험 허용. 별도 Prisma Client와 0700 root 하위 로컬 CAD 저장소 이용. 운영 Migration·실 DB/CAD/S3·Compose/Nginx/.env·GHCR 게시·인증/쓰기 활성화 없음.
- **시험·잔여:** synthetic integration(Unit) 검증 코드 추가; 실제 PR CI는 시작 전이므로 결과 `NOT RUN`. 일회용 Preview Cookie의 Path는 `/api/g7-operational`이므로 다른 CAD 경로의 프로그램 시험에서는 테스트용 Cookie를 명시적으로 넘기며 운영 브라우저 인증이 활성된 상태는 아님. S3-4는 OCI/운영 Migration/실복구·신뢰 release binding, S3-5는 릴리스별 Owner GO 및 현장 수용. 기존 유사범위 PR #128은 미병합·충돌 상태이며 자동 병합하지 않는다. #109/#96 OPEN/BLOCKED.
- **후속 정확 Squash:** `#109 | S3-3 Isolated CAD write and Audit [G7-S3-3-NO-GHCR]` 및 개별 파일 allowlist만 GHCR 미게시. 내부 로그/비밀번호/IP/실 도면 반출 금지. [S3-3 Runbook](../src/deploy/g7-s3/S3-3.md).


## #109 S3-2 — 운영 인증 라우트 기본 OFF / 분리된 Admin CLI (2026-10-26)

- **운영 적용은 금지:** 신규 예약 `/api/g7-operational/**`는 코드가 존재하더라도 `NODE_ENV=production`에서 무조건 404이며, 운영 `G7_AUTH_ENABLED`/Owner ID만 설정해도 열리지 않는다. 기존 CAD 익명 GET/Viewer/POST·Current·DELETE, Nginx/Compose, 활성 `src/prisma/migrations`·운영 Admin/Account·Audit purge는 변경되지 않았다. S3-4 신뢰된 Release binding과 S3-5 실 Owner 릴리스 승인 전 운영 환경변수·배포를 변경하지 않는다.
- **시험-only:** [S3-2 Runbook](../src/deploy/g7-s3/S3-2.md)의 UID 소유 /tmp 일회용 후보 DB와 `G7_S3_MIGRATION_TEST_ONLY=true`, `G7_S3_AUTH_API_PREVIEW_ONLY=true`, `G7_AUTH_ENABLED=false`/`G7_CAD_WRITE_CUTOVER_ENABLED=false`, 정확 loopback `G7_S3_TEST_ORIGIN`을 별도 nonproduction 프로세스에 설정한다. 운영 DB URL·실 Site/CAD/S3 값 지정 금지.
- **Admin:** `npx tsx scripts/g7-s3-admin.ts --ack-disposable-only`를 최초 생성 또는 1회 복구 시에만 **명시적으로** 실행. 관리자 비밀번호/복구 nonce, 실 계정·증거 ID/원시 로그는 사내 원본 보존, Git/CI 공유 금지. API 통한 자동 bootstrap 없음. 테스트 종료 시 승인된 임시 DB·Secret만 폐기.
- **검증:** Typecheck/Vitest/Build/E2E/Docker의 실제 PR CI HEAD Run을 확인하기 전 PASS 주장 금지. 기능 시나리오는 G7-S3-2-001~009; 기존 운영 인증 활성화/데이터를 이용한 E2E가 아님. 특정 실 리리스 App+Migrator Pair와 동일 Snapshot Restore·Owner Go/No-Go는 후속 S3-4~5.


## Issue #57 L1 — structured app log 운영 계약 (2026-10-27)

- `LOG_FORMAT=json`에서 모든 app-owned runtime 구조화 이벤트는 `schemaVersion:1`의 한 줄 JSON. `LOG_LEVEL=warn`에서 업로드 포함 `debug/info` 단계 출력은 필터되며 `warn/error`만 남는다. `LOG_LEVEL=info`에서도 Health 성공 200은 debug-only로 억제하지만 Health 장애 503은 error 출력된다.
- `X-Request-Id`(업로드 성공 JSON `requestId` 동일)로 HTTP lifecycle과 stage를 연결한다. stage/최초 실패/복구 ID는 [Logging](Logging.md) 및 [Issue57](Issue57.md) 표 참고.
- Docker `local` 보존·rotation과 수동 `docker compose logs app` 조회 절차는 기존대로. L3 영속 저장, L5 조회 API, L6 운영자 UI와 logs:read 인증·감사는 아직 구현 전. 임의 Error/Stack/경로/Locator/비밀번호/세션·S3 credential/파일 bytes/원시 로그를 이슈·PR·CI artifact에 게시 금지. Next/Prisma/Nginx/브라우저/수동 CLI 출력은 앱 JSON Schema 대상이 아님.


## 0.42.0 게시된 앱·마이그레이터 쌍 (2026-10-27)

현재 확인한 태그는 `ghcr.io/planner77/layoutmanager:0.42.0`과 `ghcr.io/planner77/layoutmanager:0.42.0-migrate`이며 둘 다 source `f2c04bf`로 게시했다. digest·Main CI·실제 시험은 [TestReport](TestReport.md) U-ISSUES124-126-127-20261027을 따른다. 아래 기존 pair 고정·같은 시점 백업·migration 성공 후 앱 기동 절차를 적용한다. 이 작업은 이미지 게시까지이며 실제 서버/.env/볼륨·Auth/G7 활성화는 실행하지 않았다. Viewer의 Three 기본/단발 대체 및 수동 전환, 미저장 작업 확인은 아래 운영 안내와 [단위 가이드](Issues124-126-127.md)를 참조한다.


## #124/#126/#127 Viewer 복구와 작업 공간 (0.42.0 후보)

DXF 직접 링크에 renderer를 생략하면 Three를 사용합니다. 기존 ?renderer=dxf-viewer 링크는 그대로 열립니다. Three 초기화/도면 처리 실패에는 dxf-viewer를 한 번 대체 시도하며 원본 HTTP 오류는 대체하지 않습니다. 로딩이 응답하지 않을 때 지역 로딩 안내에서 반대 DXF 렌더러로 중단·전환하거나 명시 dxf 링크로 다시 엽니다. 수동 전환은 양방향이며 자동 대체는 Three 실패에서 dxf로 한 번만 수행합니다. 검증되지 않은 파일 크기/시간 임계값은 새로 도입하지 않습니다. JS 탭 종료·OOM 복구는 보장하지 않으며 Adapter의 bytes 사본으로 추가 메모리가 필요합니다.

도면 그룹은 버전 목록·원본 다운로드·링크 복사·재로드·정보, 보기 그룹은 renderer·확대/축소/맞춤·전체 화면, 작업 그룹은 레이어·선택/외곽선·트리·검색·하단 도구에 접근합니다. Drawer 개폐는 원본을 다시 읽거나 임시 편집 결과를 저장하지 않습니다. 수동 renderer 전환/재로드의 임시 작업 폐기 확인은 작업을 서버에 저장했다는 뜻이 아닙니다. 미지원 기능은 사유와 함께 비활성입니다.

설계/AC와 실행 결과는 [Issues124-126-127](Issues124-126-127.md)/[TestReport](TestReport.md). 기존 생산 환경 설정/DB/CAD/S3/G7 게이트는 변경하지 않습니다. 후보 기능 작성과 실제 배포/현장 수용을 구분합니다.


## Issue #109 S3-1 — 운영 적용을 차단한 Prisma 후보/이중 Gate 작업 절차 (2026-10-26)

- **운영 보안 경계:** `src/prisma/schema.prisma`에는 신규 User/AuthSession 등이 코드생성용으로 존재하나 현재 운영 DB는 여전히 CAD 6개 Migration만 적용. 운영 `scripts/deploy.ts`는 건드리지 않으며, **활성 `src/prisma/migrations`에 S3 Auth SQL 없음**. S3 후보에 실 운영 DB URL을 주입하거나 `prisma db push`·기본 `npm run db:deploy`로 새 모델을 적용하지 않는다.
- **허용된 격리 시험:** [`src/deploy/g7-s3/README.md`](../src/deploy/g7-s3/README.md)의 명시된 `/tmp/cad-g7-s3-XXXXXX/fixture.sqlite` 준비·0600 marker, `G7_S3_MIGRATION_TEST_ONLY=true`/`G7_S3_TEST_ROOT`/`G7_S3_TEST_DATABASE_URL` = `DATABASE_URL`, `G7_AUTH_ENABLED=false`/`G7_CAD_WRITE_CUTOVER_ENABLED=false`에서만 `npx prisma migrate deploy --config deploy/g7-s3/prisma.config.ts` 실행. 경로/마커/UID·모드 실패는 `G7_S3_DISPOSABLE_MIGRATION_ONLY`로 중단. 사내 실제 DB·CAD/S3 접근 명령 아님.
- **Release/Operation 검증:** `src/server/g7-operational/preflight.ts`는 준비 상태만 반환하며 운영 라우트·실 서버 실행에는 연결되지 않음. 성공한 synthetic test는 실제 digest 서명/registry pair, Owner 사내 EV 승인, 실 동일 snapshot Restore가 아니다. S3-2/3/4에서 검증 출처 연결과 업무/API 통합 및 롤백 검증 완료 후 S3-5 Owner 실행 GO 필요.
- **GHCR 미게시:** 이 PR은 `#109 | S3-1 Operational schema and gates [G7-S3-1-NO-GHCR]` 정확 제목과 한정된 S3-1 diff만 Main CI GHCR 게시 제외하도록 설계. 사용자 이번 요청에는 PR 생성 및 CI 시작만 포함, **병합/GHCR/운영 Auth·Prisma/Nginx·Compose/.env/실 데이터 변경 금지**.
- **S3-1 완료 범위:** 공식 후보 Migration SQL/Prisma Client/Gate/격리 Unit·Integration 코드가 **신규 HEAD CI PASS까지 확인**되어야 개발 게이트 충족. 여전히 실제 운영 활성화/이슈 #109·#96 종료 불가.



## Issue #109 S2 PR #129 — GHCR 게시 없이 준비 기능 병합하기 위한 운영 게이트 (2026-10-26)

- **정확 Squash 제목:** `#109 | S2 private-evidence readiness [G7-S2-NO-GHCR]`. 반드시 **커밋 첫 줄이 완전 일치**해야 하며 본문은 여러 줄이어도 된다. 이 제목이 아닌 다른 접미/후행 공백이 있으면 S2 Main 예외가 적용되지 않고 fail-closed한다.
- **허용 경로:** `.github/workflows/docker-publish.yml`, `AGENTS.md`, `out/{Decisions,FailureLedger,Issue109-S2-Readiness,Issue109,Operation,Requirements,TestPlan,TestReport}.md`, `src/scripts/g7-s2-readiness.ts`, `src/server/g7-staging/s2-readiness.ts`, `src/tests/unit/{g7-s2-readiness,g7-staging-ghcr-guard}.test.ts` **완전 일치 목록**. `*.md`나 `src/server/g7-staging/*` 같은 포괄적 예외는 사용하지 않는다.
- **실패 시 동작:** 승인 제목인데 비허가 파일이 하나라도 있으면 release-scope가 `stderr` 오류를 기록하고 `exit 1`한다. S2 유사 제목도 오류 종료. 일반 runtime 변경·정상 tag push는 기존 GHCR 발행 정책을 그대로 유지한다. S1 별도 좁은 예외도 보존.
- **현 요청 실행 범위:** 최신 PR CI 시작 후 CI 모니터링·Squash Merge·Main CI/GHCR 게시 실행 금지. 추후 명시 승인 시 release-scope SUCCESS와 Build/Push GHCR **SKIPPED** 실제 증거를 확인하고 PR #129와 #109/#96 운영/완료 상태를 분리한다. 실제 운영 계정/Prisma Migration·Compose/Nginx/.env·DB/CAD/S3는 이 브랜치에서 변경하지 않는다.


## #109 S2 현장 증거 비반출 운영 절차 (2026-10-26)

- 공개 리포지토리로 원본 시험자료를 제출할 필요가 없다. 사내 승인 담당자가 `out/Issue109-S2-Readiness.md`의 비밀/실 데이터 제외 Manifest JSON을 사내 전용 절대경로에 만들고 **사내에서만** `cd src && npx tsx scripts/g7-s2-readiness.ts /absolute/private/s2.json`을 실행한다.
- 결과는 `BLOCKED`/`PENDING`/`READY_FOR_OWNER_REVIEW` 및 사유 코드·개수뿐이며 **모두 operationalGo=false**. 상태만 Issue #109에 적고 원본 로그·실 CAD/DB·객체 SHA·내부 URL/IP/Secret은 비공개로 보관한다. 형식 검사 성공≠실 시험 증빙 검증/실 운영 GO. 미완료 legacy Auth/Prisma/Restore·OCI pair와 배포 중단 기준은 별도 구현·검증해야 한다.


## Issue #109 / PR #125 P1 — Prisma 대상 보호 및 GHCR 정확 제목 운영 절차 갱신 (2026-10-26)

- **Staging Prisma 실행 순서 변경:** 기존 Staging README의 "루트/URL만 먼저 설정하고 Migration 실행" 방식은 더 이상 허용하지 않는다. `g7-staging-prepare.ts`가 만든 전용 `/tmp/cad-g7-staging-*/fixture.sqlite`를 확인하고 `G7_STAGING_ROOT`, `DATABASE_URL`, `G7_STAGING_DATABASE_URL`, `CAD_STORAGE_PATH`, `G7_STAGING_ORIGIN`, `G7_STAGING_ONLY=true`, `G7_RELEASE_CAPABILITY=G7-S1-STAGING-V1`, `G7_OPERATION_APPROVAL=S1-STAGING-ONLY` 및 `G7_AUTH_ENABLED=true`(격리 Staging에서만)를 **Prisma CLI 시작 전에 함께 지정**해야 한다. 실제 명령: `npx prisma migrate deploy --config deploy/g7-staging/prisma.config.ts`. Gate 검증 실패면 `G7_STAGING_PRISMA_TARGET_DENIED`로 즉시 종료; 기본 fallback/운영 DB 접속 불가. `G7_CAD_WRITE_CUTOVER_ENABLED`는 별도 기본 OFF.
- **GHCR 미게시 정책:** Main S1 예외는 Squash Commit **첫 줄**이 정확히 `#109 | S1 Staging-only integration [G7-S1-NO-GHCR]`일 때만 허용(본문 여러 줄 가능). 유사 제목/공백 suffix는 Main CI fail-closed. 승인된 Stage/docs/해당 workflow 경로 이외 변경이 있으면 error를 stderr로 출력·중단. 기존 코드 릴리스/tag 게시 정책은 변경하지 않는다. 본 요청은 실제 병합·Main CI·GHCR 게시 금지, 보완 후 새 PR CI **시작**까지만.
- **시험 및 증거:** [Run 40275956996](https://github.com/planner77/layoutManager/actions/runs/40275956996) Unit 단계 stdout/stderr Assertion 실패 및 Codex P1 3건을 [FailureLedger](FailureLedger.md)에 별도로 누적. 새 HEAD Typecheck/Vitest/Prisma/후속 E2E는 결과 미확인/PENDING. 실제 사내 운영 Auth/Prisma/Compose/Nginx/.env/DB/CAD/S3와 미승인 Audit purge/영속 API는 OFF.


## Issue #109 PR #125 — 수용·쿠키 격리·GHCR 미게시 병합 Runbook (2026-10-26)

- **Stage만:** 기존 `/api/cad-files` Multipart와 일반 Current/Delete API는 그대로. `/api/g7-staging/**` DXF JSON/base64 미러와 일회용 Prisma·SQLite/CAD 로컬 fixture는 실제 운영 DB/CAD/S3/Viewer 수용 근거 아님. `cad_staging_session`은 전용 Path로만 발급·회수; 같은 hostname의 `cad_session`은 stage에서 사용하지 않고 내부 G3/G4로 전달할 때만 적응 변환.
- **수용 출처:** 첫 PR CI [40270394055](https://github.com/planner77/layoutManager/actions/runs/40270394055) HEAD `a82a04bb` Verify/Docker 성공. 이후 쿠키·GHCR skip 코드/테스트 수정이 있으면 신규 HEAD PR CI 성공/리뷰 완료/behind=0/무충돌 확인 전 병합 보류. Node/Vitest/Prisma 자동검증과 **실 PC·Nginx/원격 S3·복원 검증은 분리**.
- **GHCR 없는 Main CI:** G7 S1에만 별도 Main release-scope 예외가 적용된다. **병합 시 squash commit_title을 정확히 `#109 | S1 Staging-only integration [G7-S1-NO-GHCR]`으로 지정**해야 하며, diff는 stage 경로·Docs·`docker-publish.yml`만 허용. 예상외 경로면 Main CI 중단(게시 불가), 일반 runtime/tag 릴리스에는 예외 금지. Main CI의 `Main CI - verify release scope` success 및 `Build and push to GHCR` SKIPPED를 실제 확인; Main CI 시작만으로 GHCR 미게시 성공 선언하지 않는다.
- **추가 미해결:** Stage→운영 Multipart Cutover 동등성, 실제 App+Migrator immutable OCI 두 digest 검증, 동일 DB/CAD/S3 snapshot 복원, 관리자 Secret·Audit 365일 이후 purge/백업 세칙, #108 비공개 원본 EV ID 및 **별도 Owner S2 GO**. 이 게이트 완료 전 운영 .env/Compose/Nginx/Prisma/업무 API/데이터는 OFF·불변, #109/#96 OPEN/BLOCKED.



## Issue #109 G7 S1 — 오프라인 Staging 전용 실행·시험 절차 (2026-10-26)

**운영 G7 AUTH/API/DDL/Compose/Nginx/.env·DB/CAD/S3 변경 금지, Owner 별도 Go/No-Go 전 운영 NO-GO.** [src/deploy/g7-staging/README](../src/deploy/g7-staging/README.md) 기준으로만 시연한다.

1. `npx tsx scripts/g7-staging-prepare.ts --ack-disposable-only`는 오직 /tmp 새 DB/스토리지/비공개 release.json을 만든다. 검증된 staging candidate **참조 digest 두 개와 source commit**을 사전에 지정해야 한다. 이후 `G7_STAGING_DATABASE_URL=file:<temp>/fixture.sqlite npx prisma migrate deploy --config deploy/g7-staging/prisma.config.ts`로 **Staging Prisma 전용 7개 Migration**을 실행한다. 기본 `npm run db:deploy` 사용 금지.
2. staging Next 앱의 `DATABASE_URL=G7_STAGING_DATABASE_URL`, `CAD_STORAGE_PATH=<temp>/cad`, `G7_STAGING_ROOT=<temp>`, 고정 `G7_STAGING_ORIGIN`을 지정. `G7_STAGING_ONLY=true`, `G7_RELEASE_CAPABILITY=G7-S1-STAGING-V1`, `G7_OPERATION_APPROVAL=S1-STAGING-ONLY` 및 `G7_AUTH_ENABLED=true`가 모두 있어야 /api/g7-staging 계층을 열 수 있다. `G7_CAD_WRITE_CUTOVER_ENABLED` 별도 기본 false. 모두 격리 테스트 값이지 Owner 운영 승인값이 아님.
3. Admin 최초/복구는 승인된 0600 Secret과 `npx tsx scripts/g7-staging-admin.ts --ack-staging-only`로 **명시 1회만**. G3 login/initial-change/session/change/logout, G4 permit/grant/disable/audit 및 CAD Staging 전용 JSON/base64 DXF upload·current·version 기능 검증. **기존 운영 CAD multipart API와 동일한 endpoint/호환 완성 아님**. 기존 익명 GET·Viewer/Current/Version/SHA 불변 확인.
4. G7 staging tests는 `tests/unit/g7-staging-gate.test.ts`, `tests/integration/g7-staging.test.ts`에서 격리 스키마 migration, 세션·권한·Audit/CAD·snapshot restore를 수행하도록 작성됨. 실제 사내 PC 2대/실 S3/운영 Restore·digest 서명 검증은 이 환경 테스트로 주장하지 않는다. 실행 못한 시험은 NOT RUN, PR CI 결과는 해당 HEAD Run/Job 확인으로만 PASS.
5. 삭제는 Staging 버전 metadata와 tombstone만 바꾸고 파일 bytes는 복구 대비 격리 볼륨에 유지. Audit 365일 물리 purge는 실행하지 않는다. 실 사내 계정/Secret/URL·CAD 및 원시 로그 공개 Git/CI 포함 금지.


## Issue #109 — G7 승인 전 활성화·중단·롤백 Runbook (2026-10-26)

**현 상태 S0 문서 준비만 가능 / 실제 운영 NO-GO.** 상세: [Issue109 S0~S4](Issue109.md). #108의 Owner 현장 시험 수용은 완료됐지만, G7 운영 증거의 비공개 식별자/릴리스·복구 계획 확인 및 별도 Owner GO 전에 운영 Auth/API·Prisma·Nginx/Compose/.env·CAD write 전환 금지.

1. **S0 NOW:** 기본 OFF 이중 게이트·승인 패키지·스냅샷/복구 체크리스트 문서화. `G7_AUTH_ENABLED`와 `G7_CAD_WRITE_CUTOVER_ENABLED`는 **현재 미구현 설계용 이름**, env 설정/문서 PR로 Auth가 켜지지 않는다.
2. **S1 ISOLATED:** 고정 소스 SHA/App·Migrator 두 digest, 정식 Schema·migration 격리 dry-run, 기존 GET/쓰기·Session/Role/Site/Audit 검증, 두 PC·실 backup+restore #108 Owner 수용 결과의 비공개 증거 검토 및 G7 Staging 실증. 실제 운영 데이터 변경 0.
3. **S2 GO/NO-GO:** 사내 승인 ID, Owner/운영자·대체자/QA·유효 창, 정확한 두 digest·Schema·migration, 같은 DB+CAD+S3 snapshot ID, Audit purge 세칙 또는 보류·잔여 위험·롤백 계획 확인. 불일치·미승인은 NO-GO.
4. **S3 APPROVED ONLY:** 쓰기 중지→같은 snapshot 안전 backup+실 Restore 확인→쌍이 맞는 migrator→FK/Version/Current/원본 bytes/SHA 검사→App Auth OFF 시작/기존 익명 GET→단발 Admin→Auth ON→별도 CAD write cutover→Audit·현장 E2E/Owner 수용. 신규 메모/타입/외곽선/로그 API·Audit purge 별도 승인 전 OFF.
5. **S4 ROLLBACK:** 쓰기 중지·세션 폐기·flag OFF→구 호환 App/Migrator pair+**같은 snapshot DB/CAD/S3** 함께 복원→원본·Version/Current·FK·객체 checksum 검증. 구 App만 신규 Schema에서 실행 금지, backup 이후 작업 손실/재처리 및 Owner 승인 전 재개 금지.

공개 GitHub에 실제 URL/IP, Secret/사용자 비밀번호, 실 CAD·S3 key·원시 로그 기록 금지. 문서 작성/CI/GHCR 게시만으로 GO 또는 실복구 PASS 아님.


## Issue #108 / G6 — 사내 전용 증거 평가 및 격리 복원 절차 (2026-10-26)

- **비운영 실행:** src/tests/fixtures/g6/manifest.example.json은 전체 NOT_RUN 템플릿. 사내 접근제한·저장소 외부의 절대경로에 복사한 manifest만 `cd src && node scripts/g6-evidence.mjs /private/g6/evidence.json`으로 검증한다. 이 CLI는 정해진 코드/건수만 출력하고 실 호스트·S3·CAD·토큰/비밀번호/SHA/로그를 출력하지 않는다. 종료코드 0은 매니페스트 구조상 READY_FOR_OWNER_REVIEW, 3은 누락/차단, 2는 입력 거부. 실제 검사 실행/성공 및 Owner 수용과 분리.
- **현장 Runbook:** 사내 지정 운영 담당자의 사전 승인과 업로드/삭제/스토리지 정리·DB 경쟁 작업 quiesce → 하나의 snapshotId로 SQLite online backup + PRAGMA quick_check/foreign_key_check 및 CadFileVersion·Current·sha256/size 동결 → 동일 시점 local CAD bytes 및 S3 실제 object version/bytes hash+size 보관 → 사내 격리 DB/스토리지로 복제해 **별도로 승인될 실제 운영 Prisma migration만** dry-run → FK/Unique/Current·Version·원본 SHA 불변 확인 → DB+CAD+S3 실제 restore/Viewer 및 기존 GET/Current 확인 → App/Migrator/DB 호환 롤백·실패 시 안전 정지·운영자/Owner 기록. S3 ETag만으로 SHA-256 검증 불가. Audit 365일 물리 purge는 세칙 미승인으로 금지.
- 실제 사내 PC 2대의 PROD Nginx 및 DEV direct/서로 다른 DB/CAD·정상 Cookie/업무 쓰기 허용·거부는 **NOT RUN**; EV ID/실제 결과 확보 전 PASS 주장 금지. 현재 인증 쓰기 Route는 운영 연결되지 않아 기존 익명 API 테스트를 보호 E2E로 주장하지 않는다. 운영 DDL/Compose/Nginx/API/실 파일 수정은 G7 #109 별도 Owner Go/No-Go 전 금지. 상세 수용행렬 [Issue108](Issue108.md).


## Issue #106 G4 — 격리 운영 절차·배포 차단 (2026-10-26)

G4는 테스트에서만 G1 guarded cad-auth-g1 임시 SQLite를 사용하는 비라우팅 서비스다. 실제 App Router, 운영 인증/관리/Outline/Type/Memo/Logs/Audit API, Prisma/DDL, Compose/Nginx/.env, 실 DB/CAD/S3/기존 CAD GET·Viewer 동작에 연결하지 않는다. #109 G7 Owner Go/No-Go까지 OFF.
검증은 G1 CAD Migration으로 만든 합성 DB의 TC-P4-G4-001~009를 실행해 Admin/Role/Site/Version, revoke 재검증, 권한 부족·CSRF, 두 연결/Unique, 생성·수정·삭제와 Audit 원자성, 안전 필드/append-only/UTC, 기존 CAD 불변을 확인한다. 실제 실행/성공은 TestReport에만 기록. Audit 365일 만료 물리 삭제·백업본 복구/파기 세칙은 추가 승인 전 수동·자동 모두 실행 금지.
향후 G7 적용 시 Version DELETE는 G4 Editor/Admin+담당 Site 사전 인가뿐 아니라 기존 삭제 비밀번호를 별도로 AND 검증하고 DB 업무 변경+감사를 한 거래로 commit해야 한다. 실 LAN Nginx/WSL2/PC 2대와 DB/CAD/S3 복구는 G6 #108 인계. 운영 Secret/비밀번호/실 로그/CAD Geometry는 공개 GitHub/CI에 기록 금지. [Issue106](Issue106.md).


## Issue #105 G3 — 운영 연결 없는 세션 검증 (2026-10-26)

[Issue105](Issue105.md)의 로그인/암호 변경/세션 서비스는 disposable G1 SQLite를 사용하는 명시 격리 검증용이다. 운영 로그인 URL/UI·Admin API나 자동 migration을 추가하지 않으며 `.env`/Compose/Nginx 설정으로 활성화할 경로를 제공하지 않는다. 운영 연결은 #109 Owner Go/No-Go 이후 별도 작업이다.

초기 및 복구 계정은 일반 session cookie가 발급되지 않는다. credential 재입력으로 초기 비밀번호를 변경하면 다시 로그인해야 하고, 일반 암호 변경/disable/recovery도 기존 세션을 모두 폐기한다. HTTP cookie의 HttpOnly/SameSite는 TLS 암호화를 뜻하지 않는다. 정상 proxy/direct 격리 시험과 실제 Windows Nginx·WSL2/사내 PC 2대의 동작은 구분하며 현장 cookie·DB/CAD/S3 backup/restore는 #108로 인계한다. 실제 실행 명령과 성공 여부는 TestReport를 기준으로 확인한다.

## Issue #104 — GHCR v0.40.5 신규 Pair 게시 절차 (2026-10-26)

- G2 격리 서비스에 대한 GHCR 신규 게시 요청은 기존 v0.40.4 이미지·Git tag/digest를 이동하지 않는 새 PATCH 버전 **0.40.5** 준비로 처리한다. 신규 PR HEAD CI 검증·review 0·main 정렬 후 squash merge하면 Main push Workflow의 `release-scope`가 변경 경로를 확인하고 후보 App/Migrator 두 개를 빌드·digest 검증한 후 `:0.40.5`/`:0.40.5-migrate` 및 latest Pair를 승격하도록 설정되어 있다.
- **실제 게시 전/후 운영 경계 동일:** G2 도구는 격리 SQLite에만 연결하고 실제 `ADMIN_* `운영 플래그, 운영 DB/Prisma Migration 및 로그인/관리 영속 API, 기존 CAD 데이터/Viewer를 켜지 않는다. Main CI 시작, GHCR 태그의 실제 게시, 사내 장비 배포·G7 운영 활성화는 각각 별도 상태이며 후자의 둘은 실행하지 않는다. [Issue104](Issue104.md), [ChangeLog](ChangeLog.md), [TestReport](TestReport.md).

## Issue #104 G2 — 명시 Admin 초기화·복구 격리 SOP (2026-10-26)

**운영 적용/자동 초기화 금지; #109 G7 전 OFF.** 사내 지정 운영 담당자 실행, Owner 책임. 인명·대리인·승인·실 Secret 경로·nonce·backup·회수 기록은 사내 비공개 운영 문서에만 작성.
1. Owner 정책·작업 요청 ID(requestId)·임시 G1 fixture DB 준비와 백업/담당자 확인. 운영 DB/실 CAD/S3/Compose에 접속하지 않는다.
2. Linux/WSL2 실행 UID 소유 0400/0600 Secret regular file을 절대 경로로 공급. 최소 8자·1024 byte 이하, 유효 UTF-8/종단 개행 불허. Symlink/0444 Compose Secret/Windows 직접/원문 .env·로그·Git·CI 아티팩트 금지. Shell trace OFF.
3. 격리 프로세스에 `ADMIN_BOOTSTRAP_ENABLED=true`+username+password file 또는 `ADMIN_RECOVERY_ENABLED=true`+기존 Admin 불변 ID+16~128 문자 nonce+password file 설정(동시 ON 금지). 사전 G1 schema가 적용된 disposable fixture에서만 `cd src && npx tsx scripts/auth-g2-isolated.ts --fixture-db /tmp/cad-auth-g1-EXAMPLE/fixture.sqlite --request-id G2_PRIVATE_RUN_ID --ack-isolated` 실행. 예시 경로/ID는 비밀 없는 placeholder다.
4. 최초 User/Role/Audit 또는 복구 nonce/password/세션 revoke/Audit **원자 commit**과 장애 rollback, 재실행·재사용 거부 확인. Audit actor=null·affected Admin ID와 requestId를 사내 비공개 담당자 승인 이력에 연결한다.
5. Secret file/mount 즉시 회수·플래그 OFF·재기동 계정 덮어쓰기 금지 및 결과·실패/대체자 기록. 운영 경로 연결, 실제 backup/restore 및 Owner Go/No-Go는 #108/#109에서 별도 승인. 이 CLI를 App/Release migrator에 연결 금지.

[Issue104](Issue104.md), [ADR-051-G2](Decisions.md). 공격·탈취 강화는 Owner 비범위이나 Secret 비로그/원자성 필수, JS 문자열 완전 메모리 파기 미보장.

## Issue #102 G0 — Owner 5개 업무 정책에 따른 운영 절차 초안 (2026-10-25)

**정책 승인 ≠ 운영 적용.** [Issue102](Issue102.md)/[ADR-051-R1](Decisions.md) 최우선 Owner 결정.
- **CAD 열람:** 사내망 사용자는 로그인 없이 기존 도면 목록·검색/위치·현재/과거 Version·Viewer·원본 파일을 읽는다. 익명에게 별도 Reader/SiteGrant 계정을 부여하지 않으며 공개 도면은 Site별 읽기 비밀 보호 대상이 아님. 새 메모·외곽선 영속 조회와 로그/감사/관리 API는 공개하지 않는다.
- **Current 지정:** 향후 G7 적용 시 로그인된 Editor/Admin과 **서버가 확인한 담당 Site/Version Grant** 모두 필요(없는 Site는 Admin도 거부). 로그인하지 않은 사용자가 보기 가능한 Current 설정 UI를 누르더라도 실제 쓰기 승인 전 로그인/권한 확인이 필요; 지금 UI/Route 수정 금지.
- **Version 삭제:** 향후 G7 적용 시 **인증된 Editor/Admin + 담당 Site Grant + 현행 삭제 비밀번호** 모두 필수. 기존 삭제 비밀번호를 제거/변경하지 않고 기존 사용자·자동화 Script 및 Current/원본 데이터 호환 검증. 비밀번호만으로 Actor·Scope 인정 금지.
- **도면 등록 POST:** Owner 승인 **로그인 Editor 이상+담당 Site**. 기존 공개 익명 조회의 쓰기 예외 아님. #106 업무권한·#108 정상 동작 시험 후 #109 별도 운영 승인까지 현행 Route 불변.
- **Admin 책임:** Owner가 내부 운영 책임을 지고 지정 운영 담당자가 최초 Admin 초기화·단발 복구를 실행한다. 실제 이름·최초 부여 절차·Secret file 경로, 마운트·사용 후 폐기, 이력은 비공개 운영 SOP(#104)에만 보관. 재시작 시 계정/암호 덮어쓰기 금지.
- **Audit 만료:** 365일 이내 Event 보존(append-only). 365일 지난 이력은 정리 방향 승인. 구체 만료 기준·수동/자동 실행·정리 시점·백업본 보존·복구 후 재정리와 예외는 **후속 승인 전 물리/자동 파기 금지** (#106/#108/#109).
- **배포/회귀:** PROD Nginx / DEV direct/개발 데이터 분리 유지. 기존 익명 GET 성공, Current·Delete 인증/Scope/비밀번호 AND 및 관리 API 비공개, 외부 Client/북마크/삭제 비밀번호 UX, Backup→격리 Migration dry-run→실 Restore를 G6에서 시험. G7 별도 Owner Go/No-Go 전 현재 익명 GET·등록/Current/삭제 API·Nginx/Compose/.env/Prisma 변경 0.


## #103 후속 Owner 결정과 감사 파기 보류 (2026-10-25)

#102 5개 업무 원칙(기존 CAD GET 익명, Current Editor/Admin+Site, Delete Editor/Admin+Site+삭제 비밀번호, Admin 초기/복구 지정 운영자, Audit 365일 경과 정리)은 승인됐으나 문서 PR #114의 병합/CI 성공은 아직 별도 확인이 필요하다. **Audit 물리·자동 파기 시각/주기/백업본 처리/복원 후 재출현 방지 SOP와 업로드 POST 권한은 미정**이다. 이번 G1 backup/restore는 합성 fixture만 대상이고 원장 행의 물리 파기 명령은 포함하지 않는다.


## Issue #103 G1 — 격리 Migration·Backup·Restore Runbook (2026-10-25)

**운영 기능 OFF / G7 미승인:** `src/tests/fixtures/auth-g1/schema.prisma`는 운영/자동 Prisma migrator 입력이 아니며 `migration.sql`을 `src/prisma/migrations`로 옮기거나 `prisma migrate deploy/db push`로 실행하면 안 된다. `src/tests/integration/auth-g1.test.ts` 실행은 내부 테스트용 `mkdtemp('cad-auth-g1-*')` 아래 `fixture.sqlite`와 합성 CAD만 만든다. App routes/Docker/Nginx/GHCR는 이 작업에서 바꾸지 않는다.

**격리 Rehearsal 표준 절차** (실 데이터 사용 시 별도 승인 및 #108 G6 증거 필요):
1. App/DB/CAD/S3 쓰기를 정지·quiesce하고 같은 시점의 DB SQLite 일관 백업(API backup), CAD local bytes, S3 object/version list·SHA·크기 manifest를 하나의 snapshotId로 보존. 백업 원본은 사내 비공개로 보관하고 Secret/CAD/SHA 실내용 Git 업로드 금지.
2. 원본이 아닌 검증용 `cad-auth-g1-*/fixture.sqlite` 사본과 보관된 객체만 격리 복제. 기존 6개 CAD migration 및 Version/Current/SHA/delete hash·5단계 FK·`foreign_key_check` 사전 기준을 기록(시스템 비밀값 미출력).
3. 격리 DB에만 `PRAGMA foreign_keys=ON`, `BEGIN IMMEDIATE`, G1 `migration.sql` 실행. 같은 transaction에서 `foreign_key_check` 확인 후 commit. 비교 시 기존 CAD 행/Current/Version/SHA/delete hash 및 파일 SHA/크기 일치, Auth FK/Unique/3-session/nonces/rollback 시험. 장애/불일치 시 rollback 및 테스트 중단.
4. **실복구 리허설:** 앱을 중단한 격리 대상에서 동일 snapshotId의 DB+CAD local+S3 객체를 함께 복구, `foreign_key_check`와 양쪽 content SHA/Current/Version 비교. 스키마 및 데이터가 백업과 정확히 같은 상태인지 확인. 실패 시 운영 적용 **NO-GO**.
5. G1 합성 S3 mirror/일회용 DB 성공은 실제 S3 백업/복구 성공이 아니다. 실제 접근/권한·복원·기존 API 호환·Nginx PROD/DEV 접속은 #107/#108, 실제 신규 Prisma/DDL 및 애플리케이션 기능 활성화는 #109 Owner 서면 Go/No-Go 후 별도 PR·배포에서만 진행.

**테스트 명령:** `cd src && npm ci && npm run db:generate && npx vitest run tests/integration/auth-g1.test.ts`; 전체 PR Verify(Typecheck/Lint/Unit+Integration/Build/E2E)+Docker는 기존 Workflow대로. 로컬 실행하지 않았다면 `NOT RUN`; PR CI 시작은 성공 증빙 아님. [Issue103](Issue103.md), [TestPlan](TestPlan.md), [TestReport](TestReport.md).


## Issue #107 / G5 — 실제 운영 변경 없는 연결 Preview Runbook (2026-10-25)

- G5는 외부 공개망 인바운드 제한·소수 내부 사용자 환경의 **정상 운영 경로 확인**이다. 추가 TLS/WAF/침투/CIDR 하드닝 대신 Nginx↔App Viewer·API/업로드·Health, DEV 직결 및 독립 데이터만 점검한다. [Issue107](Issue107.md).
- 저장소 root에서 `docker build -f src/Dockerfile --target migrator -t cad-layout-viewer:g5-migrate .` 와 `docker build -f src/Dockerfile --target runtime -t cad-layout-viewer:g5-web .` 후 `docker compose -f src/deploy/g5/compose.preview.yml --profile g5-prod --profile g5-dev up -d`.
- 기본 접속: PROD Preview `http://127.0.0.1:3302`(Nginx)·DEV Preview `http://127.0.0.1:3301`(direct); `node src/scripts/g5-preview-smoke.mjs --base-url http://127.0.0.1:3302` 및 3301을 각자 실행. 선택적인 실 도면 Viewer/다운로드 검증에는 `--version-id ID`만으로 실제 Viewer `/cad/versions/ID/viewer`와 content를 확인한다. 선택적 `--viewer-path /cad/versions/ID/viewer`는 같은 ID를 써야 하며 위치 관리 화면은 Viewer 합격으로 판단하지 않는다. Preview 도면만 허용.
- 필요 시 Preview의 `G5_PROD_PORT`, `G5_DEV_PORT`, `G5_PROD_BIND_IP`, `G5_DEV_BIND_IP`만 조절. 사내 IP·장비명·실 Secret/CAD는 사내 비공개로 유지. Windows Nginx·WSL2 upstream 실동작은 G6 별도 확인.
- 임시 도면 등록/이력/Current·삭제 비밀번호 및 (후속 G3) 쿠키 왕복은 일회용 Preview 데이터에서 **수동** 검증. Preview는 local-only 두 개의 분리된 SQLite/CAD 볼륨. 실 운영 Compose·Nginx/DB/API·Prisma·Auth ON은 G7 승인 전 금지.
- 종료는 반드시 `docker compose -f src/deploy/g5/compose.preview.yml --profile g5-prod --profile g5-dev down -v` (Preview 전용 볼륨 삭제). `src/docker-compose.yml`과 함께 쓰지 않는다. 상세 재현 명령과 AC/누락 증거는 [Issue107](Issue107.md).


## Issue #102 / ADR-051-R1 — 내부망 PROD/DEV 경량 운영 계약 (2026-10-25)

**정책 승인, 운영 비활성:** 공개망 인바운드가 제한된 사내 업무망에서 내부 사용자끼리 HTTP로 사용한다. 운영 사용자 PC는 **Nginx**를 거쳐 App에 접근하고 개발 PC는 **별도 개발 App에 직접** 접근한다. 사용자별 상세 망 방어·침투테스트·HTTP 계정/세션 탈취 대응은 Owner가 비범위로 결정했다([Issue102](Issue102.md)). 평문 HTTP가 안전해진 것은 아니며 `OWNER_ACCEPTED_SCOPE`는 테스트 PASS가 아니다.

- G5/배포 전 정상 경로 체크: 운영 Nginx URL → Upstream App Health/도면 목록·Viewer/업로드/쿠키·설정 전달, 개발 App 직접 URL → 분리된 개발 DB/도면/설정. 실제 접근 주소/포트는 사내 운영 문서에서만 관리.
- 현재 Compose의 App `0.0.0.0:3000` Publish를 운영 최종 정상 경로라고 간주하지 않는다. 필요한 진입점/Upstream/host binding 변경은 **G7 승인 후**이며 이 문서 작업에서는 하지 않는다.
- 공격 대비용 Host/Origin/Forwarded/CSRF/브루트포스 위조 시뮬레이션과 추가 TLS/MFA/WAF 등은 필수 완료 판정 제외. 기존 Auth helper 및 Secret 비로그 정책·로그인/권한/세션 정상 기능은 보존.
- G0~G6 문서/격리 구현/테스트가 통과해도 **G7 Owner 별도 승인** 없이는 운영 Auth/관리·영속 API, Prisma Schema/Migration, Nginx/Compose/.env 및 기존 공개 CAD API 인증 전환 금지. 운영 전 DB/CAD(local)/S3 동일시점 백업→격리 migration dry-run→실 Restore·이전 이미지 호환 롤백은 필수.
- 상세 `out/Issue102.md`, [ADR-051-R1](Decisions.md), [TestPlan](TestPlan.md), [Issue96](Issue96.md). 이력 내 이전 '보안 실증 없으면 운영 승인 불가'는 해당 공격·탈취 부분만 R1로 대체하며 업무·무결성 항목은 유지한다.


## Issue #99 종료 후 실 도면 운영 수용 책임 분리 (2026-10-25)

- 사용자 요청의 #99 구현 PR 병합/신규 GHCR 게시 시작과 **실제 공장 DXF 수용은 서로 다른 게이트**다. 잔여 현장 수용은 [#113](https://github.com/planner77/layoutManager/issues/113)에서 Owner가 비공개 실측과 4개 AC를 완료한 뒤 별도로 승인한다. #99를 행정 종료해도 #113 미완 상태와 Auth/Outline 운영 기능 OFF는 변하지 않는다.
- #99 코드 보완에서 태그 `v0.40.2`를 재사용하지 않고 `0.40.3`으로 정렬했다. 최신 HEAD CI 성공 이전의 병합/게시 금지, Main CI 자동 시작은 GHCR pair 완료 증거가 아님.


## Issue #99 — P1 비공개 경로 방어 및 0.40.3 GHCR 준비 (2026-10-25)

- **경로 계약 변경:** `CAD_OUTLINE_ACCEPTANCE_DXF`는 사내 승인된 절대 경로이면서 실제 파일의 canonical `realpath`가 Git checkout 밖이어야 한다. `CAD_OUTLINE_ACCEPTANCE_REPORT_PATH`도 절대 경로이며 **출력 부모 폴더를 사전에 직접 생성해 ACL 제한**, 그 부모의 symlink 해결 후 실제 경로가 checkout 외부인지 확인한다. 기존 보고서 경로·dangling symlink 및 repo로 향하는 폴더 symlink는 오류. 파일은 `wx`/0600 배타 생성하므로 2회 수행할 때는 **새로운 보고서 파일명**을 사용한다. 실패 원인에 경로/SHA/민감한 운영 정보가 출력되지 않도록 한다.
- 사내 DB/Storage 격리 및 예외 처리/정리 의무는 기존 Issue #99 Runbook 그대로이며, Node 경로 검사만으로 악의적 다른 프로세스의 디렉터리 교체를 완전히 차단하지 않는다. **일반 사용자에게 쓰기 권한 없는 전용 출력 폴더**를 준비한다.
- GHCR: Git tag `v0.40.2` 이미 존재. 새로운 source/시험 하네스에 대한 사용자 요청은 `0.40.3` package/lock 준비와 PR 최신 CI/리뷰 게이트 통과 후 Squash Main CI → App/Migrator 후보 SHA digest 검증 → `0.40.3/-migrate`, `latest/-migrate` 게시 가능성 순서. Publish 성공 여부/실 digest는 Main Job 및 OCI 레지스트리 증거로만 기록. 사전 PR CI 성공은 신규 버전 릴리스 성공 아님.


## Issue #99 — 비공개 실 CAD P0/P5 현장 수용 Runbook (2026-10-25)

1. 실제 공장 DXF 사용/보관 승인을 받는다. 서로 다른 SHA 최소 3종, supported entities 1k/10k/100k 각 대표 도면을 Owner 선정. CAD WCS XY·기준 면적·Handle/INSERT/OCS·허용 오차 및 CPU/GPU/Browser p95/heap/VRAM SLA는 **시험 전에 Owner 서면 승인**한다. 미결정 값은 fail closed.
2. 사내 네트워크의 승인 PC에서 Docker/Next app **격리된 폐기 가능한 DB+Storage**를 먼저 구성하고 승인 DXF만 넣는다. `test:outline-acceptance`는 자체적으로 `POST /api/cad-files`를 사용하므로 `makeCurrent=false`라도 DB에 버전이 **추가**된다. 운영 실 DB 및 원본 백업본 사용 금지, 종료 후 작업자가 테스트 인스턴스를 안전 폐기/원상 확인.
3. `cd src && npm run audit:outline -- --file /private/sample.dxf > /private/source.json`. 외부 CAD 기준 실측과 비교. `CAD_OUTLINE_ACCEPTANCE_DXF=/private/sample.dxf CAD_OUTLINE_ACCEPTANCE_EXPECTED_SHA256=<64자리 승인 해시> CAD_OUTLINE_ACCEPTANCE_REPORT_PATH=/private/browser.json npm run test:outline-acceptance`로 sample당 5회 실제 Browser 관측. 실 DXF path와 보고서 path는 Git worktree **외부 절대 경로**.
4. Report schema v2에는 GPU/WebGL identity·rAF frame 간격이 있으나 실제 GPU util/VRAM은 없다. 별도 OS/GPU 계측 장비에서 GPU 사용률/VRAM 및 브라우저/드라이버 식별 기록, 클릭·box·레이어·ESC/Fullscreen·Pan/Zoom·Worker Cancel 실증. 지원 Matrix는 CAD 참조와 함께 검증하거나 미지원 명시·제외 건수 기록.
5. 승인 Source JSON + Browser JSON 세 쌍 및 Owner budgets/CAD 비교/기능 수동 확인/외부 GPU 수치를 사내 manifest v1에 취합, `npm run verify:outline-acceptance -- /private/manifest.json`. CLI stdout은 BLOCKED의 **이유 코드만**. READY_FOR_OWNER_REVIEW는 Owner 검토 후보일 뿐 PASS가 아니다. 검증 명령이 실패하면 재시험·오류 원장 기록.
6. 보고서 원본/장비 상세/Source 파일/레이어/Handle/정확한 위치/비밀값·개인 정보를 GitHub Issues/PR/Public Actions/Artifacts에 게시하지 않는다. Issue #99에는 비민감 판정·장비군·비공개 증거 ID 및 Owner 수용/거절 사유만 기록. 현재는 **FIELD BLOCKED**.

자세한 manifest 구조·검증 열·수동 Owner 최종 서명은 [Issue99](Issue99.md), [TestPlan](TestPlan.md), [ADR-052](Decisions.md). 이 작업은 새 운영 API·계정/외곽선 CRUD·Migration·Reverse Proxy/Docker를 활성화하지 않으며 #96/#98 분리 승인도 그대로다.


## Issue #96 — D1~D6 .env 기반 관리자 계약과 운영 차단 (2026-10-25)

**정책 승인, 실제 인증/영속 API/Prisma/Compose 런타임 OFF.** .env.example은 비밀값을 포함하지 않는 제안이며, 현재 launcher·Docker Compose·앱 API가 ADMIN_* 값을 사용하지 않으므로 true를 지정해도 관리자나 API가 생성되지 않는다.

| 항목 | 확정 정책 / 설정 계약 | 운영 전 차단 해제 증거 |
| --- | --- | --- |
| D1 | ADMIN_BOOTSTRAP_ENABLED=false, ADMIN_BOOTSTRAP_USERNAME, ADMIN_BOOTSTRAP_PASSWORD_FILE(절대 경로); ADMIN_RECOVERY_ENABLED=false, ADMIN_RECOVERY_TARGET_USER_ID, ADMIN_RECOVERY_ONCE_ID, ADMIN_RECOVERY_PASSWORD_FILE | 실제 Secret은 .env 내 원문 금지, 읽기권한 제한 Secret mount, DB 최초 한 번/복구 단발 nonce 원자 CAS, 재시작 계정 덮어쓰기 0 및 감사 |
| D2 | 최소 8자, built-in scrypt local-v1/salt, 초기 변경·로그인 시도 제한 | 작업 비용/병렬 리소스 계측, 추측 공격·분산 worker 방어, 회복 시 전체 세션 폐기 E2E |
| D3 | 절대 8h/유휴 30분/동시 세션 3개, 원시 token 로그/DB 미보관, HttpOnly/SameSite Cookie | 영속 DB 원자 issue/check/revoke/회수·동시 login/timeout E2E |
| D4 | Admin 전용 권한 부여, 개별 Site Grant, Admin의 타 Site 무권한 자동 접근 금지, audit:read/logs:read 별도 | Version→Site DB 관계·각 Role/Site/Version 검증, Grant 변경 Audit |
| D5 | 365일 append-only Audit, 별도 권한 보유 Admin 읽기, Secret/원본 CAD/Geometry 제외 | DB Audit 쓰기/조회·복구/백업, 365일 이후 파기/backup 정책 별도 승인 |
| D6 | 사내 지정 LAN CIDR/방화벽/Reverse Proxy/backend 차단, HTTP 잔여 위험 Owner 인지 | **구체 CIDR 미제공**, trusted peer/forwarded Host 규칙/서버 직접 접근 제한과 HTTP 위험 수용·실측 기록 |

**기준:** 실제 .env·비밀번호·토큰/파일경로/사내 IP를 코드·Git·공개 CI·운영 로그에 출력하지 않는다. 비밀번호 Secret은 권한제한 파일/Compose Secret 전달 제안. 네트워크 차단은 HTTP 암호화 대체가 아니다. 서버 설정/DB 마이그레이션/신규 인증 API는 Owner 별도 운영 승인과 보안·백업·실복구 검증 후 별도 PR에서 시행한다. [Issue96](Issue96.md), [ADR-051](Decisions.md), [TestPlan](TestPlan.md).



## Issue #97 / PR #100 — GHCR 0.40.2 신규 패치 게시 운영 경계 (2026-10-25)

- `0.40.1`은 [#93 Main 40184907533](https://github.com/planner77/layoutManager/actions/runs/40184907533)의 paired 이미지 promotion+OCI 측정까지 SUCCESS, `v0.40.1` 태그는 이미 존재한다. 신규 코드 #97을 같은 버전으로 병합하면 기존 이미지 존재 검사가 Build/Publish를 건너뛴다. 소스/lock root 버전을 `0.40.2`로 올려 기존 immutable `v0.40.1` 및 GHCR alias digest를 임의로 재사용하지 않는다.
- 새 HEAD PR CI 성공 후 merge만 허용. `main` push에서 `release-scope` → app+migrator candidates build → 두 digest inspect → version `0.40.2`/`0.40.2-migrate` pair→ `latest`/`latest-migrate` 순서 게시. 실행 시작/Job 단계 성공/실제 GHCR digest 확인을 구별한다. CI monitor 생략 시 publish 성공 주장하지 않는다.
- P4 D2는 비활성 validator 모듈; #96/#98 승인 전 인증·영속 API 활성화/운영 배포 승인 아니다. 현장 업그레이드는 복구 가능한 SQLite/CAD/S3 동시 백업 및 paired digest 확인 후 별도 수행.

## Issue #97 — D2 서버 Geometry 검증 구현의 비운영 상태 (2026-10-25)

- 신규 코드 `src/server/outline/transform-attestation.ts`는 Auth/HTTP Route/Prisma/Storage/배포 플래그 없이 D3에서 미래 호출할 수 있는 순수 validator이다. 어떤 신규 로그인·외곽선 영속 GET/Write API·실제 CAD 공유 편집 서비스도 **현재 열지 않는다**.
- 운영 전 의무: #96 최초 Admin·세션/Role/Site/Version Scope 및 Audit/HTTP LAN 잔여 위험 Owner 승인, #98 원본 Storage bytes SHA 재조회·Revision CAS/Soft Delete·FK/Backup Restore·Prisma migration dry-run, #99 실 DXF 3종/브라우저·GPU 성능 현장 수용. 비승인 데이터/자격증명·CAD 원본을 Git/CI artifacts/로그에 포함하지 않는다.
- 단위/형상 검증 계약은 [Issue97](Issue97.md)/[ADR-050](Decisions.md), TC 001~009; 테스트는 실제 실행 전에 NOT RUN. PR CI 시작/성공만으로 서버 쓰기/운영 승인 주장 금지.

## Issue #31 P4-D0 — LAN HTTP 경량 계정 운영 **계약만 승인** (2026-10-25)

- **배포 네트워크:** 외부 공개망에서 인바운드 접근이 제한된 사내 LAN의 여러 PC가 `http://서버IP:포트`로 접근한다. **HTTPS/TLS/인증서 구축과 OIDC/SSO/MFA는 이번 범위에서 제외.** 계정 목적은 권한 제한·공동 편집·작성자·변경 이력. 현재 실 운영 인증 기능은 아직 없다.
- **HTTP 잔여 위험:** 일반 HTTP에서는 전송되는 비밀번호와 세션 쿠키의 기밀성/무결성이 보장되지 않는다. 인터넷 인바운드 차단·LAN 접근대역/OS 방화벽·Nginx 백엔드 직접 접근 차단은 위험 감소 수단일 뿐 TLS의 대체 증거가 아니다. 쿠키 `HttpOnly`·`SameSite`, 서버 검증 Origin/CSRF 및 명시적 로그아웃/세션 만료가 필요하나, `Secure` Cookie는 일반 서버 IP HTTP에서 사용 가능하다고 주장하지 않는다.
- **D1 후속:** User/Admin 초기화·계정 해시, 세션 발급/폐기/TTL/동시 로그인, Role/Scope Grant 관리(Version→Site DB 검증), 로그인 시도 제한, 권한 실패 감사, `logs:read` 별도 권한. 초기 Admin·복구 절차/TTL 값/허용 LAN 대역/감사 보존 기간/HTTP 위험 수용 세부 책임은 **미확정**으로 기록하고 추후 Owner 결정한다. 값을 편의상 기본 승인하지 않는다.
- **D0 구현 차단:** 이 PR은 Markdown만; `schema.prisma`, 새 session/outline/memo API, 로그인/관리 UI, Docker/Nginx runtime 설정, Migration, S3/원본 데이터·GHCR 이미지는 수정하지 않는다. 필요한 Owner 결재·보안/권한/감사/DB/백업·복구 검증 전 운영 기능 ON 금지. 기존 도면 읽기·Version/Current 계약 유지.
- **D2~D6 운영 수용:** 원본 Source SHA/stable Handle/WCS canonical+Translate/Rotate server recalculation, Same-Scope Editor 공동 편집/409 CAS, Global OutlineType(#65), soft delete+Audit, Mono-transaction Memo BROKEN_ANCHOR(#83/#84), 세션 Show/Hide 분리(#73). 실DXF 최소 3종 및 1k/10k/100k 실 GPU 시험은 P0/P5에서 별도 기록. 문서 PR CI PASS만으로 실제 운영 적합성 보장 불가.
- **참조:** [Issue31](Issue31.md), [ADR-048/049](Decisions.md), [Architecture](Architecture.md), [Database](Database.md), [TestPlan](TestPlan.md). OIDC/TLS 우선이라는 과거 기록은 D0 Owner 확정 방침으로 대체하되 원래 기록은 역사·회귀 참고로 보존한다.


## Issue #76 — Squash Merge 기본값 관리자 적용 및 CI 감사 (2026-10-25)

**현황 (2026-11-01 재조회):** 공개 GitHub REST `GET /repos/planner77/layoutManager`로 `allow_squash_merge=true`, `squash_merge_commit_title=COMMIT_OR_PR_TITLE`, `squash_merge_commit_message=COMMIT_MESSAGES` 확인. 요구값 `true / PR_TITLE / BLANK`가 아니므로 **관리자 설정 적용되지 않음**. `DESIGN.md`는 없고 기존 ADR-041/Architecture 정책을 사용한다.

**변경 방법:** [Repository Settings → General](https://github.com/planner77/layoutManager/settings) → Pull Requests → Allow squash merging 켜기 → Default commit message에서 **Pull request title** 선택. 현재 연결된 GitHub 자동화 도구에는 Repository Settings PATCH가 없어 관리자 계정으로 UI에서 직접 변경해야 한다. 공식 [UI 안내](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests) / [Repository REST](https://docs.github.com/en/rest/repos/repos#update-a-repository).

**독립 검증 명령 (공개 repo; 실패 시 미수용):**

```bash
curl -fsS -H 'Accept: application/vnd.github+json' \
  -H 'X-GitHub-Api-Version: 2022-11-28' \
  https://api.github.com/repos/planner77/layoutManager \
  | jq -e '.allow_squash_merge == true and .squash_merge_commit_title == "PR_TITLE" and .squash_merge_commit_message == "BLANK"'
```

**PR CI read-only 진단:** Verify Job은 같은 API 3개 필드의 실제 값을 확인한다. 일치=Summary `PASS`, 불일치=warning/`NOT APPLIED`, GET/JSON 장애=warning/`NOT VERIFIED`. 현재 관리자 미조치로 인한 오탐 CI 차단을 피하기 위해 **advisory/non-blocking**이다. PR CI 성공이 관리자 설정 성공을 뜻하지 않는다. 이 진단은 credentials를 출력하지 않으며 `contents:read`와 기존 트리거/Job/GHCR gate를 유지한다.

**기존 구현/시험:** PR #89 최종 PR CI 40179740394 success, Main CI 40182008444 success/단일행/빈 본문, GHCR skipped. 이 성공은 **API 병합에서 제목과 빈 body를 명시한 결과**로 저장소 Default 변경 증거가 아니다. AC-76-01/AC-76-03은 관리자 조치 전 BLOCKED, 이슈는 OPEN 유지.

**최종 수용:** 변경 후 API 응답 + 다음 정상 `#N | 설명` PR의 기본 Squash subject 한 줄/빈 body + 실제 Main Actions `MAIN CI | #N | 설명` 증거로 확인한다. API/Agent squash 병합 시 `commit_title`을 명시하고 `commit_message=""`도 계속 지정한다. 이전 Run #35/#36은 변경 불가. [Issue76](Issue76.md), [TestPlan](TestPlan.md) 참고.


### Issue #67 P1 후속 PR CI — 이미 최적화된 base Dockerfile 처리 (2026-10-25)

- `audit_standalone_layers.py`는 baseline에 실제 중복이 있는 최초 migration transition일 때만 **positive uncompressed saving을 요구**한다. 이후 PR에서 baseline과 신규 runtime이 모두 최적화돼 있으면 size delta 0도 정상으로 기록한다. 단, 최종 package SHA/native `.node` 존재 및 새 이미지에 duplicate가 없는지 검사하고 Docker Compose/Runtime/Browser smoke는 모두 그대로 실행한다. [P1 리뷰](https://github.com/planner77/layoutManager/pull/80#discussion_r4369963432) 대응이며 새 HEAD CI PASS 전 완료 주장 금지.


## Issue #67 / v0.38.1 — Standalone 웹 중복 SQLite layer 검증 및 운영 절차 (2026-10-25)

- **동일 소스/플랫폼 기준선:** PR CI는 `git show <PR_BASE_SHA>:src/Dockerfile`로 기존 Dockerfile을 복원해 현재 PR HEAD와 같은 Source/Node22.14/linux-amd64로 `runtime` 빌드. 현재 Dockerfile은 `docker buildx build --load --platform linux/amd64 --target runtime -f src/Dockerfile -t cad-layout-viewer:ci .`로 빌드한다. 이전 #28 pre-standalone / #66 migrator 이미지 크기를 비교 분모로 쓰지 않는다.
- **기준 이미지 역할:** 웹 baseline에는 `--target runtime`을 명시한다. 마지막 Docker stage가 CPU Worker여도 웹으로 비교해야 하며 `audit_standalone_layers.py`는 baseline/후보 모두 `com.planner77.g7.image-role=app`을 요구한다. 전체 파일 경로·SHA/native·중복 검사는 유지한다. CI705 실패/실제 검증은 TestReport와 FailureLedger를 따른다.
- **재현 및 실측:** `python3 src/scripts/test_audit_standalone_layers.py` → `python3 src/scripts/audit_standalone_layers.py cad-layout-viewer:baseline cad-layout-viewer:ci [summary.md]`. 실제 `docker save` TAR 각 layer의 `better-sqlite3` SHA256/파일 경로/ordinal/diffID, final 파일 동일성 및 기존 중복/new 중복 없음/네이티브 .node 존재를 검사한다. 오류 또는 saving 증거 부재 시 fail-closed. `bash src/scripts/measure-images.sh cad-layout-viewer:baseline cad-layout-viewer:phase1 cad-layout-viewer:ci [summary.md]`에서는 `docker inspect .Size` 비압축 image bytes, `docker history --no-trunc`, `du`, TTF/typeface·LibreDWG JS/WASM 개별 raw/gzip(proxy), 서버 추적 대형 파일 top20을 확인. gzip TAR/파일 압축은 실제 GHCR OCI 전송 크기 아님.
- **런타임 검사:** `docker run --rm --entrypoint sh cad-layout-viewer:ci -c 'id -u; node -e "const DB=require(\"better-sqlite3\");new DB(\":memory:\").close()"'`. PR CI Docker Compose는 **disposable** `/data`에서 migrate exit0 후 app health 200, Master 5단계→DXF 업로드, 원본/Current/Version, app stop+재migration+restart, read/delete/404, 원본 Nanum TTF/파생 typeface/LibreDWG WASM 정적 200 확인. 실제 운영 DB/CAD/S3 볼륨과 분리한다. 기존 Browser/Legacy E2E 검증이 별도로 필요.
- **정식 GHCR 게시 후 OCI 확인:** `docker buildx imagetools inspect --raw ghcr.io/planner77/layoutmanager:0.38.1` 및 `:0.38.1-migrate`의 정확한 app+migrator image digest를 읽는다. immutable digest별 linux/amd64 OCI `layers[].size` 합/공유 digest를 `node src/scripts/measure-ghcr-pair.mjs ghcr.io/planner77/layoutmanager:0.38.1 ghcr.io/planner77/layoutmanager:0.38.1-migrate`로 측정. attestation `unknown/unknown`, index/config bytes와 `docker save|gzip` proxy를 제외. PR CI에는 GHCR public tag publish 권한 요구 금지. 고정 digest/OS/arch는 해당 릴리스 증거로만 기록.
- **현장 보호/롤백:** app+migrator 같은 버전/digest 존재 확인, 동일 시점 DB/local CAD/S3 백업·복구 검증 → 기존 writer stop → migrator exit0 → app healthy → 브라우저 DXF/DWG/Hangul·S3 실제 통합 확인. 실패 시 기존 schema 호환되지 않는 앱을 임의 시작하지 말고 같은 시점 데이터/이미지 복원. `docker compose down -v` 금지. 폰트/WASM/Unicode 강제 subset·삭제 금지. 개발 시점 실제 Docker/CI/GHCR/현장 실측은 **NOT VERIFIED**. 상세 [Issue67](Issue67.md).


## Issue #66 / v0.37.1 — 최소 migrator 이미지 구축·배포·측정

**빌드 범위:** `docker buildx build --load --platform linux/amd64 --target migrator -f src/Dockerfile -t cad-layout-viewer:ci-migrate .`. `dependencies` stage 전체 `npm ci` → lock 기반 전용 manifest → offline prune → 최종 작은 `node_modules` copy. 최종 컨테이너에서 npm install/prune을 수행하지 않으므로 GHCR 이미지 Pair Pull 후 인터넷 불필요. Prisma CLI, tsx, native SQLite, schema/migrations/generated client는 남는다.

**크기 계측:** PR CI가 같은 HEAD에서 *PR base Dockerfile* migrator를 `cad-layout-viewer:baseline-migrate`, 수정본을 `:ci-migrate`로 빌드하고 `bash src/scripts/measure-migrator.sh cad-layout-viewer:baseline-migrate cad-layout-viewer:ci-migrate "$GITHUB_STEP_SUMMARY"`를 실행. `docker image inspect Size`·history·`du`·패키지 상위 목록은 로컬 **비압축**, `docker save|gzip -1`는 네트워크 전송량 대체 불가 proxy. **30%는 soft target**. #28 pre-standalone web(2.05GB) baseline을 migrator 절감률에 쓰지 않는다.

**실제 GHCR OCI 압축 계측(게시 후):** `node src/scripts/measure-ghcr-pair.mjs ghcr.io/planner77/layoutmanager:0.37.1 ghcr.io/planner77/layoutmanager:0.37.1-migrate`. Workflow가 version pair 게시/inspect 후 Job Summary에 앱/마이그레이터 각각의 linux/amd64 **압축 layer.size** 합, 단순 합, 공통 layer digest 중복 제거 합/공유량을 남긴다. OCI index/config/attestation descriptor, docker-save gzip를 OCI 다운로드 크기에 혼합하지 않는다. **실제 version tag 게시 전에는 수치·digest를 확정할 수 없다.**

**신규 설치 / 업그레이드:** 운영 DB/CAD/S3를 같은 시점에 백업하고 실제 복구 경로를 확인 → 옛 `app` writer 중지 → 동일 `version` 앱/마이그레이터 이미지 Pair 존재·digest 확인 → `docker compose --env-file .env -f src/docker-compose.yml up --no-build --force-recreate migrate`(exit 0 필수) → `up -d --no-build app` → `/api/health` 200 및 데이터·Current·hash 확인. `migrate` 서비스 이름/volume 이름/depends_on 성공 조건은 그대로다. Tagless `latest` 정규화는 `bash src/scripts/compose.sh .env ...`, digest pin은 `GHCR_MIGRATION_IMAGE`을 반드시 명시. 구 앱과 schema 변경 중 동시에 쓰기 금지.

**고장/롤백:** Prisma 또는 backfill nonzero, DB read-only·invalid migration 발생 시 app 시작 금지·migrate 로그 확인·백업 복원 정책 적용. 이전 앱에 새 DB를 그냥 연결해 rollback하지 않는다. 같은 시점 DB/CAD/S3 전체 복구 후 호환 pair로 재기동하며 `docker compose down -v` 금지. S3 credential은 migrator에 전달하지 않음. 실제 운영 저장소를 PR CI 테스트에 절대로 연결하지 않는다. [Issue66](Issue66.md) 참조.

### Issue #74 / v0.36.1 — 승인된 GHCR 패치 릴리스 경로

- 사용자가 GHCR 게시를 명시적으로 요청하여 신규 버전 `0.36.1`을 `src/package.json` 및 lockfile 루트에 부여한다. 기존 #68 GHCR scope gate는 유지하고, runtime-impacting 변경 파일 `src/package.json`이 포함되어 기존 게시 Job이 조건에 따라 실행되도록 한다.
- `v0.36.0` tag/이미지 유지. 성공한 최신 PR CI HEAD를 `#74 | Main CI 실행명 커밋 본문 유입 방지` 제목과 **비어 있는 Squash 본문**으로 병합한다. Main push는 `v0.36.1` 태그 자동 생성(미존재 시) → 앱/마이그레이터 후보 build/digest 검증 → pair 공개 태그 승격을 시도한다. Main CI **시작 != GHCR 게시 완료**.
- 저장소 기본값 `PR_TITLE / BLANK` 변경은 관리자 수행이 필요한 [Issue #76](https://github.com/planner77/layoutManager/issues/76)에 분리. 운영 배포는 앱과 migrator 같은 버전 고정·DB/CAD/S3 백업 절차 유지.

## Issue #74 — Main CI 실행명 길이 회귀 방지 (2026-10-25)

[Run #34](https://github.com/planner77/layoutManager/actions/runs/40158498214)의 간결한 `MAIN CI | #68 | 설명`과 달리 [#35](https://github.com/planner77/layoutManager/actions/runs/40159667229)·[#36](https://github.com/planner77/layoutManager/actions/runs/40162889687)은 squash commit 본문(`Refs`, 증거, 잔여 작업 등)이 `run-name`에 추가됐다. `github.event.head_commit.message`는 첫 줄이 아니라 전체 commit message다. GitHub `run-name`은 workflow 시작 전 평가되어 step의 `git log -1 --format=%s` 또는 문자열 `split`으로 해결할 수 없다.

**권장 영구 조치(저장소 관리자 1회):** Repository → Settings → General → Pull Requests → **Allow squash merging → Default commit message: Pull request title**. REST equivalent: `squash_merge_commit_title=PR_TITLE` + `squash_merge_commit_message=BLANK`. 2026-10-25 읽기 API에서 확인된 **현재 설정은** `COMMIT_OR_PR_TITLE / COMMIT_MESSAGES`이므로 사용자/관리자가 바꾸기 전에는 *적용 완료가 아님*. 변경 후 다시 조회하여 확인한다. [GitHub REST 문서](https://docs.github.com/en/rest/repos/repos#update-a-repository).

**병합 시 실행 규칙:** PR 제목/최종 squash commit 제목을 `#<Issue> | 간략한 설명` 또는 `NO-ISSUE | 간략한 설명`으로 하고, 커밋 본문은 비운다. GitHub 병합 UI의 **commit message/body** 영역을 확인하고 삭제한다. API/agent 병합은 `merge_method=squash`, `commit_title="#N | 짧은 설명"`, `commit_message=""`을 명시한다. 복수행 본문이나 불필요한 `Refs/CI` 증거는 GitHub PR 본문·Issue·FailureLedger로 옮긴다. 병합 직후 실제 main commit 메시지가 단일 행인지 확인한다.

**워크플로 예외 대응:** 수정된 `docker-publish.yml`은 commit 메시지에 LF가 있으면 `MAIN CI | SUBJECT-ONLY-REQUIRED | run N`으로 **짧고 정직하게** 표시한다. 이 경우 제목의 Issue 추출이 불가능하므로 번호를 위조하지 않는다. 단일 행 정상 메시지의 `MAIN CI | #N | 설명`, tag `RELEASE` 및 PR CI 규약은 그대로 유지한다. 메타데이터/워크플로만 변경된 main push에서는 기존 GHCR 게시 제외 게이트를 유지한다. 이전 #35/#36 실행명은 변경할 수 없다. [Issue74](Issue74.md).

## GitHub Actions 실행명 / Issue #68 (2026-10-25)

- **자동 PR CI:** PR 제목을 `#68 | Actions 실행명 정리` 형식으로 작성한다. Actions Run에 `PR CI | #68 | Actions 실행명 정리`가 표시된다. PR 번호(`github.event.pull_request.number`)는 Issue가 아니므로 표시명에 대용하지 않는다.
- **수동 PR CI:** Actions → `PR CI` → `Run workflow`에서 `issue_ref`(예: `#68`, 기본 `NO-ISSUE`), `run_description`(기본 `수동 검증`)을 지정한다. 결과는 `MANUAL CI | #68 | CI 재검증` 형태. 입력 UI는 main에 워크플로 변경이 반영된 후 이용할 수 있다.
- **Main CI:** squash 병합 시 커밋 첫 줄을 `#68 | Actions 실행명 정리`로 명시한다. `MAIN CI | #68 | Actions 실행명 정리` 형태로 표시된다. 일반 push도 동일; 이슈가 전혀 없으면 `NO-ISSUE | 설명`으로 시작한다. 비정형 제목은 `ISSUE-UNKNOWN` 표시.
- **태그 푸시:** `vX.Y.Z` 형태에서는 `RELEASE | NO-ISSUE | vX.Y.Z GHCR 이미지 게시`. GitHub token이 생성한 자동 릴리스 태그는 추가 workflow를 트리거하지 않음(기존 정책 유지).
- **GHCR 게시 제외 게이트:** main push에서 `release-scope` Job은 git `before...GITHUB_SHA` 변경 경로를 점검한다. 모든 변경이 `.md` 또는 `.github/workflows/*.yml|*.yaml`만이면 `publish=false`로 GHCR Job 전체를 `skipped` 처리한다. 이때 Main CI scope 검증은 실행된다. source/빌드/배포 자산 등 다른 경로 하나라도 변경되면 기존 버전 이미지 판정/후보 digest 게시 및 검증 단계를 유지한다. tag `v*.*.*`는 기존 릴리스 대상으로 유지한다. 비교 기준 SHA를 확인할 수 없으면 자동 게시하지 않고 Main CI에서 오류로 중단한다. 이번 #68 워크플로+문서 PR 병합은 GHCR 게시 대상이 아니다.
- 중요: `run-name`은 실행 생성 시 고정되어 과거 Run에 소급되지 않는다. commit 본문이 긴 경우 Actions 표시가 잘릴 수 있으므로 첫 줄은 간결하게 작성한다. Workflow 이름은 최종 GHCR 이미지 게시를 인증하지 않는다. 상세 [Issue68](Issue68.md)·[ADR-038](Decisions.md).


## Issue #41 v0.34.0 — Main GHCR 게시 시작·운영 게이트 (2026-10-25)

- [PR CI #40154979531](https://github.com/planner77/layoutManager/actions/runs/40154979531) 성공 → [main squash 7da613d1](https://github.com/planner77/layoutManager/commit/7da613d1ed9e2893849a3c3a7f0931d4f32ff850) 반영. [Build/publish run #40155833554](https://github.com/planner77/layoutManager/actions/runs/40155833554) **시작 확인**. Runner는 `src/package.json=0.34.0`을 기준으로 `v0.34.0` Tag(기존 태그 없으면) 및 앱/마이그레이터 후보 digest 검증 뒤 두 버전·latest 태그 승격. 사용자 지시상 모니터링하지 않으므로 **게시 성공 및 이미지 digest 아직 확인하지 않음**.
- 운영 배포 시 앱 `ghcr.io/planner77/layoutmanager:0.34.0` 및 migration `ghcr.io/planner77/layoutmanager:0.34.0-migrate` 두 이미지를 **같은 버전으로 지정**하고 실제 registry에 모두 존재하는지 확인. 기존 Docker·Compose 절차대로 DB/원본 동시점 백업 후 app stop→migrator exit 0→app start. 이번 #41은 새 Prisma migration이 없으나 배포 기본 절차를 생략하지 않는다.
- `/lab/outline-types`는 실제 저장 기능이 아닌 메모리 Preview. Admin CRUD 인증/범위/감사 및 DB 스키마 변경은 #65(#31 P4 포함)에서 Owner 승인 전 BLOCKED. #41 종료를 관리자 기능 운영 허가로 해석하지 않는다.


### Issue #41 / PR #64 — HTTP 접근 제한과 UUID 시안 보완

- `/lab/outline-types`는 문서화된 `http://<server IP>:3000`에서도 사용자가 **메모리 타입 시안을 추가**할 수 있어야 한다. `crypto.randomUUID`는 HTTP insecure context에서 불가할 수 있어 `crypto.getRandomValues` UUIDv4 fallback을 추가한다. 실제 운영관리 등록/공유/DB/API/IdP 로그인은 **여전히 없다**.
- Browser의 암호학적 난수 API도 없는 환경은 명확한 오류로 차단한다. `Math.random`·삭제 비밀번호·임의 X-User/X-Role로 우회하지 않는다. 인증·Site scope·감사 정책 승인 전 실 관리자 CRUD 접근을 활성화하지 않는다.
- 회귀 `TC-U4-E2E-HTTP-003`는 randomUUID method 없는 브라우저를 **모의한 자동 시험**으로 현장 HTTP IP/Proxy 실제 확인과 별개. [Issue41](Issue41.md).


## Issue #41 / v0.34.0 — 관리자 타입 시안 운영 경계

- 이 변경은 DB migration/API/파일 저장소/환경변수/인증 구성을 추가하지 않는다. `/lab/outline-types`는 메모리 **단일 탭 시안**이며 reload/닫기/재배포로 모두 소멸. 운영 기준정보로 Import/Export하거나 관리자 권한으로 안내하지 않는다.
- 기존 Viewer 상단 '외곽선 타입 관리'는 **Owner 정책 승인 전 disabled**. 사용자가 `/lab/outline-types` URL을 직접 열 수 있어도 실제 타입 생성/도면 분류/DB 권한은 전혀 부여되지 않는다. 유효한 Admin을 client의 X-Role/X-User·삭제 비밀번호로 대체하지 않는다.
- 후속 운영 차단 해제 체크: IdP 또는 안전한 세션, Reader/Editor/Admin 및 Site/Version scope, 감사 보존 기간/읽기 정책, DB Unique/FK/CAS, CSRF/Origin 테스트, 기존 DB/CAD 백업·dry-run migration·복구 시험 **모두 완료 후 별도 승인을 득할 것**. 현 버전에서는 이 체크리스트를 충족했다고 주장하지 않는다.
- 롤백은 PR commit revert로 충분하며 신규 DB/운영 타입 데이터는 없다. 수용 경계·시험 명세는 [Issue41](Issue41.md) 참조.


## 2026-10-25 / Issue #45 — 도면 목록 Current-only 운영·조회 동선

- `/`은 `CadLocation.currentVersionId`에 지정된 Version만 표시한다. 등록된 파일이 있어도 Current를 지정하지 않았다면 홈에서 보이지 않는다. 가장 높은 Version 번호도 Current 지정이 없으면 보이지 않는다. 이는 데이터 손실이 아니다.
- 확인·복구 동선: `위치별 버전 관리`(`/masters`)에서 사업부→제품→사업장/법인→동→층을 선택하고 **버전 이력**을 열어 Version 목록과 Current 상태를 확인한다. 해당 Version의 **Current 지정**으로 목록에 다시 노출할 수 있다. 기존 Version 원본·직접 링크는 그대로다.
- `/api/cad-files?current=false`는 기존 이력 소비자 호환으로 non-Current Version을 반환한다. 홈의 과거 `?current=false` URL은 현재 도면 전용으로 해석한다. DB migration/데이터 정리·자동 승격 작업은 필요 없으며 금지.
- 진단/회귀 및 기능 범위는 [Issue45](Issue45.md), [TestPlan](TestPlan.md) 참조. 실제 배포 전 PR CI 및 권한별 운영 검증 필요.


## Issue #31 v0.28.3 — 폐쇄망 DXF 브라우저 수용 실행

- Source-only 검증: `cd src && npm run audit:outline -- --file /private/sample.dxf` (개인/운영 CAD는 외부에 업로드하지 않음).
- 실제 Browser 검증: 별도로 `cd src && npm ci && npm run build` 수행 후 아래처럼 **원본을 가진 승인된 운영망**에서 실행한다. 앱 개발용 격리 DB/스토리지에 테스트 원본이 등록되므로 실제 운영 DB 연결 절대 금지.
  ```bash
  export CAD_OUTLINE_ACCEPTANCE_DXF=/private/sample.dxf
  export CAD_OUTLINE_ACCEPTANCE_EXPECTED_SHA256=<approved-64-char-source-sha>
  export CAD_OUTLINE_ACCEPTANCE_REPORT_PATH=/private/acceptance-results/report.json
  npm run test:outline-acceptance
  ```
- 보고서: 원본 SHA, Entity 제외/선택 수, 5회 Render Source 인덱스/공간 Index ms, Load p50/p95, JS Heap(지원 브라우저에서만), Console/PageError count. 원본 도면 bytes·Filename 실제 경로·레이어명은 포함하지 않으며 지정한 사용자 전용 경로에 파일 mode 0600으로 저장한다. 시험은 별도 Playwright config에서만 동작하고 PR CI에는 포함되지 않는다.
- 수용 전제: 실제 DXF 최소 3종과 CAD 공식 면적/좌표/INSERT·OCS 기준값을 확보하고 사용 장비/Node/브라우저/GPU·1k/10k/100k 성능 목표 및 결과를 Owner가 확인할 것. Synthetic CI CPU 결과는 이 검증을 대체하지 않는다.
- P4 보안: Owner가 IdP와 RBAC/Scope 정책을 승인하기 전 서버 외곽선 CRUD·Migration은 미배포. 운영 배포 전 DB/원본/S3 백업, Migration dry run 및 복원 증거 필수.


## Issue #31 v0.28.2 — 실도면/정밀 외곽선 검증 운영 절차

1. v0.28.1 GHCR 게시 Run `38894507390`은 성공했지만 Webpack `polygon-clipping` named-export 경고가 있었으므로 정밀 외곽선의 Production 정상 작동은 보장되지 않는다. v0.28.2 PR CI에서 실제 PRECISE Worker JSON E2E와 오류 발생 시 Next build hard-fail을 확인한 뒤 업데이트한다.
2. 폐쇄망 승인된 사용자 PC에서만 `cd src && npm ci && npm run audit:outline -- --file /private/sample.dxf` 실행. 최대 100MiB UTF-8 ASCII DXF 원본을 **읽기만** 한다. JSON stdout은 SHA, 지원 Entity/Handle/경고 분류, CPU parse/query p50/p95, heap/RSS를 표시하지만 원본 내용·레이어 이름·경로는 출력하지 않는다. 승인된 내부 위치에만 결과 보존.
3. CI synthetic 1k: `npm run test:outline-benchmark -- --quick`; 선택적 CPU 1k/10k/100k: `npm run test:outline-benchmark`. 실제 고객 CAD 화면/Worker/GPU/메모리/작업자 입력 응답과 별개다.
4. P0/P5 현장 수용은 승인된 도면 3종 이상, BLOCK/INSERT/OCS 및 CAD WCS 기준값, 버전 SHA 고정, 1k/10k/100k 현장 반복 측정, 클릭/범위 선택·Renderer/GPU·Worker/Memory 및 p50/p95 지표가 필요하다. P4 Server 영속 CRUD는 Owner 인증/역할/사업장·Version Scope/감사 정책 승인 전 미지원.


## 0.26.0 — migration job / standalone 운영 절차

**운영 적용 전** 동일 시점 SQLite DB, local CAD 원본, S3 객체의 백업 및 복원 가능성을 검증한다. migration 중 구 앱이 동시에 DB를 쓰지 않도록 한다. 실제 운영 migration과 GHCR 게시 확인은 PR 구현 범위 밖이다.

**신규 설치:** 권장 실행은 `bash src/scripts/compose.sh .env build` → `bash src/scripts/compose.sh .env up -d`. 이 helper는 `.env`를 shell에서 실행하지 않고 `GHCR_IMAGE`/`GHCR_MIGRATION_IMAGE` 두 값만 읽어 image pair를 정규화한 뒤 Compose로 전달한다. `bash src/scripts/compose.sh .env ps -a`, `logs migrate app`, `/api/health` 200 확인. migrate 컨테이너는 성공 후 종료됨이 정상이다. `GHCR_IMAGE`가 이미 태그를 포함하면 기존 raw Docker Compose 명령과 호환된다.

**GHCR 업그레이드:** `.env`에 `GHCR_IMAGE=ghcr.io/planner77/layoutmanager:0.26.0`을 설정하면 `:0.26.0-migrate`가 선택된다. **태그 없는** `GHCR_IMAGE=ghcr.io/planner77/layoutmanager`를 helper로 실행하면 app은 `:latest`, migration은 `:latest-migrate`가 되며, **raw Docker Compose를 직접 쓸 경우에는 `GHCR_MIGRATION_IMAGE`를 반드시 명시**한다. registry host의 포트는 이미지 태그로 혼동하지 않는다. Digest-pinned app은 `GHCR_MIGRATION_IMAGE`도 명시해야 하며, 동일 릴리스의 두 digest가 일치하는 source revision에서 만들어졌는지 확인한다.

- 배포 준비 확인: `bash src/scripts/compose.sh .env --print-images`(두 이미지 참조만 표시) 및 `bash src/scripts/compose.sh .env config`로 확인한다. 이미지 변수를 포함한 `.env` 전체나 Secret 값은 출력하지 않는다.
- 버전별 pair가 GHCR에 모두 존재하는지 `docker buildx imagetools inspect`로 검사한다. Workflow는 `build-<SHA>-app/migrate` 후보 digest를 먼저 게시·검증하고, 두 빌드가 모두 성공한 다음에만 버전/최신 별칭을 승격한다. **GHCR에서는 두 공개 태그를 단일 트랜잭션으로 갱신할 수 없으므로** 자동 배포의 `latest` 의존을 피하고 앱·마이그레이터를 동일한 명시적 버전 또는 각각 검증한 digest로 고정한다.

1. 운영 쓰기 중단, DB/CAD/S3 일관 백업 및 기존 이미지·Compose 기록.
2. `bash src/scripts/compose.sh .env pull app migrate`
3. `bash src/scripts/compose.sh .env stop app`
4. `bash src/scripts/compose.sh .env up --no-build --force-recreate migrate` → **exit 0인지 확인**. 실패 시 앱 기동 금지, `logs --tail 200 migrate` 확인.
5. `bash src/scripts/compose.sh .env up -d --no-build app`
6. `/api/health` 200, 기존 도면/Current/비밀번호/원본/한글 및 WASM·S3 회귀 확인.

**복구:** schema가 비호환이면 변경된 DB에 과거 앱을 직접 연결하지 말고 원본·DB·S3 같은 시점 백업과 당시 Compose/이미지를 함께 복원한다. `docker compose down -v` 사용 금지. `docker buildx imagetools inspect`의 GHCR digest는 출시 후 검증; PR CI의 `docker save | gzip`는 OCI 전송 바이트와 다른 지표이다. 상세 `Issue28.md`.


현재 소스 기준 버전은 0.26.0이다. 0.25.0 절차는 해당 시점의 DB 변경 기록이다. 아래 과거 버전별 문구는 당시 운영 기록으로 읽는다.

## 0.25.0 기준정보 migration 운영 절차

운영 적용은 쓰기를 중지한 뒤 같은 시점의 SQLite DB, local CAD, 모든 S3 object를 함께 백업한다. 복제 DB에서 `npm --prefix src run db:deploy`를 dry run하고 migration 전후 Location/Version 행 수, Location UUID/current/nextVersion/timestamps, Version UUID/filename/drawingName/description/password hash/size/SHA-256/storage locator/registeredAt/timestamps를 비교한다. `PRAGMA foreign_key_check`, Current 소속, 부모별 이름 중복, 사업부별 미분류 Product 수를 확인하고 원본 bytes의 SHA-256을 DB 값과 표본 대조한다.

검증 후 새 이미지로 migration하고 readiness, 기준정보 조회, 기존 목록·상세·Viewer·원본 다운로드, 신규 ID chain 업로드를 smoke test한다. 실패하면 새 앱을 중지하고 DB와 원본의 같은 시점 백업을 복구한 뒤 이전 이미지를 시작한다. 0.25 schema는 legacy 문자열 열을 제거하므로 이전 이미지를 migration된 DB에 직접 연결하는 rollback은 금지한다.

**현재 소스 0.19.1, 도면 이름 선택 입력· 업로드 크기 사전 검증·삭제 비밀번호·폐쇄망 업로드 진단·Docker 배포·host IP 접속·S3 호환 저장소 및 DWG 계측 지원.** 실제 게시·배포 버전은 TestReport의 해당 실행 기록을 확인한다. install/generate/deploy/dev/build/start/typecheck/lint/test/db:check/test:e2e가 동작한다. 초기 설치는 npm ci → db:generate → db:deploy 순서이다. 서버는 `0.0.0.0`으로 수신하며 기본 검증 주소는 `127.0.0.1:3100`이다.

Playwright 기본 설치는 `cd src` 후 `npx playwright install chromium`이다. 이미 설치된 Chromium을 사용할 때는 `PLAYWRIGHT_CHROMIUM_EXECUTABLE`에 실행 파일 경로를 설정한다. E2E는 기본 3101 포트와 독립 `/tmp/cad-e2e-*` DB/Storage를 사용하며, 포트 충돌 시 `CAD_E2E_PORT=3111`처럼 바꿀 수 있다. 이 임시 데이터는 운영 데이터와 분리되며 Git에 포함되지 않는다.

## 현재 확인한 환경

2026-09-07: Node.js v22.14.0, npm 11.10.0, Git 2.43.0이 존재한다. 이 사실이 선택할 Next.js/Prisma 버전과의 호환성 통과를 의미하지 않는다. 초기화 시 engine/peer 조건과 Build/DB smoke로 확인한다. Browser 및 native SQLite driver 빌드 도구 필요 여부도 그때 기록한다.

프로젝트는 Linux/WSL 등 영속 local disk가 있는 Node 환경을 기본으로 계획한다. 네트워크는 최초 package 설치·승인된 GitHub 연결에 필요하다. 폰트/WASM/worker는 로컬 자산으로 제공하는 방향이며 CDN 필수 의존을 만들지 않는다. Viewer 실행에는 WebGL/WASM Browser가 필요하다.

## 설정 파일과 변수

기존 Root `.env`는 그대로 보존하고 `.env.example`은 변수명/설명만 유지한다. 기존 파일 위에 template을 복사하지 않는다. 새 checkout에 `.env`가 없을 때만 example로 만들고 로컬 편집기에서 값을 입력한다. `.env` 전체를 화면에 출력하거나 shell `source`로 무조건 실행하지 않는다.

| 변수 | 용도 | 초기 상태 / 기본안 |
| --- | --- | --- |
| remote_repo_url | 사용자가 지정한 GitHub remote URL | 기존 값 존재, credential 없는 HTTPS URL 확인; 값 문서화 안 함 |
| remote_repo_token | GitHub 인증 | 기존 값 존재; Git 전용, 앱 전달 금지 |
| DATABASE_URL | SQLite file URL | 현재 미정의; Unit 0B에서 절대 file URL로 검증 |
| CAD_STORAGE_PATH | CAD 저장소 | 현재 미정의; 절대 local directory, public 밖 |
| MAX_UPLOAD_SIZE_MB | 파일 크기 제한 | 현재 미정의; 100 MiB 제안, 1 MiB=1,048,576 bytes |

DB 기본 위치는 `<WORK_FOLDER>/data/db/cad.sqlite`, CAD는 `<WORK_FOLDER>/data/cad`로 계획한다. 빈 앱 설정은 launcher가 repo root 기준으로 이 기본값을 계산하며 cwd에 의존하지 않는다. `DATABASE_URL`을 직접 설정할 때는 절대 `file:/.../cad.sqlite` 형태를 사용한다. 앱 설정의 우선순위는 명시적 프로세스 환경값→root .env allowlist→기본값이다. 잘못된 경로/숫자는 시작 시 값 전체를 출력하지 않고 변수명과 이유만 안내한다.

앱 launcher는 src/scripts에 구현하고 dev/build/start/Prisma/test가 공유한다. `.env`를 데이터로 parse한 뒤 세 앱 키만 전달하고 inherited Git 인증 키도 제거한다. Next의 기본 env discovery에 root .env 로딩을 맡기지 않는다. 어떤 Secret도 NEXT_PUBLIC_* 또는 next.config env에 넣지 않는다. [Next.js 공식 환경변수 문서](https://nextjs.org/docs/app/guides/environment-variables)

## 설치·DB·실행 명령

다음 명령은 src/package.json에 구현되어 있으며 Root에서 실행한다. 최초 셋업 및 실행 순서는 [README](../README.md)를 참조한다.

| 목적 | 명령 | 검증 Unit |
| --- | --- | --- |
| Lock 기준 의존성 설치 | `npm --prefix src ci` | 0B |
| Prisma Client 생성 | `npm --prefix src run db:generate` | 0B/1 |
| 개발 Migration 작성/적용 | `npm --prefix src run db:migrate` | 1 |
| 검토된 Migration 배포·최초 DB 초기화 | `npm --prefix src run db:deploy` | 1 |
| 개발 실행 | `npm --prefix src run dev` | 0B |
| Production Build | `npm --prefix src run build` | 0B 및 각 Unit |
| Production 실행 | `npm --prefix src run start` | 0B 및 통합 |
| Type Check | `npm --prefix src run typecheck` | 0B |
| Lint | `npm --prefix src run lint` | 0B |
| 자동 테스트 | `npm --prefix src test` | 0B 이후 관련 Unit |
| E2E | `npm --prefix src run test:e2e` | 4/9 |

dev/start는 기본 `0.0.0.0:3000`에서 수신하며 로컬 접속 주소는 `http://127.0.0.1:3000`, 다른 장치 접속은 접근 가능한 서버 IP를 사용한다. Next App Router와 local filesystem API를 사용하는 Node 서버이므로 정적 export만으로 실행하지 않는다. 원본 파일/DB를 src/public 또는 Build 디렉터리에 두지 않는다. 앱 실행 가능 시 현재 버전은 src/package.json에서 확인하고 README/ChangeLog와 대조한다.

## GitHub 연결·Commit·Push

원격 이름은 기존 `origin`, local branch는 `main`이다. 초기 읽기 연결에서 remote HEAD/branch가 없었다. 당시 인증 정보 존재·HTTPS URL 정합성·git ls-remote 성공을 확인했으며 write 권한은 미검증이었다. 이후 Commit/Push 확인 결과는 [TestReport](TestReport.md)를 기준으로 한다. public repo 읽기 성공만으로 token의 모든 권한을 검증했다고 주장하지 않는다.

Git 실행 전 `.env`를 비출력 parser로 읽고 remote URL을 메모리에서 비교한다. URL에 Credential이 포함됐으면 raw `git remote -v`를 출력하지 않는다. 현재 remote가 일치하므로 재설정할 필요가 없다. 새 checkout의 remote가 없을 때만 `.env` URL을 검증하여 설정하며, 다른 저장소가 연결되어 있으면 임의로 덮어쓰지 않는다.

인증은 token을 URL/명령행/문서에 넣지 않고 일시적인 GIT_ASKPASS 또는 안전한 credential helper를 사용한다. 이번 연결 확인은 임시 askpass가 프로세스 환경에서 token을 읽었고 임시 helper에는 Secret을 기록하지 않았다. shell tracing/GIT_TRACE를 켜지 않는다. Git author name/email은 인증 token과 별개이다. 2026-09-07 사용자가 제공한 작성자 정보를 이 저장소의 local config에 설정했다. 전역 설정은 변경하지 않았으며 실제 값은 문서에 복사하지 않는다.

Commit/Push 절차:

1. 안전하게 remote/branch/status/log를 확인하고 필요 시 fetch한다. 기존 remote history가 생겼으면 비교하고 무조건 pull/force push하지 않는다.
2. 작업 요약, 관련 테스트/문서/README/Database/Architecture/ChangeLog 검토.
3. `git diff --check`, 전체 intended diff 및 staged diff 확인. 새 파일은 untracked 상태에서도 내용을 검토한다.
4. `git check-ignore`와 후보 파일 scan으로 `.env`, token, credential URL, Runtime DB, CAD 원본, 임시/build 파일이 없는지 확인한다. Secret scan은 발견한 값/행을 출력하지 않고 count/category만 보고한다.
5. 정확한 파일만 stage, Conventional Commit, 필요 시 지정 origin의 현재 branch에 push한다. 최초 push 전 원격 변경을 다시 확인한다.
6. Commit ID와 Push 성공/실패, remote와 HEAD 일치 여부를 안전한 결과로 기록한다. 미검증 권한을 OK로 미리 쓰지 않는다.

인증 실패는 변수 존재→URL 형태→helper 방식→token scope/계정 접근 권한 순으로 확인한다. 값은 출력하지 않고 network/DNS, authentication/permission, branch protection 등 범주로만 안내한다. 자동 승인 검토나 sandbox 제약으로 차단되면 해당 action과 이유를 그대로 설명한다.

## 도면 이름 — 0.19.0

등록 화면의 도면 이름은 선택 입력이다. 비우면 `[사업부][사업장][동][층]_V번호`를 사용하고 입력하면 해당 이름을 우선한다. 버전 번호는 실제 등록 시 확정된다. 원본 파일명 검색과 원본 다운로드는 그대로 유지한다. 등록 후 이름 편집은 제공하지 않는다.

0.18.0에서 올릴 때에는 앱 쓰기 중지와 DB/원본 백업 후 `db:deploy`로 새 nullable 이름 Column을 추가한다. 기존 행은 NULL이며 조회 시 기본 이름이 표시된다. 새 Column 이외의 기존 metadata·Current·순번·비밀번호 hash와 원본을 비교하고 health를 확인한다. Docker 시작 절차도 같은 migration 명령을 실행한다. 실제 적용 결과는 TestReport U-ISSUE6-20260911을 따른다.

## 데이터 백업·복구 계획

### Unit DELETE 업그레이드 — 0.17.0 도입 / 0.17.1 보완

- 신규 등록은 삭제용 비밀번호가 필수다. 비밀번호를 아는 사용자는 선택 Version을 삭제할 수 있으며 열람·원본 다운로드에는 기존 정책이 유지된다. 기존 도면 비밀번호는 사용자 요청대로 최초 적용 시 `1234`로 초기화한다. 신규 등록에 이 값을 자동 입력하지 않는다.
- 실제 적용 순서: 운영 쓰기 중지→SQLite와 local/S3 원본의 일관된 백업→0.17.1의 `db:deploy`(migration+기존 NULL hash backfill)→NULL hash 0/기존 수·Current·locator 검증→앱 재시작/health·등록 페이지 확인. 기존 도면의 1234 검증은 읽기 전용 hash 검증으로 하고 사용자 도면을 시험 삭제하지 않는다. build만으로 운영 DB를 변경하지 않는다.
- backfill 실패 시 서비스 재개를 중단하고 같은 명령으로 남은 NULL 행만 재개한다. 이미 설정된 hash를 일괄 재설정하지 않는다. hash 자체를 로그/보고서에 출력하지 않고 처리 건수·성공 여부만 남긴다. 새 schema 적용 후 구버전 앱만 되돌리면 신규 등록 필수 입력과 정합성이 맞지 않으므로 호환 코드 또는 일관된 백업 복구를 검토한다.
- 삭제는 선택 Version만 대상이며 Current이면 NULL로 해제한다. 마지막 Version 삭제 후 Location은 보존한다. 성공 200은 원본 정리도 완료됐다는 뜻이고 202는 화면상 삭제 완료·원본 정리 대기이다. 원본 정리 실패는 DB의 승인된 job으로 남는다. `npm --prefix src run storage:cleanup`은 이 job만 재시도하며 다른 원본/orphan을 자동 삭제하지 않는다. 미처리 job 또는 오류가 있으면 종료 코드1이며 경로를 출력하지 않는 오류 코드로 확인한다. 실행 결과는 TestReport를 기준으로 한다.
- 비밀번호 오입력 제한 429는 남은 대기 시간 후 재시도하며 기본값/우회 비밀번호를 사용하지 않는다. 통신·COMMIT 결과 불확실은 먼저 목록에서 상태를 확인한다. 비밀번호·hash를 문의 로그나 진단 파일에 복사하지 않는다. 외부 백업·S3 versioning의 과거 원본 영구 삭제는 별도 보관 정책의 영역이다.

- 안전한 초기 방식은 앱 쓰기 중지 후 SQLite connection을 닫고 DB와 CAD directory를 함께 백업하는 것이다. WAL 사용 시 DB 한 파일만 임의 복사하지 않는다. 온라인 백업은 SQLite backup 방식 검증 후 제공한다.
- 복구는 별도 임시 경로에서 DB foreign_key_check, 파일 존재/hash, Location/Current 일치를 확인한 후 전환한다. 기존 데이터를 승인 없이 덮어쓰거나 초기화하지 않는다.
- 임시/최종 경로의 파일과 DB 참조를 대조해 orphan을 식별한다. 자동 삭제하지 않고 실행 중 upload가 아닌지·DB commit 여부·유예기간을 확인한 뒤 정리 대상으로 제시한다.
- missing content는 404와 관리용 로그로 알리고, 기존 Current/Version을 자동 삭제하거나 다른 파일로 대체하지 않는다.
- 데이터 reset/삭제/파괴적 migration은 기본 운영 명령에 포함하지 않는다.

## 장애 대응 초안

업로드 실패 화면의 **오류 상세 보기**에서 발생 시각·앱 버전·오류 코드·HTTP 상태·서버 요청 ID와 조치 안내를 확인한다. **진단 정보 복사**가 HTTP/권한 정책으로 실패하면 표시된 전체 내용을 직접 선택하거나 **진단 JSON 저장**을 사용한다. HTML·빈 응답·연결 실패와 성공 응답 해석 실패는 원문을 공개하지 않고 안전한 범주로 표시한다. 결과가 `확인 필요`이면 자동 재업로드하지 말고 목록에서 같은 도면의 등록 여부를 먼저 확인한다.

서버 로그는 업로드 요청마다 한 줄 JSON이며 `requestId`, `stage`, `outcome`, `elapsedMs`, `backend`로 수신·저장·DB 등록·정리 결과를 연결한다. 화면의 서버 요청 ID가 있으면 다음처럼 검색한다. 앱에 도달하지 않은 프록시/연결 오류는 서버 요청 ID가 없으므로 발생 시각과 프록시 로그를 대조한다. 로그에는 도면 파일명·설명·원본 locator·SQL·인증정보를 기록하지 않는다.

```bash
docker compose --env-file .env -f src/docker-compose.yml logs --since 30m --timestamps --no-color app > upload-error.log 2>&1
rg '화면에 표시된-requestId' upload-error.log
```

Compose의 app 서비스는 Docker `local` logging driver와 `max-size=10m`, `max-file=5`를 사용한다. 컨테이너 로그는 순환되고 컨테이너 제거와 함께 사라질 수 있으므로 교체·제거 전에 필요한 시간 범위를 별도 파일로 수집한다. 진단 파일과 서버 로그도 운영 정보로 취급해 접근을 제한하고 검토 후 보관 정책에 따라 폐기한다.

직접 링크 복사는 `navigator.clipboard.writeText`를 우선 사용한다. HTTP 환경, 권한 거부, 브라우저 정책 등으로 Clipboard API가 없거나 실패하면 읽기 전용 URL 입력과 동일 URL의 `도면 열기` 링크를 표시한다. 링크 도달성은 서버가 실행 중이고 사용자가 접근 가능한 동일 origin일 때만 보장된다. `localhost`/`127.0.0.1`은 링크를 여는 장치 자체를 가리키며, 사설 IP는 같은 네트워크/VPN·수신 listener·방화벽 조건이 필요하다. 공개 토큰이나 저장소 locator를 URL에 넣지 않는다.

| 증상 | 먼저 확인할 사항 | 처리 원칙 |
| --- | --- | --- |
| 앱 시작/DB 연결 실패 | 앱 변수명, 절대 경로, directory 쓰기 권한, driver version | 값 전체를 log에 출력하지 않음 |
| Upload 초과/저장 실패 | 설정 MiB 한도, 실제 received bytes, 디스크 여유·권한 | 서버 검증, transaction rollback/파일 정리 상태 확인 |
| DB locked | 실행 프로세스 수, 긴 쓰기 transaction, retry/timeout | 무제한 재시도·DB 삭제 금지 |
| Current 불일치 | pointer/소속 FK/connection foreign_keys, 캐시 | DB 사실 기준으로 진단; 임의 여러 flag 수정 금지 |
| 파일 없음 | Version 존재, 안전한 storage key, 파일 백업 | arbitrary path 요청을 허용하지 않음 |
| WASM 로딩 오류 | 동종 origin asset, MIME/URL, bundler 배포 파일, browser | 초기화 오류를 Parse 실패와 구분 |
| 도면 일부 누락/한글 오류 | Entity 지원, encoding/font, hash/기준 화면 | partial 결과와 parser/renderer 원인을 분리 기록 |
| memory 증가/느린 전환 | 반복 횟수, Worker/geometry/RAF/listener/Blob, cache 조건 | 측정 방법 명시, 오류 재현 후 Adapter 수정 |

## 세션 재개

AGENTS→README→안전한 Git 상태→package/version→ChangeLog→TestReport→해당 문서를 읽고 마지막 완료/미완료 Unit, 승인 상태, 실패 테스트, uncommitted 변경, remote 동기화, 다음 작업을 파악한다. 승인 계획 내이면 반복 전체 승인 없이 진행한다. 현재는 **문서 단계, 구현 계획 확인 대기**이다.

## 2026-09-07 실행 순서 변경

사용자가 계획 실행을 승인했다. DXF 두 Viewer와 공통 관리 기능·계측·회귀를 먼저 구현하고, libredwg-web은 그 다음 MINOR 버전으로 진행한다. DWG 선행 실험은 DXF 구현의 조건에서 제외한다. 최신 단계/승인 상태는 Decisions의 ADR-011과 TestPlan을 따른다. 기존 미실행 기록은 당시 상태이며 실제 완료 후 갱신한다.

## 목록 미표시 점검 및 Unit 3 사용법

GitHub #1 원인은 DB 저장 실패가 아니라 홈의 목록 조회 미구현이었다. 수정 버전에서 `/`는 실제 DB 목록이며 `/cad/upload` 등록 후 목록으로 돌아오면 새 행이 보인다. 도면 파일명/버전 정보 링크로 `/cad/locations/{locationId}`에 접근하고 이전 버전을 Current로 지정할 수 있다.

검색 조건은 URL query로 유지된다. 결과가 없으면 초기화로 전체 목록을 확인한다. 상세 의미와 API query는 Architecture를 참조한다. Viewer는 후속 단계로 아직 표시하지 않는다.

코드 갱신 후 `npm --prefix src run build`를 실행하고 기존 Node 서버를 정상 종료한 뒤 `npm --prefix src run start -- --port 3100`으로 재시작한다. DB/file 삭제나 DB reset은 필요 없다. 실행 환경의 DATABASE_URL/CAD_STORAGE_PATH가 등록 당시와 동일한지 확인한다. `/api/cad-files`의 total과 목록을 비교하되 사용자 파일명/원본을 공개 로그에 기록하지 않는다.

회귀 검증: `npm --prefix src test`, Build 후 `npm --prefix src run test:e2e`. 설치된 별도 Chromium이 필요하면 PLAYWRIGHT_CHROMIUM_EXECUTABLE에 절대 실행 경로를 지정한다. 테스트는 운영 DB를 사용하지 않는다.

## DXF Viewer 사용 및 장애 확인

DXF 등록 후 목록 또는 Location 상세의 **도면 보기**를 선택한다. 확대/축소, 마우스 드래그 이동, 휠 zoom, 화면 맞춤과 다시 불러오기를 제공한다. DWG는 원본/버전 관리만 지원한다.

WebGL 사용 가능한 데스크톱 Browser가 필요하다. 초기화 실패는 하드웨어 가속/브라우저 설정을 확인한다. 파싱 실패는 손상·미지원 DXF 또는 Worker 자산 요청 실패를 확인한다. 새 build의 `.next` 전체 자산을 함께 적용하고 서버를 재시작해야 한다. 파싱 Worker는 120초 timeout이며 대형 파일의 적합성은 미검증이다. 빈 도면과 오류를 성공 렌더링으로 혼동하지 않는다.

글꼴 미제공으로 TEXT/한글이 누락될 수 있다. 비교 평가 때 실제 CAD 원본과 대조하고 TestReport에 부분 지원을 기록한다. Console의 upstream parse 오류에는 도면 일부 정보가 들어갈 수 있으므로 공개 로그로 복사하지 않는다.

## Unit 5 — 글꼴 및 Viewer 선택

- DXF 도면 보기에서 `three-dxf-viewer로 열기` / `dxf-viewer로 열기`로 동일 Version을 연다. 현재는 전체 페이지 탐색이다. three Viewer에는 Layer 체크박스가 있다.
- 글꼴 원본: [Google Fonts Nanum Gothic](https://github.com/google/fonts/tree/main/ofl/nanumgothic), 다운로드 2026-09-08. 원본 `NanumGothic-Regular.ttf` 2,054,744 bytes, SHA-256 `76f45ef4a6bcff344c837c95a7dcc26e017e38b5846d5ae0cdcb5b86be2e2d31`. 원본 변경 없이 `src/public/fonts`에 보관하고 같은 폴더의 OFL.txt를 함께 배포한다.
- `scripts/fonts.mjs`가 고정 Three 0.171 TTFLoader로 `CadKorean.typeface.json`을 생성한다. 파생 typeface의 family/name은 CAD Korean으로 변경하고 원본 저작권/라이선스 정보는 유지한다. JSON은 약 25.8 MB로 TTF보다 크며 초기 전송·메모리 비용이 있다. gzip 및 실제 네트워크 성능 평가는 후속 Unit이다.
- build/dev 명령이 생성한다. Production 배포에는 `.next`와 public/fonts(생성 JSON 포함)가 모두 필요하다. `.env`나 사용자 CAD를 글꼴 폴더에 넣지 않는다. 다른 font로 교체할 때는 재배포 조건·한글 glyph·두 Viewer 포맷을 확인하고 scripts/Adapter URL/테스트를 함께 갱신한다.
- 한글 TEXT의 기본 글꼴 표시와 CAD 원본의 font/SHX/MTEXT 서식 재현은 별도이다. CP949 등 인코딩 문제는 font 제공만으로 해결되지 않는다. 현재 ASCII 구조/UTF-8 DXF를 기본 검증하며 binary DXF는 지원 평가 밖이다.

## Unit 6 — DXF 전환 사용법

도면 보기 상단의 dxf-viewer / three-dxf-viewer 버튼으로 같은 Version을 새로고침 없이 전환한다. 선택된 버튼은 비활성 표시이며 URL renderer query가 현재 선택을 반영한다. 재접속 시 해당 query를 초기 선택으로 사용한다. 브라우저 뒤로가기 이력을 매 전환마다 추가하지 않는다.

전환하면 카메라/Layer 선택은 초기화된다. 같은 화면에서의 원본 다운로드는 재사용하며 **다시 불러오기**는 원본을 다시 받는다. 읽기 실패 후 재시도할 수 있다. DWG는 이 선택 UI를 제공하지 않는다.

이전 Unit 5 절의 전체 페이지 링크 설명은 당시 동작이다. 현재 동작은 본 절을 기준으로 한다. 통합 검증 시 등록 데이터·메타데이터는 그대로 유지하고 generated test fixture를 사용한다.

## Unit 8A — 측정 및 재현

- 도면 하단 측정 상세와 JSON 저장을 이용한다. sourceWait는 실제 network fetch만이 아니라 공유 Promise 대기/메모리 반환을 포함한다. renderer 전환 시 새 기록, 명시적 다시 불러오기는 miss로 다시 측정한다.
- Root에서 Build 후 `npm --prefix src run test:benchmark` 실행. Chromium 설치/PLAYWRIGHT_CHROMIUM_EXECUTABLE은 기존 E2E와 같다. 같은 3101 테스트 포트를 쓰므로 E2E/benchmark를 동시에 실행하지 않는다. 운영 DB는 사용하지 않는다.
- 매 benchmark 시작 때 benchmark-results가 새 실행용으로 정리된다. 보존할 JSONL은 실행 전 별도로 복사한다. 결과는 각 도면·Viewer마다 새 Browser context(cold), 다른 Viewer 경유 후 같은 renderer로 복귀한 warm(memory source 재사용) 각 5회이다. warm에는 Browser/module/font cache도 영향을 준다.
- 100/10,000/100,000 LINE 반복 생성은 Entity 수를 통제하기 위한 합성 부하이다. 실도면 텍스트/블록/치수/HATCH 조합과 같지 않다. actual byte 수로 크기를 분류하고 브라우저·장비·GPU·동시 부하와 함께 해석한다. 단일 종합 점수로 기술 우열을 단정하지 않는다.
- Console/pageerror는 benchmark가 별도 수집한다. 앱의 모든 Console을 전역 가로채거나 사용자 CAD 내용을 수집하지 않는다. 앱 JSON의 error는 일반화된 오류이다.

## DXF 릴리스 회귀 검증 — Unit 9A

- 루트에서 `npm --prefix src run typecheck`, `npm --prefix src run lint`, `npm --prefix src test`, `npm --prefix src run build` 후 `npm --prefix src run test:e2e`를 실행한다. Browser 경로 설정은 기존 E2E 절차를 따른다.
- E2E 서버는 3101과 실행별 임시 DB/Storage를 사용한다. 기존 3100 사용자 데이터에 테스트 CAD를 등록하지 않는다. `workflow.spec.ts`는 UI 등록부터 두 Viewer까지 검증하며 `switch.spec.ts`는 20회 전환 자원 수를 확인한다.
- 0.8.0 Unit 9A는 테스트/문서만 변경하므로 앱/Schema/설치 의존성은 동일하다. U8A 성능 측정값을 참조한다. 새로운 환경의 재측정 시에는 별도 benchmark 명령을 사용한다.
- 기능 자동화 통과와 실도면 업무 적합성 승인은 구분한다. 전체 Entity 충실도 및 DWG는 후속 시험이다.

## DWG 최소 기술 실험 — Unit 7A

1. 고정 lock으로 설치 후 build/dev를 실행하면 `public/libredwg/{dist,wasm}`가 자동 생성된다. Production 배포에는 `.next`뿐 아니라 생성된 public 자산도 포함한다. 런타임 외부 CDN은 사용하지 않는다.
2. `/lab/dwg` 접속 후 로컬 DWG를 선택한다. 20 MiB 이하, 평면 LINE만 표시하는 실험이다. 서버 업로드/DB 등록은 수행하지 않는다. 기존 등록 DWG의 Viewer는 7B에서 연결한다.
3. `npm --prefix src run prepare:dwg-samples`는 공식 저장소 고정 커밋의 AutoCAD 2000 Line.dwg/circle.dwg를 SHA-256 확인 후 Git 제외 node_modules/.cache/cad-dwg-samples에 저장한다. 시험 샘플 원본을 Git에 추가하지 않는다.
4. Build 후 기존 Chromium 실행 파일 환경변수를 지정하고 `npm --prefix src run test:dwg`를 실행한다. 기존 `test:e2e`와 동일 임시 DB/3101을 사용하므로 두 browser suite를 동시에 실행하지 않는다. DXF 회귀는 별도로 `test:e2e`.
5. WASM 초기화 실패 시 `/libredwg/dist/libredwg-web.js`, `/libredwg/wasm/libredwg-web.js`, `/libredwg/wasm/libredwg-web.wasm`의 HTTP 200/MIME 및 생성 여부를 확인한다. 패키지 변경 시 자산 재생성/Build/서버 재시작과 DWG 시험이 필요하다.
6. npm 배포본은 GPL-3.0 표기이며 source는 Architecture 링크를 참조한다. wrapper/glue/wasm 파일을 임의 수정하지 않는다. 패키지의 README/package metadata도 생성 자산에 함께 보존한다.

성능 메모리 한계: INITIAL_MEMORY=1GB 빌드 옵션의 배포본이다. Worker를 종료해 인스턴스 생명주기를 분리하지만 저메모리 장비나 업무 대형 파일의 적합성은 별도 실측 대상이다. parse/free 실험 성공과 전체 renderer fidelity를 혼동하지 않는다.

## 등록 DWG Viewer — Unit 7B

- 일반 파일 등록에서 DWG와 메타데이터를 저장한 뒤 목록/Location에서 **도면 보기**를 선택한다. Current 관리와 원본 다운로드는 기존 규칙을 따른다. Viewer는 libredwg-web만 사용한다. `/lab/dwg`는 독립 실험으로 유지한다.
- 등록 상한(MAX_UPLOAD_SIZE_MB)과 Viewer 처리 한도는 구분한다. 현재 DWG Viewer는 20 MiB 이하의 평면 LINE만 지원하며 더 큰 원본은 저장 설정에 따라 등록할 수 있어도 표시 시 제한 안내가 나온다. 미지원 Entity는 제외 건수로 표시한다.
- 확대/축소/마우스 Pan/Fit/Resize를 사용할 수 있다. 재시도는 원본을 다시 받아 Worker를 재생성한다. WASM 404는 7A의 static asset 준비·배포 절차를 확인하고, 원본 404는 DB/Storage 복구 절차를 따른다. 원본 파일을 임의로 수정하지 않는다.
- `test:dwg`는 독립 실험과 등록 DWG UI 흐름·오류·취소를 함께 실행한다. 먼저 `prepare:dwg-samples`로 고정 공식 샘플을 준비한다. `test:e2e`는 DXF와 DWG 잘못된 입력의 공통 회귀를 실행한다. 같은 3101 테스트 서버를 사용하므로 두 suite를 직렬로 실행한다.
- 공통 JSON의 partial은 표시 제외 Entity가 있다는 의미이며 reasons.coverage를 함께 확인한다. LINE 표시 성공도 스타일/전체 Entity 정확성 보증은 아니다.

단일 Workspace의 Production 서버를 갱신할 때는 기존 start 프로세스를 중지한 후 build하고 새 프로세스로 시작한다. 실행 중인 서버와 동일 `.next`에 build하면 이전 모듈과 새 모듈이 섞일 수 있다. U7B 재시작 시 이전 프로세스의 webpack-runtime 오류를 확인했고 새 0.10.0 프로세스에서 홈/등록/WASM 정상 응답을 확인했다. 무중단 전환이 필요하면 별도 build 디렉터리/배포 절차를 먼저 설계한다.

## S3 호환 저장소 설정 — SeaweedFS 등

기본값은 local이다. S3 전환은 기존 CAD 파일을 이동하지 않고 이후 업로드의 저장 위치만 바꾼다. SQLite와 업로드 임시 파일은 계속 local disk를 사용하므로 DATABASE_URL/CAD_STORAGE_PATH를 유지한다. 기존 local 원본의 조회를 위해 CAD_STORAGE_PATH를 바꾸거나 삭제하지 않는다.

1. 관리자가 S3 호환 endpoint와 private bucket을 준비하고 앱 계정에 해당 bucket의 PutObject/GetObject/DeleteObject 권한을 부여한다. 앱은 버킷을 생성하거나 다른 bucket을 정리하지 않는다. rollback 보상 삭제 때문에 DeleteObject 권한이 필요하다.
2. Root `.env`에 아래 변수들을 설정한다. 기존 Git 변수는 보존하며 Secret은 출력/커밋하지 않는다. `.env.example`은 변수명과 빈 credential만 제공한다.

| 변수 | 설정 / 기본값 |
| --- | --- |
| CAD_STORAGE_BACKEND | local(default) 또는 s3 |
| CAD_S3_ENDPOINT | HTTP(S) origin. SeaweedFS S3 gateway 예: `http://127.0.0.1:8333`; 경로·query·URL 내 credential 금지 |
| CAD_S3_BUCKET | 미리 생성한 bucket 이름 |
| CAD_S3_REGION | us-east-1(default), 서버가 요구하는 region |
| CAD_S3_ACCESS_KEY_ID / CAD_S3_SECRET_ACCESS_KEY | 서버 전용 인증정보 |
| CAD_S3_SESSION_TOKEN | 임시 자격증명 사용 시 선택 |
| CAD_S3_FORCE_PATH_STYLE | true(default), SeaweedFS path-style 주소 |
| CAD_S3_TIMEOUT_MS | 60000(default), 1000–300000ms |

3. 기존 start 프로세스를 중지하고 `npm --prefix src run build` 후 start로 적용한다. 설정만 바꿀 때도 프로세스 재시작이 필요하다. 일반 등록→목록→Viewer를 그대로 사용하며 브라우저에 S3 주소/키를 입력하지 않는다.
4. 기존 S3 행이 있으면 local 모드로 돌아가더라도 S3 조회에 필요한 endpoint/credentials를 유지한다. 새 bucket 설정은 새 업로드에만 적용되며 이전 bucket 조회 권한도 필요하다.
5. 한 endpoint만 지원한다. endpoint 교체는 데이터 이전이 아니다. 원본 object와 DB locator를 일관되게 이전하는 별도 계획 없이 설정만 변경하지 않는다. 자동 local↔S3 이동은 제공하지 않는다.

### 장애·백업

- NoSuchKey: 원본 404. 인증/연결/버킷 문제: 안전한 503. 원본 API가 프록시하므로 S3 CORS 또는 브라우저 credentials는 필요 없다.
- PUT 불확실: 같은 `requestId`의 `storage_publish` 실패와 정제된 cause/status를 확인하고 현재 bucket의 신규 `cad/` key를 운영 도구로 대조한다. 업로드 성공 여부가 불명확한데 원본을 무조건 삭제하지 않는다.
- DB 실패 후 보상 삭제: DB에 해당 locator가 없다는 확인 후 새 object만 제거한다. 같은 `requestId`의 `compensation` warning이면 안전한 `recoveryId`를 사용해 DB와 bucket listing을 운영자가 비교한다. 삭제 전 진행 중 업로드가 없는지 확인하고 보존 기간/백업을 고려한다. 자동 orphan sweeping은 없다.
- 백업은 SQLite DB+local CAD 원본+각 S3 bucket object를 한 시점의 일관된 집합으로 보존한다. DB 파일만 백업해도 S3 원본이 복구되는 것은 아니다.
- 확인된 호환 제품은 SeaweedFS 4.45이다. 다른 S3 제품은 아래 시험/조건부 PUT·streaming GET·DeleteObject를 먼저 검증한다. 조건부 PUT을 지원하지 않는 제품에 overwrite 허용 fallback은 하지 않는다.

### 격리 자동 검증

- `npm --prefix src run test:s3`: Docker 임시 SeaweedFS/랜덤 인증/전용 임시 bucket에서 저장소 통합 시험. 기존 SeaweedFS 서비스/사용자 bucket을 사용하지 않는다.
- Production Build 후 Chromium 경로를 지정하고 `npm --prefix src run test:s3:e2e`: 별도 임시 SeaweedFS를 사용하는 전체 웹 E2E.
- 고정 이미지: `chrislusf/seaweedfs@sha256:fc9f76fa993ad69966ffeb2f65d0318fcae39c6f8e20cf68ef7b3a5cb97769e5`(4.45). 최초 실행은 이미지 다운로드가 필요할 수 있다.
- 테스트 런처가 random loopback port·임시 credential 파일(0600)을 사용하고 종료 시 해당 컨테이너·설정 파일을 제거한다. 기본 test:e2e/test:dwg는 local backend를 명시해 실제 S3로 시험 데이터가 쓰이지 않도록 한다.
- 웹 시험들은 3101을 사용하므로 직렬 실행한다. 컨테이너 종료 전에 중단되었다면 cad-s3-test-* 중 해당 실행에서 생성한 컨테이너만 확인해 정리한다.

## Docker 설치·게시 운영

Root에서 `docker compose --env-file .env -f src/docker-compose.yml build` 후 `up -d`를 실행한다. README의 Docker/pull 절차를 사용한다. `.env` 전체를 container env_file로 주입하지 않고 Compose environment의 앱 변수만 전달한다. `GHCR_IMAGE`는 image 주소, `CAD_HOST_PORT`는 host port이며 기존 Git 변수는 Git tooling에만 남는다. `docker compose config`는 실제 credential이 치환될 수 있으므로 설정 확인에는 `config --quiet`를 사용한다.

- 이름: project `cad-layout-viewer`, service `app`, container `cad-layout-viewer-app`, volume `cad-layout-viewer-data`, network `cad-layout-viewer-network`, port `http`. 같은 이름의 기존 자원을 임의 삭제하지 않는다.
- 데이터: volume `/data/db/cad.sqlite`, `/data/cad`. host `data/`는 자동 이전하지 않는다. container 교체는 volume을 보존하며 `down -v`는 사용자가 데이터 삭제를 승인한 경우에만 사용한다. 백업 전 앱 쓰기를 중지하고 DB/원본을 일관되게 보존한다.
- 바인딩: npm dev/start 및 Docker는 기본 `0.0.0.0`; 로컬 한정 실행은 `-- --hostname 127.0.0.1`로 override할 수 있다. 다른 장치에는 localhost 링크 대신 접근 가능한 서버 IP/호스트명으로 앱을 방문해 링크를 복사한다. 실제 방화벽/라우터 설정은 자동 변경하지 않는다.
- health: migration 후 앱/DB 조회 성공200 또는 안전한503. 실패 시 logs의 안전한 오류 범주와 volume 쓰기 권한, port충돌, DB migration 상태를 확인한다. endpoint는 S3 연결/모든 CAD 검증을 대신하지 않는다.
- GHCR: build 실행자가 OCI `org.opencontainers.image.source`, `revision`, `version` label을 실제 지정 저장소/commit/버전으로 전달해 image를 source와 연결한다. 저장소 URL을 Dockerfile에 하드코딩하지 않는다. 검증한 버전 tag를 publish하고 digest를 기록한다. private image pull은 package read 권한이 필요하며 visibility를 임의 공개로 바꾸지 않는다. image upload credential을 build arg나 image layer에 전달하지 않는다. Token값을 CLI에 직접 쓰지 않는다.
- 배포 범위: Linux native SQLite와 단일 app instance를 먼저 검증한다. 여러 replica, 자동 TLS/인증/공개 인터넷 운영, 기존 데이터 migration은 별도 요구 없이는 추가하지 않는다.

공식 근거: [GitHub Container Registry 인증·push/pull](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry), [Compose service/port/container 설정](https://docs.docker.com/reference/compose-file/services/), [Compose project name](https://docs.docker.com/reference/compose-file/version-and-name/). 실제 설치/실행 결과와 공식 지원 설명은 TestReport에서 구분한다.

## #225 RP workflow context 재검증

Runner 경로는 job.env에서 runner context로 계산하지 않고, 초기 step에서 RUNNER_TEMP의 절대 경로를 검사해 GITHUB_ENV에 전달한다. 초기화 실패/미실행 시 always cleanup·allowlist·artifact upload는 실행하지 않는다. PyYAML/Bash parse 외에 actionlint1.7.12의 Actions context 검증을 수행한다(공식 archive SHA-256 `8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8`). optional analyzer 설치 여부와 실제 실행 범위는 TestReport를 따른다. 이는 local workflow 준비이며 실제 dispatch/OIDC PASS가 아니다.

## #225 CP control proof 코드 전용 경계 (2026-11-06)

`src/tests/oci/cp-control-proof.py`는 기본 `plan`에서 HTTP 요청을 만들지 않는다. 별도 Owner 검토·승인된 exact packet이 있은 뒤에만 Root가 Main 전용 `.github/workflows/control-proof.yml`의 Owner-sender dispatch를 요청한다. `execute` 입력이나 packet hash 자체는 승인 증거가 아니다. 워크플로는 built-in `GITHUB_TOKEN`의 `contents:write`/`actions:read`만 사용하고 packet에 열거된 전용 `issue225-control-*` ref·verb·body만 시도한다. capability의 branch/tag별 create→update→delete receipt와 같은 source/packet/credential 경로가 없는 denial은 실행 전 차단한다. 응답은 관측값으로만 남기며, 별도 `--verify-observations` 읽기 전용 실행이 rule suite의 정확 ref/SHA/actor/시각/실패 규칙과 Actions run/attempt, capability 완료가 denial보다 앞섰는지를 확인해야 `DENIED_BY_POLICY`로 기록한다. Actions case 시각은 완료된 정확 run의 시작·갱신 시간에 30초 허용 오차로 결합하며 벗어나면 PENDING이다. rule suite/actor/API readback 미확인은 PENDING이다. 현재 실제 dispatch·정책 적용·ref 쓰기·Owner 승인은 **NOT RUN**이며 계획과 합성 테스트를 실제 보호 증거로 취급하지 않는다.

# #287 운영자 안내 — 배포 전 Worker 안전 확인

**2026-12-20 · 구현 전 가이드/예정 동작.** 현재 0.64.4 정식 게시와 0.64.3 마지막 로컬 운영 기록은 [Operation](Operation.md), [#286 증거](IssueEvidence/286.md) 기준이다. #287 구현 및 수용 전에는 개선된 상태·필드·차단이 제공된다고 가정하지 않는다. 현재 CLI는 Worker가 정지해도 FOREIGN으로 차단할 수 있으므로 우회/컨테이너 삭제하지 말고 기존 안전한 운영 Runbook 및 Owner 판단을 따른다.

## 1. 운영 작업별 안전 조건

| 작업 | 확인 및 조치 |
| --- | --- |
| 최초 설치 | 새 고유한 빈 volume, 승인 이미지와 source, .env 수동 설정. 자동 생성 flags 기본 false; App과 Migrator 정상 완료 뒤 별도 승인된 Worker 활성화만 |
| 동일 릴리스 재시작 | 기존 volume과 정확 digest/source/설정 유지, status→plan --operation start→별도 approve; App health만으로 Worker 정상 선언 금지 |
| 업그레이드 | 운영 쓰기 중단, Job 정리, 실제 단일 Worker 및 모든 writer 확인/정지, #283 복구점 및 새 격리 volume 복원 확인, target 세 역할의 승인 digest/source 확인, 새 plan→명시 승인. 이관 후 App/Worker 정지 유지, 별도 start 승인 |
| 복원 필요 | HOLD 유지·쓰기 중지, 실패 원본을 보존하고 #283 / #209에 따라 신규 빈 격리 볼륨 복원; 기존 데이터에 덮어쓰지 않음 |

## 2. 운영 준비 체크리스트

- [ ] 현재 설치 및 목표 릴리스 각각의 App/Migrator/CPU Worker 이미지 role/version/source/원격 digest와 실제 local image ID 매핑을 정확히 확인. 비활성/미지원 Worker 없는 이전 설치는 그 사실을 기록. 최신 main SHA와 정식 이미지 source SHA는 다를 수 있다. 운영 `latest` 금지.
- [ ] private .env의 GHCR_IMAGE, GHCR_MIGRATION_IMAGE, GHCR_CPU_WORKER_IMAGE(활성 시), G7_RELEASE_SOURCE_COMMIT, CAD_DATA_VOLUME_NAME, CAD_HOST_PORT, G7_RUNTIME_ORIGIN, 두 SCENE flags 확인. 동일 설치에 기존 volume 보존, 실제 운영 .env를 Git에 올리지 않음.
- [ ] App/Worker flags 및 browser Origin 일치, profile scene-cpu-worker는 승인된 단일 Worker에만 적용. Worker network none/HTTP 없음 유지. 실제 로컬 호스트 18300은 해당 PC 기록이며 다른 운영 호스트에 복사하지 않는다.
- [ ] 잘못된 프로필/누락/실행 중 Worker/타 프로젝트 연결/duplicate/기존 이미지와 target 혼합/알 수 없는 writer면 STOP. 작업 시간 독점, 처리 중 Job 확인, 승인된 정확 컨테이너만 운영자가 별도로 중지. 임의로 `down -v`, 강제 삭제, profile을 끄기만 해 writer 없는 것으로 간주 금지.

## 3. 기본 CLI 조회 예시 (현재/향후 공통 진입점)

아래는 저장소 루트에서의 **조회** 명령이다. private .env 경로로 바꾼다. 전체 config/inspect에는 비밀이 포함될 수 있으므로 공개 이슈·로그로 복사하지 않는다.
```bash
python3 src/scripts/g7-deploy.py .env status --json
python3 src/scripts/g7-deploy.py .env plan --json
```
실행은 운영 승인, #283 복구점, 모든 writer 상태 확인 및 해당 planId의 실제 검토 후에만 기존 `execute --approve-plan`을 사용한다. 업그레이드 후 별도 `plan --operation start`와 새 planId의 `start --approve-plan`이 필요하다. #287은 Worker 자동 시작 명령을 추가하지 않는다. 승인된 운영 Worker 활성화/재기동은 별도 검증된 Runbook에 따라 exact profile/service/image와 잠금/복구 상태 확인 후 수행하며 임의로 자동 실행하지 않는다. #288의 오프라인 묶음 사용은 구현 이후 별도 지침.

## 4. 예상 Worker 상태별 조치 (#287 구현 후 이름 최종 확인)

| 상태 | 의미 및 조치 |
| --- | --- |
| DISABLED | 자동 생성 미사용, Worker 강제 기동하지 않음 |
| MISSING | 활성 설정이지만 실제 Worker 없음. 설정·profile·승인 출고 근거 확인; 자동 생성 정상 아님 |
| STOPPED | 확인된 Worker 정지. 업그레이드 writer0 확인의 일부이지 전체 host writer 부재 증명은 아님 |
| RUNNING | 실제 컨테이너 실행 중, App/Worker 별개. 이관 전 운영자 중지와 재조회 |
| STALE_STOPPED | 검증된 이전 릴리스의 정지 Worker. 새 target이 검증되기 전 시작 금지 |
| CONFIG_MISMATCH / BLOCKED / WRITER_RUNNING | 변경 중지, 식별/권한/마운트/이미지/replica/출고 기록 대조, 재계획 |
| RESTORE_REQUIRED | HOLD 유지, 새 볼륨 격리 복원 |
| NOT_VERIFIED | Health/tick/업무 상태가 확인되지 않음. 운영 장애 확정 금지 |

Status/plan JSON의 state/decision, blockers, nextAction과 role/Worker 상태 요약을 읽는다. 재조회 후 planId가 바뀌면 기존 승인 사용 금지. 임의 재시도, Worker 추가 기동, .env 자동 수정, 운영 DB 덮어쓰기 없음. #291의 실제 tick 및 장애 진단은 후속 기능이며 #287은 구조 및 writer 식별까지만 보증한다.

## 5. 적용 후 확인

정확 App image/health, Worker 활성 설정과 실제 상태를 독립 확인하고 login/Site 권한/대표 도면 원본·Scene/Job 결과 및 데이터 무결성을 확인한다. 새 쓰기 후 실패하면 양쪽 데이터를 보존하고 Owner 복구 결정을 받는다. 실제 운영·현장 수용과 GHCR 갱신은 별도 승인. 관련 [#211 기존 CLI 계약](Issue211.md), [#283 복구](Issue283.md), [#282 출고](Issue282.md), [#287 상세 설계](Issue287.md).

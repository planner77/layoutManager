## 호스트 도구 v1 · #288 · 2026-12-21

동일 출고의 세 OCI 이미지와 호스트 자료를 검증하는 [폐쇄망 반입 명령](Issue288Operator.md)을 추가했다. 파일 확인·대상 점검·승인 반입·부분 상태 재조회와 G7 계획을 분리하고 #286의 경로별 선택을 확장했다. 앱·운영·출고 버전은 0.64.5를 유지한다. [시험 근거](IssueEvidence/288.md)

## 0.64.5 · #287 호스트 배포 수정 · 2026-12-21

호스트 배포 수정과 Worker 안전 검사를 포함한 정식 패치다. 세 역할을 GHCR에 게시하고 App latest와 로컬 운영을 0.64.5로 전환했다. DB 스키마를 유지하고 0.64.4에서 COMPATIBLE 한 단계를 추가했다. [출고와 로컬 전환 근거](IssueEvidence/287.md)를 확인한다.

## 미출고 · #287 호스트 CLI 수정 · 2026-12-20

- G7 CLI가 정지한 CPU Worker와 외부 Writer를 구분한다. 실제 연결과 세 역할의 이미지·재시작 정보를 승인에 포함하고 helper에서도 App 중지 전에 재검사한다. [운영자 절차](Issue287Operator.md)
- 호스트 스크립트·시험·운영 설정만 변경했다. 앱 소스 버전 0.64.4, 기존 schema 및 registry 경로를 유지한다. 이미지 게시 및 운영 전환은 별도 승인 사항이다.

## 0.64.4 — #286 검증 증거 보완 · 2026-12-20

- 정식 이미지 3개를 게시하고 App latest를 0.64.4로 이동했다. 로컬 운영은 0.64.3을 유지한다.
- 0.64.3에서 스키마 변경 없이 한 단계로 업그레이드한다. [출고 및 운영 상태](IssueEvidence/286.md)를 소스 버전과 구분한다.

- 검증 계약 시험과 Vitest 설정도 R3로 분류한다. 실행 중 변경 범위가 바뀌거나 지정 파일의 통과 기록이 없으면 차단한다. 출고 사전 검사는 최초 SHA를 `--base`로 받아 실행·검사별 로그와 재계산한 입력을 대조한다. 비공개 검증 영수증은 실행 폴더의 원본 해시와 일치해야 한다. [사용법](Issue286.md) · [결과](IssueEvidence/286.md)

## 0.64.3 — #286 후속 출고 · 2026-12-20

- 세 역할 이미지를 정식 게시하고 8300 운영에 digest로 적용했다. App latest를 이 버전으로 이동하고 후속 출고 시 해당 digest를 검증한다.

- 검증 도구 개선을 포함하는 별도 패치 버전이다. G7 0.64.2에서 같은 스키마로 전방 호환된다. [출고 정책](Issue282.md)과 [실행 결과](IssueEvidence/286.md)를 구분한다.

## 개발 도구 · #286 · 앱 버전 유지

- Viewer·Scene·G7 변경 위험과 UI 필수 시험을 독립적으로 선택한다. 검증기 단독 변경은 두 계약을 검사하고 출고 시 필수 순서와 근거 변조도 거부한다. [사용 방법](Issue286.md) · [검증 기록](IssueEvidence/286.md)

## 0.64.2 — #218 자동 Scene 안내와 인수 검증

- 원본 등록이 완료된 DXF가 CPU Worker의 변환 범위를 벗어나면 자동 Scene 생성 범위 안내를 표시한다.
- 0.64.1의 G7 스키마와 데이터 계약으로 전방 호환 경로를 등록했다. [수용 기준](Issue218.md#issue-218-종료-준비--2026-11-29)
- App·Migrator·CPU Worker를 GHCR에 게시하고 digest로 8300 운영에 반영했다. [검증 및 전환 기록](IssueEvidence/218.md#2026-11-29--ghcr-정식-게시와-8300-운영-전환)

## 0.64.1 — 복잡한 DXF의 Browser READY Scene 저장

- 운영 표본의 전체 결과를 측정해 Scene payload 52MiB, 누적 scalar 800만 개를 적용했다. 원본 DXF 업로드 한도는 기존 설정을 사용한다.
- 검증된 파선의 정점 거리 속성을 CUSTOM_DTO v2에 저장하고 복원한다. 원본 대조는 검증된 기존 방식으로 수행한다.
- G7 동일 스키마의 0.64.0 → 0.64.1 전방 호환 경로를 등록했다. [용량·복구 경계](Issue212.md#0641--운영-도면의-browser-ready-용량-보완)

## 0.64.0 — #206 저장 Scene 원본 색상 대조

- Browser READY Scene에서 원본 DXF 색상 대조를 명시적으로 실행할 수 있다. 과거 흰색으로 저장된 검정 재질은 밝은 배경에서 화면 표시를 보정한다.
- 기존 0.63.1 Tree 스키마와 호환된다. [적용 조건과 검증](Issues215-206.md#206-저장-scene의-명시-원본-대조)

## 0.63.1 — #206 배경색 입력과 터치 닫기

- 8자리 HEX 붙여넣기를 비롯한 잘못된 색상 입력은 현재 색을 유지하고 오류를 표시한다.
- 모바일에서 대화상자 바깥을 탭하면 대화상자만 닫힌다.
- 0.63.0에서 동일 스키마로 호환된다. [검증과 수용 상태](IssueEvidence/206.md)

## 0.63.0 — Issue #201 GHCR 3-role publication (2026-11-28)

- Added: DXF Version 소유 폴더와 외곽선·최상위 구역의 분류를 단일 Viewer 트리에서 탐색·검색·정렬·표시/숨김·초점 이동한다. 하위 구역은 기존 부모 관계 아래에 표시하고 임시 외곽선은 미분류 세션 객체로 유지한다.
- Database/API: TreeFolder·TreeMembership·TreeAudit sidecar, parent/scope/CAS/삭제 제약 및 append-only 감사, 새 0.62→0.63 additive migration과 fresh baseline을 등록했다. 기존 0.61/0.62의 DDL·history는 수정하지 않는다.
- Security/UI: 현재 actor·Version·SHA의 권한 거절을 Tree/Outline/Zone 보호 뷰에 함께 반영하고 명시 재시도 전 자동 재조회는 차단한다. 패널과 텍스트 검색의 pointer 우선순위, 닫기/키보드 동작을 보완했다. Worker 승인 스키마는 검토된 고정 값으로 제한한다.
- Dependency security (2026-11-15): Next/eslint-config-next16.4.6 및 transitive sharp0.35.5를 고정했다. React/Prisma/CAD와 앱0.63.0은 유지하며 audit Next/sharp 항목 제거와 잔여18경고를 구분한다. 새 의존성 static/full1151/build 및 선택Browser5+10 검증, 무해한 image 거절·다운로드 framing/SHA 회귀를 추가했다. 당시 독립 QA와 새 SHA 출고는 후속 단계였으며, 원 실패와 후속 결과는 실행 증거에 남겼다.
- Tree 편집은 폼 또는 삭제 확인을 연 시점의 revision을 사용한다. 접힌 트리에서 검색을 시작하면 일치 행과 조상 경로가 표시된다.
- 정확 source `652db4eaf849c48017c9d3fe317c8aa0a28e1461`에서 독립 QA와 release 25/25를 통과했다. Owner 승인 뒤 GHCR Candidate와 정식 App, Migrator, CPU Worker를 게시하고 원격 OCI graph와 digest pull을 검증했다. 출고·복구·실패 이력은 [IssueEvidence/201](IssueEvidence/201.md#2026-11-28--실제-owner-승인과-0630-게시)에 있다. 운영 배포는 별도 단계로 남는다.


## 0.62.0 — GHCR 3-role publication (2026-11-15)

- 이미지 source `41bd54d41fb56ceaaa1ebd4874052dc602b6287c`, plan SHA256 `da93023ac1297a600a3702a16c66ad9c4548786b6aaab16f6c7b04751fa7318d`의 App/Migrator/CPU Worker final 태그를 실제 게시하고 raw digest readback을 확인했다. 기존0.61.0 세 역할과 `latest`는 불변이다. candidate 수용과 최종 영수증·journal·runtime cache completion marker의 실제 근거는 [Issue282 증거](IssueEvidence/282.md#u282-publish-20261115--actual-0620-ghcr-publication)에 둔다.
- 다섯 원격 GET 완전 바이트 증거의 재사용을 표시하고 final 전체9역할·HEAD30회·새 작은 blob243개를 별도 관측했다. 과거 403/EOF HALT의 원인은 미확정이며 성공으로 덮지 않는다. 운영 배포 attempt1은 Root가 07:52:32 UTC에 시작했으나 `COMPOSE_WORKER_SECURITY` 사전 조건 HALT로 종료됐다. 백업·중지·제거·업그레이드0이었다. 좁은 Compose 메모리/허가 볼륨 표현 보완과 독립 QA·실제 읽기 전용 사전 검사 후 새 attempt2는 Root/Manager의 완료 마커·운영 상태·업무/CAD 보존 검증을 통과했다. 독립 실제 배포 QA가 완료 마커·journal·업무 보존 근거를 수용했다(비공개 QA SHA256 `e5dcd5a8912f6d65fecde05b8f53e77f1ba9baa1dbb5806ef04bd1dee3280a4b`). 이전 attempt1 HALT는 보존한다. Git tag·Issue 종료는 대기한다. 문서 commit은 이미지 source와 별개다.

## 0.62.0 구현·게시 전 검증 이력 — #215/#206 (2026-11-12)

- 2026-11-15 출고 도구 보완: 사용자의 명시적인 한국어 GHCR 게시·Docker 배포 지시 원문을 승인 기록에 그대로 보존해 인식한다. 부정·질문·무관한 부분 문자열은 거부하며 정확 source/plan/세 digest/ref 검증을 유지한다. 앱·Schema와 미게시 버전0.62.0은 유지한다. 새 소스의 전체 검증·이미지·실제 게시/배포 결과는 후속 실제 증거로 판정한다.
- 전역·Viewer 메뉴에 공통 서버 재조회 기반 로그인 상태를 표시하고 계정 변경·복귀·경로 진입 때 갱신한다. 비활성 탭 heartbeat는 추가하지 않았다.
- Three DXF Canvas에 브라우저 공통 RGB 배경색 선택·저장/복원 UI를 추가했다. Manager가 지원 Adapter에만 전달하며 원본 Scene/export의 색상은 보존한다. 저장된 과거 Scene의 흰색이 원래 검정이었는지는 추정하지 않는다.
- Greenfield0.61.1→0.62.0 동일 Schema 호환 edge 및 package/lock을 선언했다. Final local high-risk run `issue-215-20261112T041239-8277e5bf5269` passed 21/21, stale=false; exact source/result and limitations are in [TestReport U-ISSUES-215-206-20261112](TestReport.md#u-issues-215-206-20261112) and IssueEvidence. Feature commit `0261044a444bc1cf51e85f3e0be1be190fee33ae` was pushed to Main. The docs-only follow-up is recorded separately from this source commit; actual Git history is authoritative. GHCR publication, production deployment, and issue closure were not performed.
- #282 pre-commit clone compatibility gate repair: actual 0.61.0→0.62.0 plan had two valid `COMPATIBLE` steps; repair allows 1–32 exact compatible edges and preserves strict plan checks. Focused tests, release-local suite, typecheck, lint and build pass. Prior 0755 final-evidence write failure remains unsealed; the prior e4ad 23/23 run does not establish actual clone compatibility. Fresh exact-source clone/full release are pending Root; no GHCR write or Issue closure.
- #282 TC-MASTER-005 test-only locator repair: the duplicate was one hidden streamed SSR node outside Main plus one visible paragraph inside Main. Main-scoped exact selectors and ambiguity regressions pass the targeted migration E2E; the original c83 full-release failure remains recorded, and fresh full release is pending Root.

- 2026-11-13 후속: source `bbfe033`의 새 전체 release23/23·새 archive3-role build·실제 봉인0.61.0→0.62.0 후보 호환성 및 cleanup PASS. 앞선 pending/실패는 당시 이력으로 보존하며 새 실행 정본은 [Issue282 증거](IssueEvidence/282.md#u282-rerun-20261113--fresh-0620-full-release-validation)다. 앱/Schema/버전 변경 없이 결과만 기록했다. GHCR게시·운영배포·Issue종료는 미실행이다.

## 0.61.1 — 로컬 Issue Lifecycle·수동 GHCR 출고 (2026-11-11)

- #281 영향 기반 로컬 검증 CLI·append-only 실패 원장, #283 암호화 복구점/격리 복원, #282 source-bound 수동3-role OCI 출고를 연결했다. source `a53921a180d77861b232fb98aa6989b678aca8ac`의 exact3-role build·실제 backup/candidate 호환·release23/23·Owner GO·candidate/final raw digest readback/pull smoke 및 baseline 불변을 실증했다.
- Actions repo/15workflows disabled·Main PR/check 제거·force/delete/Tag 보호 유지 후 비강제 Main push를 확인했다. 새 Git v*tag/latest 이동·운영 배포는 수행하지 않았다. 기존 사용자 변경/운영0.61.0 Worker·데이터를 보존했다.
- 실제 tmpfs cleanup·native auth clock·공유 blob path 실패와 보완/재시험은 FailureLedger/IssueEvidence/282에 보존했다. 실제 사용자 auth·외부DR/host writer·READY 자료 한계는 남아 있다. 아래 Unreleased는 출고 전 작성 이력이며 실제 수용은 이 항목과 IssueEvidence/282를 따른다.

## Unreleased — Issue #282 실제 출고 실패 보완 (2026-11-11)

- 실제 최초 candidate에서 공유 layer의 role별 private path와 bound path가 충돌한 문제를 보완했다. canonical 경로와 허가된 개별 descriptor/bytes를 모두 검증하고 기존 transport guard를 유지한다. inherited Pending은 sanitized HALT로 처리한다.
- 원래 승인/partial journal과 config blob1개 업로드는 보존한다. candidate/final 태그는 부재이며 기존0.61.0/latest는 불변이다. 새 source/digest 검증·Owner GO 후에만 다시 게시한다.

## Unreleased — Issue #282 수동 출고 도구 (2026-11-11)

- 로컬3-role build/OCI 검증·현재 source의 로컬 시험/복구/후보 호환성·Owner 대화 승인 기록·durable publish journal·read-only reconcile 경로를 추가한다. 구현/QA/실제 게시의 상태는 IssueEvidence/282를 따른다.
- 새 정책은 PR/Actions0이며 Main 설정 전환과 비강제 push, 실제 GHCR3digest 출고는 각각 실제 readback 후 판정한다. 업무 Schema 및 앱0.61.1을 유지한다.

## Unreleased — Issue #283 복구 준비 (2026-11-11)

- 백업·암호화·일관 캡처·격리 복원 및 release baseline 준비를 구현했다. 합성 Docker/관련 독립 회귀는 통과했으며 실제 운영0.61.0의 암호화 capture·새 격리 복원·App/Worker probe·설정 roundtrip도 통과했다. 요구/AC는 Issue283, 실제 실행은 IssueEvidence/283·TestReport를 따른다.
- 실제 운영 복구점·복원·외부 장애 도메인 보관은 각 시험 후 별도로 판정하며 미실행을 성공으로 표시하지 않는다. 앱0.61.1/Schema 유지.

## Unreleased — Issue #281 로컬 검증·실패 증거 (2026-11-11)

- 로컬 `docs`, `standard`, `high-risk`, `release` 검증 프로파일과 변경 영향·필수 미실행 중단, Issue별 append-only MD/JSON 증거 및 회귀 조회를 추가했다.
- #279 PR 0회·Actions 0회 정책이 과거 PR/CI 지침보다 우선한다. Main 보호 설정 전환 및 #282 GHCR/#283 복구 검증은 별도이며 실제 결과는 IssueEvidence/281 및 TestReport를 따른다.
- 앱 기능·Schema·게시 버전 변경 없음; package `0.61.1` 유지.

## 2026-11-09 — #273 RF-01 durable checkpoints and RF-04 strict AC closure (implementation, CI unverified)

- Reuse existing exact RF01/02 GitHub PR/Main verification and RF03 Candidate/Promotion live proof without weakening #229 HOLD. Add hash-linked GitHub Issue comment checkpoints, Owner-approved single-write/one-run/nonce/previous digest, read-only PLAN and explicit manual resume policy.
- Add RF04 actual signed Candidate original ZIP/Sigstore/OCI, two separate Owner-protected release runs, Promotion operation receipt and final 3-role GHCR+old0.61.0/latest readback; owner-reviewed all-AC issue body check and third protected Issue Close approval. Persist CLOSE_INTENT before one Issue PATCH/readback; unknown result never reissued.
- Required PR CI Scope gains negative synthetic coverage. No real 0.61.1 publish/Issue close or operations change from authoring; exact new HEAD CI pending.

---

## #273 / PR #277 — RF-03 version-generic protected Candidate + Promotion integrated implementation (2026-11-09)

- **Baseline verified:** [PR CI #734 / run42535216277](https://github.com/planner77/layoutManager/actions/runs/42535216277) SUCCESS on exact previous HEAD `df9a7de8b6b86930516fc5aa3c61ddec7713455d`, 8 applicable jobs SUCCESS, #218 P1-A2 scoped SKIP, unresolved review threads0 and Draft/open/mergeable. This success is old-source proof only.
- **One-batch implementation:** after the previous Candidate GET-only GitHub/ZIP/OCI/Sigstore checks, add separate Owner-only protected `release-finalizer-rf03-candidate.yml` and `release-finalizer-rf03-promote.yml` with distinct genuine `workflow_dispatch` Runs, attempt1-only jobs, independent required environment approvals, shared `issue225-candidate-publish` concurrency group, fail-closed Main source/version/tree/review/CI/package/legacy-writer guard and exact packet SHA256/nonce. Both default to `plan` and require explicit `publish`; **no automatic publication from PR/Main CI**.
- **Reuse by isolation:** `rf03_candidate_policy.py`, `rf03_candidate_publish.py`, `rf03_verified_negative.py`, `rf03_rp_provenance.py`, `rf03_promotion_policy.py`, `rf03_registry_promotion.py` and `rf03_release_promote.py` are RF-03 scoped variants of #225 protected contracts. Exact version is derived at runtime from the checked `src/package.json` on the trusted Main; `rf03_exact_release.exact_tags` requires version **greater than 0.61.0**. Immutable actual final tags are `:X`, `:X-migrate`, `:X-cpu-worker` without `latest`/v aliases. All existing #225 v0.61.0 scripts/workflows/GHCR images/receipts remain unchanged, including #229 `HOLD_MAIN/G7_RELEASE_HOLD_TAG_BLOCKED`.
- **Candidate:** retained old-proven source-archive → three-role build, RR1+RR2/RR3 local upgrade and cleanup, bounded GHCR candidate-prefix-only publisher, OIDC-signed four subjects with pinned gh positive/negative verification and sanitized 4-file immutable artifact. New candidate version input must exactly equal its approved packet and checked source package version, old 0.61.0 source/tag cannot be published by RF-03.
- **Promotion:** authentic new-candidate run/Artifact/Owner review metadata, independently verify the **original** GitHub Artifact ZIP via fixed API GET→one-hop approved HTTPS CDN with no credential forwarding or HTTP retry, downloaded file hashes+signed Candidate subjects+actual GHCR config/manifest/platform/source, and a new separate Owner protected approval before exact three immutable version tags. Promotion retains one durable attempt journal, no silent retry, no automatic delete/overwrite/rollback/alias/latest update. Live three-role historical **0.61.0 tags** and previously observed `latest` digest must match Owner-approved `rollbackBaseline` before, immediately before PUT, and after the exact promotion; partial/unknown mismatch stops instead of claiming success. The historical 0.61.0 CPU Worker digest is required in the baseline packet.
- **Proof boundary:** the new code/CI is not a real protected Owner review or GHCR release. Main code integration, fresh Candidate and Promotion manual dispatches/Owner environment reviews, GitHub Artifact and Sigstore verification, exact final GHCR three digest readback, rollback evidence and an external-writer inventory are independent preconditions. Draft PR #277, Issue #273 OPEN, #229 HOLD, old 0.61.0 tags/latest, production App/Worker/DB/CAD/Volume/.env/backups unmodified. RF-01 durable nonce/checkpoints and RF-04 all-AC Issue closing remain separate; **never issue GO-RELEASE or close Issue on a green PR CI**.
- **Batch CI policy:** all RF-03 code, regression tests, AGENTS/design/operations/ledger changes are committed once to PR #277; final exact-HEAD required PR CI runs once from `synchronize`. Prior #734 does not validate the new source. Further PR CI only if exact HEAD fails or changes; avoid `ready_for_review` until all independent gates are complete.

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

## 2026-11-09 — #273 PR #277 RF-03 live Github evidence audit candidate

- [PR CI #717/run42518993315](https://github.com/planner77/layoutManager/actions/runs/42518993315), previous exact HEAD `da5c8782fc04008c94bcb41f676fe58b640c6ce3`, applied8 SUCCESS / scoped SKIP.
- Added GET-only real GitHub run/attempt/job, independent Owner environment approval-history, environment admin bypass strict, artifact/source metadata and code tree/version/current Main checks, bounded paths+no redirects, manual read-only workflow, mock negative regression tests and PR Scope. New HEAD CI not yet verified.
- No Sigstore cryptography, authenticated OCI digest/Registry publication, GHCR release approval, Issue close or existing 0.61.0 publisher modification. Keep #229 HOLD and prod data immutable.

---

## 2026-11-09 — #273 PR #277 RF-03 handoff evidence contract

- 기존 PR CI #716 exact HEAD `d068d637c90c3b1b995ec6e2595760531503d5e3` SUCCESS 확인 (8 적용 Job/A2 scoped SKIP).
- RF03 generic Candidate/Promotion handoff closed packet 검증 모듈, two-run/job/approval-proof separation, 3role manifest/config/platform/digest and old immutable baseline, no approval claims, fail closed. Negative unittest + required Scope step. Source 변경 후 CI 미확인.
- Writer/Owner protected approval/Sigstore OIDC/OCI verification은 기존 0.61.0 pin을 그대로 보존한 후속 RF-03 작업이며 actual GHCR/Tag/Issue Close 불변.

---

## 2026-11-09 — Issue #273 RF-02 Main + RF-03 read-only release version plan

- PR #276 final exact SHA PR CI 42513847448 PASS, squash Main `bd03e6fb601c02e5d2f74dd2d97f0c850b3b695f` tree `5c58b4369d74b4cad5694f6df46eadaf6d662990` parent `9635b153`; Main CI 42515467033 read-only HOLD SUCCESS.
- GitHub issue #273 조기 CLOSED 감지·RF-03/04 AC 미완료 근거로 OPEN 복구, 원인은 아직 미확정.
- RF-03의 source-bound read-only exact version/three-role GHCR tag plan, legacy0.61.0 immutable 거부, Main ref/CI/Owner source negative tests, owner PLAN workflow 추가. 실제 0.61.1 publisher 코드와 두 보호 환경 승인/서명/이미지 게시/Issue Close는 미구현·미실행. #229 HOLD 그대로.

---

## 2026-11-09 — #273 RF-02 PR276 P1 review fixes

- GitHub REST protected merge token Contents write 및 GITHUB_TOKEN push event workflow-suppression 확인. Integrate job에만 contents/pulls/actions write 부여; exact merge SHA/packet bound main-hold workflow_dispatch를 추가하고 Main workflow run-name/독립 readback 성공 Gate 구현.
- Read-only PLAN/Readback와 #229 HOLD, 기존 Candidate/Promotion Owner protected approvals, GHCR/Tag/Issue Close 비변경. New exact HEAD hosted CI 이전 NOT VERIFIED.

---

## 2026-11-08 — #273 RF-01 Main verified, RF-02 protected integration candidate

- [PR #274](https://github.com/planner77/layoutManager/pull/274) CI42487447127 SUCCESS, squash Main `9635b153a9c28f365b2485abb5d76d32f5be62ac` + Main HOLD CI42489515024 SUCCESS.
- 신규 RF-02 Owner workflow `plan/integrate/readback`와 exact Ruleset/PR/CI/Review/Head/Base 검증, protected squash API, merge/Main readback, no-auto-retry, Fake API negative regressions·PR Scope 연결. 신규 HEAD CI 완료 전 NOT VERIFIED.
- RF-03 GHCR/Owner approval, RF-04 Issue closure, RF-01 durable nonce/checkpoint 추가 필요. #229 HOLD 유지; 운영/기존 Registry 불변.

---

## 2026-11-08 — #273 Release Finalizer RF-01 packet/CI identity hardening

- PR274 기존 HEAD CI42481792421 성공 확인. 이후 read-only plan의 exact target, scoped AC/Owner Intent, 최대24h 유효시간, PR/Main run과 필수 Job attempt1 검증 및 workflow Owner/repo identity 제약 강화. 신규 HEAD CI는 미확인. RF02/03/04 실제 병합·GHCR·Issue 종료는 미구현, #229 HOLD 보호 유지.

---

## 2026-11-08 — #273 Release Finalizer RF-01 사전 계획 기능

- GitHub issue #273 등록. SHA256-binding 요청 packet, 정확 PR CI/Source tree/Squash/Main read-only HOLD 증거 판정, API GET-only PLAN Workflow와 선행 Python 회귀 테스트 추가.
- 기존 #229 Main/Tag GHCR HOLD, 0.61.0 signed 3-role Candidate/Promotion, 운영0.61.0은 변경하지 않음.
- 자동 protected squash/Main orchestration, 0.61.1+ 3-role GHCR publish 및 Issue AC closure는 RF-02~04 후속. 출고/종료 성공이라고 주장하지 않음.

---

## 0.61.1 — #218 Scene 목록 상태 조회 수정 (2026-11-08)

- CI: 웹 baseline 빌드에 `--target runtime`을 명시하고 레이어 검사에서 `app` 역할을 확인한다. 기존 전체 package SHA/native/중복 검증을 유지하며 CI705 실패·후속 실제 결과는 TestReport/FailureLedger에 기록한다.
- 표시 DXF100개 초과 시 상태 누락, 탭·목록·수동 갱신 사이 늦은 응답과 stale 재시도 권한, terminal/초기 조회의 무한 오류 polling을 수정한다. allowlisted 차단·재시도 대기 사유와 명시 상태 갱신을 제공한다.
- 0.61.0과 같은 G7 schema/data/runtime의 COMPATIBLE PATCH이며 기존 CPU Worker·READY 검증·G7 재시도 정책을 재사용한다. DDL/지원 Entity·운영 배포·이미지/tag 변경 없음. 실제 검사와 CI 미확인 경계는 TestReport/FailureLedger를 따른다.

---

## 0.61.0 운영 — #225 승인 파일럿 전환 (2026-11-08)

- Owner의 운영 전환·Worker 활성화 승인을 받아 새 일관0.58 백업과 별도 복원·구 앱 기동을 확인한 뒤 정식0.58→0.61 migration을 적용했다. 기존 업무 행/CAD·설치 ID 보존,0.61 App ACTIVE/health/기존 원본 SHA 및 단일 CPU Worker의 실제 격리·IDLE 동작을 검증했다.
- Scene flags2개 ON, 지원 LINE subset에 한정, 기존 Version backfill0. 새 앱 기능/DDL/패키지 버전/registry 게시·tag/latest 변경은 없다. 실제 측정·독립 QA·검증 한계는 TestReport, 실행/복구는 Operation, 사전 검사 중단과 보완은 FailureLedger를 따른다. #218/#268 및 자동 publisher HOLD는 독립 유지한다.

---

## 0.61.0 검증 도구 — 실제 snapshot 기반0.61 호환성 (2026-11-08)

- 실제0.58 OR58 archive를 새 소유 격리 자원으로 복원해 정식3digest·공식 upgrade·기존 데이터/CAD 및 앱 실행을 검증했다. 이후 동일 백업의 새0.58 복원·앱 기동과33table 보존/원본 SHA 조회도 통과했다. 기존 signed Worker/Viewer 근거는 재사용한다. 제품 schema/버전·운영 설정 변경이 아니다.
- PR269/CI699/Maincf2427f 통합과 CI698 취소/종속 gate 실패를 기록했다. 소규모 내부 파일럿의 수치 RPO/RTO 기준 부재를 사용자 답변대로 반영하며 실제 측정과 보존/복구 절차를 유지한다. 실제 실행/수용·잔여 G3 결과는 TestReport가 정본이다.

---

## 0.61.0 검증 도구 — OR58 등록 스키마 확인 (2026-11-08)

- 기존 OR58 archive 검증에서 복원 사본 간 동등성과 정확한 등록0.58 스키마·마이그레이션 이력 적합성을 함께 확인하도록 보완한다. DDL/history drift·잘못된 release/manifest·검사기 실패의 거부 회귀를 추가한다.
- 앱 기능·DB schema·package version은 유지한다. 기존 실제 capture/restore/old App·인증 조회와3-image 출고 근거는 재사용하고, BLOCK/INSERT 후속은 #268로 분리한다. 실제 검증·실패/재검증·잔여 GO-PILOT Gate는 TestReport/FailureLedger를 따른다.

---

## 0.61.0 문서 — section/table·BLOCK/INSERT 후속 지원 설계 (2026-11-08)

- 불변 실제 DXF 집계와 Autodesk primary references를 근거로 최소 `FUP5-STATIC-XY`와 이후 metadata/affine/text 등 Unit의 경계를 정했다. 변환 순서·nonzero base/nesting, recursive layer/style/visibility, world-space precision·graph/확장 budgets와 양성/음성 시험 설계를 Architecture 정본에 기록했다.
- 이번 변경은 기존 Markdown 문서뿐이며 converter/scanner/fixture·package/CI·제품 admission/Worker/DB/flags·운영을 변경하지 않는다. 변환 runtime/browser/resource 시험은 미실행이며 기존 FUP3 결과와 구별한다. 조사/설계의 독립 QA·Manager 수용은 TestReport를 따른다.
- FUP3의 CI695 적용8개 성공·PR266/Main059d070 통합을 후속 완료 이력으로 보완했다.

---

## 0.61.0 실험 — offline styled primitive candidate (2026-11-08)

- test-only 새 identity/schema에서 제한된 HEADER/TABLES, LAYER 색·off/frozen/locked/plot, BYLAYER/continuous, 공식 lineweight resolution과 dormant STYLE metadata를 기존 LINE/CIRCLE/ARC/LWPOLYLINE geometry에 결합했다. UTF8/명시1252·AC1018·INSUNITS4 제한과 미지원 semantics의 전체 거부를 유지한다.
- source-bound DTO validator/restorer는 선언 style에서 RGB·가시성·lock·lineweight resolution을 다시 계산한다. Browser synthetic proof는 hidden geometry 보존·색 pixel·curve/Float32 bounds를 확인했다. 실제 전체 DXF는 `DXF_SECTION`에서 payload 없이 거부됐다.
- FUP3는 앱 0.61.0 package/제품 parser·Builder admission/Worker·DB/Schema/flags/운영 이미지를 바꾸지 않는 검증 도구다. Root local full suite와 제한부 QA·Manager 수용 후 PR266/CI695 적용8개 성공으로 Main059d070 통합 완료. 실도면 지원·READY·pilot GO를 의미하지 않는다. 세부 결과는 TestReport FUP3를 따른다.

---

## 0.61.0 실험 — offline CPU primitive candidate (2026-11-08)

- test-only Node 후보에서 LINE/CIRCLE/ARC/straight LWPOLYLINE을 strict encoding·default XY/layer/style·유한 geometry/precision/resource 조건으로 처리한다. 별도 offline DTO/CANDIDATE와 full structural validator/restorer·fsynced private readback을 추가했다.
- synthetic5 primitives/58segments·fresh Browser의 buffer/analytic geometry/pixel·실제 120초 watchdog/부분결과 거부·kernel resource 제한을 검증했다. 기존 제품 admission은 새 builder를 거부하며 실제 전체 도면은 원본 불변/payload0으로 거부한다.
- 새 합성/guard 검사를 CI scope gate에 연결했다. 앱 버전·runtime parser/Builder allowlist·Worker/DB/Schema/운영 설정·이미지 게시를 변경하지 않았고 실제 READY/GO를 주장하지 않는다.

---

## 0.61.0 검증 도구 — DXF capability·격리 clone 정상 인증 (2026-11-08)

- 원본 bytes/SHA를 보존하는 bounded DXF inventory와 malformed/encoding/finite vocabulary/graph depth·시간 상한 시험을 추가했다. 실제 파일의 entity/blocks/layers/styles와 지원 확대의 누락 범위를 구체화했다. 결과는 INVENTORY_ONLY다.
- fresh 복원 volume/exact0.58 App/internal network·단일 목적지 localhost tunnel로 사용자 정상 clone 로그인 후 Current/원본/Viewer 및 선택 업무 데이터/CAD 보존을 확인했다. 검증 자원은 정리하고 detached 복원 volume을 보존했다. 정상 UI logout 미완료와 초기 fingerprint/umask 보완은 TestReport·FailureLedger에 기록했다.
- 새 합성 시험을 PR CI scope job에 연결했다. 앱 버전·제품 parser/Builder/Worker/Schema·운영 배포/flags·registry/tag/latest를 변경하지 않았고 READY/파일럿 GO를 주장하지 않는다.

---

## 0.61.0 검증 — 실제 도면 CPU eligibility와 인증 조회 (2026-11-08)

- 공개된33f377 source와 동일 parser로 실제 backup 도면의 지원 조건을 조사했다. LINE2 대조군 처리/실제 DXF의 parse 거부를 독립 재현하고 실제 CAD·계정·권한·운영 설정은 변경하지 않았다.
- 사용자 직접 로그인 후 운영0.58의 Session/목록/Location·Current·원본 size/SHA와 명시적 dxf Viewer 표시 완료를 확인했다. Viewer47GET/비GET0이며 기존 공개 CAD 정책의 기능 검증으로 한정한다. 격리 restore clone의 인증 UI는 미실행이다. 이번 parser 대조를 READY 생성/게시 성공으로 기록하지 않는다. 앱 코드/버전·배포·flags·태그 변경0이다.

---

## 0.61.0 검증 — 운영 0.58 실제 백업·격리 복원 (2026-11-08)

- 사용자 유지보수 시점 승인 후 실제6file/1,751,040byte recovery archive를 보존하고 같은 원래 App을8.545초에 healthy로 재개했다.
- 새 빈 owned volume의 raw/33table 전체 logical rows·schema/migration/install/CAD SHA 복원, 정확oldimage/internal HTTP200·cleanup·시작 후 보존을 확인했다. 독립 actual QA 및 Root 대행 Manager가 관측 범위를 제한부 수용했다. private 보관본을 feature worktree 밖에도 SHA 검증하여 보존했다.
- host 외부 writer 독립 배제·인증된 업무 HTTP·READY Scene/off-host 내구성·미래 RPO0은 미검증이다. 소스/운영 버전·flags·배포·태그·registry를 변경하지 않았으며 파일럿 NO-GO를 유지한다.

---

## 0.61.0 시험 도구 — 운영 0.58 백업·격리 복원 준비 (2026-11-08)

- FR-225-OR58/TP-225-OR58을 추가하고 정확 기존 image/container/volume·설치 identity에 결합한 별도 plan/capture/restore/startup/cleanup 도구를 준비한다. 원래 App 재시작 시간을 확보하는 120초 실행 예산, readonly 원본, 새 빈 소유 볼륨, 실패 자원 정리와 비공개 결과를 적용한다.
- PR259/최종 CI687 적용8개 성공·동일 tree 검증 후 정상 Main5836d66으로 통합했다. 정확 source/결과 hash는 TestReport를 따른다.
- 보완한 controller3481의 실제 합성 snapshot/restore·내부 HTTP200·모든33table/파일 보존과 두 실패 주입을 독립 QA 및 Root가 검증했다. 운영 실행은 대기다.
- 실제 임시 startup의 host port 가정 HALT를 보존하고 internal network/host 공개0·정확 clone의 내부 HTTP 검사로 보완한다.
- PR CI에 Docker 쓰기 없는 OR58 회귀·구문 검사를 연결한다. 운영 실행·독립 QA·임시 Docker 시험 결과는 TestReport에서 구분한다. 앱 기능/DB Schema/버전 변경·이미지 게시·운영 업그레이드는 없다.

---

## 0.61.0 — 승인된 private 3-image 출고 검증 완료 (2026-11-08)

- Source Main33f377/CI683 필수8개 PASS에서 candidate42396085571의 세 이미지/GHCR graph·digest runtime/RR1/RR2/RR3/정리 및 OIDC4-subject/6negative 검증을 완료했다. Root도 고정 CLI로 online/bundle8회 실제 암호 검증을 수행했다.
- 별도 실제 Environment review의 promotion42398185878에서 원문을 재생성하지 않고 App0.61.0/Migrator0.61.0-migrate/CPU Worker0.61.0-cpu-worker를 승격했다. 후보와 최종 raw bytes/digest 동일·private399(기존396불변+신규3)·기존0.60/latest·보호 설정/legacy 보존을 조회했다.
- 이전 실패2건과 진단 budget2건은 이력으로 유지한다. 자동 publisher HOLD/Scene flags OFF·GO-PILOT NO-GO·운영 배포0/두 이슈 OPEN을 유지한다. 정확 digest와 한계는 TestReport를 따른다.

---

## 0.61.0 진행 — 실제 점 포함 업로드 ID의 최소 수리 (2026-11-08)

- PR256/CI682 필수8개 PASS/Main72181f4 뒤 새 protected taxonomy 진단42392837552에서 빈 POST1회·202·정제 artifact를 확인했다. fixed singular upload ID의 dot 분류를 실제 관측했으며 원문·토큰 형식은 미확인이다.
- singular bounded ID에만 점을 허용하고 plural·traversal·session/권한 보호를 유지한다. diagnostic은 공통 path grammar를 참조한다.
- 기존 두 candidate 실패와 소진된 두 진단 budget을 보존한다. 새 source QA/full CI/Main·새 candidate packet/run/실제 환경 review 후에만 게시를 검증한다. 0.61 태그3 absent/기존0.60/latest 불변·운영 flags OFF/자동 HOLD/GO-PILOT BLOCKED 유지.

---

## 0.61.0 진행 — 실제 후보2 실패 보존 및 구조 진단 준비 (2026-11-08)

- FS 수리는 PR255/CI681 적용8개 SUCCESS로 Main31998d6에 통합됐다. candidate45 등 독립78회귀와 실제 게시 결과를 구별한다.
- 새 candidate42388044377은 build/RR1/RR2 뒤 CA_UPLOAD_LOCATION_REFUSED로 실패했다. OIDC/verification/artifact/정식 승격은 미실행이며 기존0.60/latest 불변·후보/정식 태그 부재를 재확인했다.
- 경로 값을 노출하지 않는 taxonomy 진단을 준비한다. 추가 요청은 새 source/QA/full CI/Main/packet/실제 환경 review 뒤에만 수행한다. 운영 flags OFF/자동 HOLD/GO-PILOT BLOCKED 유지.

---

## Unreleased — #225 finite GHCR upload-session compatibility (2026-11-08, 0.61.0 유지)

- Fixed: 고정 repo의 공개 단수/복수 upload 경로와 descriptor-bound 한 번만 쓰는 세션을 준비한다. origin/namespace/manifest 경계와 stop 정책을 유지하고 raw query를 보존한다.
- Evidence: 실제 진단202는 기존 path 조건 실패를 확인했지만 원문 route는 미확인이다. 공개 1차 근거·합성 RED를 별도 기록한다. 추가 POST0. 독립 QA78/compile/diff 및 빈 fragment 경계 보완을 통과했으며 full CI·새 Main/후보는 후속이다.

---

## Unreleased — #225 protected upload-location diagnostic (2026-11-07, 0.61.0 유지)

- Added: exact source/CI/Owner run/실제 환경 review에 묶인 고정 package blob-init 1회 진단 경로를 준비한다. 원본 Location·opaque 값·credential 대신 bounded 구조/hash만 산출하며 parser 허용 범위나 이미지 태그를 바꾸지 않는다.
- Verification: Mainb8/CI679 적용8개 성공 뒤 candidate42378293644는 publish Location guard에서 실패했다. build/RR1/RR2 성공과 서명·artifact 미실행, ref 재조회 및 opaque session unknown을 분리해 기록한다. 독립 predecessor82 guard와 최종 fixed-Accept delta의 진단9/compile/diff를 통과했다. 새 전체 CI/Main·실제 진단은 별도다.

---

## Unreleased — #225 CI678 실패 관측 누락 보완 (2026-11-07, 0.61.0 유지)

- Test diagnostics: 실패한 PR CI-owned App의 고정 상태·health와 Admin Site revoke의 route/시각을 cleanup 전에 bounded 출력한다. 조회/출력 실패가 원래 오류·정리를 바꾸지 않으며 POST 재시도·assertion/timeout 완화는 없다.
- Verification: 기존 CI678은 FAILURE/원인UNKNOWN으로 보존한다. 로컬3회 전 구간 PASS는 미재현 근거이며 실제 CI 성공이 아니다. 고의 실패 주입5건과 독립 QA의 exit/cleanup/redaction·전체 TypeScript·syntax·diff 검사를 통과했으며 새 전체 CI를 요구한다.

---

## Unreleased — #225 실제 출시 통제 검증·GHCR root 응답 호환성 (2026-11-07, 0.61.0 유지)

- Verification: Owner/Actions 기본 권한12 + 보호 ref 거부14의 실제 규칙 평가 증거를 조회 전용 감사와 독립 QA로 수용했다. strict helper PENDING/원래 directFF PR 기대 불충족을 보존하고, 동일 ID final 보호 복원·시험 자원 정리·legacy disabled·writer/Environment readback을 기록했다.
- Fixed: GHCR root의 관측된 정확 placeholder challenge 하나를 허용하되 고정 token URL/service/실제 package scope와 credential 전달 제한을 유지한다. 아직 새 full CI/Main·private 후보/정식 게시 결과는 별도다.
- Scope: 미게시 0.61.0의 release-tool 호환성 수리이며 기능·Schema·운영 데이터/flags 변경은 없다.

---

## Unreleased — #225 merge-only server proposal 증거 연결 (2026-11-07, 0.61.0 유지)

- Fixed: squash 거부 Suite의 server proposal SHA를 exact PR metadata·before-parent·head tree와 연결하는 merge-only 검증을 보완한다. 일반 Ref exact after-SHA와 기존 인가·active rule·context·time·source 검증은 유지하며 임의 Git commit 조회를 허용하지 않는다.
- Verification: 실제 기존 Suite/후보 GET으로 확인한 계약 차이이며 새 controlled-ref 요청은 없었다. 최종 source는 독립 CP12+LP26=38 PASS, compile4/diff PASS와 실제 저장 형상의 old8b RED→current GREEN 로컬 재현을 통과했다. 이전 CI674는 head8b1b95b의 전체 PASS이며 추가 source의 새 required CI/Main은 별도다.

---

## Unreleased — #225 실제 Rule Suite/disabled 응답 계약 보완 (2026-11-07, 0.61.0 유지)

- Fixed: active Suite의 선택 `evaluation_result` absence를 허용하되 exact fail/active expected rule/identity·immutable Ref·source 검증을 유지한다. 실제403의 원문 `Unable to retry disabled workflow`만 finite classifier에 추가한다. unknown/auth/near message와 evaluate-only 실패는 거부한다.
- Verification: 독립 reader 실제 PASS, 보호 Environment 생성/readback 및 legacy publisher disable·별도 bounded diagnostic의 실제 범위와 source QA/CI 결과는 TestReport를 따른다. 원래 helper 실패를 새 성공으로 바꾸지 않으며 세 번째 probe를 실행하지 않는다. 제품/Schema/버전/Scene flags·운영 데이터·기존 image/tag/alias는 그대로이며 full control proof/private candidate/promotion은 미완료다.

---

## Unreleased — #225 승인된 Work 1–4 실행 준비 및 인증 장애 (2026-11-07, 0.61.0 유지)

- 문서: 사용자 승인 범위·TC EX-01–07, 실제 인증 장애와 재개 순서, packet 검토 및 실제/로컬 증거 경계를 기록했다. 제품 코드·Schema·버전·Scene flags를 변경하지 않았다.
- 결과: 정확 Main의 bounded packet/default plan과 독립 검증의 실제 범위는 TestReport를 따른다. 기존 credential401·연결 앱 Rule Suite403으로 live control proof/legacy 차단·GHCR 권한·candidate/promotion은 미완료다. 운영 데이터·정책·이미지·태그를 변경하지 않았으며 HOLD/GO-PILOT BLOCKED를 유지한다.

---

## Unreleased — #225 LI 독립 QA·실제 pagination 읽기 수용 (2026-11-06, 0.61.0 유지)

- 검증: LP25/별도 proof118, 실제 bridge1(newLP25 child)·targetedTS/ESLint/static/source2protected52는 독립 PASS. Root의 실제 frozen local helper readback도164completed/unique·6page30×5+14·최대385,683bytes<1MiB로 완료했고 Manager가 제한된 읽기 단위를 수용했다. 원문 응답은 저장하지 않고 정제 metadata만 보존했다.
- 경계: code bytes3867587은 이 관측 시점 Main에 미게시이며 base/source11532의 RP4 signature와 후속 operator code/fullCI·새 Main preflight를 구분한다. packet생성/disable/rerun/Owner 승인·GHCR출고/운영 변경0. 기존100개1,267,824bytes 실패·처음30개 단일page379,253bytes 관측과 실제 전체164 traversal을 분리한다. freshCI/통합/clean-source preflight는 별도다.

---

## Unreleased — #225 실제 signed proof 수용·legacy inventory pagination (2026-11-06, 0.61.0 유지)

- 실제 RP4: source11532/run42123080929의 same-run registry/runtime/recovery/cleanup·OIDC4subjects/negative6와 완료 후 expected artifact1개를 독립 QA가 확인했다. Root도 server ZIP digest·정확7-file·pinned CLI4same-bundle/certID/subject map을 검증했고 Manager는 이 proof-only unit을 수용했다. 과거 proof2/3 실패·652 취소와 opaque internalUNOBSERVABLE 경계는 보존한다.
- LI: 실제 GET-only operator preflight의 LP_RESPONSE_TOO_LARGE를 보존하고 기존1MiB/100pages cap 아래에서 정확30-row pagination을 사용한다. helper의 route/query/listbound5literal만 바꾸고 full164·exactmultiple60·oversize30·변경/잘림/중복/active/권한 및 false-readiness 방지를 검사한다. source2 외 proof 의존성은 보존하고 실제 이후 source의 증거는 별도로 기록한다.
- 상태: 개발자 LP25+별도 proof118/static은 PASS, 독립QA·브리지·freshCI/Main·수리 코드의 실제 전체 GET 읽기는 이 기록 시점 대기다. 실제 정책/환경/legacy disable/rerun·candidate/final GHCR·Owner release GO·운영 배포는 승인하지 않았다. 제품/Schema/버전/flags/HOLD는 유지한다.

---

## Unreleased — #225 실제 proof3 오류 framing 최소 수리 (2026-11-06, 0.61.0 유지)

- 검증기: 관측된 leading1LF+기존 quoted issuer wrapper+trailing1LF 한 형식만 finite whitelist에 추가한다. `.strip()`·임의 whitespace/issuer 허용은 도입하지 않고 genuine pre/post positive·project cert/4-subject/argv/hash·typed mismatch guard를 유지한다. 독립 원문45바이트/SHA 회귀와 두 full verifier seam의 RED/metadata0→GREEN을 추가했다.
- 실제 결과: proof3는4-subject 서명 생성 뒤 wrong-workflow 단계에서 FAILED다. Root의 별도 genuine4-subject/원본 전후 검증 및 단일 wrong-workflow 진단, expected6-file artifact1개의 ZIP digest·완료 후 `.dockerbuild` 없음은 확인했다. 전체 negative6 성공·verification metadata·최종 출고 근거는 아니다. 과거 RP2 build records 내용은 계속 미검사다.
- 역할·검증: 독립 PN 로컬100+별도 LP17·정적 검사 수용 후 RC5 bytes를 보존해 기존 PR244에 합친다. 합산118 및 새 exact-head CI/Main/actual proof는 별도이며, 앱 버전/flags/HOLD·운영 자원은 유지한다. 기존 원문 framing을 누락한 Root/Manager/fixture 검토 이력을 보존한다.

---

## Unreleased — #225 exact-digest 최종 승격 실행 경로 준비 (2026-11-06, 0.61.0 유지)

- RF-C: 고정 package의 최종3-ref만 허용하는 promotion workflow·packet builder·narrow registry adapter와 fsync intent journal을 추가한다. candidate provenance source A와 promotion code B/실제 fresh Owner review를 구분하고 pinned candidate verifier·raw graph·RT 승격 계약을 재사용한다. partial/unknown/HALT와 NO_OP 최종 readback, 정제 progress/receipt를 검사한다.
- 검증: 독립 로컬117 focused proof 및 별도 LP17, actionlint7/YAML7/Bash123·compile·default0HTTP 계획·frozen source5/protected40은 PASS다. 실제 후보 증거·환경/권한·Owner exact-digest GO·출고는 NOT RUN이며, 새 principal/PAT를 기본 요구하지 않는다. 제품/Schema/버전/flags/HOLD·운영 자원은 유지한다.
- 선행 통합: PR #242의 primary CI649(175files/1,103tests·실제 Docker 복구/정리)와 Main163/HOLD SUCCESS, GHCR SKIPPED를 확인했다. 실제 project proof3는 이 기록 시점 RUNNING으로 별도 판정하며 기존 proof2 실패/UNKNOWN 원인을 보존한다.

---

## Unreleased — #225 레거시 publisher 제어 검증 도구 (2026-11-06, 0.61.0 유지)

- CI/검증: contents:read Main HOLD workflow와 기본0HTTP·정확 packet/source/run에 결합된 operator helper를 준비했다. 수정된 affirmative disabled-cause 판정과 stale accepted-attempt PENDING 경계를 포함한 독립 로컬17회귀·Vitest bridge·정적 검사는 PASS다.
- 범위: 실제 Owner 승인, legacy disable/readback, 안전 HOLD run의 실제 rerun denial 및 package 통제는 NOT RUN이다. 기존 publisher·정책·GHCR·운영 자료는 변경하지 않았으며 전체 GO-PILOT BLOCKED·출고 HOLD를 유지한다.

---

## Unreleased — #225 실제 배포·복구·릴리스 통제 입증 (2026-11-05, 0.61.0 유지)

- RF-A/B candidate preparation: 고정 Owner/source/environment review·packet/run/job 결합, clean archive3-role/RR1/RR2·소유 정리 뒤에만 bounded private candidate 업로드, 실제 graph/digest runtime·별도 candidate OIDC verifier 경로를 추가했다. default plan은0HTTP, 환경 payload는 미적용 검토안이다. required scope CI에 focused fake 시험을 추가하며 실제 candidate/API/OIDC/Owner GO·최종 승격은 NOT RUN/PENDING이다. RP/CP/RT 계약과 기존28 회귀를 유지한다.
- RF bounded review repair: completion marker의 exact receipt/owned-set 재검증과 registry CID/name 양쪽 absence, NO_OP의 최종3-ref readback을 추가했다. candidate build-record post upload는 false로 고정한다. local fake/static 검증이며 actual post-job artifact inventory와 플랫폼 environment 생성 시점은 미관측이다.

- RP2 execution repair: 실제 childObserved=false timeout 실패/UNKNOWN 원인 및 implicit `.dockerbuild` artifact metadata를 보존한다. timeout fixture만 별도 startup/readiness gate 뒤4s timer를 arm하며 일반 journey timeout/ownership은 유지한다. byte-identical g7 helper command fixture·cleanup 및 artifact-upload-off 회귀를 추가하고 proof job build record upload를 끈다. 로컬 tiny-owned/정적 성공은 새 hosted proof/OIDC·post-job artifact 검증을 대신하지 않는다.

- Verified baseline: PR #237 exact HEAD CI #636(1,102 tests 포함)와 Main CI #158 SUCCESS 및 Main 통합을 현재 외부 상태로 재확인했다. 이전 로컬 실패 기록은 보존한다.
- Test/CI: 세 기존 OCI target을 정확 Git archive에서 빌드하는 receipt와 실제 loopback registry의 raw manifest/config/layer SHA·digest pull/run·거부·정리 시험을 추가한다. 실제 과거 GHCR0.60 pair로부터 승인 upgrade/복원·기동을 검증하는 후속 흐름을 진행한다.
- RR1 repair: PR #238/CI #638의 identity 비교 실패를 보존하고 classic config ID와 containerd target ID를 검증된 descriptor→manifest→config→RootFS 연결로 구분한다. 집중10 회귀와 최종 frozen bytes의 독립 actual classic roundtrip/정리 검증 및 정확 HEAD hosted/containerd CI #639가 통과했다. PR #238/Main CI #159 통합 뒤 GHCR 출고는 HOLD로 skip됐다.
- RR2/RR3: 실제 GHCR0.60 pair 설치부터 승인 업그레이드, 독립 CPU Worker·새 Viewer, 동일 백업 정식 복구 및 이전 digest App의 인증 readback을 mandatory OCI CI에 연결했다. 최종 29개 경로 frozen source의 독립 로컬 8단계 QA와 exact owned cleanup, PR #239의 정확 HEAD hosted CI #641 및 Main CI #160이 PASS로 통합됐다. 실제 hosted nonce/출처/정리와 완료된 보충 duplicate CI #642(SUCCESS metadata, 통합 근거인641과 구분)는 TestReport를 따른다. GHCR 출고는 HOLD로 skip됐다. 이전 인증 실패 원인 UNKNOWN과 관측 한계를 보존한다.
- RP 준비: exact Main source/workflow/tree의 동일-run RR1–RR3 후 cleanup→4 subjects OIDC→GitHub CLI certificate/subject/원인별 음성시험을 연결하는 proof 전용 workflow를 추가한다. 독립 local synthetic 6/6 및 mock cleanup/schema QA는 PASS, 실제 OIDC·live cryptographic verification은 NOT RUN이다. 공개 allowlist와 코드/실제 proof/정식 출고 경계를 유지한다.
- RP RV: PR240 첫 source의 GitHub workflow pre-job validation 실패를 보존하고 job.env의 runner context를 초기 runner step/GITHUB_ENV로 이동한다. 같은 Actions-aware validator RED/GREEN과 초기화 실패 경계·집중7은 로컬 PASS이며 독립 QA/새 exact HEAD CI 및 실제 OIDC는 별도다.
- Combined CP/RT: CP 기본0HTTP·Owner-sender 수동 control-ref 관측과 별도 actor/run/rule-suite verifier, RT 실제 client 없는3-ref raw manifest 승격 알고리즘을 검증 준비에 포함한다. Source와 모델/QA/실패 이력을 보존하고 RP7+CP6+RT15를 필수 scope job에 연결한다. LP 제외, actual external API/signature/publication/Owner GO는 NOT RUN이다.
- SAN: pinned gh signer regex의 escaped dot 진단을 literal filename으로 검사하던 false rejection을 최소 수정한다. exact pattern/actual SAN 및 causal mismatch만 허용하고 generic/infra 오류 거부는 유지한다. 이는 합성 RED/GREEN이며 실제 CLI crypto 증거는 아니다.
- Control: 현재 source ref·Tag Ruleset·package/environment 권한을 읽기 전용 확인하고 검토 가능한 미적용 policy JSON을 준비했다. 실제 실행 결과는 [TestReport](TestReport.md), 전체 AC는 [TestPlan](TestPlan.md)의 RR1–RR5를 따른다. 제품/Schema/버전/flags/HOLD·운영 자원·기존 release tag와 alias는 유지한다.

---

## Unreleased — #225 converter 장애·복구 검증 (2026-11-05, 0.61.0 유지)

- Test: 기존 필수 OCI proof에 실제 parser 실행 프레임을 검증하는 시험 전용 inspector와 KILL/주입 cgroup OOM 후 영속 Job 재시도·Scene 복구를 추가한다. 기존 READY·원본·Audit 보존과 로컬 세 이미지 source/role/version/ID 확인을 보강한다.
- Scope: 제품 소스·Schema·Dockerfile·버전·자원 제한은 유지한다. 새 시험의 실제 결과·역할 검토·#231 읽기 전용 관측은 [TestReport](TestReport.md), 기준은 [TestPlan](TestPlan.md)을 따른다. 정식 registry 출고/운영 수용은 미완료이며 Scene flags OFF·GHCR HOLD·GO-PILOT BLOCKED다.

---

## Unreleased — PR #236 GO-INTEGRATE 확정 (2026-11-05, 0.61.0 유지)

- 합성 populated G7 0.60→0.61 upgrade/CPU 처리/격리 restore의 test-only 변경을 [PR #236](https://github.com/planner77/layoutManager/pull/236)으로 통합. 정확 PR HEAD CI #634와 merge SHA Main CI #156 SUCCESS; 적용 Job과 출고 HOLD의 상세는 [TestReport](TestReport.md).
- 제품/Schema/flags/운영 자료 변경 없음. #225/#218/#231 OPEN, GO-PILOT BLOCKED, >=0.61 GHCR HOLD; 이전 실패와 당시 NOT VERIFIED 기록은 역사적 사실로 유지.

---

## Unreleased — #225 업그레이드·복구 검증 (2026-11-05, 0.61.0 유지)

- Verified: PR #235 HEAD `baf2ec6`의 PR CI #632/#633 SUCCESS와 Squash Main `e9eb2e9` 통합을 확인했다. 과거 실패·취소는 보존한다.
- Tests: 합성 G7 0.60의 기존 Browser Job/유효 READY Scene을 대상으로 정확 계획 승인 0.61 업그레이드·독립 CPU Job·같은 백업의 격리 복구 및 거절 경로를 연결한다. 구현·실측은 TestPlan/TestReport를 따르며 새 exact HEAD CI 결과는 별도다.
- Scope: 시험/문서만 변경한다. 제품 버전·Schema·Worker·CI Gate·Scene flags OFF·GHCR HOLD 및 운영 자료는 유지한다.

---

## Unreleased — PR #235 CI 회귀 보완 (2026-11-05, 0.61.0 유지)

- Test: P1-D E2E의 잘못 닫힌 중첩 DTO 타입을 명시적인 `CpuLineDto`로 정리해 TypeScript/Playwright 구문 오류를 수정했다. 기존 로그인 완료 대기, CPU Builder allowlist·Version/SHA, 부분 표시 경고·실제 LINE 형상·원본 GET0·reload와 세 음성 경로 검증은 유지한다.
- Test: 로컬 구역 이력 시험의 201 Zone/Geometry 쌍 준비를 단일 transaction으로 묶어 준비 시간을 26,716ms에서 114ms로 줄였다. 두 reset 모드·보존 행 수·revision 및 15초 timeout은 유지한다.
- Validation: 전체 PR 커밋에 연결된 #624~#631 실패·취소 기록을 [FailureLedger](FailureLedger.md)에 보존한다. 제출 전 실제 검증은 [TestReport](TestReport.md), 새 exact HEAD CI 결과는 모니터링하지 않아 NOT VERIFIED다. 시험/문서만 변경하며 제품 버전·기능 플래그·GHCR HOLD는 유지한다.

---

## 2026-11-04 — #225/B3 Draft PR #232

Signed G7 Site-authorization batch Scene status/verified immutable READY, separate Home/Location Scene status+visible pending polling, bounded transient-failure manual Retry with Actor/Site/CSRF/CAS and permitted authorization audit added as Draft. Existing immutable G7 schema/release unchanged, flags OFF, GHCR HOLD. GO-INTEGRATE/GO-PILOT not yet approved; real OCI/Viewer restore pending.

---

## 2026-11-04 — Issue #229 GHCR publish hold (개발 후보)

PR #228의 비활성 B2-B 코드를 Main에 통합할 때 발생할 수 있는 v0.61.0 자동 App/Migrator GHCR 게시를 차단하도록 버전 기반 지속 릴리스 HOLD를 도입. Main CI 자체는 유지, candidate tag는 fail-closed, 기존 #216 출처 고정 복구·0.60.0 이하 출고 유지. 별도 정식 CPU Worker 3-image Release GO가 승인되기 전까지 hold 해제 금지. 정확 새 PR CI 최종 결과는 아직 미검증.

---

## 2026-11-04 — #225 B2-B CPU Worker 0.61.0 release (Draft)

독립 CPU Worker CLI/강제 시간 제한 및 비루트 OCI, Compose opt-in 보안 제약, 0.61 G7 CPU schema/승인형 additive migration, 관련 회귀 및 PR CI Worker image smoke 정의를 추가. 기존 0.60 이미지/운영 DB·CAD 불변. GO-PILOT과 CI 결과 별도 검증 필요.

## Unreleased — #225 B2-B guarded future CPU Worker pipeline (Draft, 2026-11-04)

- [PR #228](https://github.com/planner77/layoutManager/pull/228) B2-B: 별도 CPU Builder v1 scope, CPU 전용 Queue Enqueue/Claim/Stale/Retry, G7 Worker 최신 Actor/Site/Role 재인가, 원본 CAD SHA/immutable Scene Blob readback, 초기 CurrentScene CAS+Job READY+Audit 같은 DB Tx, One-tick 내부 실행기와 예외/복구 Unit. 기존 Browser Builder/public Scene publish, v0.60.0 Schema/이미지/운영 데이터는 그대로 유지.
- `SCENE_CPU_WORKER_ENABLED`는 신규 signed G7 미래 release 전에는 항상 차단; 출시용 독립 CPU Worker OCI/비루트 자원·네트워크 격리/제한된 2D 외 Entity/B3 상태·Retry 및 실제 Pilot 검증 미완료. GO-PILOT 승인하지 않음. 신규 PR CI 정확 HEAD PASS 전 검증 완료 아님.

---

## 2026-11-04 — #225 0.60.0 G7 Job 스키마/승격 후보 (Draft)

0.59 Zone 기반 시스템의 불변 태그를 유지하면서 신규 Job DDL을 별도 승인 MIGRATION으로 등록; 신규/승격 이력 및 Zone/Outline/Memo 회귀·SQL 정합성 검증 코드 추가. 아직 배경 Worker/Scene 게시/UI·운영 자동화 미구현, GHCR/실 DB 변경 없음. CI·현장 수용은 별도.

---

## 2026-11-04 — #225 B1 자동 Scene Job 저장 준비 (Draft / 미운영)

- 단일 Worker 정책에 따라 Job ID/상태 판단의 pure 계약 다음 단계로 Prisma 모델·후보 G7 SQL 및 기본 OFF의 DXF 업로드 원자적 Enqueue 코드를 준비함.
- CAS claim/timeout/retry 판정과 독립 SQLite 스키마·모의 트랜잭션 회귀를 추가. 기존 0.59.0 G7 baseline·Registry와 운영 이미지는 변경하지 않음.
- 신규 G7 release migration/실 Worker/권한 재검사·Scene 저장/목록 UI 미구현; GO-PILOT 미승인. 세부 [Issue225](Issue225.md).

---

## 0.59.0 — #218 Scene Fidelity 및 Sandbox 후속 후보 (2026-11-03)

- CUSTOM_DTO v2에 material 렌더 속성·실제 ShapeGeometry parameters·index/drawRange 및 원본 선택 index/binding 계약을 추가했다. fresh restore에서 world bounds와 render coverage를 재감사한다. v1은 fidelity UNKNOWN으로 읽는다.
- PR #223 CI #545 test-only 보완: G7 E2E의 v2 scope/sourceSHA·mapping5/render6/observed5/excluded1 및 fresh/reload 무파싱 검증을 정합화하고, 본문 실패에도 모든 owned session/context를 정리한다. 실제 세션2개 강제오류·정상 cap3 회귀와 cleanup 음성시험을 추가했다. 제품 코드/SemVer는 그대로다.
- Package/lock0.59.0 및 동일 DB baseline의 G7 forward COMPATIBLE edge. 기존0.58.1 source/tag·원본·DB·volume·배포는 보전한다.
- PR #222 검증 전용 병합: Main2efae76, exact HEAD CI #543 9/9 성공, tree 일치, #218 OPEN. Sandbox/Node의 실제 근거는 [Issue218Sandbox](Issue218Sandbox.md). 최종 검증과 GO는 [TestReport](TestReport.md)를 따른다.

---

## 2026-11-03 — #218 P1-A2 live Adapter parity·프로세스 안전성 후속 검증

- Test-only: 실제 Adapter와 독립 CPU 후보의 동일 입력/전체 DTO·기하·재질·텍스트/Layer/fresh restore 비교 및 명시적 PARTIAL matrix.
- Test-only: 실제 timeout/SIGKILL/OOM/지연 오류와 각 fault 후 독립 새 변환·복원, 고정된 resource/보안 경계 및 안전한 evidence/accepted gate. 기존9+추가parity/process 검증을 필수 CI에 연결.
- 제품0.58.1/운영 기능/DB/GHCR 무변경. 최종 실행·GO 제한은 [TestReport](TestReport.md) 및 [FailureLedger](FailureLedger.md).

---

## 2026-11-03 — #218 / PR #221 CI discovery and proof-resource correction (test-only)

- Fix CI #540 zero-test filters with actual exhaustive Playwright discovery5+4 before image build.
- Reuse build-time full Korean font, string packet transport and full finite coordinate comparison with bounded test-report overhead; keep actual converter/manifest/SHA/validator/file/fresh restore and original security/resource limits.
- Regression/evidence: [TestReport](TestReport.md), [FailureLedger](FailureLedger.md). Package remains0.58.1; no runtime release, #218 GO or new CI success claim.

---

## 2026-11-03 — #218 CPU P0 success and isolated required A2 resource retest

CI #539 (exact 883be450...): P0-1 through P0-5 and auxiliary tests PASS, final full source/DTO/restore test FAIL with Playwright Worker SIGKILL and Docker OOMKilled=true. Postmortem artifact confirms cgroup OOM flag, sampled memory up to 1.024GiB/1.5GiB (not true peak). Change A2 workflow to execute P0 five tests and full A2 four tests in two fresh, sequential, equally restricted containers; archive per-phase OOM/status/stats, no docker-exec memory sampling, preserve 1.5GiB cap and full mandatory Verify. Exact new CI results not yet measured. #218 OPEN/P1-A2 GO BLOCKED, no Worker/G7/GHCR release.

---

## 2026-11-03 — #218 P0 crash isolation and one-commit diagnostic framework

CI #538 (3b1c8c1...) passed application Quality/Docker/Chromium/G7 but failed dedicated A2 CPU test at page.evaluate: Target crashed after reference browser initialization. No OOM/renderer/parser root cause measured. Preserve original E2E mode ALL while adding opt-in actual DTO_ONLY and phase markers; split synthetic P0-1 WebGL-only, P0-2 LINE DTO, P0-3 Korean/nested DTO, P0-4 format-cost comparison, P0-5 page-abort, then required full A2 SourceSHA/manifest/validator/file/fresh restore. Docker wrapper collects exit/OOM/resource evidence prior to cleanup with limits unchanged. Exact new CI outcome NOT VERIFIED; #218 OPEN, P1-A2 GO BLOCKED, no Worker/G7/GHCR release.

---

## 2026-11-03 — #218 PR #221 / CI #525 CPU-only proof의 검증된 Scene PoC 코드 통합

- Source `8042b1cd...`의 CI #525: 앱 Quality/Chromium/G7/Docker PASS, 전용 CPU-only 변환 초기화 `SYNTAX_INVALID_REGEXP` FAIL. Chromium 156→153 변경해도 재현되어 단순 버전 원인설 반증; 보조 3 PASS, 원본 DXF/DTO/fidelity 미실행.
- 중복 작성된 `src/tests/a2/headless-browser.ts` 삭제, `src/tests/a2/headless.spec.ts`에서 기존 성공 `tests/e2e/scene-poc-browser.ts`를 브라우저 엔트리포인트로 재사용. 동일 합성 한국어·중첩 BLOCK·큰 좌표 DXF, CPU-only SwiftShader, Source SHA/한글 text-index, 정본 CUSTOM_DTO Manifest/SHA/full validator/temporary-file persistence/fresh browser Restore 및 WCS/Layer/Stable ID 비교 추가.
- 기존 E2E 테스트/프로덕션 업로드·SceneRepository/G7/Prisma/Compose/GHCR 변경 없음. A2 CI 실결과·실 사용자 Builder/현장/OOM/권한 수용 전 GO 금지, #218 OPEN/P1-B/C/D 미착수.

---

## 2026-11-03 — #218 P1-A2 PR #221 CI #514 RegExp runtime 오류 후 Browser 환경 정렬

- 실패 `PAGEERROR_SYNTAX_INVALID_REGEXP`는 synthetic browser bundling startup에서 발생; Node compile pass, 실제 DXF→Scene pipeline 미호출. 다른 앱 CI/일반 Browser/G7/Docker는 성공, CPU A2 mandatory fail과 Verify 종속 fail을 별개로 기록.
- CI #514 일반 Scene PoC가 Playwright Chromium153에서 성공하였고 A2 Debian apt Chromium156에서 실패한 차이를 확인. 정확한 regex/의존성·버전 원인 미확정이므로 시험용 `Dockerfile` 브라우저만 npm lockfile의 Chromium153으로 정렬, esbuild `target:chrome153`, `browser.version()` Gate 추가. 테스트 조건 완화 없음.
- AGENTS/FailureLedger/TestReport/TestPlan/Issue218/Decisions/Operation에 근거와 미확인 범위 기록. #218 OPEN, P1-A2 GO 보류, P1-B/C/D/운영 GHCR·G7·DB 미착수.

---

## 2026-11-03 — #218 / PR #221 CI #506 browser SyntaxError 검증·원인 국소화

- 정확 CI #506 (source `06d6bda...`)에서 앱 Quality/General Chromium/G7/Docker 전부 성공. 독립 CPU-only Proof `HARNESS_SCRIPT_REQUESTED → PAGEERROR_SYNTAX → A2_HARNESS_PAGEERROR:SYNTAX`로 Scene 본 시험 실패, 보조 3 PASS. 실제 DXF/DTO/Validator/Restore 미실행.
- `headless.spec.ts`의 Test-only esbuild IIFE Chromium 호환 `chrome115` target, 정확 bundled JS `vm.Script` syntax-only 체크 및 synthetic JS SyntaxError lexical category/line/column 안전 로그 추가. 기본 시험 실행·원본 Session/Role/Worker/Storage/CI resource/Required tests는 변경하지 않음.
- 원래 JS SyntaxError 토큰·번들 위치는 이전 로그 부재로 미확정; 새 CI 실행 후만 판정. P1-A2 GO BLOCKED, Issue #218 OPEN/P1-B/C/D 금지, GHCR 운영 게시 없음. [실측 #506](https://github.com/planner77/layoutManager/actions/runs/41561632191), [원장](FailureLedger.md).

---
## 2026-11-03 — #218 PR #221 CI #495 가상 페이지 Origin·초기화 Error 수리

- CI #495: Quality/Chromium/G7/Docker/UID10001·synthetic watchdog/위험 preflight PASS, CPU Headless 핵심 시험은 BUNDLE/TTF/Chromium 시작 후 `PAGEERROR_OTHER`로 `sceneA2` 미등록, `A2_TIMEOUT:HARNESS_READY` FAIL. 실제 DXF 변환/Validator 미실행.
- 임의 HTTP `p1-a2.invalid`을 potentially trustworthy `localhost`로 대체하고 script route served·SecureContext/UUID 검증, JS pageerror allowlist 즉시 실패, 정적 host 회귀 추가. 원인은 Crypto 관련 가능성이나 원본 JS 오류 분류 부족으로 확정 불가.
- Playwright 전체 시험/DTO·원본 파싱/full validator/Rootless CPU Container·read-only/network-none, Required CI 전부 유지. 변경은 시험 파일/문서뿐이며 P1-A2 GO BLOCKED, #218 OPEN/P1-B/C/D/운영 GHCR 미착수. [실측 #495](https://github.com/planner77/layoutManager/actions/runs/41558698574), [원장](FailureLedger.md).

---

## 2026-11-03 — #218 PR #221 CI #485 CPU-only Headless 변환 timeout 진단/안전 차단 개선

- CI #485: Quality/전체 일반 Chromium E2E/G7/Docker SUCCESS. 별도 CPU-only proof는 합성 위험 preflight PASS이나 실제 DXF→Scene 변환·검증 시험 180,000ms timeout FAIL, 내부 어느 단계에서 지연되는지 미관측. A2 GO 불가.
- 실험 브라우저의 allowlisted SOURCE/WEBGL/DXF_PARSE/SCENE_BUILD/CUSTOM_DTO/VALIDATE/RESTORE/RENDER milestone과 호스트의 Bundle/Font/Browser/Resource 로깅을 추가하고, launch/navigation/converter 비동기 deadline 및 last-phase error를 도입. 정지 Promise가 FAIL되는 회귀 추가.
- 테스트 skip·전체 timeout 증가·CI Required Gate 완화 없으며 Docker UID10001/read-only/network none/CPU·RAM 상한, 운영 SceneRepository/G7/Prisma/Compose/GHCR 기존 정책 불변. 실패 증거는 [CI #485](https://github.com/planner77/layoutManager/actions/runs/41555129727), [FailureLedger](FailureLedger.md) 참조. #218 OPEN / P1-A2 GO 차단 및 P1-B/C/D 진행 없음.

---

## 2026-11-03 — #218 PR #221 CI #479 원인별 수리(TS2322/EROFS 유사 ENOENT)

- Quality `headless.spec.ts:34 TS2322`: TTFLoader 타입 `string`과 브라우저 폰트 생성 정책의 `{en:string}` 간 데이터 모양 불일치. 기존 Node PoC의 guarded record 접근과 일치시키고 기존 Font/한글 정합 시험 보존.
- CPU-only A2 Docker 이미지/UID10001 검사 통과 후 `read-only` 컨테이너에서 Playwright 기본 artifact `/app/src/test-results` 생성 `ENOENT`; `outputDir:/tmp/a2-playwright-results`로 수정. read-only/비루트/네트워크 차단·자원 제한·Required CI 조건 불변.
- 실제 synthetic DXF→Scene 시험은 이전 CI에서 실행 전 실패. P1-A2 GO BLOCKED, #218 OPEN, 후속 P1-B/C/D·GHCR/배포 작업 없음. [CI #479](https://github.com/planner77/layoutManager/actions/runs/41551357571), [원장](FailureLedger.md).

---

## 2026-11-03 — #218 P1-A2 CPU-only Headless DXF→Scene 검증 실험 코드 (GO 대기)

- #208/#217 direct Node NO-GO 후속으로, 운영 기능과 분리된 `src/tests/a2/`에 실제 pinned DXFViewer + Chromium software WebGL(실험) DXF→Object3D→CUSTOM_DTO(full manifest/SHA/domain validator)→file/restore + 동일 synthetic browser 비교 설계와 테스트 추가.
- 실 synthetic AC1024/한국어 TEXT·MTEXT/2-level BLOCK/INSERT/LINE/CIRCLE/LWPOLYLINE/Unit·WCS, 2^18 확장량·cyclic BLOCK·unsupported Entity의 보수적 fail-closed preflight 및 Vitest 추가.
- 별도 CPU-only Debian/UID10001 Chromium 시험 이미지와 PR 전용 `a2-cpu-probe` required Verify 의존을 새로 추가. 기존 PR CI/G7/품질 테스트 정책 유지.
- AGENTS, Issue218, Requirements/Architecture/Decisions/Database/Logging/Operation/TestPlan/TestReport/FailureLedger/README 갱신. 기술 alternative B(Node parser+Three 변환) 미구현, A도 실제 실행/정합성 미검증. Worker/Job/G7/Auth/SceneRepository/Prisma/운영 Compose/GHCR 릴리스 미변경. **P1-A2 BLOCKED, #218 OPEN, 후속 P1-B/C/D 금지.**

---

## 2026-11-03 — #216 GHCR 복구 PR CI #476 TypeScript 테스트 타입 보완

- `issue216-ghcr-workflow.test.ts`에서 상이한 선택적 key를 가진 오류 주입 input union이 `Record<string,string>`과 호환되지 않아 TS2345. Runtime code/GHCR 검증 수용 실패가 아니라 CI Quality의 테스트 코드 타입 오류.
- 문자열 env override 유형을 명시한 `Record<string,string>[]`로 정확화. FAIL 원장 및 미실행 경계 유지, CI strict/테스트/기존 release source/tag·운영 데이터 변경 없음.

---

## 2026-11-03 — #216 GHCR immutable release recovery candidate

- Main PR #219 검증 CI #475 8/8 SUCCESS, Main squash `934e5561...` 및 annotated `v0.58.1` 태그 생성 확인. Main CI #138의 GHCR 상태 판정은 두 차례 `G7_RELEASE_REGISTRY_CHECK_FAILED`로 fail closed해 Build/Promotion이 미실행.
- 현재 #216 원인 분류 중 '원본 Buildx stderr 비노출'은 확정이고 '표준 `ERROR: REF: not found` 미인지'는 검증 대기 가설. Manifest exact-ref missing 분류·안전 진단 추가, 태그/원본 SHA 고정 복구 Gate와 OCI role/version/revision/amd64 검사를 구현 후보로 편성. 새 SemVer 강제 발행 대신 v0.58.1 immutable source 보존.
- Unit/Scope 회귀·설계/운영/FailureLedger 갱신. 복구 PR CI/새 Main GHCR 게시 결과 및 실 image digest는 아직 미확인; 실 운영 .env·DB/Volume/CAD 불변.

---

## 0.58.1 — Issue #216 신규 immutable 릴리스 후보 (2026-11-03)

- #212 Scene 수동 생성 실패 진단 및 #208 P1-A Node direct NO-GO 결과를 포함한 Main 코드의 새 이미지 게시를 위해 package/lock 0.58.1 동기화. v0.58.0 tag와 기존 App/Migrator digest 유지.
- G7 registry에 기존 0.58.0→0.58.1 COMPATIBLE edge 추가. Semantic zones schema ID/baseline/checksum 및 data/runtime contract 동일, 신규 SQL migration 없음. 0.56→0.57→0.58→0.58.1 전체 경로 검증.
- Main/tag GHCR release의 기존 pair 재게시 SKIP, 부분 pair HALT 및 source 불일치 HALT, 두 candidate digest 확인 후 버전 pair 승격 계약과 unit/통합/host Python 회귀 및 운영 문서 갱신.
- GitHub 원격 PR 후보 단계. PR CI 성공·Main GHCR 실제 digest·운영 .env/DB/CAD/Volume 변경 및 현장 수용 NOT VERIFIED/NOT PERFORMED. 자동 Scene Worker/Queue/UI는 #218 별도 미구현. [Issue216](Issue216.md).

---

## 2026-11-03 — #208 P1-A 검증 PR #217 병합, 전체 자동 Worker #218 승계·GHCR #216 별도

- PR #217 exact 기능 HEAD `5501770c6773980672b1e2c6f54ccaaaf21874d4`의 [CI #472](https://github.com/planner77/layoutManager/actions/runs/41524840539) **8/8 SUCCESS**, 리뷰 thread/미해결0·충돌0·Main behind0 후 [Squash `a4f040c`](https://github.com/planner77/layoutManager/commit/a4f040c641d6d7192caa711142bfb66cfcab825c). [Main CI Run41528536561](https://github.com/planner77/layoutManager/actions/runs/41528536561) 시작만 확인·완료 미모니터링.
- 직접 Node `three-dxf-viewer`의 WMF/RTF 브라우저 의존 NO-GO+안전 차단·DTO serializer/상태 도메인만 코드/합성 테스트로 수용. #208은 `SUPERSEDED_BY_#218 / closed:not_planned`, 전체 원래 자동 Worker·큐·목록 상태 요구 AC01–09는 [후속 #218](https://github.com/planner77/layoutManager/issues/218) OPEN.
- package/version `0.58.0` 기존 App+Migrator GHCR pair 유지, 새 immutable SemVer·G7 등록 업그레이드·OCI digest 게시를 [릴리스 #216](https://github.com/planner77/layoutManager/issues/216) OPEN에서 추적. 기존 릴리스 중복 게시 skip 정책, 이번 Main CI 시작만으로 신규 GHCR 게시 주장 금지. 운영 데이터·Auth/Writer·CAD/Volume 불변.
- 이번 사후 기록은 docs-only Main 변경, 새로운 런타임·GHCR 이미지 산출 대상 아님.

---

## 2026-11-03 — PR #217 / #208 CI #457: 직접 Node DXF 변환 NO-GO 및 unhandled rejection 차단

- [Run41520729471](https://github.com/planner77/layoutManager/actions/runs/41520729471)의 Quality Unit은 962/962 assertion PASS이나 pinned `three-dxf-viewer@1.0.44`의 `getFromPath` 하위 WMF/RTF 브라우저 전역 `window` 접근으로 비동기 **unhandled rejection 4건** 발생, CI 실패. Docker/TypeScript/Lint 정상, E2E는 미실행.
- `node-converter-poc.ts`: `NODE_DIRECT_DXF_STATUS=NO_GO_ASYNC_DOM_DEPENDENCY`를 도입하고 Node process에서 upstream 변환 호출 전에 `SCENE_CONVERTER_UNAVAILABLE`로 안전하게 종료. 오류 무시·window mock·partial Asset READY 금지.
- `scene-node-converter-poc.test.ts`: 잘못된 기존 positive Node-DXF assertion을 **실제 증거에 따른 NO-GO** expected failure로 바꾸고, 별도 pure Three Group→기존 CUSTOM_DTO full validator→restore 시험으로 하위 serializer 동작만 검증. Source/Font validation negative tests 유지.
- AGENTS/Requirements/Architecture/Decisions/Issue208/Logging/Operation/TestPlan/TestReport/FailureLedger/README를 최신 A1 NO-GO와 대안 headless/Node 파서 검증 대상으로 동기화. 운영 업로드·G7/Scene/Current/DB/Volume/Compose/릴리스 변경 없음. 수정 HEAD PR CI/후속 기술 GO/자동 Worker·목록 UI·Issue 종료는 별도 미검증/미구현.

---

## 2026-11-03 — #208 / PR #217 CI #445 Font stage 실패·빌드 독립 보완

- [PR CI #445 Run41517145247](https://github.com/planner77/layoutManager/actions/runs/41517145247) Quality Unit **959/960 PASS·1 FAIL**: Node Scene synthetic PoC가 `FONT_PREPARE/SCENE_FONT_UNAVAILABLE`로 중단. TypeScript/ESLint·Docker smoke는 성공, Browser/G7 E2E는 선행 실패로 미실행. root cause는 빌드 시 생성되는 `CadKorean.typeface.json`을 빌드 **이전** Unit에서 읽는 순서 불일치.
- `src/server/scene/node-converter-poc.ts`에 tracked `NanumGothic-Regular.ttf`의 TTFLoader 기반 in-memory TypeFace 준비 및 명시 `.json` path 호환, 안전 파일 형식/크기 한도 추가. `scene-node-converter-poc.test.ts`는 실제 TTF 입력으로 완전한 DXF→CUSTOM_DTO/restore 검사를 유지하고 누락 글꼴·손상 TTF/JSON·지원하지 않는 확장자 오류를 검증.
- AGENTS, Architecture, Decisions, Issue208, TestPlan/TestReport/FailureLedger/README를 실제 CI 실패에 맞춰 갱신. Viewer/기존 스크립트/DB/권한/Scene/Volume/CI workflow·GHCR 변경 없음. 새 CI 성공·Node CPU-only 완성·자동 Worker/목록 UI는 미확인/미구현.

---

## 2026-11-03 — PR #217 / Issue #208 CI #442 TS 수리·안전 타입 계약 보강

- CI Run41514760273 (`completed/failure`)의 Quality TS2345×1/TS2322×2 및 Docker의 동일 TypeScript 빌드 종속 실패를 분석. Reader/G7/Runtime·Docker Config 문제로 오진하지 않음.
- `node-converter-poc.ts`: 불신 Font JSON을 runtime guard 후 `FontLoader.parse` 입력으로 좁혀 실패시 공개 안전 코드만 반환.
- `scene-serialization.ts`: 실제 `preflightSceneRoot` 반환 4개 통계를 정확한 `ScenePreflightStats` required type으로 정의. 필수 개수를 임의 0으로 치환하거나 기하 검증·Scene cap을 완화하지 않음.
- `scene-build-diagnostics.test.ts` 및 `scene-node-converter-poc.test.ts`: numeric compile contract, malformed typeface/에러 비노출 회귀 추가. AGENTS/Issue208/TestPlan/TestReport/FailureLedger 갱신.
- 새 PR CI 시작 전 완료·Node CPU-only 실제 변환/OCI 수용·Worker/Queue/UI/배포/Issue 종료 **NOT VERIFIED**. P1-A 선행 게이트 유지.

---

## 2026-11-03 — Issue #208 P1-A Node CPU-only Scene PoC / 설계 게이트 (부분 구현)

- 신규 `node-converter-poc.ts`: pinned 실제 DXF→Three Object3D→CUSTOM_DTO/manifest validator→restore를 Node CPU-only에서 시도하는 격리 실험. 안전한 SHA/font/크기 실패 분류, synthetic fixture 실행형 Vitest.
- 신규 `scene-build-job.ts`: Phase/Job state 전이, READY pointer 우선순위, safe allowlist/backoff 및 unit tests. P1-B durable queue와 독립 Worker/게시·P1-C 도면 목록 상태/UI·P1-D Docker/Greenfield 배포는 **아직 구현되지 않음**.
- [Issue208](Issue208.md)/Architecture/Decisions/Requirements/Database/Logging/Operation/TestPlan/TestReport/FailureLedger/AGENTS/README 문서에 기술 게이트 및 미실행 증거 명시. 실제 CI 결과·CPU-only 실증/배포·현장 수용/Issue 종료는 NOT VERIFIED.

---

## 2026-11-03 — #212 PR #214 합격·Main 병합과 새 GHCR 릴리스 #216 후속

- 최종 PR CI #440 (Run41508339395) 8/8 SUCCESS; 앞선 #438 TypeScript TS18046 및 #439 Greenfield R3 상태 기대값 실패를 수리한 검증된 Source HEAD `ef83a210c16abe040c7ae451d14012a8469085b9`를 Main `1ba46dc4a2fd50e06ce84069fce98977c55632bf`로 동일 tree Squash. Issue #212 closed/completed. Main CI #130 시작 확인, 결과 모니터링 생략.
- 패키지 버전 `0.58.0`/기존 `v0.58.0` GHCR App/Migrator 이미지쌍과 운영 데이터는 유지. 중복 버전의 신규 이미지 게시가 자동 수행되지 않는 릴리스 공백은 [#216](https://github.com/planner77/layoutManager/issues/216)에 추적; 검증된 신규 release 버전/registry·digest 확인 전 #212 Scene 수정이 GHCR에 반영되었다고 주장하지 않는다.

---

## 2026-11-03 — PR #214 Greenfield E2E Scene 상태 문구 계약 보완 (#212)

- 실패 CI #439 / Run41504441240의 `typed-outlines.spec.ts:196`은 이전 상태 메시지 `원본 DXF 변환 완료`를 기다려 25/26 E2E에서 1건 실패. 신규 화면의 정상 `THREE_SCENE_ARTIFACT_READY`와 서버 미게시, fallback 부재 및 `three-dxf-viewer`를 검증하도록 테스트 수정.
- 런타임 UI/Scene 직렬화·한도·서버 게시·Source/DB/Current/G7 권한/CI 정책은 변경하지 않는다. 기존 #438 실패 이력 보존; 새 CI는 시작만 확인하고 결과 미모니터링.

---

## 2026-11-03 — PR #214 / #212 CI #438 TypeScript 테스트 보완

- `scene-build-diagnostics.test.ts`의 `unknown` rejection을 `ViewerLoadError` 런타임 guard로 확인하여 TS18046 3건의 신규 테스트 타입 문제를 수정했다. 안전 오류 코드/문구·비밀 비노출 검증은 유지하며 TypeScript strict/CI gate를 완화하지 않는다.
- 최초 실패 Run41463408681/Quality Job125338491789 및 별도 Docker 성공/Browser 미실행은 FailureLedger·TestReport에 보존한다. 후속 PR CI 시작만 수행하고 결과/현장/배포/GHCR 성공은 미확인.

---

## 2026-11-02 — Issue #212 수동 Scene 생성 단계 진단과 CUSTOM_DTO 검증 (PR CI 후보)

- Fixed: 3D 변환 실패를 `adapter-load:LOAD` 단일 코드로 감추던 브라우저 수동 Scene 경로를 phase·allowlisted code/숫자 통계와 정확한 상태로 분리. 실패 후 `dxf-viewer` 성공을 Scene Asset 변환 완료·저장 가능으로 오인하던 안내와 Save 조건 보완.
- Changed: `CUSTOM_DTO` 저장 전 중복 Three JSON 트리 할당/inspection 제거, 대신 기존 `validateStoredScenePayload`·manifest SHA/ID/typed attribute와 32MiB/node/scalar/depth 상한을 정확 적용. Optional index Warning은 필수 Scene 실패와 분리.
- Tests: 합성 단계/프라이버시/한도/fallback Unit 및 중첩 Scene ID/Geometry round-trip regression 코드 추가. 로컬/CI/현장 성공 **NOT VERIFIED**; PR CI 시작 후 완료 모니터링 생략.
- No schema migration/Source·Current 변경/G7 Auth·Writer 조작/GHCR 게시/실 CAD 반출. 서버 Worker·업로드 자동 생성·목록 상태는 #208, 현장 실 DXF/GPU는 #113/#193. [설계](Issue212.md), [원장](FailureLedger.md).

---

## 2026-11-02 — #211 PR #213 CI #436 실패 수정 및 Codex P2 체인 보고

- 정확 실패 Run41449453584: 기존 `GF-109-CI-CONTRACT` 정적 테스트가 새 통합 CLI로 대체된 첫 Compose 시작 명령을 찾지 못함(Unit 943/944, Docker Job SUCCESS). 실 CI의 승인된 신규 설치/재시작 + first-admin/CAD/영속 smoke 순서를 유지한 채 테스트의 12개 필수 단계로 갱신.
- #209 `g7-upgrade.py` stdout filter에서 사라진 등록 release `steps`를 검증된 `COMPATIBLE/MIGRATION` 안전 목록으로만 제공, 잘못된 chain/plan 해시는 통합 CLI에서 fail-closed; 실제 helper→frontend 직렬화 회귀 추가. 원본/DB/DDL/Registry/Writer0/Backup/Site Auth 변경 없음.
- 새 PR CI는 commit push로 시작하되 완료/성공·현장 수용은 확인 전 NOT VERIFIED. [FailureLedger](FailureLedger.md) / [Issue211](Issue211.md).

---

## 2026-11-02 — #211 G7 통합 호스트 배포 Frontend (PR 후보)

- `src/scripts/g7-deploy.py`: #109 최초 Greenfield·동일 릴리스와 #209 registered release upgrade를 분리/통합 안내하고 read-only 검사→해시 지문 승인을 요구한다. 업그레이드 후 App STOPPED, 별도 승인 start. Docker volume/project/network/이미지 pair/비밀 출력 경계를 유지한다.
- `src/scripts/test_g7_deploy.py` + PR CI py_compile/unit 및 disposable Compose smoke, `out/Issue211.md`와 관련 Requirements/Architecture/Decisions/TestPlan/Operation/Runbook 문서를 추가한다.
- DB Schema/registry/manifest 계약·Auth/Writer·업무 CAD 원본은 수정하지 않는다. CI 성공·GHCR 게시·현장 수용은 미확인, 병합/Issue 종료 없음.

---

# 0.58.0 — #209 Greenfield 등록 릴리스 업그레이드 (개발 후보)

- Added: 설치와 업그레이드 분기, 번들 compatibility/forward migration registry, preflight/plan/apply/status/isolated restore, DB/CAD 일관 복구 세트·private journal 및 manifest atomic commit.
- Fixed: PR #210 P2의 stopped WAL/no-sidecar 읽기 전용 사전 점검 및 readonly recovery 검증. private stable read copy와 live-WAL 실제 조회를 구분하고 Docker 회귀를 추가했다.
- Added: 실제 이미지 쌍·writer 정지를 검사하는 호스트 도구와 원인 코드/단계/복구 안내. 기존 Auth/인가·원본·Current·삭제 보호 계약은 유지한다.
- Compatibility: 최초 지원 source0.56/0.57→candidate0.58; 미등록 버전·과거 레거시·S3/Expert 자동 업그레이드는 BLOCKED. 이미 게시된0.57 이미지는 변경하지 않는다. 실제 검증/실패와 미수용 범위는 TestReport/FailureLedger를 따른다.
- Delivery: [PR #210](https://github.com/planner77/layoutManager/pull/210) 게시 및 PR CI 시작만 확인했다. 완료 모니터링은 생략하며 병합·Tag/GHCR·운영 업그레이드는 별도 승인/검증 전이다.

## 0.57.0 — #202 / #204 구현 후보 (2026-11-02)

- Added: 기본 도면 목록의 권한 기반 메모 제목·본문 검색, Version 단위 결과·일치 개수/최대3 미리보기 및 정확한 메모 링크. 빈 조건의 기존 조회·Current/전체 버전 계약을 유지한다.
- Fixed: 기준정보 이름만 저장할 때 다른 세션에서 변경한 상태·Site 종류를 덮어쓰지 않도록 변경 필드만 PATCH한다. UUID·부모·참조 데이터 불변 정책의 회귀를 보강한다.
- Tests: 전체924 Unit, 독립 General27/signed3 Browser, 이름·G7/감사·메모/구역/원본 보존 및1k/10k/100k SQL 계측을 검증했다. 실제 범위/실패/재시험은 TestReport/FailureLedger를 따른다. 로컬 코드·합성 후보를 수용했으며 새 PR CI 결과·릴리스는 미확인이다.

---

## 0.56.0 — Issue #196 의미론적 구역 (Main 병합, GHCR 게시 기동)


- Added: 층별 구역 ID·업무 메타데이터·부모 계층, Site 카테고리, Version/SHA/Scene별 Polygon mapping과 G7 권한·CAS·멱등 생성·감사·논리 삭제.
- Added: Viewer 구역 생성/목록, 기존 객체 Snap과 자유 WCS 입력, 계층 트리·상세·검색·표시·Bounds focus 및 공통 이동 패널 연계.
- Fixed (PR #200 CI/review): G7 OFF 구역 조회 생략, 일시적 조회 실패 후 수동 재시도 접근, 수동 Viewer 전환 중 진행 원본 공유. 실패 원장/재시험을 보존하며 버전0.56.0을 유지한다.
- Schema: 신규 빈 Greenfield 전용 baseline, 과거 설치 fingerprint 보존. 기존 운영 Volume 자동 이전 없음.
- 검증·제약: 단순 Polygon, 교차점 Snap 미지원, V2 자동 경계 이관 없음. 실제 결과는 TestReport/FailureLedger의 #196 기록을 따른다. PR #200 최종 CI 8/8 SUCCESS·Main ae928b4 병합·#196 종료 완료. Main CI 41339438989의 GHCR App/Migrator 게시 시작; 실제 게시 완료·digest·배포·현장 #113/#193 수용은 미확인.

---

## 2026-11-01 — PR #194 CI 시험 보완 (0.55.3 후보 유지)

- `TC-E2-E2E-001`이 메뉴 종료의 지연 포커스 복원과 경합해 Ctrl+Z를 input으로 보내지 못한 시험 순서를 보완한다. trigger 복원→input 포커스 확정 후 native 이벤트·전역 기본동작 비차단·Undo 불변을 검사한다.
- 실패 Run `41293959571`과 실제 재현/로컬 검증·새 CI 경계를 [FailureLedger](FailureLedger.md)/[TestReport](TestReport.md)에 누적한다. 제품 코드·Schema·API·배포 변경 없음.

---

## 2026-11-01 — #191 위치 기준정보 트리/상세 편집 (PR CI 후보)

- /masters 5열 카드 CRUD→반응형 계층 트리+선택 상세, 검색/비활성 필터/키보드/명시적 저장·확인·이력 링크.
- MasterRepository 신규 자식 생성 시 비활성 조상 검증 강화. API payload/DB schema/Version/Current/원본/Auth/Audit 미변경. Unit/Integration/Browser 테스트 갱신.
- 신규 검증 및 원격 PR CI 결과 NOT VERIFIED; GHCR 게시/병합·배포 아님. [설계/수용](Issue191.md).

---

## 0.55.2 — #81/#160 Owner Managed 코드 병합·릴리스 기동 (2026-11-01)

- PR #192 HEAD `3da74d76134e69924018e519ff4ce458e96c7487`, [PR CI 41281582636](https://github.com/planner77/layoutManager/actions/runs/41281582636) Verify/Docker 둘 다 SUCCESS, [Squash Main `b3fcf3eda19177f52e00c0191d5ffb9f333bb0e8`](https://github.com/planner77/layoutManager/commit/b3fcf3eda19177f52e00c0191d5ffb9f333bb0e8) 성공.
- [Main CI 41283558627](https://github.com/planner77/layoutManager/actions/runs/41283558627) 시작 확인, App 0.55.2/Migrator 0.55.2-migrate GHCR 실제 게시/OCI digest 결과 NOT VERIFIED. Epic #81/#160 코드 범위 closed/completed; S7 필드 #193 OPEN 및 #96/#113/#190 기존 미수용 유지. 사후 문서 업데이트는 GHCR 재게시 대상 아님.

---

## 0.55.2 후보 — Epic #81/#160 교차 무결성 (2026-11-01)

- 동일 Origin+Scene ID가 중복되면 Memo Session Snap 선택·이동·projection을 차단, 연결 메모 마지막 WCS 유지. S6 reset DB 조회 행의 ID 유일성 강화.
- 회귀 Unit 2개·설계/ADR/요구/시험/실패 원장 갱신. `src/package.json` / `src/package-lock.json` 0.55.2 일치, 기존 v0.55.1 GHCR tag 이동 금지. [세부](Epics81-160.md).

---

## 0.55.1 코드/합성 검증 완료 — PR #189 Owner Managed Squash Main (2026-11-01)

- PR CI [41278134690](https://github.com/planner77/layoutManager/actions/runs/41278134690) Verify/Docker 성공, Main Squash `19167bc3274ac7955ecb2935602f0404cd0a82bf` 및 [Main CI 41280051780](https://github.com/planner77/layoutManager/actions/runs/41280051780) 기동 확인. `v0.55.1`/GHCR App·Migrator 게시·OCI digest는 확인 전 NOT VERIFIED.
- #186 코드·합성 범위 `closed/completed`; 실제 DXF/GPU·frame/Heap·2PC 현장 AC는 #190 `OPEN/BLOCKED` 이관, #96/#113 유지. 이전 성능 수치로 개선이나 장기 leak-free 증명 불가.

---

## 0.55.1 PR-C 후보 — #186 Memo projection 및 Heap 진단 강화 (2026-11-01)

- 100-pin WCS 투영을 한 번의 CSS canvas rect 읽기와 단일 Three.Vector3 재사용으로 처리. 기존 단건 projection/legacy fallback 유지, React 동일 screen snapshot no-op.
- Three adapter dispose 시 Render controls 'change' listener와 큰 source/renderIndex/SceneAsset 참조를 명시 해제. 기존 Browser source·Scene·CAS·audit·작성자 정책 그대로.
- 0 Memo/100 Visible/100 Hidden pan frame p50/p95와 3회 Dispose GC heap/DOM/Worker/listener를 나눠 측정하는 Browser test 보완; pure 100 pin+candidate batch unit 추가.
- 실제 개선 수치, 이전 16.8MB Heap의 앱 누수 여부, GPU/VRAM/2PC Owner 수용은 **NOT VERIFIED**. #186은 필드 수용 전 Open 유지, #96/#113과 구분. 기존 v0.55.0 이미지는 변경하지 않음.

---

## 0.55.0 후보 — #172 Memo 동일 Site Editor 공동 수정 (2026-11-01)

- Site/Version/Role/Session/G7 서명 권한을 확인한 Editor는 다른 작성자의 영속 Memo 내용·좌표·일정/완료·표시/그룹·Anchor 수정 가능. Memo 논리 삭제는 작성자 또는 동일 Site Grant 가진 Admin으로 제한.
- SOURCE_ONLY의 타인 메모 Anchor 해제 EDIT 허용, ALL에서 타인 소유 Memo 일괄 삭제는 Site Admin에게만 허용. Group 작성자 자체 권한 유지, 그룹 제거 시 타인 메모 미분류 처리.
- Memo GET actor/canDeleteAny 표시 힌트, Viewer 삭제 버튼 비활성화·문구 정비, Signed G7 단위/Greenfield 두 브라우저 회귀 추가. 신규 DB Schema·원본 CAD·Renderer·release gate 변경 없음.
- **실행 증거:** 실제 새 PR CI/Owner Managed QA 완료 전 기능 수용 미확정. 기존 GHCR 0.54.x 태그 재사용/변경 금지, 2PC 현장 수용 별도(#96/#172/#113).

---

## 0.54.1 후보 — #37/#49/#50 Viewer/Logs 통합 신뢰성 (2026-11-01)

- Fixed: Viewer 실행 메뉴에서 비활성화된 링크 항목에 실제 이동·다운로드 href가 남지 않도록 fail-closed 처리. 활성 URL 명령과 기존 패널·원본/생성 선택을 유지한다.
- Fixed: 서버 로그 요청/작업 타임라인의 확인된 cursor 만료·영속 로그 저장소 오류에서 실패한 단계는 제거하되 별도 인가된 메인 목록은 유지. 인가 실패·알 수 없는 오류는 전체 로그 Row 폐기.
- Added: #37/#49 통합 합성 DXF·Generated Rotate/Undo/Redo·원본 SHA E2E, #50 Timeline 저장소 오류 Greenfield E2E, Viewer 메뉴 Unit, [통합 인수 문서](Epics37-49-50.md).
- Scope: 기존 Auth/Audit, CAD 원본/DB/Volume, #63 원시 컨테이너 로그 수집 제외. 새 CI·현장 검증은 NOT VERIFIED. 이 항목은 게시/Release 완료 기록이 아니다.

---

## 0.54.0 후보 — #91 R5b 보이는 메모 교환 파일 (2026-11-01)

- Added: 선택한 local/server Memo의 전체 한글 제목·본문을 GLB/embedded glTF의 PNG plane·핀·연결선으로 표현한다. 숨김과 포함을 분리하고 Memo-only 및 DXF/Generated 혼합, AUTO/수동 미터 글자 높이를 제공한다.
- Added: 같은 revision의 세션 projection 또는 canonical/BROKEN WCS 증명, 읽기 전용 snapshot, 서버 Memo GET의 호환 actor/Version/SHA/Scene envelope와 전후 선택 row 검증. 권한 실패 후 private 선택을 제거하고 local 선택을 보존한다.
- Fixed: 실제 Browser에서 발견한 메모 글자 수직 반전을 수정했다. 원본 정밀도 복구 불가 고지와 Version/SHA를 실제 artifact에 포함하고, 비가역 snap target은 마지막 WCS의 BROKEN으로 처리한다.
- Validation: BUILD2·typecheck PASS, whole lint0 errors/기존9 warnings, 전체unit131 files/883 PASS, 독립 QA General146 PASS, Greenfield21 PASS, Auth/Legacy 각1 PASS. 1k/10k LINE+10Memo 실제 load 계측을 포함해 LOCAL CODE+SYNTHETIC ACCEPT/Draft PR GO이며 게시·새 CI는 후속이다. 실패와 재시험, font/PNG 취소 및 heap 한계는 [TestReport](TestReport.md)를 따른다. 기존 Schema/DDL/운영 DB·원본·Current는 변경하지 않는다.

## 0.53.0 후보 — #91 R5a GLB / glTF 교환 파일 (2026-11-01)

- Added: DXF three-dxf-viewer의 렌더 레이어 및 확정 local/권한 있는 server Outline을 선택해 GLB 또는 embedded glTF로 내보내는 읽기 전용 기능. 원본 배치 baseline과 현재 Generated 기하를 구분한다.
- Added: 단위→미터·오른손계 XZ·중심/지정 원점, Layer별 제외 및 스타일 손실 사전 안내, 부분 산출 동의, 현재 actor/서버 내용 재검사, 취소 후 결과 폐기와 owned 자원 정리.
- Fixed during development: material-group 확장 정점의 사전 한도 누락을 독립 QA로 발견하고 복사 전 검증으로 보완. 실제 r171 exporter의 Lines/Points unlit 표시는 export-only material로 유지한다. 공개 로컬 내보내기는 보호된 Outline/Site 권한에 종속시키지 않는다.
- Validation: foreign Three guard 회귀31 PASS, 최종 전체unit127 files/858 PASS, 독립 QA 일반Browser128 PASS, Greenfield17 PASS, Auth/Legacy 각1 PASS, type/lint/build PASS(기존lint9 warnings). LOCAL R5a ACCEPT 후 Draft PR184 게시 및 정확9accf8b의 Verify/Docker CI SUCCESS를 확인했다. 실제 결과는 [TestReport](TestReport.md)를 따른다. 단일 Node 합성 계측을 Browser/GPU/실 CAD 성능으로 해석하지 않는다. Memo는 R5b 후속이며 #91 종료·병합·GHCR/배포는 아직 하지 않았다. 서버/API/DB/영속 Scene 형식 변경 없음.

## 0.52.0 후보 — #174 메모 스냅 선택·연결 유지 이동 (2026-11-01)

- Added:12 CSS px 안의 Endpoint/Vertex/Center 후보 선택과 명시 OFF, 키보드/터치용 목록,44px 핀 hit target. raw WCS와 선택 후보를 분리하고 동일 key/context를 다시 검증한다.
- Added: 세션 연결의 동일 target inverse 유지 이동 및 서버 anchor KEEP/DETACH reposition. 기존 Memo owner/Scene·Memo·target CAS/Audit를 유지하며 새 Schema는 없다.
- Fixed during development: 준비한 메모 의도의 Actor와 확정 Actor가 다른 client lifecycle 결함을 실제 RED로 확인했다. 직접 Session actor 증명 및 비동기 조회 generation 무효화로 보완하고 Root/독립 QA 집중 GREEN을 확인했다.
- Fixed: BLOCK renderer의 singleton Material을 유효한 전체 group coverage 조건에서 projection에 포함해 서로 다른 INSERT 후보를 유지한다. 외부 라이브러리/Source 권한은 변경하지 않는다. 개발 Auth 양성 시험은 owned disposable fixture의 opt-in clock으로 역행 환경을 통제하며 production guard를 유지한다.
- 후속 원격 검증: 정확 R4 `458d3da`의 CI41233433577 Verify/Docker SUCCESS. 아래 로컬 결과와 별도로 TestReport에 최종 CI815개 unit 및 Browser gate를 기록했으며 현장·배포 완료를 뜻하지 않는다.
- Validation: 기능/계측 로컬 수용 및 Draft PR GO. 최종 전체unit123/814, 일반Browser124, Greenfield13, Auth/Legacy 각1 및 집중/독립 QA 결과는 [TestReport](TestReport.md), 실패는 [FailureLedger](FailureLedger.md)를 따른다. Frame budget 초과와 두 번째dispose heap 증가 원인은OPEN이며 성능/장기누수·실 CAD/2PC·PR CI·GHCR/배포 수용은 아직 미완료다. 단일Viewer10k Memo 지원을 주장하지 않는다.

## 0.51.0 후보 — #71/#73 타입 지정 영속 외곽선 (2026-11-01)

- Added: 해당 Version/Site 권한으로 전역 활성 타입 카탈로그와 저장 외곽선을 조회한다. Reader는 조회, Editor 이상은 타입 지정 저장·수정·논리 삭제를 수행한다. 동일 사용자·Version·Idempotency-Key와 동일 정규화 요청의 재시도는 기존 결과를 반환하고 다른 내용은 409로 차단한다.
- Added: 서버 Snapshot을 참조하는 Viewer 타입별 트리·Overlay·선택·표시·내보내기. 서버 항목은 브라우저 GeneratedDocument Undo에 넣지 않으며 Scene pointer 변경에도 저장 기록과 WCS 연결을 유지한다. 모바일 도구는 좁은 화면에서 간결하게 표시한다.
- Export: 검증된 원본 기반 행은 Source-v2, 앱 WCS 행은 APPGenerated-v2 snapshot으로 분리한다. 교환용 APP ID는 새 UUID이고 서버 저장/Source 인증의 증명이 아니다.
- Schema: 새 빈 Greenfield baseline `202611010001`에 영속 타입/receipt 계약을 포함한다. 기존 운영 DB/볼륨 자동 migration은 없다. 현재 개발 후보 검증 범위와 전체 PR CI·현장 수용 잔여는 TestReport를 따른다.

## 0.50.0 기록 — #65 전역 외곽선 타입 관리 (2026-11-01)

- Added: Global OutlineType 목록·등록·수정·비활성화·복구 API와 기존 Viewer 이동 패널을 재사용하는 관리 화면. 서버 Admin/CSRF/활성 쓰기 권한, Unicode 이름 key·Unique, revision CAS 및 전용 append-only 감사를 적용한다.
- Schema: 당시 빈 Greenfield 신규 baseline에 OutlineType/OutlineTypeAudit와 실제 CadOutline 타입 FK를 추가했다. 과거 baseline/DDL/운영 볼륨은 보존하며 자동 migration은 제공하지 않았다. 당시 후속이던 타입 확정·영속 트리 사용은 위 0.51.0 후보에 구현했다.
- Validation: 전체 Vitest114files/760tests PASS, Production Build/Typecheck/Lint PASS(기존 경고11개), Greenfield 브라우저4/4 및 수정한 기존 Gate2files/4tests PASS. 일반 CAD 초기115PASS/2FAIL의 구404기대 수정 이력은 보존하며 별도 실행을 새 전체117PASS로 합산하지 않는다. 독립 QA26PASS와 실제 Migrator build·tmpfs 신규설치/재시작/FK PASS. 원격 CI·현장·배포는 별도이며 역할별 근거는 TestReport/FailureLedger를 따른다.

## 0.49.0 후보 — #60/#61/#62 운영 로그 조회 (2026-10-31)

- Added: 기존 G7 세션·Admin+logs:read·감사를 재사용하는 전역 로그 읽기 인가, 고정 private JSONL 조건 조회 API, bounded snapshot cursor와 정제 DTO.
- Added: 별도 운영 화면의 기간/레벨/출처/작업/상관 ID 검색, 최신순 목록·상세·시간순 타임라인, 명시 페이지 조회와 비활성/일부/만료/오류 안내.
- Docs: 잔여 18개 이슈를 의존 순서대로 PR 단위와 정책/현장/관리자 작업으로 매핑. 실제 DB/운영 권한·Compose/Volume/원시 로그 수집 변경 없음.
- Validation: 전체 Vitest 731/731 PASS 후 새 Proxy 보안6/6 PASS, 일반 CAD E2E117/117 및 통제 합성 시계 Greenfield3/3 PASS, 최신 Production Build/Typecheck/Lint PASS(기존 경고11개). 서로 다른 실행을 전체737회 단일 실행으로 합산하지 않는다. 실제 시계 역행 실패·fixture 조치·독립 QA와 PR CI/현장 잔여는 TestReport/FailureLedger에서 분리한다.

## [0.48.0 후보] Issue #55 / #56 브라우저 GENERATED 편집 (2026-10-31)

- #55: 기존 WCS XY GeneratedDocument Rotate 명령을 그룹 Pivot 계산, 수치 편집(+ = CCW), Canvas ↻ Ghost/ESC/PointerUp 확정, Undo 1단계에 연결. 기존 SOURCE/RENDER/mixed fail-closed, Hole/MultiPolygon 및 immutable base 보존.
- #56: `cad-generated-objects` 브라우저 JSON v2 Export/Import. Version/SHA/INSUNITS/UUID/Origin/Provenance/허용 rigid operations/Geometry/크기 검증, 전체 성공 시 atomic replace; 기존 #31 v1/typed v2 Legacy와 다운로드 호환 유지. 서버 업로드/자동 DB 저장 없음.
- 메뉴 위치는 #127 `도면` 그룹과 #138 기존 `작업 → 선택·편집 도구` 이동 패널을 재사용. `src/package.json` + `src/package-lock.json` 버전 0.48.0 후보. 회귀 및 구현 상세 [Issues55-56](Issues55-56.md). PR CI/현장 수용 결과 미확인.

---

## 0.47.5 — PR #177 Owner Managed 병합·GHCR Main 실행 인계 (2026-10-31)

- #139(UTF-8 vs stale ANSI_949 text index), #138(공통 Viewer movable Layer/Outline/Tools/TEXT Panel), #137(전체 도면 목록 Link + 미저장 Confirm) 구현·합성 회귀 및 [PR CI 41166539969](https://github.com/planner77/layoutManager/actions/runs/41166539969) Verify/Docker SUCCESS.
- 3 Codex P1 리뷰 답변/Resolved, Main 충돌 0. [Squash `82ebb4c8`](https://github.com/planner77/layoutManager/commit/82ebb4c8b953b96497e7b287d600d8f6a9f59af4), 관련 Issues #139/#138/#137 `closed/completed` (합성 코드 범위).
- Main [CI 41167762237](https://github.com/planner77/layoutManager/actions/runs/41167762237) release-scope SUCCESS / GHCR job 시작. **App/Migrator 0.47.5 이미지 게시 성공·정식 digest는 아직 미확인**. 기존 v0.47.4 및 실운영 Auth/DB/볼륨/현장 원본 변경 없음. 이 항목은 post-merge docs-only 증거 기록.

---

## 0.47.5 — PR candidate #139 → #138 → #137 (2026-10-31)

- #139 DXF $ACADVER/legacy ANSI_949 정확 판정 및 UTF-8/CP949 strict 한글 검색 회귀.
- #138 공용 MovableViewerPanel을 레이어/외곽선/도구/텍스트 검색으로 확대, M4 메모 호환 및 Canvas/검색 상태 보존.
- #137 Viewer 좌측 맨 앞 전체 목록 이동 앵커와 미저장 작업 확인. 서버/DB/Source/Auth 불변. PR CI 및 GHCR 미수행.
- 설계/테스트 [Issues137-139](Issues137-139.md).

---

## 0.47.4 — verified GHCR App/Migrator paired release (2026-10-31)

- [PR #176](https://github.com/planner77/layoutManager/pull/176) delivers #88 M6 persisted Memo share link and #90 M7 secure cross-drawing search. Release source Main `328bbdc0ca02649cc551a61962cec9e76816ccde` from successful [PR CI #349](https://github.com/planner77/layoutManager/actions/runs/41158289254).
- [Main CI #100](https://github.com/planner77/layoutManager/actions/runs/41159460418) **SUCCESS** with `v0.47.4` tag at release source; App `ghcr.io/planner77/layoutmanager:0.47.4`/`:latest` `sha256:fb608774450146144c0f47f0aa651df8d9b38d9166b005a366448dd9e9ea3140`; Migrator `:0.47.4-migrate`/`:latest-migrate` `sha256:aa9ed793289654b78ea39907e5145e810813956ad1c41669f6bfa81107c161e5`. The old `v0.47.3` release remains immutable.
- #88/#90 closed/completed (code/CI implementation scope only). No physical field G7/2-PC/100k search performance acceptance or production deployment included. These notes are docs-only post-release evidence, not a new GHCR image source.

---

## 0.47.4 — #88/#90 Release candidate (2026-10-31)

- Persisted Memo M6 URL/share/validated WCS focus and M7 G7 Site-scoped global DB search (see the earlier Unreleased section for details).
- Preserve published `v0.47.3` pair from PR #175. Advance `src/package.json` and `src/package-lock.json` to `0.47.4`; release eligibility requires new exact-head PR CI and post-merge Main GHCR evidence. **Not published by this candidate commit.**

---

## Unreleased — #88/#90 Memo URL + cross-drawing Search (2026-10-31)

- M6 #88: authenticated Version/SHA-pinned persisted Memo deep link, WCS camera focus and Tree highlight, hidden temporary display, Clipboard/direct-link fallback, bad UUID/renderer/Anchor fail-closed; reused existing Viewer grouped menu.
- M7 #90: Current-only-by-default dedicated CAD home Memo search, optional historical Version, location/group/author/status/due filter, Site/role/revocation-limited parameterized SQLite search endpoint, safe snippet and result → M6 focus link. No CAD raw Source fetch or new DB migration.
- Regression tests and design/operations notes added. **PR CI/Chrome/Typecheck/Build NOT RUN at this writing**, GHCR/Merge/Issue closure not performed; see [Issues88-90](Issues88-90.md) and [TestReport](TestReport.md).

---

## 0.47.3 — PR #175 merged Owner Managed, GHCR release pending (2026-10-31)

- [PR #175](https://github.com/planner77/layoutManager/pull/175) #85 M4 Memo Tree + #86 M5 optional schedule/completion merged from successful [PR CI #341](https://github.com/planner77/layoutManager/actions/runs/41142161238) (two successful jobs, exact head a6d3bdef). The earlier TS18047 and WebGL PNG exact-match regressions are repaired and documented in FailureLedger.
- Main Squash `c3e55a95ed2c7a61413e5b0577004252994fe988`; both implementation issues closed Owner Managed with deferred memo-parent hierarchy, existing-volume migration and site acceptance explicitly excluded.
- [Main CI #41145893248](https://github.com/planner77/layoutManager/actions/runs/41145893248) initiated expected App/Migrator v0.47.3 paired GHCR publication. Images/digests and CI success NOT YET VERIFIED; a later docs-only Main push does not change the runtime release SHA.

---

## 0.47.3 PR #175 — E2E WebGL layer restoration regression correction (2026-10-31)

- 2차 PR CI #41139632431: Docker/TypeScript/Lint/Unit/Next Build success, Playwright 101 passed / 2 failed due byte-exact Canvas PNG comparison after layer/fullscreen restoration. Added test-only normalized source-stroke similarity helper, retaining CSS fullscreen/Layer selection/Canvas identity/source request invariants. Related AGENTS, Decisions, TestPlan/TestReport and FailureLedger updated. New HEAD CI not yet verified; Main merge/GHCR/Issue close not done.

---

## 0.47.3 PR #175 corrective changes (2026-10-31)

- Correct strict TypeScript TS18047 x5 from first PR CI #41137913177 (and dependent Docker Next baseline failure); shared desktop movable Memo Tree with pointer/keyboard/reset and modal fallback (#138 P1).
- Fix local group assignment/deletion synchronization with MemoSession and search completion filtering (Codex P2 x2). Preserve old v0.47.2 one-row Anchor baseline for read-only runtime compatibility while maintaining exact schema checks.
- Three review threads replied/resolved; Unit/E2E/Greenfield compatibility tests and failure ledger updated. New PR CI will run on final HEAD; no GHCR or issue closure.

---

## v0.47.2 정식 GHCR Release 발행 확인 (2026-10-31)

- [#173](https://github.com/planner77/layoutManager/pull/173) Issue #84 Memo M3 자동 Session Snap·서버 영속 Attachment, #167 SOURCE_ONLY/ALL Origin Reset 코어 구현. [PR CI #332](https://github.com/planner77/layoutManager/actions/runs/41127321736) SUCCESS 및 [Main `59068a62ad8bb4e90b9d016ed0ddc0e6ae639ab7`](https://github.com/planner77/layoutManager/commit/59068a62ad8bb4e90b9d016ed0ddc0e6ae639ab7) Squash 완료.
- `v0.47.2` 태그 및 App `ghcr.io/planner77/layoutmanager:0.47.2`/`:latest` `sha256:45d6df2cdb2100d2cf6b20264f0a39bc407938902b1490492c4c5a29036a5c06`, Migrator `:0.47.2-migrate`/`:latest-migrate` `sha256:77841b57e0e44b80b914beacedb02e4ce81bef2d0acb4524c545a19d6e47d6ad` 동시 후보 검증·정식 pair promotion SUCCESS. [Main CI #95](https://github.com/planner77/layoutManager/actions/runs/41131717206) 최종 SUCCESS, [docs-only Main CI #96](https://github.com/planner77/layoutManager/actions/runs/41132397577) SUCCESS/GHCR SKIPPED.
- Issue #84/#167 코어 코드/합성 CI 종료, 잔여 UI/성능 #174, 정책 #172, Site/Auth/DXF/2PC #96/#113, Epic #160 S7 OPEN. 기존 운영 DB/Volume 이관 또는 실 CAD 현장 수용 미진행.

---

## 0.47.2 — PR #173 M3/S6 (2026-10-31)

- [PR #173](https://github.com/planner77/layoutManager/pull/173)에서 #84 Memo WCS 자동 Endpoint/Vertex/Center 12px 스냅, 임시 GENERATED/RENDER 세션 변환·Undo/Redo/삭제 복원, 영속 CadMemoAnchor 생성·권한·CAS·감사, 삭제된 Memo의 dangling Anchor 회귀 보완을 구현.
- #167 Source-only·ALL 초기화 메뉴/명시 확인 및 현재 Version 정확 ID·Revision 검증·단일 거래 soft delete+Audit, 원본 DXF/READY Scene/Current 불변. 신규 Greenfield `G7-GREENFIELD-ANCHOR-20261031-1` 별도 초기 스키마. 패키지·lock `0.47.2`.
- [PR CI #332](https://github.com/planner77/layoutManager/actions/runs/41127321736) 성공·Squash [`59068a62ad8bb4e90b9d016ed0ddc0e6ae639ab7`](https://github.com/planner77/layoutManager/commit/59068a62ad8bb4e90b9d016ed0ddc0e6ae639ab7). [Main CI #95](https://github.com/planner77/layoutManager/actions/runs/41131717206) release-scope Job `124324008108` SUCCESS, GHCR Build/push Job `124324087630` **in_progress/PENDING**. 릴리스 태그 `v0.47.2`는 merge commit `59068a62ad8bb4e90b9d016ed0ddc0e6ae639ab7`에 생성 확인. App/Migrator 실제 pair 게시 성공/OCI Digest는 이 문서 기록 당시 **NOT VERIFIED**, 이후 실제 CI/Registry 로그 확인 전 SUCCESS라고 주장하지 않는다.
- 잔여 #174 UI·성능, #172 Memo 작성자 정책, #96/#113 현장, #160 S7 별도. 기존 DB 이관 및 실제 운영 배포 미실시.

---

## v0.47.2 PR #173 M3 추가 보완 (2026-10-31)

- #84 임시 GENERATED / DXF_IMPORTED WCS 후보 ENDPOINT·VERTEX·CENTER 12px 자동 스냅을 구현하고, 브라우저 세션의 Target local anchor와 생성·렌더 Transform/Undo/Redo를 연결. Delete→BROKEN_ANCHOR(last WCS)·동일 ID Undo→복귀, SOURCE_ONLY 강제 해제, 명시적 WCS 확정, 임시 관계 저장/공유 불가 안내.
- #84/#167 Codex P1 수정: 개별 Memo DELETE 및 전체 초기화 시 dependent Anchor cleanup을 동일 SQLite transaction 내에서 실행해 이후 Outline/CAD 작업 불필요한 충돌 차단.
- 신규 Unit/Chromium E2E 작성; 실제 최신 HEAD CI 성공은 실행 결과 확인 전 보장하지 않음. 운영 DB/Volume Migration, 서버에 저장되지 않은 SceneWork 영속 전환, Field Approval은 제외.

---

## v0.47.2 구현 후보 — Issue #84 M3 / #167 S6 (2026-10-31)

- 업무 메모 FREE/ATTACHED/BROKEN_ANCHOR, 서버 영속 APP_CREATED UUID 및 인증된 SOURCE Ref 연결; Outline move/rotate/delete 시 종속 Memo world WCS/revision/audit 동기화.
- DXF_IMPORTED 기준 SceneWork만 복구하는 SOURCE_ONLY와 명시 확인 후 Current Version의 APP_CREATED/Memo를 한 서버 거래에서 soft delete 하는 ALL 초기화. 임시/영속 객체의 범위 분리, 원본 Scene/DXF/Current 불변.
- 별도 CadMemoAnchor 스키마 + 새 빈 Greenfield marker, 이전 business baseline 보존, 0.47.2 package/lock. 실제 CI/GHCR/현장 acceptance는 미확인. #172 타 작성자 Memo 편집 정책 미변경.

---

## v0.47.1 공식 GHCR 발행 — Issue #98/#83 (2026-10-30)

- 최종 PR #171 CI #316 SUCCESS, Squash Main [e1984e26](https://github.com/planner77/layoutManager/commit/e1984e26a8649f0ac2bce3b0cb74ce69b163441e); [Main CI #93](https://github.com/planner77/layoutManager/actions/runs/41064962451) SUCCESS.
- 신규 `v0.47.1` 및 `ghcr.io/planner77/layoutmanager:0.47.1`+`:0.47.1-migrate`·latest pair 게시 성공. 정확 SHA-256은 [FailureLedger](FailureLedger.md)에서 확인. 기존 `v0.47.0` 유지.
- Issue #98/#83 코어 구현 종료, #172·#65/#71/#73·#84·#96/#109/#113 후속 수용 별도. 현장 설치·기존 볼륨 이전·복구·Auth 활성화 미실행.

---

## 0.47.1 — #98/#83 CadOutline·CadMemo 별도 업무 영속 Release 후보 (2026-10-30)

- 기존 0.47.0 GHCR App/Migrator 정식 쌍을 덮어쓰지 않도록 `src/package.json`과 lockfile을 함께 0.47.1로 승격.
- 신규 빈 Greenfield에 CadOutline, CadMemo 및 불변 감사 테이블. 사이트/세션 검증, WCS 좌표, SOURCE SHA/Handle 확인, Revision CAS, 논리 삭제, 별도 영속 Overlay 및 메모 재접속 복원.
- PR #171 Codex P1/P2 세 건 보완, #311 strict TypeScript·#314 Vitest server-only import 실패 회귀를 보완하고 #315 두 Job 성공 확인. 버전 bump 이후 최신 CI 성공/병합/Main CI/GHCR 게시 사실은 각각 실제 관측하기 전 미확인.
- #65, #84, Editor 공동 편집 및 실 현장 이전/수용은 별도이며 운영 데이터/볼륨/DRM/S3 무단 변경 없음.

---

## #98/#83 업무 외곽선·메모 별도 영속 PR 후보 (2026-10-30)

- 신규 빈 Greenfield DDL에 CadOutline/CadMemo/CadBusinessAudit, 불변·append-only SQLite trigger와 Prisma 모델 추가. 기존 Scene·구 baseline fingerprint·서버 G7 인증 정책 유지.
- G7 ACTIVE Version-Site 읽기/쓰기, Memo 작성자-only 수정/삭제, Outline Site Editor 협업, Revision CAS/Soft Delete/감사. APP_CREATED 독립 WCS 기하와 서버 소유 SOURCE SHA/Handle canonical 검증을 분리.
- Memo Viewer: ACTIVE 재접속 서버 복원과 분리된 text/move 작업; OFF 기존 임시 M1 동작. Outline Viewer: 명시적 서버 저장, 개별 WCS Overlay, 이름/위치/회전/논리 삭제와 세션 Show/Hide.
- 타입 #65, 연결 Memo #84, 기존 볼륨 전환, QA/CI 결과 확인, 병합/GHCR/배포/이슈 종료는 별도.

---

## 0.47.0 후보 — #166 Scene S5 일반 객체 작업

- 원본 Handle 매핑과 독립적인 Three.js Stable ObjectRef 선택, 지원 WCS 2D 렌더 기하의 임시 APP_CREATED 외곽선 생성 및 기존 목록·편집·메모 소비 경로를 연결한다.
- DXF_IMPORTED 이동·회전·표시 차분과 전용 Undo/Redo를 immutable 기준 Scene·원본 DXF에서 분리한다. 혼합 Origin 변경은 전체 거절한다. 정밀 원본 SHA/Handle/canonical 검증은 명시 모드에서 유지한다.
- 렌더 기반 외곽선 provenance는 선택적이며 strict 원본 JSON 계약과 구분한다. 새로운 DB/서버 업무 API·운영 migration·배포는 없다. 실제 검증과 미실행 범위는 TestReport, 누적 실패는 FailureLedger를 따른다. PR CI 결과 확인 전 릴리스/수용 완료를 주장하지 않는다.

---

## 0.46.0 후보 — #164/#165 Scene Asset 영속화·Scene-first Viewer

- #168 Scene domain/custom DTO를 재사용하고, typed array·geometry·Origin/ID·Version/source SHA·문자 검색 sidecar를 서버/브라우저에서 검증한다. Local/S3 immutable bytes와 SQLite SceneAsset/CurrentScene CAS·Audit, 실패 후보 추적을 추가한다.
- 신규 Greenfield exact baseline과 별도 격리 SQL 후보를 추가한다. 기존 7-migration 경로 및 기존 exact baseline은 유지하며 실제 운영 DB에 적용하지 않는다.
- READY 재진입은 저장 Scene을 복원하고 원본 GET/converter/outline parser를 시작하지 않는다. 명시 변환·저장은 기존 도면 메뉴에 연결하고 missing/corrupt/incompatible 및 기존 레거시 경로를 구분한다.
- 기존 G7 권한·Site·CSRF·Audit를 재사용한다. APP_CREATED/#98/#83 독립 영속 API, S6 reset, 현장/운영 수용은 포함하지 않는다. 실제 실행 결과·실패 이력은 [TestReport](TestReport.md)/[FailureLedger](FailureLedger.md)를 기준으로 하며 CI 성공 관측 전 AC 완료 처리하지 않는다.

---

## 0.45.0 후보 — PR #168 Codex P2 Custom DTO 복원 보완

- `scene-custom-dto.ts`에서 정규화된 정수형 BufferAttribute의 원시 저장 타입과 normalized flag를 보존하고 타입·범위·오버플로·지원되지 않는 특수 Attribute를 명시 거부하도록 변경했다. 미기재 type의 구 PoC Custom DTO는 잘못된 결과를 만들지 않고 거부한다.
- `SC-08` Vitest 정상/음성 회귀와 TestPlan/TestReport/Decisions/FailureLedger를 갱신했다. 이전 PR CI 성공과 수정 HEAD CI 미검증 상태를 구분한다. 운영 API/DB·CAD·GHCR/배포는 변경하지 않는다.

---

## 0.45.0 후보 — #161–#163 CAD Scene S0/S1/S2

- 순수 SceneAsset/SceneObject/AppObject·manifest 계약과 검증기를 추가하고 Version/source SHA·schema/builder/renderer/frame·불변 생성 Origin/ID를 구분했다. 실제 adapter 렌더 트리와 GeneratedDocument에 연결하며 기존 SOURCE/GENERATED·Undo/Redo·메모/JSON 동작을 유지한다.
- 실제 `three-dxf-viewer@1.0.44` 합성 DXF에서 Three JSON·GLB·전용 DTO bytes를 생성하고 새 Browser 컨텍스트에서 복원하는 기본 Playwright 실험을 추가했다. 손상·scope·metadata·format·외부 자원·overlay 혼입 검증과 포맷별 충실도/크기/시간을 기록한다.
- 신규 DB/API·Scene 저장/cutover·S5 선택/편집 활성화·원본 변경·배포는 포함하지 않는다. 실제 시험과 실패/수정 이력은 [TestReport](TestReport.md), [FailureLedger](FailureLedger.md)를 기준으로 한다. 현재 PR 후보이며 CI/GHCR/현장 수용 완료 기록이 아니다.

---

## 0.44.2 후보 — #109 표준 Compose 신규 설치 및 최초 관리자 웹 설정

- 일반 Compose의 빈 볼륨에 최종 Schema를 생성하고 호스트 일회용 코드로 웹 최초 Admin 설정; 기존 권한·세션·감사를 유지하는 신규 설치 후보. 기존 DB 자동 삭제/이관은 하지 않는다.
- PR #159의 2차 CI 실패(`40946304142`): 익명 CRUD smoke를 기대하던 테스트를 현행 인증 Greenfield 설치/CAD/재시작 계약에 맞췄다. Native SQLite·레이어 감사 검증은 보존했다.
- 독립 로컬 QA에서 발견한 최초 Setup E2E의 전역 alert 모호성을 설정 폼 범위로 제한해 검증한다. API·보안 정책은 변경하지 않는다.
- 설치·개발 문서의 순서를 사업장 생성 → 본인 명시 Site Grant → 동·층 생성으로 정정했다. 상세 실제 검증은 [TestReport](TestReport.md), 누적 실패는 [FailureLedger](FailureLedger.md) 참조. PR 후보 유지; GHCR 게시·병합·현장 수용 완료 기록이 아니다.

---

## 0.44.1 후보 — #153 Greenfield 신규 설치

- 빈 독립 DB/새 CAD 볼륨에 최종 Schema와 G7 Auth/Role/Site/Audit 기능 구축, 예전 DB 데이터·HOLD·Migration 사용 안 함.
- 단발 Site seed/Owner 신규 서명/초기 Admin, 별도 보관 DXF를 수동 업로드.
- PR 후보 상태; CI·GHCR·현장 설치 완료 주장이 아님.

# ChangeLog

## 0.44.0 후보 — Issue #153 G7 운영 통합

기존 Auth/Session/Role/Site/Audit를 실제 Runtime API·관리 UI·CAD 거래에 연결하고 별도 서명 Runtime Gate와 격리 Migration/Restore 실행 경로를 추가한다. 실제 운영 활성화·정식 이미지/태그·병합·배포는 이번 작업에서 수행하지 않는다. 검증 결과는 TestReport의 #153 절을 따른다.

- PR #156 P2 보완: Site 비활성화의 영향을 해당 Site CAD 쓰기로 한정하고 다른 Site·로그인·Admin 재활성화 경로를 유지한다. Migration/Restore 강제 종료 후 실행 잠금과 HOLD를 통한 명시 복구 회귀를 추가한다. 미릴리스 0.44.0 후보 내 보완이며 실제 결과는 TestReport의 PR #156 절을 따른다.

## v0.43.0 후보 — Issue #82 세션 WCS 메모 및 Renderer UX (2026-10-28)

- MINOR 신규 기능. `three-dxf-viewer`에 session-local MemoDraft WCS XY 앵커·핀·레이블, 위치 drag/좌표 명시 확정·텍스트만 저장/ESC rollback·Version/SHA 격리, Source/Generated Tool 상호배타와 비지원 Renderer fail-closed 적용. #127 `작업 > 메모 추가/편집`과 하단 Drawer 재사용. 메모 영속, 사용자인증 및 공유는 #83 등 후속 비범위.
- `v0.42.1`은 기존 릴리스 태그이므로 앱/lock root를 `0.43.0`으로 정렬. 기존 App/Migrator Tag/Digest 이동 금지. Main CI를 통한 새로운 Pair digest·릴리스 게이트 및 실제 게시 결과 검증 필요.
- 버전 정렬 전 [PR #111 CI 40580691233](https://github.com/planner77/layoutManager/actions/runs/40580691233) Verify/Chromium/Legacy/Docker SUCCESS. 정렬된 **최종 HEAD PR CI는 미실행/미검증**, 그 결과와 최신 리뷰·Main 충돌 확인 전 병합 금지. 현장 CAD/GPU/운영 DB·Prisma/G7 Auth/Writer/Owner GO OFF.

## v0.42.1 후보 — Issue #57 공통 Logger·UploadDiagnostics 단일화 (2026-10-27)

- 기존 #18 구조화 Logger 재사용 및 업로드 별도 console JSON emitter 제거. Versioned Schema v1, 안전한 필드 allowlist/정적 Error code·category 재정제, `LOG_LEVEL`/`LOG_FORMAT` 단일 필터 적용. 공개 진단/첫 실패/요청 ID 계약 유지, 반복 성공 Health 200 debug-only.
- 일부 수동 CLI의 원시 Error 메시지 출력 제거; 단위 회귀 테스트 및 운영/개발 가이드 동기화. 최초 PR CI의 Migrator Logger→Catalog 누락에 따른 Docker smoke 실패를 COPY closure/Node import 사전검사/TC-LOG-MIG-001로 보완했으며 수정 HEAD CI 결과는 미검증. 기존 API 응답/DB Migration·Viewer·G7 Auth 활성화 및 로그 보관/조회 API/UI는 변경/추가 없음.
- 소스·PR CI 후보이며 CI PASS, GHCR 이미지 게시, 병합 또는 사내 운영 적용 완료가 아니다. [Issue57](Issue57.md), [TestReport](TestReport.md) 참고.


## v0.42.0 — #124/#126/#127 목록 고정·DXF 복구·Viewer 메뉴/Drawer (2026-10-27)

- 홈에만 앱 내비게이션·제목/작업·검색/Current·요약을 sticky로 적용하고 desktop 밀도·mobile 추가 필터와 동적 anchor/focus offset을 조정. 기존 #93 검색/URL/Current 의미 보존.
- DXF 기본 renderer를 three-dxf-viewer로 정렬, 유효한 explicit dxf 및 DWG LibreDWG 유지. 실제 renderer init/load 오류만 자동 dxf 대체 최대 1회, source/취소 오류 구분, 지역 loading UI에서 수동 탈출·동일 bytes 재사용·임시 작업 손실 확인.
- Viewer 두 정보 헤더·접근 가능한 설명, 도면/보기/작업 그룹 명령, Canvas와 독립적인 좌/우/하단 Drawer. 원본/Generated/Undo/레이어 상태와 수명주기 경계 보존.
- Release: PR #132 Squash main `f2c04bf`·v0.42.0, 최신 PR CI 40352404675/전체 Unit352·E2E86·legacy1/Docker 및 Main CI 40354233607 PASS. GHCR 앱·migrator 0.42.0 pair 게시·registry inspect, #124/#126/#127 completed 종료. DWG 고정 진단/실험 probe 보완, 독립 DWG4·focused13 및 실제 브라우저 200% 확대 검증을 포함한다. 상세 수치/digest·초기 실패는 TestReport U-ISSUES124-126-127-20261027/FailureLedger, 설계는 [단위 가이드](Issues124-126-127.md)·ADR-053을 따른다. #113 현장 수용과 운영 배포는 별도.


## Unreleased — Issue #108 G6 증거 매트릭스·합성 복원 검증 준비 (2026-10-26)

- Offline src/scripts/g6-evidence.mjs와 전체 NOT_RUN 예제, Unit TC-P4-G6-001~006 추가. 합성 SQLite(운영 CAD 기존 6개 schema migration)+local CAD/mock-S3 두 버전으로 backup→별도 G1 fixture migration dry-run→손상 주입→실복원 Integration TC-P4-G6-007 작성. 현장 Runbook/AC·TC/ADR/설계·시험 문서를 Issue108에 동기화.
- 새 HEAD 자동 Test/PR CI 완료는 아직 확인 전 NOT VERIFIED. 사내 Windows/WSL2 Nginx·PC 2대 실 E2E·실 S3/DB/CAD Backup/Restore, Owner G6 수용과 별도 #109 G7 Go/No-Go는 **NOT RUN/PENDING**. 운영 Auth/API/Prisma/DDL/Compose/Nginx/.env/실 DB/CAD/S3/GHCR 변경 0, 기존 익명 CAD GET 유지. [Issue108](Issue108.md).


## v0.41.1 후보 — Issue #106 G4 격리 Auth Grant/Audit Pair 이미지 (2026-10-26)

- G4 코드/테스트는 [PR #120](https://github.com/planner77/layoutManager/pull/120) 최종 HEAD `d4afaf0ae3cee51a172dad9305533d941daa5706`의 [PR CI 40253887969](https://github.com/planner77/layoutManager/actions/runs/40253887969) Verify·Docker 2개 Job `completed/success`, P1 2건 답변·Resolved 및 behind=0 후 squash 병합됐다. [Main CI 40254890094](https://github.com/planner77/layoutManager/actions/runs/40254890094) **시작 확인**; GHCR 실제 게시 완료와 구분한다.
- 기존 `v0.41.0`와 `0.41.0`/`0.41.0-migrate` GHCR Pair는 이미 게시된 불변 릴리스다. 본 후속 릴리스 PR은 신규 `0.41.1` 버전을 `src/package.json`·lock root에 맞춘다. 새 PR CI 성공 및 승인 후 Main에서 App/Migrator candidate digest 검증·paired version/latest 승격이 수행되어야 실제 게시로 판정한다. 새 CI 시작 전후 이미지 게시 성공을 선행 주장하지 않는다.
- 격리 Auth G4 외 운영 기능 활성화 0. 기존 익명 CAD GET/Viewer/파일·Current/Version/삭제 암호/실 DB·S3 불변, G7 #109 별도 Owner 승인 전 OFF. [Issue106](Issue106.md), [FailureLedger](FailureLedger.md).


## 2026-10-26 — #106 G4 격리 Role/Site/Version·Grant·Audit

G1~G3 기반 G4 비라우팅 서버 인가, Admin Grant/disable, 안전 append-only Audit, 테스트용 ShadowOutline CAS 및 TC-P4-G4-001~009 추가. 기존 익명 CAD GET/Viewer, 운영 Prisma/API·Compose/Nginx/원본·Version/Current·삭제 암호 및 GHCR 불변. 자동 시험 PASS/배포가 아니며 실제 운영 활성화 #109 G7 전 OFF. [Issue106](Issue106.md).


## 0.41.0 — Issue #105 G3 격리 세션 (후보, 2026-10-26)

- 비운영 로그인/초기 및 일반 암호 변경/logout, DB-backed 32 byte/hash-only 세션·8h/30m/최대 3개 원자 발급/회수, 현재 DB Actor와 정상 cookie/Origin/CSRF 검증을 추가했다. 상세 [Issue105](Issue105.md), 실제 구현·시험 상태는 TestReport를 기준으로 한다.
- 기존 G1/G2 fixture 계약을 재사용하며 운영 Auth Route/UI·Prisma/migrations/Compose/Nginx/DB·CAD 원본/Current/삭제 비밀번호 변경·활성화 없음. 기존 CAD GET는 익명 유지한다.
- 내부 기능 추가 MINOR 후보로 package/lock/README 버전을 정렬한다. PR CI 시작은 성공/병합/게시가 아니며 이번 요청에서 GHCR 게시·배포를 수행하지 않는다.

## v0.40.5 후보 — #104 G2 격리 Admin 최초 생성·복구 (2026-10-26)

- 이전 G2 코드 HEAD `f5f7ea2e`의 [PR CI 40234510320](https://github.com/planner77/layoutManager/actions/runs/40234510320) Verify·Docker Job 모두 **completed/success**. 이 성공은 아래 버전 정렬 전 HEAD의 증거일 뿐 새 HEAD의 PR CI 통과가 아니다.
- GHCR App/Migrator Pair는 기존 `v0.40.4` tag·digest를 재사용하지 않는다. 신규 `src/package.json`과 lockfile 루트 버전을 **0.40.5**로 정렬하여 새 Pair를 정식 Main CI가 게시하도록 준비한다. 격리 G2 서비스는 운영 Route에 연결하지 않았으므로 PATCH 릴리스 후보로 간주하고 **실 운영 인증/Admin/Prisma 활성화는 G7 #109 승인 전 OFF**.
- 새 HEAD PR CI Verify·Docker 성공/리뷰 0/main 무충돌 후 squash merge→Main CI의 `release-scope`와 candidate digest·Pair 승격이 시작된다. GHCR 배포/실제 게시 성공은 Main CI 시작만으로 보장되지 않는다. 승인된 현장 G6·G7 이후 운영 활성화 별도.

#103 G1 일회용 SQLite 계약을 활용한 명시 최초 Admin 단발 생성·복구/nonce·Session revoke, Linux Secret 권한 검증, 9개 Integration TC와 지정 운영 담당자용 비공개 SOP 템플릿 추가. **운영 API/Prisma/Compose의 인증 기능 활성화 없음.** 신규 GHCR v0.40.5 후보 package/lock 변경 외 운영 설정은 불변. 실제 GHCR 공개 게시 여부는 Main CI 결과 확인 전까지 NOT VERIFIED. [Issue104](Issue104.md).


## v0.40.4 — Issue #107 G5 경량 Preview 및 Viewer 정합성 (2026-10-26)

- PROD Nginx→App/DEV App 직결 **비운영** Preview, 독립 SQLite/CAD·네트워크, 정상 Health/CAD 목록·Viewer/content Read-Only Smoke 및 Unit·CI Compose config-only 검증 추가. 추가 침입·탈취 방어는 Owner 정책상 비범위.
- PR #115 구 HEAD d771d553 CI 40201366001 Verify/Docker 성공 이후 Codex P2 리뷰 4371142398에 따라 관리 화면을 Viewer로 오인할 수 있는 검증을 실제 /cad/versions/ID/viewer 요청으로 교정하고 Unit TC-P4-G5-007 추가.
- 기존 v0.40.3 GHCR pair를 재사용하지 않고 src/package.json/lock root 0.40.4로 정렬. 수정 HEAD PR CI [40224438075](https://github.com/planner77/layoutManager/actions/runs/40224438075), Main CI/GHCR App·Migrator Pair 게시 [40225537167](https://github.com/planner77/layoutManager/actions/runs/40225537167) 모두 성공, 태그 v0.40.4 확인. 실제 LAN 기능 E2E는 #108에서 NOT RUN.
- 기존 운영 Nginx/Compose/Auth/API/Prisma/DB/CAD/S3/원본 SHA·Current 불변. G6 현장 수용과 G7 별도 Owner 운영 승인 유지.


### #82 PR #111 — #99 Main 코드·정책 통합, ADR-053 재번호화 (2026-10-25)

- #99 실 DXF Private evidence gate/CLI, symlink path 보호, 테스트와 npm `verify:outline-acceptance` script를 최신 main에서 모두 유지. #99 실DXF ADR-052는 불변, #82 WCS Memo ADR은 중복 방지 위해 ADR-053으로 이동. 0.41.0(app/lock root)과 현 0.40.3 main 패치 이력을 구분하며 재게시·태그 이동·GHCR 승격 없음.
- 새 통합 HEAD CI에서 U1 shared Memo Dock 정정과 #99 Unit/Build/E2E 회귀를 다시 검증해야 한다. CI 시작은 PASS와 다름.


### Issue #82 / PR #111 — 2차 CI 77/78 E2E 회귀 U1/M1 계약 수정 (2026-10-25)

- 최초 lint 실패 교정 뒤 PR CI [40198344153](https://github.com/planner77/layoutManager/actions/runs/40198344153)에서 Typecheck/Lint/Unit/Benchmark/Build/Docker PASS, Chromium E2E 77 PASS/1 FAIL (U1 기존 dock 부재 assertion). Legacy SKIPPED.
- Memo M1 FREE WCS가 Source stable Handle 없이도 지원되는 현행 설계를 유지하며, U1 test assertion을 Memo status Dock과 Source/Outline 도구 미노출 개별 검사로 전환. dxf-viewer·DWG에서는 Memo disabled 검증, 무Handle DXF의 WCS 메모 생성 신규 TC-M1-E2E-006 추가. 원본 U1 기능/스크롤·ESC·레이어 테스트 유지.
- 제품 코드·앱 버전 0.41.0·API/DB/Prisma/Auth/원본 SHA/Current/GeneratedDocument/배포 정책 불변. 새 HEAD CI 미확인; 기존 실패 원장 보존.


### Issue #82 / PR #111 — 최초 CI ESLint 차단 및 편집 리뷰 보완 (2026-10-25)

- 기존 `1515eca` [Run 40196496297](https://github.com/planner77/layoutManager/actions/runs/40196496297) Verify Typecheck PASS/ESLint 2 errors FAIL, 나머지 Verify SKIPPED, Docker Job PASS. React ref/render 규칙 위반, E2E let→const, 불필요 lint suppression 제거.
- [P1 4370961641](https://github.com/planner77/layoutManager/pull/111#discussion_r4370961641) 기존 memo pin/list 접근 도구 독점, [P2 4370961642](https://github.com/planner77/layoutManager/pull/111#discussion_r4370961642) Drag click이 편집 폼 미저장 텍스트를 덮어쓰는 결함 수정. `TC-M1-E2E-004/005` 추가, 실패 원장 누적. 최신 CI 결과 전 NOT VERIFIED, 버전 0.41.0 및 기존 Source/DB/Auth/Current 불변.


## v0.41.0 — Issue #82 CAD 메모 M1 WCS 세션 Overlay (2026-10-25 / PR CI 검증 전)

- `MemoSession` 도메인(Version UUIDv4+SHA64/UUIDv4 local, NFC 제목·본문 유효성, WCS finite ±1e12, 100건 상한), `CadMemoOverlay` WCS 고정 pin+plain-text label, 클릭 자유 배치/위치 드래그 Ghost 취소·확정, 수치 이동과 텍스트만 별도 수정/삭제.
- `ViewerManager/ThreeDxfViewerAdapter` CSS px↔WCS Orthographic 변환과 카메라/Resize 갱신; M1 메뉴/툴을 Viewer shell에 연결하고 #40 Outline 생성/Generated 선택·Source hit-test와 분리. 메모는 Reload/Version/Renderer 전환에서 소멸하고 Auth/영속 저장이 없음을 명시.
- Unit 6/E2E 3 및 opt-in Benchmark 2(1k/10k synthetic DXF) 작성, [Issue82](Issue82.md)/ADR-053·Requirements/Architecture/TestPlan/TestReport/README/AGENTS 동기화. Native/실 CAD/GPU/100 Memo 성능 미실측. Typecheck/Lint/Unit/E2E/Build/Docker/PR CI 결과 **NOT RUN/NOT VERIFIED**(실제 완료 뒤 판단).
- `src/package.json`/`src/package-lock.json` root 0.41.0 정렬. DB/API/Prisma/Auth/Docker/Version·SHA/Current/원본·Generated edit·#2 설명 기능 불변, 영속 #83 별도 차단.


## Unreleased — Issue #99 PR #110 P1 보안 리뷰 보완 / GHCR v0.40.3 후보 (2026-10-25)

- 원 HEAD `6377426` [PR CI 40195335561](https://github.com/planner77/layoutManager/actions/runs/40195335561) Verify/Docker 모두 SUCCESS. 이후 P1 리뷰에서 실제 repo 외부 경로가 Symlink를 통해 repo 내부를 가리킬 수 있는 개인 정보/도면 SHA 기록 위험 지적.
- `private-acceptance-paths.ts`의 canonical 실제 경로 비교, 기존 별도 사내 출력 디렉터리 필수, 기존 Report/symlink 덮어쓰기 금지 및 `wx/0600`·쓰기 직전 부모 재검사로 보완. TC-P0P5-PATH-001~006 Unit 추가, Private E2E 연계. 2차 Run은 원본 성능/정확도 현장 수용과 분리.
- 기존 `v0.40.2` tag와 immutable 이미지를 재사용하지 않도록 신규 paired GHCR 발행 **준비 버전 `0.40.3`**으로 package/lock 정렬. 최신 HEAD CI, Main CI/GHCR 게시 및 현장 수용 여부는 별도 증거 확보 전 NOT VERIFIED. 영속 운영 Auth/API/Prisma/Viewer/원본 DXF/Current 기능 OFF 유지.


## Unreleased — Issue #99 실 DXF P0/P5 Evidence Readiness (2026-10-25)

- 승인 real DXF 3종/1k·10k·100k, Source audit SHA + Browser report Schema v2/5회, CAD WCS·면적 및 Source↔Render·BLOCK/OCS·지원 Matrix, 외부 GPU telemetry와 8개 조작/Owner SLA를 **비공개** manifest로 검증하는 fail-closed pure gate/CLI + TC-P0P5-001~008 Unit 작성.
- `test:outline-acceptance`는 승인 SHA·Repo 외부 report path 필수. 로컬 Three Browser의 box interaction 시간·rAF frame p95·WebGL identity를 계측하나 GPU 이용률/VRAM은 외부 장비 검사. 기존 `audit:outline` source-only와 공개 synthetic benchmark 분리 유지.
- Owner 현장 샘플/SLA/실측/서명 **NOT RUN/BLOCKED**, `READY_FOR_OWNER_REVIEW`는 합격 아님. 기존 CAD 원본/SHA/Current/Version, DB/API/Prisma/Viewer Adapter/GHCR/Docker/인증 런타임 불변, 앱 버전 0.40.2 유지. [Issue99](Issue99.md), ADR-052, TestPlan/TestReport.


## Unreleased — Issue #96 비활성 인증·Scope·세션·감사 도메인 (2026-10-25)

- D1~D6 Owner 세부 정책/ADR-051 반영. UserAccess/Version↔Site deny-first 권한, .env 단발 Admin 계획, local scrypt password, 8h/30m/3개 session, 세션 귀속 CSRF/로그인 시도 제한, Audit allowlist/365일 cutoff, Unit TC-P4-D1-003~012 코드 추가.
- 인증/영속 API·DB/Prisma/Migration·Docker/Compose·Viewer/원본/Current·GHCR **변경 없음**. 사용자 기능이 아직 비활성이므로 package 0.40.2 유지. 실제 Typecheck/Unit/PR CI/사내 LAN·복구 검증 성공 여부는 증거 확보 전 NOT VERIFIED.



## v0.40.2 — Issue #97 / P4-D2 DXF 서버 Canonical·강체 이동/회전 오프라인 검증기 (2026-10-25)

- 새 `server/outline/transform-attestation.ts`: 기존 v1/v2 canonical JSON과 편집 D2 확장(baseGeometry/ordered Translate·Rotate/pivot/최종 geometry/선택적 affine claim)을 **독립적으로** 검증. 불변 DXF bytes SHA/Version/INSUNITS·Stable Root Handle·0.02 tolerance·CONVEX/PRECISE Polygon/Multi/Hole은 서버 재계산, scale/shear/reflect/Z/nonfinite/oversize/미지원 child instancePath·BLOCK/OCS fail-closed.
- 1e9 WCS 인근 작은 Polygon의 면적 상쇄를 줄이기 위해 서버 canonical attestation과 순수 Geometry 계산의 링 면적을 상대좌표 삼각형 방식으로 변경. Unit TC-P4-D2-001~009 추가. [ADR-050](Decisions.md), [Issue97](Issue97.md), TestPlan/TestReport.
- 신규 게시용 앱 버전 **0.40.2**로 정렬(이전 GHCR v0.40.1 앱·마이그레이터 Pair 이미 게시되어 동일 버전 태그 재사용 금지; 기존 서버 Route/DB/Prisma/Viewer 기능 활성화 없음). D1 #96·D3 #98 및 실DXF #99 현장 게이트 불변. 실제 CI/로컬 시험 결과 확인 전 **NOT RUN**, 이미지 게시/운영 적용 아님.

## v0.40.1 — Issue #93 도면 목록 Current 기본 유지·이전 Version 검색 복원 (2026-10-25)

- #45의 '홈 항상 Current-only/토글 없음' UX를 조정. 기본 조회는 **Current-only**, 검색 영역에 **현재 버전만 표시** 단일 버튼(기본 ON) 복원, OFF에서 이전/현재·Current 미지정 Location 도면까지 목록에 표시·검색. 기존 #16 Current 드롭다운 복원 없음.
- `versions=all`을 홈 전용 검색 모드로 도입하고 기존 `/?current=false`는 홈에서 전체로 정규화. `/api/cad-files?current=false`는 이전 버전만 조회하는 기존 API 계약 그대로 유지. 중복/모드 충돌 조회 거부. 토글/검색/페이지 링크/뒤로/새로고침에서 검색 조건과 `pageSize`·모드 지속, 기본 Current 초기화.
- 도메인 `drawingListParams/drawingListUrl`, UI `ListFilters` GET forms, Unit/Integration/Chromium E2E(검색·페이지네이션·Current 교체·API 분리) 보강. DB Schema/원본 bytes/SHA·Current 0~1/Renderer·인증·외부 API 변경 없음.
- 검증: 코드·시험 작성, 실 실행 **NOT RUN** (원격 Github Connector 및 로컬 checkout/DNS 제한); PR CI 성공 및 릴리스/게시 추정 금지. [Issue93](Issue93.md), [ADR-034-R1](Decisions.md), [TestPlan](TestPlan.md), [TestReport](TestReport.md).

## v0.40.0 — Issue #54 E4 GENERATED WCS 이동·그룹 이동 (2026-10-25)

- DXF three-dxf-viewer에 이미 선택된 확정 외곽선의 WCS 수치 입력(ΔX/ΔY) 및 경계 Drag Ghost Preview→pointerup 단일 Translate·Undo/Redo 추가. 다중 동일 Delta, Polygon/MultiPolygon/Hole, WCS bounds/hit/Tree/JSON 동기화. `$INSUNITS` 0/누락은 단위 미상 표시.
- SOURCE/혼합·숨김·중복·stale·NaN/Infinity/과도한 이동 fail-closed. ESC/Space Pan/2차 Touch/PointerCancel/LostCapture/Blur/Zoom/Fit/Resize/Renderer 전환에서는 Preview/Stage/GPU 해제. Area Selection/Source/Worker/기존 트리·삭제를 보존.
- 신규 TC-E4 Unit 4건/E2E 3건 작성, `out/Issue54.md` 및 Requirements/Architecture/ADR-047/TestPlan/TestReport/README/AGENTS 갱신. CI/실도면 검증 전 NOT RUN. 원본 DXF bytes/SHA/Layer/Current·Server API/Prisma/권한/DB/배포 계약 불변.

## v0.39.0 — Issue #53 E3 생성 개체 안전 삭제·다중 삭제 (2026-10-25)

- 생성 확정 Polygon/MultiPolygon/Hole의 단일·다중 삭제를 Toolbar·Tree 행·선택 Canvas 우클릭·Canvas 초점 Delete/Backspace로 제공. 명칭/개수 모달로 Confirm/Cancel, ESC/modal 취소 무변경, 원본·혼합 선택 거부 및 E2 Version/SHA/UUID·동일 선택 재검증 유지.
- U6 레거시 이력 없는 `deleteSavedOutline/discardLegacy` 제거: 모든 삭제가 E2 원자 `Delete(ids)`와 Undo/Redo로 통과. Deleted GPU group dispose, Tree/Canvas/JSON 동기화, selected stale ID 제거, 생성 ON/OFF 별도 모드 정책 유지. Source/Preview/DB/API·DXF bytes/SHA/Layer/Current 불변.
- Unit TC-E3-UNIT-001~005·Chromium E2E TC-E3-E2E-001~003 작성, #43/Manager 회귀 갱신. 실행기 checkout 실패로 로컬 타입 검사·Unit/Build/E2E/실 CAD/GPU **NOT RUN**. 새 PR CI/릴리스 성공과 혼동 금지. [Issue53](Issue53.md)/[TestPlan](TestPlan.md)/[TestReport](TestReport.md).


### v0.38.1 / PR #80 — 이미 최적화된 이미지에서 CI false failure 방지 (P1 리뷰, 2026-10-25)

- 최초 [PR CI 40170910369](https://github.com/planner77/layoutManager/actions/runs/40170910369) 최초 HEAD `6a35660`의 Verify/Docker PASS. 후속 [P1 리뷰 4369963432](https://github.com/planner77/layoutManager/pull/80#discussion_r4369963432)에서 모든 PR에 이전 중복/positive saving을 요구하면 정상 후속 PR도 막는 결함을 발견.
- Docker layer audit는 baseline에 duplicate가 있던 transition에서는 SHA/positive size saving 필수, 이미 없던 PR에서는 package SHA/native/no-dup을 계속 확인하고 delta는 참고로만 보고한다. Python 미래 PR regression fixture를 추가. 새 HEAD PR CI 성공 전 결과를 PASS로 재사용하지 않는다.


### v0.38.1 — Issue #67 웹 Standalone better-sqlite3 중복 COPY 계층 안전 제거·계측 (2026-10-25)

- Docker `runtime`에서 `.next/standalone` 이후 별도 `node_modules/better-sqlite3` COPY 제거, Prisma/native dynamic trace 유지. Native `.node` 유무와 `better-sqlite3` 메모리 DB 사용 가능 여부가 image build-time gate. Database schema/API/Viewer 및 #66 migrator/Compose/GHCR paired release 계약 불변.
- Python Docker 실제 `docker save` TAR layer package path/SHA-256 identity/중복 bytes + negative synthetic fixture, 비압축 `docker inspect .Size`, history/du, 원본 TTF·파생 한글 typeface·LibreDWG JS/WASM raw/gzip proxy 및 top20 server traced files. gzip TAR는 GHCR OCI 압축 층 크기가 아님.
- PR Docker CI disposable `/data` master 등록/DXF API 업로드→migrator 재실행/app 재시작→health/Current/content 조회/삭제 후 404. 기존 Typecheck/Lint/Unit/Build/Chromium E2E/Legacy migration/정적 자산 검사 유지. Package/lock 0.38.1 동기. **작업 시점 신규 image 절감·PR CI 성공·GHCR OCI compressed 수치 및 현장 수용은 미측정/NOT VERIFIED**. [Issue67](Issue67.md), [TestPlan](TestPlan.md).


### v0.38.0 / Issue #52 QA 보완 (2026-10-25)

- 테스트 helper의 공유 Polygon 참조가 deep-copy mutation으로 후속 fixture를 오염시키던 원인을 `structuredClone` 격리와 fresh fixture assertion으로 수정. 제품 validator/Ring closure 검증, 앱 버전 및 기능 동작은 변경하지 않음.
- 독립 로컬 gate Unit 202/202, Typecheck/Lint/Build, Chromium E2E 65/65, Legacy migration 1/1 PASS. PR CI 성공·로컬 Docker·실 CAD/GPU/배포를 주장하지 않음. 상세 [TestReport](TestReport.md) / [Issue52](Issue52.md).

### v0.38.0 / PR #79 Typecheck 차단·P2 무결성 보완 (2026-10-25)

- 첫 CI `40168296155`의 E2E 테스트 Event TS2339 2건을 input keyboard type 좁히기로 보완. 뒤 Verify 단계 SKIPPED, 별도 Docker SUCCESS 보존.
- 고 WCS 면적 계산, Undo 복원 용량 정책, staged command 최신 선택 검증 및 TC-E2-UNIT-006~008 추가. 새 CI/실도면 검증 전 성공 미주장.


## v0.38.0 — Issue #52 E2 생성 개체 Document/Undo·Redo 기반 (2026-10-25)

- `GeneratedDocument`를 Version·SHA 기반 브라우저 메모리 단일 상태로 도입: E1 UUID, legacy local-N, 기준 WCS Geometry·provenance, transform/visible/edit flag 유지. Overlay Scene/Hit/Tree/기존 임시 JSON은 Document에서 투영하며 GPU 그룹 증분 갱신/dispose.
- Generated-only/전체 선택 검증과 원자적 Delete/Translate/Rotate 도메인 명령(후속 E3~E5 UI 미구현), preview-independent stage/commit/cancel, Undo/Redo 최대 100단계·추정 16MiB 및 Redo 분기 무효화.
- Viewer Undo/Redo 버튼과 Ctrl/⌘+Z·Ctrl/⌘+Shift+Z·Ctrl+Y(입력 native 우선), Session 작업 소멸 안내. 원본 DXF/DB/서버 API·Source 인덱스 변경 없음; #31 P4 보안 Gate 유지. 
- Unit/Chromium E2E 시나리오·[Issue52](Issue52.md)/ADR-044/Requirements/Architecture/TestPlan/TestReport/README/AGENTS 문서 갱신. 로컬/현장 검증 NOT RUN, PR CI 성공은 확인 전 주장하지 않음.


### PR #78 / 최초 CI 보완 — v0.37.1 버전 유지 (2026-10-25)

- [Run 40167191799](https://github.com/planner77/layoutManager/actions/runs/40167191799): TypeScript/ESLint PASS, Vitest **187 PASS/1 FAIL** (`TC-IMAGE-003` 이전 `node scripts/run.mjs deploy` 기대와 새 migrator `tsx scripts/deploy.ts` 불일치); Unit 실패로 이후 Build/E2E/Legacy SKIPPED. 기존 테스트를 실제 분리된 migrator entrypoint와 Compose 생명주기 계약으로 개정, `TC-IMG66-010` Migration→Backfill 순서 회귀 추가.
- Docker Job 별도 SUCCESS: linux/amd64 **1,336,572,597→578,862,325 bytes**, 비압축 **56.69% 감소**, gzip tar proxy **462,720,650→212,574,989 bytes**. OCI GHCR 계층 및 실제 운영 복구 실측은 미완. 기능 Dockerfile/DB/API/버전 변경 없음, 최신 HEAD CI 결과 전 전체 PASS 주장 금지.

## v0.37.1 — Issue #66 독립 migrator 경량화 (2026-10-25)

- Build: 원 `src/package-lock.json` 고정 전체 의존성에서 migrator 전용 runtime manifest를 생성하고 오프라인 prune해 단 한 번 실행하는 `migrator` 타깃에 필요한 CLI/native 및 DB/backfill source만 복사. 웹 `runtime`/schema/Viewer/API·원본은 변경하지 않는다.
- CI: PR base migrator와 신규 migrator의 linux/amd64 비압축 이미지 크기, history, `du`, gzip proxy 비교 및 강제 실패·Compose smoke 강화. 30%는 soft target. Main GHCR version pair가 실제 게시된 후 linux/amd64 OCI 압축 layer 중복/공유 digest를 측정한다.
- 기존 `migrate` Compose 성공 의존, /data, UID 10001, Debian glibc/OpenSSL/CA, tag/digest pair와 candidate→public 순서, 업그레이드/롤백 절차 유지. **실제 Docker/PR CI/OCI 계측 결과는 실행 전 NOT VERIFIED.** [Issue66](Issue66.md), [TestPlan](TestPlan.md), [Operation](Operation.md).
## v0.37.0 — Issue #51 E1 원본/생성 통합 선택 (2026-10-25)

- 생성 Overlay의 CSPRNG UUIDv4 세션 참조/Origin·Version·SHA 계약과 전용 Generated 객체 조회 추가. v1/v2 다운로드의 local-N은 그대로 유지.
- #31 SOURCE SpatialIndex/Layer/Renderer 검증을 유지하면서 GENERATED Polygon/MultiPolygon/Hole의 화면 hit, 왼→오른쪽 포함/오른→왼쪽 교차, Ctrl/⌘ 토글을 SelectionController로 통합. 트리 선택/표시·숨김과 강조/카운트 동기화.
- Pan/원본·생성/생성 전용/#40 외곽선 소스 선택 모드 분리. SOURCE/혼합 선택은 readonly, GENERATED-only는 향후 로컬 편집 대상; 실제 명령은 #52~#55. Server/DB/Source DXF 불변.
- Unit/E2E 코드 및 Issue51/Architecture/Requirements/ADR-042/TestPlan/TestReport/README/AGENTS 동기화. 로컬 시험 NOT RUN, PR CI 성공 미확인.


## v0.36.1 — Issue #74 Main CI 실행명 안정화 및 명시적 GHCR 릴리스 (2026-10-25)

- 한 줄 Squash commit은 `MAIN CI | #Issue | 요약`, 커밋 본문이 있으면 긴 문자열 대신 `SUBJECT-ONLY-REQUIRED | run N`을 표시한다. #34 정상 표기 유지, #35/#36의 불필요한 본문 노출 회귀 방지.
- 사용자의 **GHCR 게시 지시**로 패치 버전 `0.36.0 → 0.36.1`을 `src/package.json`과 lockfile 루트에 동기화한다. 기존 `v0.36.0` 태그는 움직이지 않고 main `release-scope`의 정상 runtime change 판정 → 신규 `v0.36.1` 태그 및 앱/마이그레이터 쌍의 digest 검증·게시 경로를 사용한다. 실제 게시 성공은 Main Job 확인 전 **NOT VERIFIED**.
- 관리자 Squash 기본 메시지 변경(`PR_TITLE/BLANK`)은 [#76](https://github.com/planner77/layoutManager/issues/76)에서 별도 추적한다. 실제 app/DB/원본/런타임 의존성/배포 파이프라인 작업 단계는 불변. 이전 [PR CI 40163919324](https://github.com/planner77/layoutManager/actions/runs/40163919324) 성공은 **버전 변경 전 HEAD만** 검증함. [Issue74](Issue74.md), [FailureLedger](FailureLedger.md).

## v0.36.0 — Issue #43 U6 브라우저 세션 외곽선 목록 (2026-10-25)

- DXF three-dxf-viewer 상단 외곽선 목록 토글·우측 도킹 트리/legacy grouping, 임시·개수·종류 표시, 키보드 접근성, compact 320px, 메뉴 포커스 복귀.
- SavedOutline Overlay 개별/그룹 표시·숨김, 선택 및 WCS Polygon/MultiPolygon Envelope 확대·독립 강조; CAD Source Layer/Worker/기하 불변, ON 도구에서만 개별 임시 삭제. Adapter local ID 단조 증가, Session 100건 제한, Reload/Version 폐기.
- Unit/E2E 코드·Issue43/AGENTS/README/Requirements/Architecture/ADR-040/TestPlan/Report 동기화. #65/#31 P4의 Admin/Server API/영속 저장 미승인 유지. PR CI 전 실행 결과 NOT RUN.


## 2026-10-25 — Issue #68 GitHub Actions 실행명 개선 / 메타데이터 GHCR 게시 제외

- Added: PR CI, Main CI, Release의 최상위 `run-name`; 수동 PR CI `issue_ref` / `run_description` 입력. 신규 PR/squash 제목은 `#Issue | 설명`, 이슈 없는 경우 `NO-ISSUE | 설명`, 비정형은 `ISSUE-UNKNOWN`으로 표기한다.
- Release safety: 신규 `release-scope` Job이 main의 Markdown/Workflow YAML만 포함하는 변경을 감지하면 GHCR Publish Job을 skip한다. Tag push 및 런타임 변경은 기존 GHCR 이미지 pair 계약을 유지하며, 확인 불가능한 비교 기준은 게시 전에 실패 처리한다.
- Compatibility: 기존 workflow trigger/권한/concurrency/이미지 페어 빌드/게시 Step은 불변, 단 조건부 게이트 Job 추가. 앱 version 및 database 변경 없음. 새 Run에서만 적용되고 CI/게시 성공을 의미하지 않는다. [Issue68](Issue68.md), ADR-038, [Operation](Operation.md).


### v0.35.0 / PR #70 — 첫 Chromium E2E 회귀 보완 (2026-10-25)

- 초기 [Run 40157734271](https://github.com/planner77/layoutManager/actions/runs/40157734271)은 Unit/Lint/Build/Docker PASS, Chromium 57 PASS/1 FAIL, legacy migration SKIPPED. 원인: #31 기존 테스트의 두 번째 Canvas drag가 U5 확장 도크 사용 후 스크롤된 페이지의 **음수 Y**에서 시작.
- [test `a5d9f843`](https://github.com/planner77/layoutManager/commit/a5d9f8430e06fe3b223dc97157c917ac6e793394): 두 Canvas 실제 드래그 전 `scrollIntoViewIfNeeded` / viewport 확인, selection/geometry assertions 유지. 런타임/DB/API 변경 없음.
- 실패 로그·Artifact 보존: [FailureLedger](FailureLedger.md). 수정 HEAD의 CI 성공/운영 배포는 확인 전 미확정; SemVer `0.35.0` 유지(아직 병합되지 않은 PR 테스트 교정).


## 0.35.0 — 2026-10-25 / Issue #42 U5 타입 연계 안전 선행 (PR CI 미검증)

- `outline-assignment.ts`: 현재 DXF Version/SHA/scope 바인딩, active 타입 검증·이름 NFC/기본 이름·ID 독립 계약 추가.
- `SavedOutline`, ViewerManager/Three adapter, Viewer UI에 타입 지정 메타데이터 및 이름 입력 경로 추가. **#65 실 서버 타입 카탈로그 미구현으로 U5 typed 확정 disabled**, #41 lab 타입은 연결하지 않음. U3 구형 미분류 브라우저 임시 확정은 유지.
- JSON v1 legacy export/parser 보존 및 typed/mixed v2 추가; source Handle·geometry·kind 독립 유지. Unit/E2E gate 시험 코드·AGENTS/README/Issue42/Requirements/Architecture/Decisions/Database/TestPlan/Report 동기화.
- 영구 저장/API/Prisma/DDL/IdP/RBAC/Audit·트리뷰 없음. 실제 사용 가능 판정과 Test PASS는 #65/#31 P4 승인 및 PR CI/현장 검증 전 보류. 상세 [Issue42](Issue42.md).


## v0.34.0 PR #64 검증·병합 및 릴리스 시작 근거 (2026-10-25)

- [PR CI 40154979531](https://github.com/planner77/layoutManager/actions/runs/40154979531) SUCCESS: Typecheck/Lint/Unit·Integration/Synthetic Benchmark/Build/Chromium E2E/Legacy Migration E2E/Docker. 직전 실패 [40153913566](https://github.com/planner77/layoutManager/actions/runs/40153913566)는 원장에 보존; 시안 alert locator 및 HTTP UUID P2 수정 검증.
- PR #64 → main [squash merge 7da613d1](https://github.com/planner77/layoutManager/commit/7da613d1ed9e2893849a3c3a7f0931d4f32ff850), 변경 버전 v0.34.0. [Main/GHCR workflow 40155833554](https://github.com/planner77/layoutManager/actions/runs/40155833554) **시작 확인**, 완료·digest·태그 게시 실증은 미확정.
- 원 이슈 #41은 범위 분할로 닫되, 실제 Admin 영속 API/DB/RBAC/Scope/감사/외곽선 typeId 연계는 미구현·Owner 승인 대기하여 [#65](https://github.com/planner77/layoutManager/issues/65)에 이관. 운영 Admin 기능 완료로 표현하지 않음.


### v0.34.0 / PR #64 — 첫 CI E2E 실패·HTTP UUID 리뷰 교정 (2026-10-25)

- [Run 40153913566](https://github.com/planner77/layoutManager/actions/runs/40153913566) Chromium E2E **55 PASS/1 FAIL**(프로토타입 error alert + Next route announcer 중복 locator), Legacy migration SKIPPED; TypeScript/Lint/Unit/Benchmark/Build/Docker PASS. [FailureLedger](FailureLedger.md).
- Corrected: `TC-U4-E2E-PREVIEW-001` alert locator를 prototype scope로 한정, 일반 사내 HTTP의 `crypto.randomUUID` 부재는 CSPRNG `getRandomValues`→UUIDv4 fallback으로 해결. [P2 review](https://github.com/planner77/layoutManager/pull/64#discussion_r4369348797) 및 `TC-U4-UNIT-005/006`, `TC-U4-E2E-HTTP-003` 신규 회귀. 코드 [`b389b66e`](https://github.com/planner77/layoutManager/commit/b389b66e11a34ad6fa737fc5ff760277d192797a).
- No change: v0.34.0 버전, Renderer/Source/Viewer/DB/관리자 권한 게이트. 수정 HEAD의 새 PR CI **결과 확인 전 NOT VERIFIED**.


## 0.34.0 — 2026-10-25 / Issue #41 관리자 최상위 외곽선 타입 비영속 안전 시안

- Added: 타입 계약 및 순수 NFC/trim·중복·길이·sortOrder·UUID·revision CAS 시뮬레이션·비활성/복구 도메인, `/lab/outline-types` **비영속 React UI 시안**, UNIT/E2E 회귀 스위트. 브라우저 reload 시 데이터 삭제.
- Blocked intentionally: **실 Viewer 관리자 메뉴 disabled 유지**, 계정/Admin RBAC·Scope·Audit 결정 전 `/api/outline-types` CRUD, DB migration, 영속 저장, 외곽선 typeId FK, 트리/분류 기능 미구현. 단순 시안을 관리자 기능 완료로 표시하지 않는다.
- Compatibility: Viewer/Renderer/Canvas/레이어/기하 #31·#40, CadFileVersion/원본/Storage 불변. `src/package.json`/lockfile 루트 버전 0.33.0→0.34.0. [Issue41](Issue41.md), ADR-037 및 관련 기준 문서 갱신.
- QA: 신규 TC-U4-UNIT-001~004, TC-U4-E2E-PREVIEW-001/GATE-002는 **코드 작성됨, 로컬 NOT RUN**, PR CI 결과 모니터링 전 NOT VERIFIED.


## 0.33.0 — 2026-10-25 / Issue #40 외곽선 생성 메뉴 ON/OFF U3 (PR CI 검증 전)

- Added: `ViewerMenuBar` 외곽선 토글 ON/OFF + 접근성 상태/지원 사유. 정상 DXF+three-dxf-viewer+검증된 Source↔Render 매핑/64-hex Version SHA에서 ON→select/하단 도구, OFF→Pan/Worker·미확정 Preview·Selection 취소 및 안내. 기존 확정 Overlay·JSON 다운로드 유지(OFF 읽기 도크).
- Safety/Compatibility: #31 Geometry/Worker/source audit/hidden layer/ESC 우선순위·#38/#39 앱셸·Canvas/Zoom/Source 유지, reload/Renderer/Version 간 격리, stale Promise guard. Overlay visibility/영구 DB API/권한/관리타입/트리 구현 제외. Version `0.32.0 → 0.33.0`, `src/package-lock.json` 동기화.
- Tests/Docs: TC-U3-UNIT-001~003, TC-U3-E2E-001~003, 기존 #31/private/#38 테스트 조건 갱신, [Issue40](Issue40.md), [ADR-036](Decisions.md), Requirements/Architecture/TestPlan/TestReport/README/AGENTS/Issue31 갱신. **typecheck/lint/unit/build/Chromium/실 CAD는 새 PR CI 증거 전 NOT RUN**, 성공 판정하지 않는다.


### PR #48 첫 CI 실패 및 P2 리뷰 보완 (2026-10-25)

- 실패 Run [40149077671](https://github.com/planner77/layoutManager/actions/runs/40149077671): TypeScript PASS, ESLint `react-hooks/refs` FAIL(+ `exhaustive-deps` warning), Unit/Build/E2E SKIPPED, Docker runtime PASS. [FailureLedger](FailureLedger.md).
- 수정: Ref 접근이 렌더 과정으로 전파되지 않도록 `useCallback`/정적 Renderer JSX 및 안정적인 load effect dependency. Space Pan은 캔버스에만 적용, 버튼 포커스에서는 Space 클릭을 허용(#48 P2 리뷰). E2E Enter ON → Space OFF → Space ON 및 Space+drag 회귀 추가.
- 수정 후 PR CI는 새 HEAD에 대한 **검증 전**, 처음의 성공 단계를 이 HEAD의 PASS로 재사용하지 않는다.

### PR #48 2차 CI Chromium E2E 실패 및 Fixture/기대 수정 (2026-10-25)

- [Run 40150085136](https://github.com/planner77/layoutManager/actions/runs/40150085136): TypeScript/ESLint/Unit/Benchmark/Build PASS; Chromium E2E 52/54 PASS (2 FAIL); Legacy migration E2E SKIPPED; Docker runtime PASS.
- #31 E2E가 reload 후 기본 OFF인 상태에서 선택 도구 렌더를 기대하는 회귀 테스트 불일치를 수정하여, OFF/도구 부재를 먼저 확인하고 다시 ON 뒤 선택 개수 0을 검증.
- #40 E2E용 합성 `LWPOLYLINE`에 필수 group `90=4`가 없어 dxf-viewer parser `n must be greater than 0 vertices` 실패. Autodesk DXF Reference 기준으로 두 Square Fixtures의 vertex count를 추가. 실제 앱/Geometry/Worker 변경 없음. [Issue40](Issue40.md), [FailureLedger](FailureLedger.md) 참조.
- 코드 [`fd1f4613`](https://github.com/planner77/layoutManager/commit/fd1f4613c1cc69b2f383c7cc4129a8d95d70ec39) 이후 새 PR CI 결과는 **NOT VERIFIED**. 이전 성공 체크를 수정 HEAD 성공으로 오인하지 않는다.

## 0.32.0 — 2026-10-25 / Issue #39 레이어 메뉴·도크 U2 (PR CI 검증 전)

- UI: U1의 단일 `layerPanelOpen` 상태를 메뉴/내부 접기에 연결. 가능한 경우 레이어 도크 host를 유지하고 숨김 시 내부 panel만 닫아 `aria-controls` 대상으로 유효하게 유지. 접기 버튼 삭제 후 메뉴에 포커스 복귀 및 키보드 Enter/Space 재열기.
- Compatibility: 기존 체크박스/전체 선택·해제의 실제 `ViewerManager.showLayer` 및 Canvas/Source/줌 상태, #25 CSS/native 진입, 모바일 도킹/검색/외곽선 도구 유지. 미지원 Renderer/DWG/0 layer/로딩/오류에서 메뉴 disabled 및 aria-controls 제거. DB/API/migration/원본/의존성 변경 없음.
- Tests: Vitest `TC-U2-UNIT-001` 강화 + Chromium `TC-U2-E2E-001~003`(패널·레이어 독립/포커스/320px/Renderer/reload/모의 native/zero drawable) 신규 작성. **로컬 CI/실 CAD 검증 NOT RUN**. PR CI는 생성 이벤트에서 시작하며 통과 판정 전까지 결과 미검증. [Issue39](Issue39.md).

## 0.31.0 — 2026-10-25 / Issue #45 Current-only 도면 목록 (PR CI 결과 확인 전)

- Changed: `/` 목록은 Current Version만 서버에서 조회. 초기·검색·초기화·검색 필터·페이지네이션·과거 `current=false` URL에서도 Current-only 결과/count 유지. 최신 버전이 Current가 아니라면 표시하지 않음.
- UI: #8의 `현재 버전만 표시` 토글/전용 컴포넌트 제거. Current-only 요약/빈 상태 문구, `위치별 버전 관리` 링크 및 기준정보 층별 `버전 이력` 진입 추가.
- Compatibility: `GET /api/cad-files?current=false` 기존 API와 Location 상세 전체 버전/Current 변경·삭제·직접 Viewer/원본 다운로드 유지. Location Current 0~1개 및 DB schema·원본 불변.
- Test: TC-LIST-045-001~003, Workflow/Link/Name 회귀 갱신, 관련 요구·설계·운영 문서/ADR 추가. **최초 PR CI #40142618328: Typecheck PASS, ESLint FAIL(신규 JSX apostrophe 2건), Unit/Build/E2E SKIPPED, Docker PASS**. `69e6b175`에서 escape 처리 및 리뷰가 지적한 `TC-ISSUE-001/LIST`의 비Current 홈 선택 회귀 보완. 새 HEAD 결과 미검증. [FailureLedger](FailureLedger.md), [Issue45](Issue45.md), [TestReport](TestReport.md).


## 0.30.0 — 2026-10-24 / Issue #38 앱형 Viewer 메뉴바·도킹 셸 (PR CI 시작 전)

- Added: `ViewerAppShell`(CSS/native 공통 shell, left/center/right docking host, mobile compact panel, 하단 도구, status), `ViewerMenuBar`, 독립 `ViewerAppState` reducer, U2/U3/U6 확장 계약.
- Changed: 기존 #17 fullscreen layer panel을 controlled dock으로 전환. 상단 레이어 메뉴에서 보이기/숨기기를 제어하되 실제 layer visibility·Canvas/zoom·원본 다운로드 상태는 보존. 검색 패널의 controlled 열기/ESC 처리, selection→search→native→CSS ESC 우선순위 명시.
- Compatibility: 기존 Renderer(dxf-viewer/three-dxf-viewer/libredwg-web), version URL, #31 브라우저 임시 결과/JSON, #25 native 사용자 활성화/immersive policy 및 DB/API/schema/CAD bytes 유지. Outline ON/OFF·tree·Admin 관리는 후속 이슈까지 메뉴 비활성.
- Tests: U1 state Unit + 2 DXF Renderer/손상 DWG/모바일/레이어/ESC Playwright 신규 작성, #31 회귀 수정. **실제 검증 NOT RUN**. 상세 [Issue38](Issue38.md), [FailureLedger](FailureLedger.md), [TestReport](TestReport.md).


## 0.29.0 — 2026-10-17 / Issue #25 도면 Viewer 기본 immersive 진입 (PR CI 전)

- PR #36 E2E 회귀 보완: Run `38974687861`에서 40 PASS/4 FAIL (도면 원본명 중복, 설명 a11y label 누락, FONT 2 Renderer 일반 모드 버튼 기대). 원본명 중복 제거, 설명의 표시 및 접근성 계약 복원, FONT E2E의 fullscreen→normal 전환 절차 추가. TypeScript/ESLint/Unit/Build/Docker 성공은 이전 HEAD에 한정하고 수정된 HEAD의 검증은 새 PR CI 대기.

- PR #36 보완: 최초 CI `38963238965`의 ESLint `react/no-unescaped-entities` 2건을 JSX escape로 해결. P2 native fullscreen top-layer에서 global loading spinner가 숨겨지는 구조적 문제를 같은 Viewer shell 자손 spinner로 방지. 지연 reload/native 상태 합성 E2E (`TC-ISSUE25-002`) 추가. **보완 후 PR CI 검증 전**.

- Added: 목록·Location·공유/직접 Version URL·새 탭·재로딩의 CSS fixed `100dvh` viewport 전체 화면 기본 진입; 모든 Viewer DXF 2종/DWG 1종 공통 적용.
- Added: immersive shell 안에 파일명/Version·원본명/위치, DXF Renderer, zoom/fit, 레이어/텍스트 검색/외곽선, 원본 다운로드, 링크 복사, 상태·오류·재시도, 일반 Viewer 종료/목록 복귀 표시.
- Changed: 브라우저 native Fullscreen API는 명시적 버튼 클릭 시에만 시도. native 해제/ESC와 앱 CSS immersive 종료를 별개로 관리. HTML/Body scroll lock, app header inert/focus cleanup, 모바일 dvh 대응.
- Compatibility: 기존 링크 Renderer query·Version UUID/원본 API, DB/마이그레이션·Viewer Adapter 기능 호환. Renderer 변경/Resize/원본 요청/cleanup은 기존 계약 유지.
- Tests: TC-ISSUE25-001 2종 DXF E2E 및 기존 Viewer/Layer/Search/Outline/Link/Metric/DWG regression 코드를 변경. **PR CI 및 실제 현장 수용은 아직 미확인**, PASS로 기록하지 않음.
- Details: [Issue25](Issue25.md), [TestPlan](TestPlan.md), [TestReport](TestReport.md).



## 0.28.3 — 2026-10-16 / Issue #31 P0/P5 보완과 P4 원본 검증 사전 계약 (PR CI 전)

- Fix: 미지원 BLOCK 내부 자식이 있어도 root INSERT가 stable=true가 되는 오매핑을 차단, 512-샘플 상한을 초과한 대형 ARC/CIRCLE의 chord tolerance 위반을 거부.
- P4 trust boundary: immutable DXF SHA/Version/Unit/고유 Handle 검증과 서버 재계산 Polygon symmetric-difference 검증 모듈, 변조 방지 Unit 추가. **실제 API/DB/인증/영구 저장은 Owner 정책 미승인으로 미구현**.
- P5: PR CI의 synthetic 1k/10k/100k 벤치마크 확대, private real-DXF Playwright 5회 Browse/Select/Mapping/load p50·p95/Heap test config, 결과 파일 Git/Docker 제외.
- Tests/Docs: P0 fail-closed·P4 canonical attestation Unit, 재현 프로토콜/운영 체크리스트 및 요구·설계·테스트 문서 갱신. CI/실 DXF 수용은 미확정.


## 0.28.2 — 2026-10-16 / Issue #31 Production PRECISE Worker import 수정 (PR CI 전)

- Fix: `polygon-clipping@0.15.7`의 Webpack ESM default export로 `union` 호출하여 v0.28.1의 named-export warning을 해결하도록 수정.
- Build/Release: `scripts/run.mjs`에서 unresolved import/export 경고는 Next Build exit 0이어도 fail-closed; PR·Docker 공통 안전장치.
- Test: default import/Union 면적/빌드 warning Unit, Production E2E PRECISE Worker 계산→확정→JSON 좌표·면적·SHA 확인, PR CI synthetic 1k benchmark smoke.
- P0/P5: 100MiB 이하 UTF-8 ASCII 현장 DXF의 read-only private source audit 명령(원본·경로 미출력). 현장 정확도/100k GPU는 여전히 별도 수용.
- P4: 영속 DB/API/인증 변경 없음 (Owner 정책 승인 전). 신규 PR CI/실도면 운영 수용은 미확정.


## 0.28.1 — 2026-10-16 / Issue #31 후속 P0/P5와 P4 기초 (PR CI 전)

- Fixed: top-level DXF Source Handle/type/layer/WCS box와 THREE rendered Object3D 1:N bbox 합산 대조. 미렌더·불일치 도형 선택을 제외하고 UI에 진단 수를 표시.
- Performance: bounded spatial tile index, giant Entity overflow 및 광역 선택 fallback, Worker source-index/render audit/spatial build 시간 표시. 1k/10k/100k synthetic CPU DXF benchmark CLI 추가.
- P4 foundation: Version/SHA/정상 Handle/Polygon JSON의 검증 함수·Unit 추가. **Server outline DB/API 및 별도 인증은 미구현**, Owner 승인 대기.
- QA: mapping/spatial/JSON validator Unit 및 DXF Viewer mapping E2E 추가. PR CI/실도면·GPU 성능 PASS 미확인.



### 0.28.0 / PR #30 CI #55 Workflow E2E 회귀 보완 (2026-10-16)

- Typecheck/ESLint, 136 Unit·Integration, production Build, Docker smoke 및 신규 TEXT/MTEXT 검색 두 Browser E2E가 PASS. 기존 Workflow E2E 1건은 44개 도면/25개 기본 페이지네이션에서 과거 등록일(2026-09-08) Version을 첫 페이지에서 찾는 기대가 잘못되어 실패.
- 등록 이후 원본 파일명 UI 검색과 업로드 Version ID 기반 Current 검증으로 테스트 안정화. 앱/DB/API 구현 변화 없음. 전체 CI 및 독립 QA는 신규 Run 검증 전 미확정.


## 0.28.0 — main 0.27.0(#31) 정렬 + GitHub #26 DXF 텍스트 검색 통합 (PR CI 대기)

- 기존 main의 DXF 객체 선택·볼록/정밀 외곽선 생성 및 관련 라이브러리와 테스트를 보존하고 DXF TEXT/MTEXT 검색, 위치 Pan/Zoom, Worker 인덱스를 결합.
- PR #30 CI #54: TypeScript/ESLint/126 Unit·Integration/Build/Docker PASS; Renderer 전환 시 캐시 검색의 working 플래그가 남는 E2E 2건 FAIL. Effect 결과·오류 분기에서 로딩 상태를 직접 종료하는 수정 및 추적 문서 반영.
- DB/API/migration 및 추가 npm dependency 없음 (polygon-clipping은 기존 main #31 의존성). 0.28.0은 미게시/PR CI 검증 전 후보 버전.



### 0.27.0 / PR #30 / CI #52 Browser Fixture regression repair

- CI #52: TypeScript/ESLint, Unit/Integration 125/125, production Build and Docker smoke PASS. Browser E2E 38/40 PASS; newly added TEXT/MTEXT search variants failed because the E2E's literal \n in a // comment suppressed the entire MTEXT insertion statement.
- Extracted shared DXF fixture (group-code array + LF join) and added Unit TC-TEXT-FIXTURE-001 checking three TEXT and one MTEXT with normalized Korean text. Browser tests now import the shared fixture. Viewer production code unchanged.
- Final result, real CAD and QA remain pending until follow-up CI.



### 0.27.0 / PR #30 CI #49 E2E fixture 수정 (2026-10-16)

- Typecheck/ESLint/125 Unit·Integration/Build/Docker PASS; Browser E2E 38 PASS / 신규 2 FAIL.
- 공식 DXF에 따라 MTEXT 테스트 파일에 group 41(width), 71=1(top-left), 72=1(left-to-right)을 명시하고 TEXT handle을 유효한 hex로 갱신. CI trace의 RenderMText "Unhandled alignment" 원인 해결을 목표로 한 테스트 데이터 보완.
- 운영 소스 변경 없음. 최종 Browser E2E 및 독립 QA 결과 재검증 대기.



### 0.27.0 / PR #30 보완 (2026-10-16)

- Fixed: JSX 렌더링 중 ViewerManager ref 읽기로 발생한 ESLint react-hooks/refs 실패를 stable getter로 변경.
- Fixed: DXF Unicode escape가 바로 뒤의 영문 16진 문자까지 잘못 소비하던 문제를 정해진 4자리 코드로 제한하고 회귀 테스트 추가.
- Verification: PR CI #42 (38865738285)는 TypeScript/Docker success, ESLint failure, Unit/Browser skipped. 후속 PR CI 및 QA 판정 대기.



## 0.27.0 — 2026-10-16 / GitHub #26 (PR CI 전)

- Added: 현재 DXF 내 TEXT/MTEXT 문자열 부분검색, 한글/영문/숫자, 정규화된 MTEXT, 결과 선택·이전/다음 및 world XY Pan/Zoom. 2D BLOCK/INSERT 좌표 해석과 미지원 Entity 집계.
- Added: 재사용 가능한 브라우저 Worker text index, ViewerSource 캐시, 두 DXF Adapter의 focusBounds, 전체 화면 Viewer shell의 접이식 검색 패널.
- Compatibility: DB/API/migration/새 npm dependency 없음. DWG 텍스트 검색은 미지원. 기존 #25 기본 fullscreen 진입은 별도 작업.
- Tests: TC-TEXT-001~006 Unit, TC-TEXT-E2E-001 브라우저 테스트 소스 추가. 이 시점 정적/실행/CI PASS 및 실제 업무 도면 수용은 **미확인**.


## 0.27.0 — 2026-10-16 / GitHub #31 (PR CI 재검증 전, 범위 제한)

- Feature: three-dxf-viewer의 DXF 객체 클릭/다중·방향별 영역 선택, 레이어 동기화, 독립적인 Convex 및 실제 폐곡선 Polygon Union(+MultiPolygon/Holes), Worker 취소 및 Preview/임시 확정·JSON 내보내기.
- Design: Version SHA + Entity Handle, 기본 2D WCS/INSERT 변환·INSUNITS, 오류가 있는 Entity의 명시적 제외; polygon-clipping@0.15.7(MIT) 도입. 브라우저 임시 결과만 지원, 서버 DB/API/원본 변경 없음.
- Validation: 최초 PR #32 CI #38868848174 TypeScript/Docker PASS, ESLint prefer-const 실패로 Unit/E2E 미실행. Fullscreen ESC/Preview stale/오목 Hole P2 리뷰 3건 보완 및 회귀 테스트 추가. 신규 CI·독립 QA·실도면 검증 전. 범위·미지원과 P4 정책 대기는 [Issue31](Issue31.md).


## 0.26.0 — 2026-10-16 / GitHub #28 (CI 전)

- Web: Next standalone 및 native SQLite 기반 Docker 운영 이미지로 축소; 비교용 phase1 타깃 추가.
- DB: migration/backfill은 별도 일회성 migrator 타깃으로 분리. Compose는 성공 종료 이후 웹을 시작한다. UID10001, 단일 /data, DXF/DWG font/JS/WASM/스토리지 계약 유지.
- Release: 앱·마이그레이터를 SHA 기반 후보로 각각 빌드·검증한 후에만 동일 릴리스의 공개 태그를 승격하도록 변경. 태그 없는 `GHCR_IMAGE`를 `:latest`/`:latest-migrate` 쌍으로 정규화하는 `scripts/compose.sh` 추가. GHCR 다중 태그 승격의 비원자성을 고려해 운영은 버전/digest pair 고정·백업·구 앱 중단·migration 성공 후 시작 필수.
- Test: 최초 PR #29 CI #30 run `38858349603`의 정적/Unit/Browser/Legacy migration, Docker 빌드·측정, migrate/backfill 정상. **Docker smoke 실패**는 컨테이너 기동 직후 curl exit 56 재시도 누락으로 확인해 보완함. 비압축 크기 baseline 2,054,848,814 → runtime 376,228,092 bytes, **81.69% 절감**(동일 linux/amd64); 최종 smoke/재CI, 독립 QA, GHCR 게시 상태는 재검증 대기. TC-IMAGE-010~012 추가.


## 0.25.0 — 2026-10-15

- 사업부→제품→사업장/법인→동→층 기준정보 CRUD, 활성/비활성 및 SITE/LEGAL_ENTITY 종류를 추가했다.
- 등록을 완전한 활성 ID chain으로 제한하고 모든 위치 조회를 master join으로 전환했다. 기본 도면 이름 네 부분 형식은 유지하고 제품을 별도로 표시한다.
- 기존 Location ID와 Version/Current/순번/metadata를 보존하는 `미분류` 이관과 충돌을 거부하는 층 전체 이력 재분류를 추가했다.
- 검증: 독립 QA에서 정적 검사·빌드, Unit/Integration 109개, Browser 38개, 실제 legacy migration 1개, S3 6개, DWG 4개를 통과하고 Manager가 수용했다.
- 게시: source `e8189b4`를 지정 저장소의 기능 브랜치에 게시했다. PR CI는 일반 E2E와 실제 legacy migration E2E를 실행하도록 구성했다. Tag/GHCR 게시·운영 migration·배포는 수행하지 않았다.

# 0.24.0 — GitHub #17

- Added: 전체 화면 `three-dxf-viewer`에 접이식 레이어 패널을 추가했다. 현재 DXF 레이어의 개별 표시/숨김, 전체 선택/전체 해제, 내부 스크롤을 지원하며 일반 화면 `LayerDropdown`과 선택 상태를 공유한다.
- Changed: 레이어 조작은 기존 `ViewerManager.showLayer()`를 재사용해 Viewer/Adapter/Canvas 재생성과 원본 재다운로드 없이 즉시 반영한다. 현재 Zoom/Pan 상태를 유지하고 `dxf-viewer` 등 다른 Viewer에는 전체 화면 레이어 UI를 표시하지 않는다.
- Tests: PR #21 최종 CI run `35278486135`에서 TypeScript, ESLint, 23 files/105 Unit·Integration, Production build, Chromium E2E 35/35가 모두 통과했다. `TC-ISSUE17-001`은 복수 레이어, 개별/일괄 토글, 동일 Canvas 유지, 추가 content GET 없음, 전체 화면 종료 후 view state 복원, 일반 드롭다운 동기화, 다른 Viewer 미표시를 검증한다.
- Version: 신규 UI 기능이므로 SemVer MINOR `0.23.0` → `0.24.0`. DB schema/migration, API contract, 외부 dependency 변경 없음.
- Release: PR #21을 squash merge한 commit `b7fdeb34e25f0dc66790ed421bcaf105f6801db3`에서 `v0.24.0`을 생성하고 `ghcr.io/planner77/layoutmanager:0.24.0` 및 `latest`를 digest `sha256:bfd80f24e43b5e108c480b3a51913daa66d47331c880855f340233468616993c`로 게시했다. 상세 근거는 `Issue17.md`와 `Release-0.24.0.md`를 따른다.
- Limitation: 매우 많은 레이어를 가진 실제 업무 DXF의 현장 사용성·성능은 CI 범위 밖이며 운영 smoke test 대상으로 남긴다.

# 0.21.1 — GitHub #14

- Fixed: 사설 IP HTTP 등 비-Secure Context에서 전역 로딩 작업 ID 생성이 `crypto.randomUUID()`에 의존해 Viewer 콘텐츠 요청 전에 중단될 수 있던 회귀를 수정했다. Provider-local sequence 기반 ID로 변경해 Secure Context 의존성을 제거했다.
- Tests: PR #15의 GitHub Actions run `35231047884`에서 TypeScript, ESLint, 22 files/100 Unit·Integration, Production build, Chromium E2E 34/34가 모두 통과했다. `TC-ISSUE14-001`은 `crypto.randomUUID` 부재 조건에서 콘텐츠 요청, dxf-viewer/three-dxf-viewer 표시 완료, global overlay 해제를 검증한다.
- Version: 기존 기능 회귀 수정이므로 SemVer PATCH `0.21.0` → `0.21.1`. DB schema, API contract, 외부 dependency 변경 없음.
- Release: PR #15를 squash merge한 commit `642bde71f9d9c0e1205df66c3828489ff2d4078f`에서 `v0.21.1`을 생성하고 `ghcr.io/planner77/layoutmanager:0.21.1` 및 `latest`를 digest `sha256:fbb7b21ab81250a3d0a47fa963683895f57e8c02a9f4ceac57f37170469be451`로 게시했다. 상세 근거는 `Release-0.21.1.md`를 따른다.
- Limitation: 실제 사설 IP HTTP + 기존 0.19.2 named volume 조합의 현장 smoke test는 GitHub Actions 범위 밖이며 운영 배포 시 별도 확인한다.

# 0.21.0 — GitHub #10

- Added: 도면 Viewer에 전체 화면 진입/종료를 추가했다. 표준 Fullscreen API를 우선 사용하고 제한되는 환경에서는 CSS fixed viewport fallback으로 화면 가용 영역을 최대화한다.
- Added: 전체 화면 안에서 확대·축소·화면 맞춤·이동과 명시적인 종료 버튼을 제공한다. `Escape`는 native/fallback 모두 종료하며 `fullscreenchange`로 브라우저 자체 해제와 상태를 동기화한다.
- Changed: 전체 화면 전환은 Viewer/Canvas를 재생성하지 않고 같은 DOM의 크기만 바꾸므로 현재 확대/이동 상태를 불필요하게 초기화하지 않는다. 기존 dxf-viewer `autoResize`와 three-dxf-viewer/DWG `ResizeObserver` 경계를 유지한다.
- Tests: PR #13의 최초 run `35210713169`은 Playwright 합성 ESC와 native fullscreen 해제 차이로 Viewer E2E 2건이 실패했다(31/33). ESC를 명시적 종료 경로로 보강한 최종 기능 head `9eff6d438ec86fffd6acdc99ea4d046c028f6690`의 run `35211193682`에서 TypeScript, ESLint, 22 files/100 Unit·Integration, Production build, Chromium E2E 33/33이 모두 통과했다.
- Version: 신규 UI 기능이므로 SemVer MINOR `0.20.0` → `0.21.0`. DB schema 및 외부 의존성 변경 없음.
- Release: PR #13 병합 후 `Build and publish Docker image` workflow가 `v0.21.0`, `ghcr.io/planner77/layoutmanager:0.21.0`, `latest`를 관리한다. 실제 merge SHA, workflow run, digest는 `Release-0.21.0.md`를 기준으로 한다.

# Unreleased — GitHub #8

- Added: 도면 목록에 `현재 버전만 표시` 빠른 토글을 추가했다. ON은 기존 `current=true` 조회를 재사용하고 OFF는 Current 조건을 제거한다.
- Changed: 토글 전환 시 파일명·도면 설명·사업부·사업장·동·층·형식·페이지당 표시 조건을 유지하면서 `page=1`로 초기화한다. `aria-pressed`와 활성/비활성 시각 상태를 제공하며 기존 `current=false`(이전 버전만) 필터는 그대로 유지한다.
- Tests: `TC-LIST-008/009`로 URL 상태 보존·페이지 초기화·기존 조건 AND 결합·Current 미지정 Location 제외를 검증하고, Playwright에서 OFF→ON→OFF와 검색조건·`aria-pressed`·표시 행 변화를 검증했다.
- CI: PR #11의 최초 실행은 기존 `TC-NAME-003` fixture가 현재 도면 이름 안내 UI와 불일치해 30/31 E2E로 실패했다. fixture를 요구사항에 맞게 갱신한 두 번째 실행에서 typecheck, lint, 22 files/100 unit·integration tests, production build, 31 E2E가 모두 통과했다.
- Scope: DB schema, Current 지정/교체 transaction, Location별 Current 최대 1개 규칙 및 API contract는 변경하지 않는다.

# 0.19.1 — GitHub #7

- Changed: 공통 header 좌측 제목의 CAD 접두어와 P.O.C. 배지를 제거해 Layout Manager로 표시한다. 실제 검증·배포 기록은 TestReport U-ISSUE7-20260911을 따른다.

- Release: 소스 `83b8e53` push, GHCR0.19.1 게시/pull, 실제 이미지 제목·홈 링크 검증과 기존 볼륨 백업/배포·healthy·데이터 보존 확인. GitHub #7 완료 종료.

# 0.19.0 — GitHub #6

- Added: 위치·버전 기반 기본 도면 이름과 등록 시 사용자 이름 선택 입력. 원본 파일명과 별도로 목록·Location·Viewer에 표시한다.
- Database: 사용자 이름의 nullable column 추가로 기존 도면을 기본 이름으로 표시한다. 실제 migration·시험·게시/배포 결과는 TestReport U-ISSUE6-20260911을 따른다.

- Release: 소스 `0b1c620` push, GHCR 0.19.0 게시/pull 및 이미지 Browser·db:deploy 재실행 검증 완료. 기존 볼륨 백업 후 migration/배포·healthy·기존 데이터/원본 보존과 기본 이름 표시를 확인하고 GitHub #6을 완료 종료했다.

# 0.18.0 — GitHub #5

- Added: three-dxf-viewer 레이어 다중 선택 드롭다운과 전체 선택·전체 해제, 선택 개수 표시. 현재 Viewer에서 선택을 유지하며 새 load와 Renderer/Version 전환 시 초기화한다.
- Tests: 여러 레이어의 실제 canvas 표시·숨김/복원, 메뉴/키보드·일괄 조작·수명주기 회귀를 보강하고 검증했다. 실제 결과와 배포 기록은 TestReport U-ISSUE5-20260911을 따른다.

- Release: 소스 `543423d` push, GHCR 0.18.0 게시/pull 및 이미지 Browser 검증 완료. 기존 볼륨 백업 후 배포/healthy·원본/전체 메타데이터 보존을 확인하고 GitHub #5를 완료 종료했다.

# 0.17.2 — GitHub #4

- Fixed: 삭제 대화창을 표와 분리해 긴 파일명·위치·경고 문구의 줄바꿈과 좁은 화면의 버튼 접근을 보장한다. 키보드 포커스 및 닫기 동작을 modal Dialog로 관리한다.
- Tests: 목록/Location·화면 크기·긴 텍스트·오류/정리대기 상태의 Browser 레이아웃 회귀를 보강한다. 실제 시험·게시·배포 결과는 TestReport U-ISSUE4-20260911을 따른다.

- Release: 소스 `56fb1c4` push, GHCR 0.17.2 게시/pull 및 기존 볼륨 백업·재배포/healthy·원본/메타데이터 보존 확인. GitHub #4에 검증 요약 댓글을 남기고 완료 종료했다.

# 0.17.1 — GitHub #2 / #3

- Fixed: 파일 선택과 제출 시 서버 설정의 최대 MiB를 기준으로 사전 검증해 초과 파일의 전송을 차단한다. 서버 413 검증을 유지한다.
- Tests: 기존 도면 설명의 UI 메모 등록·저장·조회 회귀와 100 MiB 경계/설정 변경/전송 차단 시험을 보강한다. 실제 결과는 TestReport의 이슈 조치 기록을 기준으로 한다.
- Fixed: 미게시 DELETE 구현의 서버 비밀번호 검증 누락과 제한/정리 경계에 대한 게시 전 보완. 실제 검증·배포 결과는 TestReport에 기록했다.

- Release: 소스 `27a132f` push, GHCR 0.17.1 게시·pull 및 기존 볼륨 재배포/healthy 확인. 기존 도면 2건의 원본·메타데이터를 보존하고 삭제 비밀번호1234 적용을 읽기 전용 검증했다. GitHub #2/#3 댓글·완료 종료. 상세 근거는 TestReport U-ISSUES-20260911.

# 0.17.0 — 2026-09-11 Unit DELETE

- Added: 신규 등록 삭제 비밀번호, 비밀번호 확인 후 선택 Version 삭제, 기존 Version 비밀번호 1234의 salt hash 초기화.
- Added: 삭제 Current 해제, 순번 재사용 방지, DB 승인 기록 기반 local/S3 원본 정리와 실패 재시도.
- Compatibility: 신규 업로드 API의 비밀번호는 필수이며 미입력400. DB migration/backfill 필요. 0.17.0 커밋 당시 원격 게시·운영 DB 적용·배포는 미완료였다.
- Tests: 당시 자동 시험은17 files/74 tests였다. TC-DELETE 전체 수용 결과는 아니며 게시 전 보완과 실제 DB 적용 결과를 TestReport에서 확인한다.

# 0.16.0 — 2026-09-09 Unit OBS

### Added

- 업로드 실패 화면의 안전한 진단 상세, 직접 선택·Clipboard 복사·JSON 저장과 공개 진단 Console 보조 출력을 추가했다.
- HTTP/비JSON/빈 응답/연결 실패/잘못된 성공 응답을 구분하고 결과 불확실 시 목록 확인을 안내한다.
- 서버 생성 요청 ID와 단계별 한 줄 JSON 로그로 수신·저장·DB 등록·정리·응답을 연결하며 S3 원인 chain을 정제해 보존한다.
- Docker Compose에 `local` 로그 드라이버의 10 MiB × 5개 순환 보관을 지정했다.

### Fixed

- 임시파일·보상 정리 실패가 최초 업로드 오류 또는 확정된 등록 성공을 덮지 않도록 처리했다.

### Tests

- 실제 결과와 배포 image/digest는 TestReport `U-OBS-20260909`를 기준으로 한다. 실제 폐쇄망 장애 재현은 별도이다.

# 0.15.0 — 2026-09-09 Unit 8B

### Added

- libredwg-web DWG Viewer의 WASM 초기화·DWG 파싱 단계 계측을 공통 Metrics JSON에 연결했다.
- 등록 폼 설명 입력 영역을 넓은 강조 섹션으로 재배치하고 홈 목록에서 Current를 직접 지정할 수 있게 했다.

### Tests

- Unit 53개, DWG E2E 4개, typecheck/lint/build 통과. 실제 업무 도면·장기 메모리·GPU/WASM 메모리는 미검증이다.
- 0.15.0 linux/amd64 이미지를 GHCR에 게시하고 인증된 pull 및 digest 일치를 확인했다.
- DWG 통합·기존 회귀 16개와 20회 Viewer 전환 검증을 통과했다.

## 0.14.0 — 2026-09-09 Unit DESC

### Added

- Version별 도면 설명 입력·목록/Viewer 표시와 설명 literal 부분 검색.
- 기존 행을 빈 설명으로 보존하는 SQLite additive migration.

### Tests

- Unit 테스트 52개 통과. 설명 UI E2E는 후속 실행 대상으로 기록한다.
- 최신 Dockerfile로 GHCR `0.14.0` 이미지를 재빌드하고 push/pull digest 일치를 확인했다.

애플리케이션 버전의 단일 기준은 `src/package.json`이다. 아래 Bootstrap 기록은 당시 상태이다.

## 0.13.0 — 2026-09-08 Unit DEPLOY

### Added

- 한국어 주석과 명시 이름을 갖춘 Dockerfile/Compose, named volume, 비root 실행, DB readiness endpoint.
- localhost/host IP 접속을 위한 기본 수신 주소, GHCR image/host port 환경 예제와 README build/pull 절차.

### Tests

- 최종 실행 검증일2026-09-09: 자동51개·local E2E16개·typecheck/lint/build, Docker localhost/hostIP, 세 renderer, 재생성 후 Version/Current/원본 영속성 통과. Secret검사121건/위반0. GHCR0.13.0 push 및 인증된 pull의 digest 일치 확인. 실제 digest/소스 commit은 TestReport U-DEPLOY-20260908에 기록했다.

### Known Issues

- 기존 host data 자동 이전 및 여러 app replica를 지원하지 않는다. DB/임시 CAD 디스크는 S3모드에서도 필요하다.

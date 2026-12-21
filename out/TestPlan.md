## TC-288-01~12 · 폐쇄망 반입 · R3 및 high-risk

[AC별 시험표와 명령](Issue288Verification.md)을 따른다. #286에 새 경로 자동 분류와 전용 시험을 등록하고, 발신측과 분리된 실제 무망 Docker에서 반입 전후 참조·볼륨 불변, 부분 실패 및 재확인, G7 승인·복구를 검증한다. [기준선](IssueEvidence/288.md)은 제품 인수에 합산하지 않는다.

## TC-0645 · #287 출고 및 로컬 전환

1. 버전·lock과 0.64.4 → 0.64.5 한 단계, 0.64.3 → 0.64.5 두 단계 COMPATIBLE을 확인한다. 역방향, 임의 migration, 누락·과잉 단계를 차단한다.
2. 최초 기준 a773f077을 유지해 TC-287-01~06과 버전 회귀를 high-risk로 실행한다. #284 R3에서 독립 Reviewer가 동결 소스와 실행 증거를 검토한다.
3. 정확한 main에서 전용 #282 release와 #283 봉인 복원·후보 호환성을 확인하고 실제 세 역할 digest와 계획에 대한 Owner GO 후 후보·정식·App latest를 대조한다.
4. 점검 창에서 로컬 원본을 보존하고 새 복구점의 격리 복원본으로만 전환한다. 18300, G7·권한·상태, 단일 Worker, 데이터 보존과 복귀 경로를 확인한다.
5. 게시 후 latest 기준 변경을 회귀 검사하고 [실제 결과](IssueEvidence/287.md)에 연결한다.

## TC-287-01~06 · R3 동결 검사

[AC와 시험 입력](Issue287.md)에 따라 Python 정책 시험과 필수 `g7-compose`에서 profile·세 역할·drift·정지·별도 기동·HOLD·격리 복원을 확인한다. 0.62.0의 승인형 이관 및 0.64.3의 호환 이관에 실제 빌드한 0.64.4를 사용한다. #218 Worker/READY, #283 백업, #286 선택기와 로그 대조를 유지한다. [실행 기록](IssueEvidence/287.md).

## #286 검증 계약과 0.64.4 패치

- TC-0644-01은 package·lock 버전 일치와 0.64.3 → 0.64.4 단일 COMPATIBLE 경로, 역방향·중복·migration 거부를 확인한다. 기존 경로와 DB 스키마를 보존한다.
- TC-0644-02는 최초 기준 `b97e68b`에서 [TC-286-01~07](Issue286.md)과 버전 경로를 함께 동결하고 R3 전체 검사와 추가 승인된 마지막 독립 QA를 요구한다. 선택 경로와 명령을 함께 바꾼 영수증도 거부해야 한다.
- TC-0644-03은 정확한 Main SHA의 전용 release, 복구점, 격리 복원·호환과 세 OCI 역할을 검증한다. TC-0644-04는 [출고 계약](Issue282.md)에 따른 실제 GO와 후보·정식·latest의 원격 대조를 요구한다. 운영 전환은 별도다.

- TC-0644-05는 후속 출고에서 latest가 0.64.3으로 돌아가면 BASELINE_DRIFT로 차단하고 검증한 0.64.4 App digest만 수용하는지 확인한다.

## #286 후속 0.64.3 출고

[실행 기록](IssueEvidence/286.md)과 [실패 원장](FailureLedger.md)을 함께 확인한다. 이후 출고 기준 검사에서 latest가 이전 0.60.0을 가리키면 BASELINE_DRIFT로 차단해야 한다.

- TC-0643-01은 package·lock 및 동일 스키마의 단일 호환 경로와 역방향 거부를 확인한다. TC-0643-02는 정확 SHA의 release 검사·세 OCI 역할·복원·독립 QA를 확인한다.
- TC-0643-03은 [승인된 latest 예외](Issue282.md)와 후보·정식 단계의 digest, 기존 버전 불변을 대조한다. TC-0643-04는 새 운영 복구점과 격리 이관, 운영 전환 후 데이터·파일·App·Worker 상태를 확인한다.

## #286 추가 회귀 · 0.64.3 · R3

기준 `b97e68badcf71320d63722a26d0c29446fdfbe34`에서 [기존 AC와 TC](Issue286.md)를 재사용한다. TC-286-01·05에 검증 계약 시험 단독 변경의 등급을 추가한다. TC-286-06은 docs에서 실행하지 않는 시험 지정 거부와 계획 선정 사유, 출고 재검사 시 base·경로·위험 일치를 확인한다. TC-286-03·07은 작업 파일 내용이 같아도 검증 도중 변경 경로가 늘면 stale로 차단해야 한다. TC-286-07에서 파일별 실행 결과를 대조해 종료값이 0이어도 선택한 파일 전체가 SKIP이거나 결과가 누락되면 차단한다. 기존 선택기와 source_state를 공유하고 제품·운영은 변경하지 않는다. root가 구현과 high-risk 검증을 맡고 동결 후 별도 읽기 전용 CLI 검토자가 AC별 결함과 실행 증거를 독립 판정한다. 내장 위임은 사용하지 않는다.

독립 QA 1차 지적을 추가 검증한다. TC-286-01은 Vitest 설정 단독 변경에서 실제 단위 시험을 포함한다. TC-286-06·07은 출고 사전 검사에 최초 기준 SHA를 별도로 전달하고 변경된 영수증의 HEAD 기준 축소 계획과 다른 검사·이전 실행 로그 대체를 거부한다.

독립 QA 2차에서 확인한 TC-286-06 회귀는 시작·종료의 시험 선택과 명령을 함께 바꾸고 로그를 그대로 둔 경우다. 원래 실행 디렉터리에 별도 보관한 영수증 해시와 대조한다. 누락·변조·다른 실행의 해시와 덮어쓰기 모두 거부한다.

## #286 변경 경로별 로컬 검증 선택

[TC-286-01~07](Issue286.md)에서 AC1은 단독 위험·UI 선택, AC2는 Git 변경 집합·혼합 위험·라우팅과 Task Context, AC3은 계획·실행·출고 증거와 실패 주입을 검증한다. R3 독립 검토와 동일 소스의 high-risk 필수 검사를 적용한다. [변경 전 재현과 실제 결과](IssueEvidence/286.md)

## Issue #218 로컬 인수 재검증

0.64.2의 필수 로컬 검증 범위는 [#218 L-01~08](Issue218.md#issue-218-종료-준비--2026-11-29)을 따른다. 서명 HTTP와 두 인증 세션의 저장 Scene 여정을 실행별 세 OCI 이미지와 새 G7 볼륨에서 확인한다. 운영 자료는 #283 복구본의 별도 호환 시험에서 사용한다.

## 0.64.1 Browser READY 용량·파선 검증

- TC-212-CAP-1 기하 누적 상한 이내와 초과, 개별 Shape·인덱스 상한 유지, lineDistance 파선 왕복과 개수 불일치 거부.
- TC-212-CAP-2 두 운영 DXF의 읽기 전용 복제본으로 격리 G7에서 인증된 Browser 생성, 32MiB 초과 POST, READY 재접속과 원본 GET 0, 명시 대조와 원본 GET 1, Scene·원본 체크섬 보존.
- TC-212-CAP-3 0.64.0 운영 동일 시점 복구 사본에서 0.64.1 전방 호환·저장 파일 및 DB 참조 무결성, 32MiB 초과 Scene의 복구 스캐너 검증, 필수 릴리스 회귀.
- 합성 한도와 운영 복제본은 별개 결과로 기록한다. [수용 범위](Issue212.md#0641--운영-도면의-browser-ready-용량-보완)

## Codex 워크플로 #284 검증 계획

[Issue284의 AC01–AC08](Issue284.md)이 문서, 실제 CLI, 위험 라우팅, 증거·토큰·회귀 검증의 정본이다. 기존 필수 manifest와 출고·복구 계약 시험을 유지한다.

## #201 TC-T201-28 검색 및 편집 세션 회귀

전체 접기 뒤 코드 검색의 일치 행과 조상 표시, 검색 종료 후 접힘 복원을 확인한다. 서로 다른 실제 서명 세션에서 같은 폴더나 소속에 변경을 준 뒤 카테고리 작업으로 Tree를 갱신하고, 기존 폼/삭제 확인의 revision과 서버 409 및 DB 보존을 검사한다. V1의 실제 서명 PATCH 응답을 V2 전환 뒤에 보내고 V2의 Tree와 미연결 Zone Enter 전후의 실제 WCS 마커 투영 좌표를 검사한다. 폴더 표시·숨김에서 실제 저장된 메모와 핀이 유지되는지, 모바일 Tree에서 중첩 삭제 확인을 ESC로 닫으면 Tree와 포커스가 복귀하는지 확인한다. [ADR-T201-28](Issue201.md#adr-t201-28--검색-결과-공개와-편집-시점의-revision-2026-11-28)

## #201 TC-T201-20 계정 전환 intent 결합 (2026-11-15)

[Issue201](Issue201.md) ADR23의 실제 same-role A→B cookie-only 전환에서 기존 폼 mutation0/DB folder·audit불변/oldscope·폼0과 새B 명시 작업을 검증한다. `tests/greenfield-e2e/issue201-unified-tree.spec.ts` TC-T201-G7-ACTOR와 `tests/unit/g7-runtime-client.test.ts`의 same-response actor/CSRF·missing/mismatch/OFF 음성 시험을 실행한다. release 선택에는 해당 unit 경로를 추가한다. 이전 Reader403/명시invalidated 시험만으로 이 AC를 대신하지 않는다.

## #201 TC-T201-18/19 재개 회귀 (2026-11-15)

[Issue201](Issue201.md) ADR-T201-21/22의 명시 사용자 승인 문구 exact-set/binding 음성 회귀와 Version 삭제 Tree 기록 보존을 검증한다. `tests/test_release_local.py` 및 `tests/integration/unified-tree.test.ts`, `tests/integration/delete.test.ts`가 구현 추적 경로다. release 선택에는 `--unit tests/integration/delete.test.ts`도 포함하고, signed Browser14+Tree2와 default17+Tree를 최신 build에서 별도 검증한다. 미실행 또는 이전 source 결과는 새 PASS로 승계하지 않는다.

## #201 TC-T201-12 실제 권한 회수 후 표시 폐기

같은actor의 다른 실제 session이 SiteGrant를 회수한 뒤 Viewer mutation403에서 Tree/Outline/Zone 표시·폼0과 반복조회loop0, grant복구+명시retry 복원을 검증한다. 기존 Root RED assertion은 완화하지 않는다. [Issue201](Issue201.md) ADR-T201-15 참조.

## #201 TC-T201-09 verifier 선택 roundtrip

명시 unit/e2e 선택을 start/end metadata와 출고 필수 manifest 재생성에 동일 결합하고 변경/누락/unsafe 경로 및 inferred gate 삭제를 거절한다. [Issue201](Issue201.md) ADR-T201-12 참조.

## #201 TC-T201-08 출고 호환 보완

등록된0.63 Tree sidecar의 exact clone migration/planId 및 기존 데이터·CAD 보존과 drift 음성 회귀를 추가한다. [Issue201](Issue201.md) ADR-T201-10과 TC-T201-08을 따른다. 기존 COMPATIBLE strict equality는 유지한다.

## #201 TREE-01~06 검증 계획 (2026-11-13)

[Issue201](Issue201.md) TC-T201-01~07을 수행한다. Pure tree composition, 실제 SQLite CAS/FK/RBAC/audit/upgrade, signed Browser 혼합 트리·V1/V2·staleactor·320px/keyboard/20cycle lifetime 및 기존 outline/zone/memo/panel 회귀가 필수다. 원장에 있는 OFF/retry·source race·modal·clock failures를 유지하며 미실행 PASS 금지. Developer 뒤 독립 QA, Manager 인수 뒤 root release 검증 순서다.

## TP-215-206 (2026-11-12)

후속 #206 시험은 [HEX 입력과 터치 닫기 보완](Issues215-206.md#206-hex-입력과-터치-닫기-보완)의 항목을 적용한다. 단위 색상·Manager 검사, 실제 Three DXF Canvas/Scene·export, #126/#127/#138과 DWG를 관련 회귀로 확인한다. 실제 결과는 [#206 증거](IssueEvidence/206.md)에 추가한다.

#126의 지연 로딩 전환 뒤에도 대체 렌더러의 배경색 메뉴가 비활성이고 사유가 있는지 검증한다. #38의 대체 DXF에는 #201의 탐색 허용과 외곽선 생성 제한을 각각 적용한다.

AC-BG-05의 명시 대조에는 실제 Browser READY를 재현한 Chromium과 WebGL 판독을 사용한다. 원본 다운로드 횟수와 SHA, 검정·흰색·유색 재질, 결과 전후 GLB·glTF 바이트, 서로 다른 Builder와 형상·재질 불일치를 검증한다. [설계](Issues215-206.md#206-저장-scene의-명시-원본-대조)

[Issues215-206](Issues215-206.md)의 T215-01~04, T206-01~05, T-COMBINED가 시험 계약이다. 최종 controlled-clock frozen high-risk verifier `issue-215-20261112T041239-8277e5bf5269`는 **21/21 PASS**, stale=false로 완료됐다. native-clock 실패와 그 뒤 승인된 기존 disposable monotonic fixture 검증은 구분하여 기록하며, AC별 지원/부분 범위는 [TestReport U-ISSUES-215-206-20261112](TestReport.md#u-issues-215-206-20261112), 두 이슈의 증거는 [IssueEvidence/215](IssueEvidence/215.md) 및 [IssueEvidence/206](IssueEvidence/206.md)에서 확인한다. 실제 Ctrl+Plus 브라우저 확대, 현장 CAD/GPU, GHCR·운영 배포는 미검증이다.

## #282 로컬 3-role 출고 (2026-11-11)

TP-282: [Issue282](Issue282.md)의 L01–L08/AC282-1–8을 따른다. focused source/proof·OCI·publisher 음성 회귀와 실제 sealed baseline replay를 먼저 독립 QA한다. Root의 clean exact source 3-role build, 전체 release profile, 후보 clone compatibility 및 실제 Owner GO 이후 candidate/final readback은 별도 단계이며 선행 synthetic PASS로 대체하지 않는다. 결과는 [IssueEvidence/282](IssueEvidence/282.md)와 TestReport에 기록한다.

---

## #283 로컬 복구 설계 (2026-11-11)

TP-283: T01–T08 및 AC283-1–8의 정본을 따른다. synthetic 검증과 실제 운영 capture/fresh restore/compatibility를 별도 판정하며 필수 NOT RUN은 완료로 승계하지 않는다. 요구·설계·AC·시험 정본: [Issue283](Issue283.md). PR/Actions 호출0, 실제 결과는 TestReport/IssueEvidence에 기록한다.

---

## #281 로컬 Gate 시험 계획 (2026-11-11)

[Issue281](Issue281.md)의 TC281-01~06을 구현·QA의 정본으로 사용한다. 네 프로파일, 위험 자동 승격, 실제 FAIL→원인→수정→PASS, 필수 NOT RUN stop, 고위험 기존 자산 재사용, append/마스킹/회귀 조회를 검증한다. PR/Main Actions는 실행하지 않으며 과거 CI 기록을 새 소스 PASS로 재사용하지 않는다. 독립 QA의 실제 결과와 실패·보완·재시험은 [TestReport](TestReport.md) 및 [IssueEvidence/281](IssueEvidence/281.md)를 따른다. 로컬 PASS와 별도 release baseline/GHCR/운영 NOT RUN을 구분한다.

---

## TP-273-RF01-RF04-CI741 — 새 nonce 계약에 맞는 양성 synthetic fixture 회귀 (2026-11-09)

1. 실제 보호 규칙: 서로 다른 Owner `workflow_dispatch` run ID는 동일 `requestNonceSha256`을 공유하면 **무조건 거부**, timestamp·JSON·packetSha 변경으로 우회 불가. 동일 run 및 동일 packet에서 여러 단계만 허용. 기존 거부 음성 테스트 변경 금지.
2. `test_sequential_sha_chain_and_readable_recovery`: run222 Main/nonce1과 run333 Close/nonce2, 단계2-4는 동일 run333 + 같은 packet. 모든 4단계 순서/이전 SHA/시도 ID/원본 nonce 해시를 확인.
3. `test_issue_store_single_append_and_exact_close_patch`: 각 분리된 synthetic run(321..324)에 새 32-hex 원본 nonce, 새 packet SHA, 불변 repo/Issue/PR/Tree/Main release identity를 사용해 GitHub Issue 댓글 chain과 readback 및 single PATCH 정상 검증. 이후 재호출은 차단.
4. `#741` 실제 Scope 8 tests 2 ERROR 로그를 근거로, 코드 정책 완화 없이 해당 두 fixture만 보정한다. 새 HEAD 필수 PR CI 전 PASS 주장 금지. 0.61.0 baseline/Tag/latest/HOLD/운영 데이터와 Issue #273 보존.

---

## TP-273-RF01-RF04-REPLAY — Owner request nonce 독립 영속 바인딩 (2026-11-09)

1. RF01 동일 `nonce`로 `issuedAtEpoch`, `expiresAtEpoch` 또는 JSON 직렬화만 변경해 다른 `packetSha256`를 생성한 후 두번째 Owner workflow_dispatch로 `CANDIDATE_VERIFIED`를 제안하면 반드시 `RFCP_NONCE_OR_RUN_REUSED` 거부한다. Hash 변화 자체는 새 요청 nonce를 뜻하지 않는다.
2. Checkpoint entry에는 원본 Owner request nonce SHA256 별도 `requestNonceSha256` required field가 존재하며 `chain()`은 같은 원본 nonce를 같은 `runId+packetSha256` 조합에 한해 복수 stage에서 허용한다. 다른 run/packet, 위조된 comment, stage timestamp 재발행은 거부한다.
3. `IssueStore.append()`는 실제 입력 packet nonce 해시와 entry의 필드를 비교하며 기존 원격 full-chain readback, 저널 단계 predecessor, no retry, close intent 방어를 유지한다. `execute(close)` 역시 packet SHA 변화와 독립적으로 nonce 재사용을 거부한다.
4. 기존 #740 PASS는 이전 정확 HEAD 전용. 이 보완은 새로운 exact-HEAD 필수 CI/리뷰 해결 후에만 병합 가능. #229 HOLD/기존 GHCR tag/latest/운영 데이터/Issue #273 유지.

---

## TP-273-RF01-RF04-CI738 — predecessor checkpoint negative regression (2026-11-09)

The required `test_strict_nonce_replay_stale_prev_foreign_comment_and_tampering` must reject calling `release_finalizer_checkpoint.proposed_event()` with `previousSha256` unequal to the SHA256 of the actual latest `encode_event` (and reject a nonempty predecessor for first stage). The previous event must also match exact identity and Main. Keep this synthetic negative test unchanged, preserve strict `IssueStore.append()` full-chain readback, retry refusal, #229 HOLD, and required PR Scope execution. PR CI #738 FAILED this assertion; patched HEAD needs new hosted CI. No synthetic result proves live GHCR/Owner authority.

---

## TP-273-RF01-RF04 — durable nonce/checkpoint and AC-verified Issue closure (2026-11-09)

1. Exact `RELEASE_FINALIZER_REQUEST_V1` reuse: freshness/expiry, same repo/Owner/Issue/PR/source/tree/base/version/roles and checked intent. A new packet+nonce is required for an explicit resume and binds last SHA; no automatic writer resumption from CI.
2. Bounded issue-comment chain `MAIN_VERIFIED → CANDIDATE_VERIFIED → PROMOTION_VERIFIED → CLOSE_INTENT`: strict schema, SHA256 content/previous links, distinct event nonce, Bot author+issue source, run attempt1, monotonic ID/order, duplicate/replayed/missing/foreign/edited/partial page rejection. A single POST is followed by exact GET/readback; unknown network result => HALT without retry.
3. RF01 current exact PR/Main evidence must be from actual run/required Job/merge SHA/one parent/Main ref and read-only HOLD. Scope must exercise the new unit with existing RF01/RF02/RF03 tests, preserve prior CI successes as old-HEAD historical evidence only.
4. RF04 `close` fails without distinct successful RF03 Candidate/Promotion Owner-protected runs, separate environment review receipts, authentic GitHub artifact ZIP SHA, pinned gh/Sigstore four subjects, authenticated linux/amd64 3-role candidate OCI, exact promotion receipt, final three immutable GHCR refs and 0.61.0/latest baseline GET/HEAD. No certificate/registry/pass string from input alone is allowed.
5. Exactly all AC IDs of issue body must be checked; no missing/duplicate/foreign ID or body SHA/owner intent drift. Separate third fresh Owner protected close approval, exact live Main/Job/packet. Writer records `CLOSE_INTENT` then executes a single Issue PATCH and exact readback. A pre-existing CLOSE_INTENT, ambiguous POST/PATCH, issue already closed or partial release must never retry/update.
6. Negative synthetic tests: stale predecessor, nonce/packet replay, malformed comment, wrong Bot, inconsistent source, incomplete/unchecked AC, bad bundle hash, missing live evidence, second close, missing context; extra writes blocked and no GHCR mutations. New exact HEAD required PR CI; reviewer threads0/conflict0.
7. Preserve #229 HOLD_MAIN/Tag RuleSet, existing0.61.0 three-role digest/latest/production data and two actual independent Owner releases. Never mark synthetic unit PASS as GHCR/Owner live proof or auto-close Issue #273.

---

## TP-273-RF03-POSTCHECK — 성공 journal과 최종 release receipt 원자성 (2026-11-09)

- **P1 재현:** synthetic Promotion 3-role `COMPLETE` journal 또는 기존 final refs `NO_OP_CONFIRMED` 직후 immutable 0.61.0 three-role/`latest` baseline readback 오류를 주입한다. Publisher는 실패를 전파하고 journal 마지막 이벤트에 terminal `HALT`를 기록해야 한다. 실 GHCR PUT 없이 실패 경로를 검증한다.
- **독립 progress gate:** `COMPLETE`/`NO_OP_CONFIRMED` 성공 이벤트만 있고 `operation-receipt.json`이 누락·잘못된 JSON·packet/run/source/state mismatch이면 sanitized `progress.json`의 state는 절대 `COMPLETE`/`NO_OP`이면 안 된다. `PARTIAL_RELEASE/UNCERTAIN/HALT`로 보수적으로 노출하고 성공 영수증을 공개하지 않는다.
- **보호 회귀:** 유효한 final receipt만 성공 진행 자료에 포함하며 재시도/overwrite/rollback/latest alias/Issue Close를 추가하지 않는다. `src/tests/oci/test_rf03_protected_release.py`를 기존 필수 PR CI Scope에서 실행하고 새 정확 HEAD CI 성공·review threads0·Main ruleset 충족 전에는 merge 불가. 이전 #736 PASS 재사용 불가.

---

## #273 — RF-03 version-generic Candidate/Promotion protected integration test plan (2026-11-09)

1. RF03 Candidate packet closed schema/Owner exact repo+workflow/source/tree/package/current version (>0.61.0)/role set/nonce/protected workflow_dispatch attempt1; explicit input.version matches packet. Old `CANDIDATE_PREFIX_AUTHORIZATION_V1`, workflow and `0.61.0` reject.
2. Separate Candidate protected approval, actual required PR/merge/Main CI source/tree checks, three clean-archive App/Migrator/CPU Worker build labels, RR1/RR2/RR3 and cleanup, candidate exact tag publish only, signed OIDC four subjects and pinned gh positive/negative checks. Failures, existing candidate conflicts and unknown HTTP do not retry/relabel/alias.
3. RF03 Promotion packet closed schema, distinct Candidate and Promotion source/Owner run, artifact ID/name/size/ZIP SHA256/4 file digests, all three role descriptor and exact final tags, historical 0.61.0 3 digest + previous latest SHA/absence, additional controls, nonce, independent protected Owner dispatch and proof of disabled legacy writer.
4. Original GitHub ZIP GET must be fixed owner/repo/artifact ID, redirect host HTTPS allowlist, second GET without GitHub token or cookies, bounded exact original bytes SHA256, no retry on unknown/timeout; reverify exact extracted file hashes before any GHCR write.
5. Actual authenticated candidate OCI config/index/manifest/amd64/source/version + signed four-subject certificate identity, fresh protected Promotion approval, immutable historical baseline read before + immediately before + after publication. Final target state all absent or exact, partial/ambiguous HALT, journal intent before any of three raw manifest PUTs, exact digest readback. No `latest` writes or historical version overwrite.
6. Synthetic negative unit tests: mismatched/replayed packet/run, old version, wrong roles/source/version, wrong gh signature, zip host/digest/size/credential forwarding, historical missing/wrong worker/old latest, unknown/partial final set. Reuse #225 original smoke/policy tests unmodified and prior RF03 tests; require new exact HEAD CI, unresolved review threads0/conflict0.
7. Stage after CI: code stays Draft/Issue OPEN until new writer enters verified Main, two **actual separate** Owner protected approvals, live candidate/protected Promotion, GHCR final digests and rollback baseline real readback; RF-01 checkpoint and RF-04 AC closure separate. No automatic Owner GO from CI.

---

## #273 — RF-03 Candidate-first evidence-chain tests (2026-11-09)

1. **Source/approval metadata:** exact RF-03 handoff, current Main B ref and source A/B tree+package version, Candidate Owner/manual run attempt1, matching environment policy/actual Owner reviewer and run+job, Artifact inventory ID/name/source/size/digest/expiry. Promotion run may be absent; no acceptance of Promotion approval by proxy.
2. **Original Artifact ZIP:** require externally supplied original GitHub Archive bytes, exact metadata SHA256/size, four exact safe root filenames, no duplicate/missing/extra/traversal/directory/symlink/unsupported compression/encryption/oversized/decompression-bomb payload. Extract only new private directory, rehash archive and all receipt/bundle/verification files, bind SHA256SUMS of 3 OCI manifests plus receipt.
3. **OCI/Sigstore chain:** compare 3-role, source, version, sha256 manifest/config/platform with actual authenticated GHCR GET-only readback; run pinned gh v2.103.3 proof for 4 subjects online and with bundle using existing signer/SLSA certificate guards, then independent metadata and Candidate tag recheck for drift. No reused signature/approval or synthetic result should produce GO.
4. **Negative tests:** changed Main/Owner/run/job/approval, expired/wrong Artifact, wrong ZIP digest, unsafe ZIP paths/modes/sizes/CRC, tampered OCI and signer, changing registry tag during verification, changed GitHub metadata during signed verification. Independent (run ID + SHA + digest + role) required for all.
5. **Stop boundary:** even all Candidate evidence matching cannot authorize Promotion or final 3-image GHCR publication. Signature result remains `CANDIDATE_SUBJECTS_CLI_CHECKED_NOT_RELEASE_GO`; Owner GO/Promotion/latest/Issue closure NOT_VERIFIED. Synthetic readers produce `BLOCKED_SYNTHETIC_NOT_LIVE_EVIDENCE`. New exact-HEAD required PR CI must pass; do not reuse #733.

---

## #273 — RF-03 signed Candidate subject verification test plan (2026-11-09)

1. Verify strict RF03 handoff source/version/run/role identities; existing downloaded `candidate-receipt.json`, `candidate-bundle.sigstore.json`, `verification.json`, `SHA256SUMS` SHA256 binding; top raw 3-role manifest files from private `rf03_oci_readback.check` workspace, distinct digest/config/platform.
2. Verify the exact `gh v2.103.3` executable is byte-identical to the selected member in the **SHA256-pinned** official tar archive. Reject wrong archive, changed binary, symlinked file and wrong executable.
3. In a future approved real read-only run, verify four subjects online **and** against the candidate bundle with fixed `--repo`, signer workflow digest, source commit/ref, GitHub-hosted runner only; compare full SLSA subjects/issuer/repo/Owner/run attempt1 certificate using the existing #225 policy.
4. Synthetic regressions: Source/Tree/version/run/role drift, missing/tampered top Manifest, changed receipt/bundle, bad signer workflow/issuer/OIDC source/run, malformed/duplicate verification JSON, pinned archive/member mismatch and fail-closed no-secret diagnostics. No synthetic check counts as real cryptographic proof.
5. Required PR CI must compile and run the new synthetic tests on the exact HEAD; no write privileges added. Even valid Candidate proof is `BLOCKED_INDEPENDENT_OWNER_PROMOTION_AND_REGISTRY_PROOF`; Owner approvals, Promotion verification, actual GHCR final role digests and RF-04 closure are separate.

---

## #273 — RF-03 GHCR root challenge cross-mode regression test (2026-11-09)

Preflight must preserve `candidate_registry.GHCR` default publisher `pull,push` scoped challenge allowlist (including original unspecific and fixed root placeholder realms). New `pull_only=True` client must request only `repository:planner77/layoutmanager:pull` scope. Positive tests: exact realm in each mode produces an exact mode-specific token URL. Negative tests: legacy publisher refuses `pull` realm and RF-03 read-only refuses `pull,push` realm, with exactly one unauthenticated root GET and no token request. Reuse unchanged historical `test_candidate_publish.py`. Required PR CI Scope exercises both suites, and former CI #731 failure is not proof of the revised source.

---

## #273 / PR #277 RF-03 next unit: PR CI #730 success and exact-version OCI readback (2026-11-09)

- [PR CI #730 / run 42525255763](https://github.com/planner77/layoutManager/actions/runs/42525255763) **SUCCESS** on previous exact HEAD `b7116c6c889d291b0222a618b85ca11fe38026c1` (attempt1, 8 applicable SUCCESS, 1 scope SKIPPED). PR #277 remains Draft/OPEN with zero unresolved review threads. This is not a pass for the new code.
- New `rf03_oci_readback.py` uses the existing #225 `candidate_registry.collect_graph` to read 3 exact Candidate OCI graphs and independently check top digest/media/size, platform manifest, config, source, role, linux/amd64 and version. Legacy default remains `0.61.0`; only strict RF03 handoff supplies `version>=0.61.1`. `ReadOnlyGHCR` reuses bounded GHCR Distribution reads but requests a **pull-only token**, refuses all HTTP mutation verbs and restricts tags to the 3 exact Candidate identities. A final tag readback detects sequential drift, not a registry CAS.
- New required PR CI unit `test_rf03_oci_readback.py` uses only synthetic fixture registry and exercises direct manifests/OCI index, legacy version pin, wrong label/digest/platform, missing manifest, final-tag drift, private workspace reuse and POST/PUT rejection. Synthetic success is NOT live GHCR proof.
- Even authenticated matching OCI graphs are **not** Sigstore/OIDC signer proof, two fresh protected Owner approvals, release GO, final GHCR publication, rollback-baseline readback, or RF-04 AC closure. Output stays `BLOCKED_OWNER_SIGSTORE_AND_RELEASE_AUTHORITY_REQUIRED`, `signatureVerification/ownerAuthority=NOT_VERIFIED`, `registryPublication=NOT_RUN`, `externalWrites=0`. Existing Candidate/Promotion writers remain pinned at 0.61.0 and were not modified/executed.
- Preserve #229 HOLD_MAIN/G7_RELEASE_HOLD_TAG_BLOCKED, historical 0.61.0 three immutable images, tags/latest and production App/Worker/DB/CAD/Volume/.env/backups. PR #277 **Draft**, Issue #273 **OPEN**, no release/Issue close/operation. New HEAD PR CI must be checked separately. Next: actual signed artifact bytes + independent Owner protected Candidate and Promotion verification, then protected writer, RF-01 checkpoint and RF-04 AC.

---

## RF-03 material byte preflight follow-up (2026-11-09)

- PR #277 CI #718 / run 42521782477: exact prior HEAD `ea17b29c60b2ee1ba00f4597feb794029b01653d`, eight applicable jobs SUCCESS, one A2 scoped SKIP, unresolved review threads 0. **This evidence applies to the prior HEAD only.**
- New `src/tests/oci/rf03_material_preflight.py` performs **GET-independent local byte checks**, on a private downloaded artifact directory, restricting file names to receipt, Sigstore bundle, verification JSON and SHA256SUMS; rejects symlinks, unknown/missing names, duplicate checksum subjects, unsafe paths, changed byte hashes, duplicate JSON keys and malformed material. The handoff and original RF-01 plan are rechecked before accepting any bytes.
- `test_rf03_material_preflight.py` covers positive byte bindings and negative tampering/path/legacy release cases and is in mandatory `pr-ci.yml` scope. This is a **non-network, non-publisher, non-cryptographic preflight**. A supplied bundle or `verification.json` containing an assertion of success is never sufficient to verify Signer identity, OIDC subject, Rekor/Sigstore contents, GHCR manifest/config/platform or actual Owner authority.
- All successful outputs remain `BLOCKED_INDEPENDENT_SIGSTORE_AND_OCI_PROOF_REQUIRED`, `externalWrites=0`, `signatureVerification=NOT_VERIFIED`, `ociGraphReadback=NOT_VERIFIED`. Next required unit: reuse existing `release_promote.verify_material`/candidate registry and checksum-pinned gh verifier in a separately reviewed version-generic RF-03 verifier; authenticate actual GitHub downloaded bytes and independent protected Owner approvals; then implement version-generic Candidate/Promotion writers with no-overwrite/partial-state proof.
- Keep PR **Draft**, #273 **OPEN**, #229 HOLD, existing 0.61.0 GHCR/image/tag/latest and operating DB/CAD/Worker/backups unchanged. No GHCR/Tag/Issue writer or deployment introduced. New HEAD CI is required; prior CI #718 MUST NOT be reused for the new source.

---

## TP-273-RF03-LIVE — 실제 GitHub read-only evidence gate (2026-11-09)

| 항목 | Positive/Negative |
|---|---|
| L01 | handoff 구조+정확 Candidate/Promotion 각각 workflow_dispatch run metadata; repo ID, Owner/trigger actor, Main branch, attempt1, 성공/정확 package Source/Tree/Version |
| L02 | 각 publish Job id/name/status SUCCESS와 다른 run/job ID, expired/cancelled/skipped/re-run/foreign workflow/actor/SHAs 배제 |
| L03 | run별 실제 GitHub `/approvals` 1개 approved + Owner ID + exact existing protected environment ID/name. 제출 approvalEvidenceSHA가 canonical API-fields receipt와 일치하는지 확인; 위조 hash/다른 env/이벤트 거부 |
| L04 | GitHub `/environments/issue225-candidate-publish` 기존 보호 환경 reviewer/branch/no-admin-bypass. `can_admins_bypass` true 또는 미노출은 `RF03_ENV_ADMIN_BYPASS_UNKNOWN`로 STOP; 허위 false 추론 불가 |
| L05 | Candidate Artifact GET ID/name/size/digest/expired false/정확 run repo/source 및 inventory 유일성. missing/bad digest/foreign/expired/partial/다중 artifact reject |
| L06 | Candidate source A와 Promotion source B의 Git tree, `src/package.json` version, 현재 Main ref==Promotion B; source drift/old package refuse |
| L07 | fixed GitHub API GET allowlist, no redirect, Owner-only workflow_dispatch/attempt1/checkout source, SHA256 input. foreign/ISSUE/merge/PUT/path traversal/unknown params reject |
| L08 | 정상 fake API에서도 `BLOCKED_CRYPTOGRAPHIC_OCI_AND_REGISTRY_PROOF_REQUIRED`, Owner/Sigstore/OCI/GHCR=NOT_VERIFIED/NOT_RUN, externalWrites0. PR #277 새 HEAD CI/리뷰/충돌 분리 검증 |
| L09 | 아직 미충족: RF-03 실제 버전-범용 protected Candidate/Promotion, two independent Owner GO, OIDC/Sigstore artifact bytes verification, OCI role/source/platform/config bytes, authenticated GHCR final digest and legacy alias/no-retry readback, RF-01 durable nonce, RF-04 AC closure |

Fake API는 실제 Owner 승인이나 라이브 환경 성공을 증명하지 않는다. Python 테스트 `test_rf03_live_evidence.py`; 우선 Github CI Scope 실행.

---

## TP-273-RF03-HANDOFF — Candidate→Promotion 구조적 증거 계약 (2026-11-09)

| ID | 검증 내용 |
|---|---|
| H01 | source-bound RF03 PLAN과 RF03_RELEASE_HANDOFF_V1 packet의 strict sha256/중복 JSON key·unknown field·repo/owner/packageId·version>0.61.0·PR/Main runAttempt1 |
| H02 | Candidate vs Promotion distinct run ID/job ID/packet SHA256/approval Evidence SHA256; 개별 workflow path, SHA/tree/code source, Owner ID, attempt1 |
| H03 | artifact Id/size/reviewed candidate receipt SHA, signatureBundle/verification checksum 64hex 형태. 단 해시는 Owner authorization·OIDC signature verification이 아님 |
| H04 | 3-role App/Migrator/CPU Worker exact candidate ref + release final tag, source/role/platform linux/amd64/media type/digest/config/platform manifest/size 검증, role manifest digest 중복 거부 |
| H05 | old0.61.0 immutable rollback baseline 3 role digest, no automaticRollback; alias/latest/old target·cross source·tag collision/unknown extra 필드 거부 |
| H06 | fake claimed approval/digest를 제시해도 결과 `BLOCKED_LIVE_OWNER_CRYPTO_REGISTRY_PROOF_REQUIRED`, Owner/Sigstore/Registry NOT_VERIFIED, externalWrites0 |
| H07 | existing 0.61.0 Candidate/Promotion pin 및 #229 HOLD 회귀, CI Scope Python compile + negative unit, 변경 HEAD의 새로운 required CI 성공 및 리뷰/충돌 없음 |
| H08 | 실제 0.61.1+ protected writer·독립 두 실제 Owner approval·signed OIDC·OCI readback·partial/unknown·no retry는 별도 RF-03 남은 acceptance |

테스트 파일: `src/tests/oci/test_rf03_release_handoff.py`; synthetic 형식 검증을 실제 GHCR 출고 증거로 사용할 수 없다.

---

## TP-273-RF03-PRE — exact source-bound 3-role release PLAN 음성 검증 (2026-11-09)

- R3P01 정상 RF-01 Packet/Main first-attempt CI verified, Main ref==실제 Squash SHA, source tree+release version 일치 시 **읽기 전용** `BLOCKED_LEGACY_WRITER_VERSION_PIN`만 출력. Candidate/Promotion/Issue 인수 증거는 NOT_VERIFIED, externalWrites0.
- R3P02 `0.61.0` 역사적 배포 버전·구버전 재게시 거부. 범용 SemVer `0.61.1/0.61.2/0.62.0/1.0.0` 구성을 검증하되 prerelease/leading zero/int overflow 거부.
- R3P03 실제 GHCR 대상은 `:version`, `:version-migrate`, `:version-cpu-worker` 정확 3개; RF-01 Packet `:v<version>`은 release 요청 의도이며 tag 생성이 아님. 별도 최신 alias 자동 승격 금지.
- R3P04 wrong Issue/PR SHA/tree/source/version, Owner/Repo, Main CI 미완료·재시도, releaseRequired false, wrong release target, Main ref drift·wrong type, 모든 부정 케이스 fail-closed.
- R3P05 기존 `registry_promotion.VERSION=0.61.0`, `candidate_policy.ROLES`, `promotion_policy.template().version=0.61.0` 불변/기존 #229 HOLD regression. 새 workflow GitHub GET 최소권한, GHCR/write/Issue 닫기 금지.
- R3P06 새 정확 PR HEAD required Scope/전체 applicable CI PASS 및 Codex review0, Ruleset 충족 전 merge/0.61.1 GHCR 게시 금지.
- R3P07 실제 protected Candidate/Promotion 코드 version-parameterization과 각각 **독립 승인** OIDC/3 role OCI digest/rollback·registry readback은 후속 RF-03 구현 필수(이번 PLAN은 이를 수행하지 않음).

---

## TP-273-RF02-P1 — 권한·후속 Main CI trigger 검증 (2026-11-09)

- P1-A: 실제 GitHub REST squash에 필요한 `contents:write`, Main dispatch `actions:write`는 **integrate job만**; plan/readback job은 read-only. Token scope가 넓어도 코드가 임의 Repo/Issue/GHCR write하지 않도록 fixed routes 검증.
- P1-B: GitHub_TOKEN merge 뒤 push 재트리거 없는 상태에서 정확 Main ref SHA CAS 후 `workflow_dispatch` 1회 요청. 이벤트에 정확 `rf02_merge_sha`와 `rf02_packet_sha256` 입력, 오류/timeout/no HTTP204은 HALT no-retry.
- P1-C: Main hold workflow는 기존 push 회귀 유지하고 dispatch input SHA==GITHUB_SHA, packet sha256=64 lowercase hex 검증; `HOLD_MAIN` 강제 불변.
- P1-D: Readback 동일 packet SHA+merge SHA인 dispatch run, `head_branch=main`, repo ID, workflow path, attempt1 및 required HOLD Job SUCCESS일 때만 `MAIN_VERIFIED`; 최신 pending은 `MERGED_WAITING_MAIN_CI`. Wrong SHA/packet/title/source/repo, retry/cancel/FAIL/SKIP은 성공 불가.
- P1-E: 자기 PR CI success/리뷰0/mergeability/ruleset 기존 Gate 유지; 중복 integrate는 정상 protected merge가 거부, remote timeout/unknown도 자동 재시도/rollback 금지.
- P1-F: 새 정확 HEAD hosted CI 및 리뷰 해결 전 Main 병합 금지; #229 HOLD/GHCR/tag/Issue Close 불변.

---

## TP-273-RF02 — protected owner integration exact-source 검증 (2026-11-08)

| ID | Gate / Negative |
|---|---|
| RF02-01 | Main 및 packet exact base SHA, 정확 PR Head·Tree·Package Version·Issue Open·Ready·mergeable True, Main ref 일치; drift·Draft·Issue Closed 거부 |
| RF02-02 | GitHub active ruleset ID/branch scope, squash-only, required aggregate strict, review thread resolution, bypass actors0/current user bypass=never. 규칙 변경·불확실 응답 fail closed |
| RF02-03 | GraphQL read-only Review Thread pagination+PR HEAD identity/모두 resolved. REST CHANGES_REQUESTED 거부·page overflow 거부 |
| RF02-04 | 정확 PR의 최신 HEAD CI attempt1/실제 적용 Job 전체 Success; A2 scoped Skip만 허용, doc-only PR은 필수 aggregate/scope 성공. Foreign PR association·CI FAIL/CANCEL/SKIP 거부 |
| RF02-05 | plan/readback 명령 외부 writes0, integrate Owner actual actor+sender/repo ID/attempt1 검증, 단일 정확 HEAD squash; API unknown/timeout no auto-retry |
| RF02-06 | Merge readback 실제 SHA/tree/단일 parent 및 Main push run/attempt1. 없거나 pending이면 MERGED_WAITING_MAIN_CI로 분리, FAIL은 성공 아닌 HALT. 성공한 Main 정확 run만 MAIN_VERIFIED |
| RF02-07 | RF-03/04 미구현 중 GHCR/Tag/Issue write0, #229 HOLD 유지. 새로운 HEAD Python unit/필수 Scope 및 full PR CI 확인 전 PASS/병합 주장 금지 |

Synthetic Python fake API 테스트는 `test_release_finalizer_integrate.py`에 배치한다. 실제 GitHub merge/dry-run 검증과 hosted CI 결과는 별도. Legacy #229 HOLD, 0.61.0 기존 digest/운영 상태와 분리.

---

## TP-273-PR274-REVIEW-P2 — 다른 PR CI evidence spoof 거부 (2026-11-08)

- P2-01 Open PR에서 `pull_requests=[{number:other}]` + 동일 HEAD/branch/same repo면 `WAITING_EXACT_PR_CI` 반환.
- P2-02 Merged PR도 **비어 있지 않은 다른 PR association**은 branch fallback을 허용하지 않는다.
- P2-03 Open PR의 빈 association은 성공으로 재사용하지 않고 정확 CI 대기; Merged PR의 빈 association + 같은 repo/branch/HEAD는 기존 squash 후 readback 호환 PASS 유지.
- P2-04 자기 PR의 최신 CI 실패를 다른 PR의 더 최신 CI 성공이 가리지 못하고 `RF_LATEST_CI_NOT_SUCCESS`로 중단.
- P2-05 Hosted 정확 신규 HEAD의 required Scope/aggregate SUCCESS 및 PR review thread 해결 전 병합 금지. 기존 CI 42485818897 성공은 이전 HEAD 근거로만 보존.

---

## TP-273-RF01-HARDEN — exact target·expiry·AC·CI attempt 회귀 (2026-11-08)

- HR01 `releaseTarget`은 `ghcr.io/planner77/layoutmanager:v<version>`만 수용. 외부 Registry/`latest` 거부.
- HR02 `issuedAtEpoch`≤현재≤`expiresAtEpoch`, TTL≤24h; 만료·초과 기간 거부.
- HR03 `ownerIntent` 세 Bool과 요청의 일치, 고유 AC ID, Close 시 AC 목록 필수. Intent는 실제 Owner 권한 증명이 아니다.
- HR04 PR/Main run 및 필수 Job `run_attempt=1` 확인; 재실행 attempt2를 PASS로 간주 금지.
- HR05 baseline PR CI 42481792421은 이전 HEAD 전용. 새로운 Hosted PR CI는 수정 소스 기준 별도 시작·완료 근거로만 기록.

---

## TP-273 — Release Finalizer 공통 기능 단계별 검증 (2026-11-08)

| Test | 필수 계약 |
| --- | --- |
| RF01-01 | Packet SHA256/닫힌 Schema/정확 Repo+Owner/PR+Issue/HEAD+tree+base/version>=0.61/3role/nonce/stopPolicy. 중복 키·추가 필드·임의 version·잘못된 타입 거부 |
| RF01-02 | 정확 PR source/tree/package version, latest PR CI/필수 aggregate+scope SUCCESS만 재사용. Ready 새 run FAIL·SKIP·취소·미완료·페이지 초과/중복 RUN 거부 |
| RF01-03 | PR Open/Draft 별도 상태; Squash merge의 실제 tree·단일 parent==승인된 base와 Main push release-HOLD Job 정확 SHA 성공만 수용; base pointer의 병합 후 자연 진행은 허용 |
| RF01-04 | Issue/PR 혼동 거부, live API timeout/잘못된 응답/비정상 token은 HALT. GitHub workflow PLAN은 contents/pulls/issues/actions read만, GHCR·Issue write0 |
| RF01-05 | releaseRequired/closeIssue 요청만으로 외부 GHCR 게시·Issue 완료를 인정하지 않음. signed 3role release/명시 AC receipt 미검증은 `NOT_VERIFIED` |
| RF02 | Ruleset/미해결 리뷰·Draft→Ready 재검증/충돌/merge CAS 및 Main CI exact SHA, merge 후 최신 Main drift에 대한 재확인. 후속, NOT IMPLEMENTED |
| RF03 | 기존 #229 Main/tag HOLD positive+negative, exact protected Candidate/Promotion 3-digest/OIDC/2 fresh Owner review/release version, old alias no overwrite, unknown partial fail-closed. 후속, NOT IMPLEMENTED |
| RF04 | Issue 전체 AC 충족/후속 분리·Owner GO/실제 release receipt 결합 후 딱 1회 close, 중복 호출 안전·source drift 거부. 후속, NOT IMPLEMENTED |

RF-01 CI Scope에 `src/tests/oci/test_release_finalizer.py`를 연결한다. 실제 Python 및 Hosted CI **결과 확인 전 NOT VERIFIED**. Read-only plan 성공은 출고/Issue 종료 성공이 아니다.

---

## TP-218-CI705 — native package 비교 재현/수리 (2026-11-08)

- C705-T01: 실패한 Docker audit의 실제 baseline/current 파일 집합·SHA 차이 및 각 build context/dependency/cache 입력을 대조한다. 가설과 관측을 분리한다.
- C705-T02: 기존 audit의 파일 누락·SHA 변조·native binding 부재·중복 layer·크기 gate 음성 시험을 유지하고 재현된 원인에 대한 최소 회귀를 추가한다.
- C705-T03: 수정된 동일 source baseline/current의 실제 Docker layer audit와 native SQLite smoke를 실행한다. 환경상 미실행이면 NOT RUN과 대체 증거를 기록하며 remote 성공을 추정하지 않는다.
- C705-T04: 관련 선행 Python/CI 계약 회귀·필요한 build/type/lint 검사, Developer 완료 검토 후 독립 QA 문서/검증, root 최종 review/conflict/secret 확인을 수행한다. 새 exact HEAD PR CI는 시작만 확인하며 완료 감시/병합/배포하지 않는다.

---

## TP-218-RR2-PATCH — source0.61.1 업그레이드 경로/선행 실패 (2026-11-08)

기준: `src/server/g7-operational/greenfield-upgrade-registry.ts`의 등록 경로와 `src/tests/integration/g7-greenfield-upgrade.test.ts`. 단일 운영 source0.61.0은 유지, 해당 proof는 **폐기 가능한 테스트 전용** old0.60.0→candidate0.61.1 경로다.

| Test | 검증 조건 |
| --- | --- |
| R2P01 | Scope 선행 Python `test_rr2_cleanup.py`가 실제 `require_upgrade_plan`의 `decision=UPGRADE_MIGRATION_REQUIRED`, `installedVersion=0.60.0`, `targetVersion=CURRENT_VERSION`, `registryChain=['MIGRATION','COMPATIBLE']`를 PASS로 검증 |
| R2P02 | 누락된 COMPATIBLE, 역순, 추가 MIGRATION, 추가 COMPATIBLE, 잘못된 installed/target version, `UPGRADE_COMPATIBLE` 결정은 모두 `RR2_UPGRADE_PLAN_INVALID`로 fail-closed |
| R2P03 | 기존 실제 Docker RR2는 정확 old GHCR pair/source/digest와 후보3-image/role/manifest identity, owned timeout/cleanup, wrong-plan approval 거부, 정상 마이그레이션 후 STOPPED readback, CPU Worker·Viewer, immutable backup/restore·cleanup을 기존 Gate 그대로 확인 |
| R2P04 | Scope·G7/Chromium·Static/Unit/Build·Docker·Required Verify가 정확 **새 PR HEAD**에서 성공하기 전 이 Unit/PR/Issue 또는 GO 확대를 PASS라고 기록하지 않음 |

실제 CI #704의 단계별 결과·오류는 FailureLedger/TestReport의 U-218-CI704에 보존하며, 이 문서는 시험 완료 증거가 아니다. 새 PR CI는 시작 확인 후 완료 모니터링하지 않는다.

---

## TP-218-L05 — Scene 목록 조회 결함 회귀 (2026-11-08, 구현 전)

선행 설계/AC는 [Issue218](Issue218.md) 최신 LS01–07이다. 아래 L05-01–06은 같은 요구의 검증 묶음이며 최종 결과는 LS01–07로 추적한다. 기존 #225 signed 업로드→독립 CPU Worker→verified Scene·새 Viewer, KILL/OOM·복구/운영 근거는 해당 기능의 기존 증거로 재사용하며 이번 상태 UI 시험과 구별한다.

| TC | 필수 검증 |
| --- | --- |
| L05-01 | 0/1/100/101/201개·중복 ID·DWG에서 모든 표시 DXF를100개 이하 순차 batch로 누락 없이 조회; per-row 요청 금지 |
| L05-02 | 실제 React layout-effect commit probe의 disabled→enabled/A→B→A 및 취소를 무시한 늦은 응답/오류, 탭 숨김→재개·목록 변경·수동 갱신·해제에서 이전 generation state/timer/retry 권한 복원0 |
| L05-03 | pending만 polling; known pending의 연속 통신 실패 유한 복구, 초기/terminal 실패 자동 loop0·명시 상태 갱신; HTTP 오류를 Job 실패로 바꾸지 않음 |
| L05-04 | FAILED/BLOCKED/RETRY_WAIT allowlisted 사유/phase의 한글·일반 fallback; private 값 미노출·DWG 해당없음·원본 성공과 Scene 실패 구별 |
| L05-05 | 실제 React/Browser에서 상태/갱신/재시도 버튼·키보드/오류·좁은 화면 검증; 기존 signed G7 재시도 정책·READY 검증 회귀 |
| L05-06 | package/lock0.61.1, 기존0.61.0 identity 보존·같은 schema COMPATIBLE edge·다운그레이드 거부·release HOLD; build/type/lint/관련·전체 unit·필수 PR CI 시작 |

실제 FAIL/미실행은 FailureLedger/TestReport에 분리한다. 이번 인계는 PR CI 시작 확인까지만 수행하고 모니터링·병합·운영 배포는 수행하지 않는다.

---

## TP-225-G3-ACTUAL — 승인된 제한 파일럿 전환 (2026-11-08, Manager)

사용자 명시 응답 **“운영 전환·Worker 활성화 승인”**과 Operation의 구체 전환안에 따른다. 추가 숫자 SLA/기능 범위를 승인 조건으로 만들지 않는다. Root만 운영 작업을 수행하며 독립 QA는 실제 receipt를 읽기 전용으로 검증한다.

**실행 수용:** G3A01–06의 승인된 운영 작업과 읽기 전용 독립 QA를 근거로 Manager는 **ACCEPT_LIMITED_PILOT**으로 판정했다. Fresh capture/old restore, 공식 migration/flags OFF smoke, 실제 flags ON 단일 Worker·기존 business/CAD 보존과 소유 정리/rollback 보관을 확인했다. 실제 운영 인증 Scene journey 미실행과 signed candidate E2E 재사용, 유한 host metadata 관측, NO_NUMERIC_SLA를 구분한다. 정확 측정/receipt/hash와 사전 HALT 이력은 TestReport G3 및 FailureLedger가 정본이다. 최종 문서 required CI/통합·이슈 종료는 Root의 후속 처리이며 운영 재승인 단계가 아니다.

| TC | 수용 기준 |
| --- | --- |
| G3A01 승인·identity | PR270/Main365ebe/CI700 적용8개 성공과 사용자 GO를 기록. 기존 운영 App/volume/port/Origin/G7 정책 및 승인 불변 App/Migrator/Worker3digest/source33f377을 확인. 기존 사용자 dirty Compose/.env·Git tag/latest/추가 GHCR 쓰기0. |
| G3A02 fresh 복구점 | 승인 quiet window에 현재 writer/정확 App을 확인하고 새 동일 epoch DB/WAL/CAD/설치·필수 복원 설정을 private 보관. freeze의 수락 쓰기0·source identity·hash/정합성 및 fail-safe 재개를 실제 관측 범위대로 기록. historical archive를 fresh capture로 재명명0. |
| G3A03 rollback 준비 | fresh 복구점의 등록0.58 schema/history·전체 기존 행/Current/원본 SHA·설치 identity를 독립 복원/readback으로 확인. 백업/원래 old image·설정을 유지. 새 쓰기 발생 뒤 rollback은 새 DB/CAD/감사 상태를 먼저 보존하고 새 목적지에0.58을 복원; 기존 live volume 덮어쓰기0. |
| G3A04 정식 전환 | 별도 private 설정·검토된 Compose와 fresh 공식 plan 지문으로0.58→0.61 apply/start. 먼저 flags OFF에서 exact App·health/G7/기존 조회·schema와 기존 business/CAD 보존 확인. old App/new schema 혼용0·stale plan 재생0. |
| G3A05 제한 활성화 | 승인 범위에서 Scene 두 flags ON, 정확 단일 CPU Worker1개·UID10001/CPU1/RAM768MiB/PID64/read-only root/network none/같은 volume을 readback. 기존 backfill·계정/권한 변경0. 지원 subset/미지원·SourceIndex 경고를 유지하며 기존 signed exact-digest E2E와 새 운영 상태 관측을 구별. |
| G3A06 실제 판정 | 실행/중단·복구점/경과시간·보존·cleanup을 private receipt와 정제 문서에 기록하고 독립 QA→Manager 수용. 운영 실패/미실행은 숨기지 않음. NO_NUMERIC_SLA, 자동 publisher HOLD, #218/#268 독립 AC 유지. 완료 근거 확인 후 Root가 #225 종료를 판정. |

---

## TP-225-G2-CLONE — 실제 snapshot 업그레이드 및 제한 LINE 검증 (2026-11-08, Manager)

| TC | Acceptance Criteria |
| --- | --- |
| G2C01 | immutable archive625e6b…의 hash/exact registered0.58/schema/manifest를 재확인하고 새 nonce-owned private empty volume만 복원. 기존 OR58 old App/auth restore 근거 재사용; 원본 archive/운영 volume 불변. |
| G2C02 | 승인 게시된0.61 App/Migrator/Worker3 manifest digest/source/role을 pin. 실제 clone에서 정식 upgrade 경로를 실행하고0.61 schema/install state 및 기존 business rows/CAD/Current 보존 비교. 구버전 App/new schema 혼용0. 이후 새0.61 App을 exact image ID/source/nonce/mount/internal network/host port0에 결합하여 flags OFF로 시작하고 bounded health/status 및 정책상 공개 허용 CAD 조회·원본 SHA를 확인. 시작 전 전체 행 보존, 시작 후 선택 business/CAD 보존을 구별. |
| G2C03 | 게시된 정확3digest에 결합된 기존 signed candidate RR2/RR3의 지원 LINE HTTP upload→자동 QUEUED→분리 CPU Worker READY/immutable DTO→fresh authenticated Viewer/reload/원본 GET0 근거를 재사용. 결합이 불충분하면 기존 경로의 별도 synthetic 재검증. synthetic 설치와 actual snapshot clone의 증거를 명시적으로 구분. |
| G2C04 | 실제 clone 인증은 사용자 정상 로그인만. 기존 password/hash/session reset/copy/extraction0; 권한·Site 수정0. 인증 미확보는 해당 actual-clone 경로 NOT RUN으로 유지하고 독립 synthetic journey 진행. |
| G2C05 | Worker nonroot/read-only/resource/network isolation 및 exact owned cleanup을 검증. G2 업그레이드 관측 뒤 의도적 baseline 복귀 리허설은 기존 FUP1 helper로 동일 immutable625e archive를 또 다른 새 empty owned volume에 복원하고 exact0.58 App/HTTP·business/CAD hash를 확인한다. 새 스키마 in-place downgrade나0.61 생성 backup의 정식 restore PASS로 확대하지 않는다. 새 테스트만을 위해 기존 운영 stop/capture/start0. immutable archive 최종 hash 동일. |
| G2C06 | Developer→Manager review→독립 QA→Manager 수용. 관련 자동검사와 exact-HEAD required CI 통과; source0.61.0 유지. 실패/한계 및 실제 TC별 결과를 TestReport/FailureLedger에 기록. |
| G2C07 | 사용자 “소규모 조직에서 내부적으로 운영할 예정이라 딱히 기준이 없습니다.”에 따라 NO_NUMERIC_SLA. 숫자 목표 부재를 blocker로 두거나 임의 목표 생성0. 실제 백업 시점/복구 경과시간·freeze 수락쓰기0·백업 기준 손실0을 보고하고 rollback 전 신규 쓰기를 보존한다. G1 historical writer 한계와 G3 exact maintenance/flags GO는 별도. 구체적인 digest/복구점/실행·중단·복구 절차 준비 뒤 승인 요청; 자동 GO-PILOT/이슈 종료0. |

**실행 판정:** G2C01/02/05 실제 격리 upgrade·App public readback·이후 같은 archive의0.58 replacement-volume 복귀/cleanup 및 독립 fingerprint 확인을 수용했다. G2C03은 정확 출고3digest의 기존 signed candidate 근거 재사용이고 G2C04의 actual-clone 정상 인증은 NOT RUN이다. G2C06 로컬 검증/독립 QA 완료와 새 exact-HEAD CI를 구별하며, G2C07의 Owner 운영 GO는 아직 별도다. 실제 수치/한계는 TestReport U-225-G2-ACTUAL을 따른다.

**G2 attempt1 실제 lifecycle 수리:** 새 App의 Docker CREATED 상태에서 `NetworkID`가 빈 값인 관측으로 start 전 identity 검사가 실패했다. network object의 정확 ID/name/internal/nonce·container network mode/name 집합은 시작 전에 확인하고, CREATED의 빈 runtime ID만 허용한다. 다른 비빈 ID는 거부하며 start 이후 HTTP/health 성공 전에는 정확 runtime NetworkID를 요구한다. created-empty 양성·wrong-ID 음성·started-empty 음성 회귀를 추가하고 이전 실패/미시작을 보존한다. 새 nonce 재시도와 독립 QA 전 full G2 PASS로 기록하지 않는다.

---

## TP-225-G1-SCHEMA — 기존 OR58 exact 0.58 검증 보완 (2026-11-08, Manager)

Issue225의 G1 최소 구현: 기존0.58 실제 복원 결과는 보존하고, 두 복사본의 동등성과 등록 release/schema 적합성을 구별한다. 제품/운영 변경 없이 기존 OR58 archive verifier에서 G7 schema/release 정본을 재사용한다.

| TC | 수용 기준 |
| --- | --- |
| G1S01 | repository-registered0.58의 실제 full schema/history와 local CAD/asset를 가진 소유 synthetic archive 통과. exact validator가 fingerprint/restore preflight 경로에서 호출됨을 검증한다. 단순4table fixture 통과는 더 이상 exact-schema 근거가 아니다. |
| G1S02 | 등록 application table/column/index/trigger drift 또는 추가 application object는 두 archive에서 동일해도 거부. SQLite 내부 object와 migration 메타 테이블 자체 DDL은 기존 validator의 범위를 따른다. 검증 실패는 restore volume create 전에 발생한다. |
| G1S03 | migration 누락/extra row/잘못된 checksum/미완료 또는 rolled-back history 및 newer0.60/0.61 baseline 거부. source0.58 declaration/schema ID/manifest 불일치를 거부한다. |
| G1S04 | 기존 integrity/FK/local CAD/Scene bytes mismatch/S3 locator 거부 및 WAL disposable-copy 처리 보존. DB/CAD/archive 원본 hash 불변, 운영 Docker/network/.env 접근0인 synthetic 시험. |
| G1S05 | bridge가 필요하면 bounded subprocess, 실패/잘못된 출력 fail closed, stdout/stderr에 DB행·원본 경로·credentials 유출0. 검사 런타임/의존성 부재는 성공으로 fallback하지 않는다. |
| G1S06 | 독립 QA→Manager, 관련 자동 테스트·typecheck/lint/build 및 CI 기존 scope 연결 확인. 실제 operating archive 재검사/운영 중지·복원/독립 writer 증명/RPO·RTO 수용은 실행되지 않았다면 NOT RUN. GO-PILOT NO-GO와 FUP5/#268 독립 범위 유지. |

---

## TP-225-FUP4 — 지원 범위 설계 수용 기준 (2026-11-08, DESIGN_ONLY)

현재 수용 대상은 조사·설계·독립 검토다. 아래 future implementation 시험 설계는 실행 PASS가 아니며 converter 구현과 runtime proof는 다음 별도 Unit이다. 정확 semantics/reference의 정본은 Architecture FUP4다.

| TC | 현재 설계 수용 조건 |
| --- | --- |
| FUP4-D01 boundary | docs-only diff, source0.61/operating0.58·product/CI/code 변경0. 현재 actual fullfile UNSUPPORTED/NO-GO와 미래 지원 설계를 구별 |
| FUP4-D02 observed coverage | immutable archive/source SHA 결합, selected metadata3열만, section/header/table/record/unsupported vocabulary aggregate와 BLOCK graph/INSERT 형태를 조사. 이전 inventory 추정과 새 관측을 구별; 실제값 공개0/원본 변환0 |
| FUP4-D03 primary meaning | Autodesk primary sources로 section/table/BLOCK_RECORD/BLOCK/INSERT common fields·transform·inheritance의 사실 확인. format 사실·이번 좁은 정책·미확인 의미를 명시; unknown/metadata blanket skip 금지 |
| FUP4-D04 transforms | basepoint/scale/rotation/insertion 및 nested 행렬 순서의 손계산 golden. 음수/mirror·nonuniform circle/arc·zero·OCS/Z·array·attribute 정책과 각각 양성/음성 계획이 빠짐없음 |
| FUP4-D05 inheritance | layer0 및 named layer, BYLAYER/BYBLOCK color/linetype/weight·visibility/locked/plot에 대해 context와 resolution 순서 및 block 밖 BYBLOCK 정책 명시; 숨겨진 unsupported geometry도 전체 거부 |
| FUP4-D06 graph/resources | unique symbol/handle·BLOCK_RECORD owner/ref·missing/cycle/depth/shared DAG 규칙, instance/expanded primitive/segment/time/memory/DTO 한도, transform후 좌표·정밀도0.05+0.05mm cap·failclosed 계획. raw definition수와 expansion수 구별 |
| FUP4-D07 smallest unit | 실제 전체파일 통과를 약속하지 않는 최소 구현 Unit, 선행 metadata와 geometry 의미 범위, 후속 bounded Units, 새 offline identity와 기존 FUP3/product admission 보존을 명시 |
| FUP4-D08 review | Manager 요구/AC→Developer aggregate 분석+primary research→Manager 설계검토→독립 QA source/math/evidence 검토→Manager 제한부 설계수용. 실행하지 않은 app/runtime/browser 테스트 PASS0; Root docs 검사/PR CI/merge 별도 |

---

## TP-225-FUP3 — HEADER/TABLES·layer/style 후보 AC/TC (2026-11-08, 구현 전)

아래 항목은 구현 전에 확정한 수용 기준이다. 실제 실행 결과와 제한은 TestReport FUP3를 따른다. Architecture FUP3 canonical contract가 의미 정본이다.

| TC | 수용 조건 |
| --- | --- |
| FUP3-01 structure | required HEADER/TABLES/ENTITIES·종료/유일성, TABLE/ENDTAB nesting·capacity70(actual<=capacity)·256/table768total·name/handle/case collisions·canonical nonzero/no-leadingzero hex handle·A/a duplicate 및01/000A rejection·cross-table owner330 mismatch·owner330 일치·missing layer/continuous refs·unknown table/section/header/field 음성. 순서변경 가능한 record field는 중복검사로 처리 |
| FUP3-02 color | layer ACI1–7/BYLAYER, entity explicit override, entity/layer RGB420 precedence(충돌62포함), 24bit 경계. unsigned misuse/unknownACIwithout420/BYBLOCK/negativeentity/colorbook 음성. independent RGBgolden 비교 |
| FUP3-03 visibility | off/frozen/entity60 hidden, locked visible/nonfade, plot0 interactivevisible. hidden geometry/segment retained 및 full validation; hidden invalid/unsupported input 전체reject. Browser hidden-fixture 영역 pixel0, visible/locked expectedcolorpixel>0 |
| FUP3-04 linetype/weight | continuous only·missing ref/BYBLOCK/dash/complex record 거부; entity/LAYER/DEFAULT weight precedence와 공식enum·LWDISPLAY0/hairline metadata 비교, display1/invalidenum/xrefreject. actualwidth fidelity 주장0 |
| FUP3-05 dormant STYLE | finite metadata/no externalfontread/defaultmetrics/stylecount 보존; unknownflags/shape/vertical/bigfont/invalidfontpath/unknown1071reject. STYLE있어도 TEXT/MTEXT/ATTRIB payload0. 현재 style/header 읽기가 fullfile지원 증거아님 |
| FUP3-06 DTO | newidentity/exactkeys/source/count/declared+resolved 재검증; forgedRGB/visibility/locked/weight/origin/ref/duplicateID/lateNaN 거부. FUP2 tool/DTO회귀·제품newbuilderManifest/admissionreject·oldLINEcontract 유지 |
| FUP3-07 actual proof | private durable readback·전체 geometry/precision/resource caps 유지; 전체importclosure hash bound actualnormal+120s stall partialreject/kernel limits/ownedcleanup; newfreshBrowser numeric/material/color/hiddengoldens+pixels/errors0. 기존FUP2proof 재명명0 |
| FUP3-08 actual unsupported/privacy | immutablewholeDXF finalsource replaypayload0/hash보존·새rejectstage만 기록, 원본transcode/filter/authread0. publicnames/handles/font/text/coords0, selectedmetadata3columns만. 원래 dirty 내용 불변, operating/retained volume data 미mount·미변경, 앱/운영버전·제품변경0 |
| FUP3-09 acceptance | Developer→Manager source review→독립QA→Manageractualscope 수용. test-only버전0.61유지; fullCADREADY/pilot/OOM미실행claim0; Rootfullchecks와exactheadCI별도 |

---

## TP-225-FUP2 — offline primitive 후보 구현 AC/TC (2026-11-08, 요구사항·결과 추적)

FUP2-02/04 closure 추가 음성: 유효하게 표현될 수 있는 group70=0 open polyline `[A,B,C,A]`도 이 canonical subset에서는 전체 후보 payload0으로 거부한다. closed flag의 repeated terminal과 별도 fixture로 검증하고, 입력 bytes/hash·flag 불변을 확인한다. 이는 문서 전체 DXF invalid 증명이 아닌 UNSUPPORTED 범위 검사다. FUP2-05에는 fake clock으로 parser/geometry cooperative deadline 거부를 재현하는 회귀를 추가하고 실제120초 parent watchdog 실행과 구별한다.

아래는 구현 전에 확정한 승인 AC이며 실제 실행·한계·최종 수용은 TestReport FUP2를 따른다. Architecture FUP2 구현 계약의 offline CANDIDATE를 검사하고 제품 READY 수용을 요구하지 않는다.

| TC | 실제 수용 조건 |
| --- | --- |
| FUP2-01 byte/parser | UTF8와 explicit1252 synthetic positive, source bytes/SHA 불변; 미정의1252 bytes·malformed UTF8·누락/충돌 codepage·odd/truncated pairs·NUL/EOF·중복 section/field·unknown header/entity/field/section 음성. 임의 skip/추측 encoding0. |
| FUP2-02 primitive golden | LINE, CIRCLE, ARC350→10/10→350/사분면 boundary, open/closed straight LWPOLYLINE. endpoint/bbox/radius/orientation/closed connectivity를 독립 analytic golden과 비교. same-angle ARC·radius<=0·invalid vertexcount/flags·bulge/width·nondefault normal/Z/layer/style·duplicate/zero-length 음성. |
| FUP2-03 precision | tessellation sagitta<=0.05mm 및 원 double→Float32 vertex Euclidean<=0.05mm, 합산<=0.1mm. 큰 양/음 좌표·작은 radius·극단 sweep·float collapse·segment cap 초과 음성. 저장후 실제 buffer/연결을 검사하고 self-reported bound만 신뢰0. |
| FUP2-04 envelope boundary | exact offline schema/state CANDIDATE/builder/source·units·ID/order/count·buffer key/type/finite/length/caps full validation. unknown key/builder/state/foreignSHA/duplicateID/late scalarNaN/falsecount/truncated buffer 거부. 제품 validSceneScope/Manifest/payload 경로는 새 Builder를 거부; old Builder로 임시 relabel0. |
| FUP2-05 durable bounded runtime | private exclusive tempfile fsync/readback byteSHA/fullvalidation·owned cleanup; input16MiB/pairs300000/segments5000/coord1e6/payload32MiB 경계. 실제 parent120s 강제timeout/kill와 resource-restricted synthetic 실행·부분결과 미수용을 기록. Docker fixture와 제품/운영 자원을 구별. |
| FUP2-06 fresh Browser | synthetic saved candidate bytes를 fresh Browser 별도 restorer에 전달; golden geometry/Float32buffers/segments/bbox 동일, canvas visible/pageerror0. Node generation과 별도 Browser reconstruction을 구분하고 production Viewer READY라고 표시0. |
| FUP2-07 mixed/actual unsupported | 지원 LINE과 unsupported entity/section을 혼합하면 전체 후보 payload0. 실제 immutable DXF 전체는 UNSUPPORTED·원본 SHA 보존이 기대값; 일부 entity만 빼내 성공 처리0/real source artifact0. |
| FUP2-08 isolation/regression | test-only src paths·앱0.61.0 유지, production import/admission/Builder/Worker/Schema/DB/flags 변경0을 검토. 기존 strictLINE 양성/음성·unknownBuilder rejection 회귀. Developer→Manager review→독립 QA→실제 TC별 PASS/NOT RUN 수용, 원래 dirty tree·auth material 접근0. |

---

## TP-225-FUP1 — 최소 후속 Unit AC/TC (2026-11-08, Manager 구현 전)

| TC | 수용 조건 |
| --- | --- |
| FUP1-01 original binding | immutable backup SHA와 실제 DXF SHA/byte length를 private evidence에 결합하고 전후 원본 hash 동일. 원래 operating/보존 restore volume 미변경. 실 CAD/DB/text/path/auth material 커밋·public 출력0. |
| FUP1-02 bounded inventory | bytes/pairs/section/entity/depth/시간·메모리 한도, truncated/odd group/duplicate section/invalid code/EOF/binary DXF/encoding conflict 음성. 엄격 LINE synthetic positive와 실제 파일 결과 구분. 선언 ACADVER/codepage/units, closed entity-count 및 layer/style/extrusion/block/text feature flag를 분석; unknown을 silent ignore 금지. |
| FUP1-03 renderer decision | 실제 inventory 결과로 다음 smallest converter subset/encoding policy·추가 TC를 명시. FUP1 자체 READY/지원 PASS0. 지원 확장 시 새 builder identity·원본 bytes SHA·geometry/units/layer/style/text/block 근거와 unsupported fail-closed 필요; 기존 builder/Job/Schema 의미 변경0. |
| FUP1-04 fresh clone authority | 새 nonce-owned empty volume·정확 old image/설치 identity·기존 backup만 사용. retained restore/운영 volume 재사용0. internal no-host 기본; 필요 시 별도 localhost-only bridge의 upstream/CID/network/port·Origin/Host/CSRF 정합성과 소유 cleanup을 검증. signed origin 요구를 약화하지 않음. |
| FUP1-05 legitimate user auth | 사용자 직접 clone 정상 로그인, fresh browser context, source cookie/session export·DBauth material 읽기·계정/role 변경0. 사용자 입력 전 AUTH_PENDING. clone 로그인만 clone auth PASS; source 로그인 성공을 재사용 증거로 표시0. |
| FUP1-06 protected reads | 인증 후 허용 Location/Version/Current·원본 size/SHA·Viewer 조회; HTTP origin/CSRF/auth 결과와 정상 auth/audit 부수효과 구분. 업무 row/원본 불변, Scene0이면 READY 관측 NOT RUN. 기존 공개 CAD 계약은 별도 보호 인가 증명으로 확대하지 않음. |
| FUP1-07 validation | Developer 구현→Manager source review→독립 QA; 실제 offline 파일 분석·clone route/login 실행별 상태와 한계 기록. 테스트용 synthetic provenance와 실제 파일을 구분. 운영 배포/flags/registry/latest/Git tag/issue closure0; GO-PILOT 자동 승격0. |

---

## TP-225-ARV — 인증 업무 조회·READY 검증 (2026-11-08, Root 대행 Manager 설계)

| TC | 조건 |
| --- | --- |
| ARV-01 identity | 실제 source0.58·기존 image/config/volume healthy를 읽기 전용 확인하고 backup 보존·원래 사용자 변경 보존. 실 운영 중지/배포/flags·계정/권한 변경0. |
| ARV-02 legitimate auth | 기존 계정의 정상 로그인/현재 승인된 browser context만 사용. 사용자가 직접 비밀번호 입력, 채팅/로그/명령·스크린샷으로 수집0, DB session 재사용/위조/계정 복구 우회0. 접근 경로가 없으면 필요한 사용자 동작을 요청하고 AUTH_PENDING 표시. |
| ARV-03 business reads | 로그인 뒤 허용된 Location/Version/Current 표시, 원본 GET/size/SHA, Viewer 읽기를 기존 데이터로 검증. 기존 공개 CAD 계약의 기능 관측이며 보호된 Site 읽기 인가 증명으로 확대하지 않는다. 원래 운영 source와 격리 clone 결과를 구분한다. 토큰/개인정보/원본 내용은 public 출력0; 정상 Auth/Audit 변화와 업무 데이터 변경 구분. 쓰기·권한변경·재시도/업로드 없음. |
| ARV-04 READY eligibility | 실제0.58의 Scene/Job schema·READY0과 제품 flags OFF의 의미, published0.61 CPU converter의 지원 조건을 primary code/이미지로 확인. 운영에 새로운 READY를 만들지 않으며 기존 CI/합성 proof를 실제 dataset READY로 relabel 금지. |
| ARV-05 isolated verification | 추가 READY 시험이 필요하면 새로운 owned namespace/빈 테스트 데이터·정확 승인 이미지·테스트용 정상 로그인 경로로만 실행하고 실제 운영·백업복사본의 계정/권한/원본은 변경하지 않는다. eligible subset/unsupported/미실행을 구분하고 owned cleanup. |
| ARV-06 acceptance | 실제 실행/Actor/범위·한계를 기록하고 독립 QA→Root 대행 Manager 수용. 미실행 PASS/무조건 pilot GO0. 문서·정상 commit/push/필요한 scoped CI를 완료. |

---

## TP-225-OR58 — 실제 운영 0.58 복원 검증 AC/TC (2026-11-08, Manager 설계 AC)

RF-09의 운영 baseline 잔여를 최소 범위로 검증한다. 기존 registry 출고 수용과 GO-PILOT NO-GO는 유지한다. 실제 사용자 유지보수 응답 후 운영 stop/capture/restore/startup·보존 관측을 실행했다. TC별 관측 성공과 host writer 독립 배제·인증 HTTP/READY의 미검증을 구분하며 TestReport U-225-OR58-ACTUAL-20261108을 따른다. 모든 AC를 일괄 PASS로 바꾸지 않는다.

| AC / TC | 실행·수용 조건 |
| --- | --- |
| OR58-01 inventory | 정확 original App/Migrator container ID, local immutable image ID/RepoDigest(존재 여부), source/version/role/platform, volume mount, install manifest/schema/migration history/health를 비밀 값 없이 결합. 이미지 label은 signed provenance로 표현하지 않는다. `.env`/원본/DB/credentials 출력·커밋0. |
| OR58-02 preflight | private ignored 0700 evidence/0600 files, 충분한 공간과 owned resource nonce, 정확 source volume 및 모든 mount/writer inventory, bounded capture/start timeout와 fail-safe original restart 계획을 실행 전에 검토. unrelated RR2/registry 자원 접근·정리0. |
| OR58-03 snapshot | 승인된 짧은 maintenance에서 정확 기존 App graceful stop 및 exit/volume writer0를 실제 관측. source를 readonly mount하여 DB+잔존 WAL/SHM+CAD/Scene+G7 identity를 하나의 capture epoch로 외부 private recovery set에 보존하고 전후 inventory/hash 일치 확인. live tar/순차 online DB+CAD copy를 같은 snapshot으로 주장하지 않는다. host 외부 writer 배제 근거가 없으면 한계/미확인을 명시하고 same-snapshot PASS 보류. |
| OR58-04 recovery point | writer0 확인 시각, capture 시작/완료, original restart/healthy 시각과 정지 시간을 기록. freeze 시점까지 committed data loss0을 검증한 범위에서만 주장. 재개 후 실제 장애 시 잠재 손실은 snapshot 이후이며 목표 RPO와 관측 elapsed age를 구별; 미래 사고 RPO0 주장0. |
| OR58-05 isolated restore | 새 empty nonce-owned volume에 동일 recovery set을 실제 복원. 원본 volume readonly/덮어쓰기0. recovery set 및 restored copy에서 SQLite integrity/FK/exact schema·installation/migration identity, 모든 business table logical rows/hash, Current/Version/Job/Scene/Audit 및 CAD/Scene bytes/size/SHA를 비교. WAL 복구·정규화는 disposable copy에서만 수행. |
| OR58-06 exact old startup | 실제 operating image ID0.58만 pull/build/migrator/upgrade 없이 새 namespace/internal network에 시작하며 host port 공개0. 외부 통신·worker/자동 job·실 secret 전달 차단을 유지하고, 정확 clone CID 안에서 `docker exec`로 `127.0.0.1:3000`의 health/status HTTP 응답을 실제 검사한다. old schema+old App 일치 및 권한상 허용된 기존 HTTP 조회/source/Current/READY를 검증. 인증 부재는 NOT RUN으로 남기며 계정 생성·권한 변경·운영 token 탈취0. |
| OR58-07 preservation | capture 후 원래 container/image ID/volume/config/port/healthy 보존. 원래 서비스는 capture 직후 재개하고 격리 restore 동안 정지 유지하지 않는다. immutable captured state와 restored business state 보존을 확인하되 재개된 운영 DB의 정당한 후속 변경을 실패나 freeze 증거로 오인하지 않는다. |
| OR58-08 acceptance | Developer 구현·실제 실행 증거→독립 QA→Manager 수용. 실제 stop/start/backup/restore/HTTP/negative 미실행을 PASS 금지. public docs는 정제 hash/count/result만; DB/CAD/사용자 행/원본 이름/auth material은 private 유지. 복원 근거 수용이 자동 pilot/deploy/flags GO는 아니다. |

---

## #225 실제 완료 추적 — registry와 운영 수용의 분리 (2026-11-08)

| 요구사항/AC | 구현 또는 실제 통제 | 검증/실제 결과 |
| --- | --- | --- |
| reader/CP | M62 helper·Owner/Actions matrix·같은 ID의 최종 Main/v* 정책 | 실제12 capability+14거부 외부 감사/독립 QA 수용, 최종 복원·own fixtures 정리; strict PENDING/직접FF 기대값 미충족과 공동실패 한계 보존 |
| LP/writer/environment | legacy355693716 disabled·168완료·safe probe 거부·Owner 보고 패키지 ACL·환경265 | 실제 disabled-rerun403/3번째 rerun POST0, 최종 private399/기존396불변, main-only/sole Owner/false admin bypass; 새 API grant attestation은 없음 |
| DOT01–05/RA | singular ID dot·공통 grammar·bounded session·fresh source33/CI683/candidate5283 | 로컬독립93+추가57, 실제 CI47/13·Vitest1103/필수8개, candidate42396085571의 graph/runtime/복구/OIDC4/negative6/정리 PASS |
| RF-C/RC | signed candidate 원문을 exact3 final ref로 복사 | promotion42398185878의 별도 실제 review·fresh crypto/graph·COMPLETE3/3 및 독립 최종 raw bytes/digest/config/기존 별칭 보존 |
| 파일럿/운영 수용 | registry-only baselinea6와 operating0.58을 구별 | 운영 동일 snapshot/schema/RPO/restore/old App start 미확인으로 NO-GO; 배포/flags/latest/Git tag/issue 종료0 |

결과 정본과 exact digest는 TestReport U-225-REGISTRY-20261108이다. 순차 registry 관측은 atomic 변경·외부 writer 완전 배제 증거가 아니다.

---

## TP-225-OBSERVED-DOTTED-UPLOAD-ID — 실제 singular 세션 ID 문자 보완 (2026-11-08)

실제 protected taxonomy2 run42392837552/source72181/packet97218의 결과 SHA20cbbaa4034a1a0cbb8ce3e3aa8b4ee35683c007b7fd52b6f930a8a7d34baa29를 Manager가 확인했다. 단일POST202 응답의 raw/resolved path는 동일 fixed singular `/v2/planner77/layoutmanager/blobs/upload/` prefix이며 마지막 단일 segment length39/classes alpha,digit,hyphen,dot, query0이었다. 모든 currentFS 조건이 true이고 pathPattern만 false다. dot 위치/개수/UUID 또는 숫자 suffix 의미는 미관측이며 원문 ID는 미보존이다. 이 정보로 추가 diagnostic POST 없이 최소 실제 문자 보완을 수행한다.

| AC / TC | 최소 범위 |
| --- | --- |
| DOT-01 | **singular upload 경로에만** 기존 ASCII ID charset에 literal dot를 추가해 `[A-Za-z0-9_.-]{1,200}`를 허용한다. plural uploads 경로는 기존 `[A-Za-z0-9_-]{1,200}` 그대로 유지한다. 관측39길이나 UUID+'.digits'로 임의 schema를 만들지 않는다. fixedrepo/origin과 단일segment/bounds는 동일하다. |
| DOT-02 | raw 단독 '.'/'..' segment 거부를 URL resolution 전에 유지한다. percentencodedpath/encoded dot·separator, slash/backslash/control/nonASCII/다른repo/manifest/userinfo/fragment/port 변형 등 기존 거부는 그대로다. opaque ID 내부 dot은 path traversal segment와 구별한다. session descriptor/digest/size/path·durable intent·singleuse·uncertainnoRetry·rawquery bytes 보존은 변경하지 않는다. |
| DOT-03 | 합성 length39 alpha/digit/hyphen/dot 단일segment로 oldRED/newGREEN을 재현한다(실제ID 복원/출력0). dot 위치가 다른 허용 사례·1/200 bounds 및 plural-dot 거부, singular '.'/'..'/traversal/encoding/201길이/기타문자 음성을 추가한다. 실제 runtime upload 성공은 후속 candidate에서만 관측한다. |
| DOT-04 | diagnostic currentCandidatePredicate의 pathPattern을 정확한 새 singular/plural grammar와 동기화하고 실제 upload_target과 deterministic adversarial equivalence를 검증한다. taxonomy 출력/네트워크/protocol/workflow 권한 및 protectedreview gates는 바꾸지 않는다. source는 candidate_registry.py/test_candidate_publish.py/registry_upload_diagnostic.py/test_registry_upload_diagnostic.py 네 파일의 최소 변경만 허용한다. |
| DOT-05 | 실제 구현 주체는 Root Developer fallback으로 기록한다. Manager review→독립 QA candidate/diagnostic/registry/promotion 전체 관련 회귀→정상 fullCI/Main→새candidate3packet/nonce/freshattempt1/실제delegatedOwnerreview를 따른다. 후보70/fdfd 실패 및 진단7f/97218 소진 budget은 불변이며 반복POST/운영변경0. |

Manager는 위 bounded source 구현 GO를 판정한다. dot 클래스의 실제 관측과 원문token의 미확인을 구별하며 제3후보 성공을 선행 주장하지 않는다.

---

## TP-225-UPLOAD-TAXONOMY — 두 번째 실제 후보 실패의 최소 경로 관측 (2026-11-08)

candidate2 run42388044377/source31998d6/packetfdfd9020은 실제 CA_UPLOAD_LOCATION_REFUSED로 실패했다. 3-role build/RR1/RR2 및 cleanup 성공은 publish/OIDC/서명/artifact 성공이 아니다. 기존 finite 두 경로는 실제 응답을 수용하지 못했으며 old진단7f의 path 정보 부족과 소진 budget을 보존한다. 추가실행은 oldrun/packet retry가 아닌 별도 검토된 source/새packet/freshattempt1의 새 진단이다.

Manager는 protected upload diagnostic의 **sanitizer-only taxonomy 설계/구현 준비 GO**를 판정한다. 기존 exactOwner/Main/CI8/env265/실제platform review 및 single fixedrepo emptyPOST budget·fsyncintent·noPUT/follow/retry/redirect/opaque값보존금지를 그대로 유지한다. publisher allowlist/권한/credentialscope를 변경하지 않는다. 먼저 candidate/final/oldalias GET-only 상태와 실패run artifact inventory를 기록한다.

새 taxonomy는 원path 값 대신 bounded segment count와 순서별 length/character-class flags/hash, 고정 vocabulary(v2/planner77/layoutmanager/blobs/upload/uploads)의 exact 일치 label만 제공한다. unknown segment 원문은 절대 출력하지 않는다. terminal decimal-only/UUID-shape, leading slash·trailing slash count, 반복slash/dotsegment/percentescape/encodedseparator 존재 및 exactfixedrepo singular/plural prefix 여부를 포함한다. finite parser의 원문에서의 조건별 boolean 결과(scheme/netloc/userinfo/fragment/control/ascii/path grammar/query key/percent)도 출력하여 어떤 조건이 실패했는지 구별한다. decimal/UUID classification은 값·순서추정·서버의 identity 의미를 선언하지 않는다.

원Location은 ≤기존cap, segment count/각length/총artifact크기 bounded를 유지하고 unknownquerykey는 hash/length만 기록한다. known vocabulary외 raw host/path/query/opaque ID, 번호값, URI/credential/error dump0. emptyfragment/bare?#·trailing slash·중복/encodedsegment·malicious canary·긴path를 fake 응답으로 검사해 정보 충분성과 비노출을 확인한다. original rawpath와 resolvedpath taxonomy를 구별하되 URLfollow하지 않는다.

Developer→Manager→독립 QA가 exactsource/hash 및 protocolparity(기존fixedAccept/zero-body/auth)를 검토한 뒤 정상 fullCI/Main을 거친 actualnewMain/newpacket에만 단일POST 검토를 적용한다. 추가실제POST의 현재 권한은 아직 준비단계이며 concretepacket/QA/실제waitingrunreview 전0. 결과가 불충분/새로운 route이면 임의 sameorigin 허용으로 전환하지 않고 PENDING이다. 두 candidate실패와 이전publicroute inference를 정확히 보존한다.

**이번 구현의 TC:** (TAX-01) actual current FS upload_target의 모든 거부 조건과 진단 predicate booleans의 fake-input 동치(기존 plural-only predicate를 최신 finite upload|uploads/no-literal# 의미로 교체); (TAX-02) unknown path의 bounded raw/resolved segment taxonomy·leading/trailing/repeated slash 및 decimal/UUID/encoding 분류; (TAX-03) 고정 vocabulary외 opaque path/query/host/userinfo canary 비노출·최대출력/segment 수 제한; (TAX-04) 기존 단일POST/intent/uncertainnoRetry/redirect거부/actualOwner·CI8·envreview guard 회귀. 이 changeset은 `registry_upload_diagnostic.py`와 `test_registry_upload_diagnostic.py` 두 source/test만 변경하며 publisher upload_target·workflow권한·POST protocol은 바꾸지 않는다. 임의 URI의 원인 분류를 가짜 namespace 추정으로 대체하지 않는다.

---

## TP-225-FINITE-UPLOAD-SESSION — 공개 GHCR 경로의 최소 compatibility 수리 (2026-11-08)

Manager는 [직접 GHCR protocol 관측](https://gist.github.com/shizhMSFT/b77f2d7f993268a1bdd45a7462866906)과 [Jib 실제 PUT 사례](https://github.com/GoogleContainerTools/jib/issues/4301)의 singular `/blobs/upload/<uuid>` 및 OCI server-issued URL 계약을 확인했다. 이는 public route 근거이며 이번 실제 opaque Location이 singular였다는 관측은 아니다. 실제 run42383905261은 기존 path predicate 실패까지만 증명했다. 추가 진단 POST 없이 finite compatibility 수리를 진행한다.

| AC | 최소 구현 및 회귀 |
| --- | --- |
| FS-01 | fixed ghcr.io HTTPS/exact netloc와 fixed repository 아래 `/blobs/upload/<id>` 또는 `/blobs/uploads/<id>` 두 grammar만 허용한다. 기존 id charset `[A-Za-z0-9_-]`/1–200 bounds를 유지한다. userinfo/fragment/controls/backslash/dot traversal/encoded separator/다른 repo/manifest/tag/arbitrary URL/redirect는 거부한다. |
| FS-02 | 실제 fixed repo init202가 반환한 URL만 transient session capability로 등록하고 원 resolvedpath/rawquery를 exact descriptor digest/size/검증 localPath와 결합한다. schema에 없는 URI를 caller가 임의로 PUT할 수 없고 session은 동일 blob에 한 번만 소비되며 성공/실패/uncertain 모두 재사용 불가다. generic request route를 broad하게 열지 않는다. |
| FS-03 | raw query는 기존 허용키 범위/유한개수/중복 및 기존digest없음/정상 encoding을 검증하되 원 bytes를 decode-reencode하지 않는다. 원 query 끝에 expected digest 한 개만 붙이고 session path를 재구성하지 않는다. unexpected key/duplicate/state ambiguity/malformed percentencoding은 FAIL. URL/token/opaqueID/query값은 로그·journal·artifact에 남기지 않는다. |
| FS-04 | test-first singular knownshape RED→GREEN, 기존 plural·relative·원querybytes보존 positive 및 hostile origin/repo/manifest/traversal/encoding/query/replay/wrong descriptor·size/localPath/unsolicitedPUT 음성을 검증한다. uncertain201 아닌 응답/transporterror 뒤 retry0과 sessioninvalidate, fixedtoken scope·journalintent·boundblob201digest검증도 유지한다. |
| FS-05 | Developer→Manager review→독립 QA candidate/promotion/registry 회귀→정상 fullCI/Main→새candidatepacket+실제environment review 후 genuine runtime verification을 수행한다. 이번 수리의 성공 예상은 inference이며 실제 URI 확인/게시 성공으로 선행 기록하지 않는다. oldcandidate70c2 FAIL/artifact0 및 diagnostic7f budget 소진을 보존한다. |

Manager는 위 bounded source 수정 GO를 판정한다. 추가POST/원진단재실행은 허용하지 않으며 product flags/policy/권한/운영deploy는 변경하지 않는다.

---

## TP-225-OPAQUE-UPLOAD-URI — 실제 path 가정 불일치와 후속 설계 (2026-11-08)

실제 단일 진단 run42383905261은202/Location length79/relative·query0·fragment0를 관측했다. 기존 predicate의 https/exactnetloc/query 허용은 모두 true이나 pathPattern/fixedrepo upload prefix만 false였다. 원 URI는 보존하지 않았으므로 새 public path grammar는 아직 UNKNOWN이다. 진단 artifact 및 packet7f125의 POST budget 소진을 보존하고 추가 POST/재시도0.

[OCI Distribution POST-then-PUT](https://github.com/opencontainers/distribution-spec/blob/main/spec.md#post-then-put)는 relative server-issued upload URL을 허용하고 관례적 경로를 의무 namespace로 규정하지 않는다. PUT URL은 반환 URI를 보존하면서 필요한 resolution/digest만 추가해야 한다. 이 공식 계약과 실제 GHCR 관측을 구별하며 spec만으로 임의 endpoint를 허용하지 않는다.

후속 최소 설계는 fixedorigin/fixedrepo-init의 실제202에 대응하는 transient session capability를 exact local blob descriptor(digest/size)와 연결하고 단일 PUT에만 소비한다. credential은 fixed ghcr.io에만 전달하고 redirect/follow·manifest/tag/다른repo/임의 write URL0, location/opaque ID/query값 persist0, uncertainretry0을 유지한다. raw path/query를 parse후 재직렬화해 token semantics를 바꾸지 않는다. malicious userinfo/host/port/controlchar/dotsegment/encodedseparator/fragment/duplicate-digest/다른API route와 descriptor/session재사용은 거부하는 테스트가 필요하다.

현재 GO는 primary-source read-only 조사와 설계 준비뿐이다. 공개적으로 확인된 GHCR finite upload-route grammar 또는 명시적으로 검토된 opaque endpoint 신뢰 경계를 확보한 뒤 Manager/QA가 정확 허용 범위를 결정한다. sameorigin만으로 임의 URL을 수용하는 수정은 미승인이다. 추가 관측이 꼭 필요하면 opaque값을 숨기고 fixedpath taxonomy만 관측하는 별도 packet/normalMain/실제environment review/단일 budget을 다시 검토하며 기존 진단을 자동 반복하지 않는다. parser수리 후 독립QA/fullCI/newMain/newcandidatepacket이 필요하고 이전 실패candidate는 promotion 입력이 아니다.

---

## TP-225-PROTECTED-UPLOAD-DIAGNOSTIC — 권한·검토를 유지한 단일 세션 관측 (2026-11-07)

Root의 실제 postfailure registry GET는 candidate3/final3 모두 authenticated absent, 기존0.60/latest 불변이다. 기존 Owner OAuth는 read:packages만 확인되고 write:packages가 없으며 token 교환200만으로 push claim을 증명하지 못했다. 따라서 local POST0이며 원202 upload session의 상태는 unknown으로 보존한다.

Developer는 sourceb8 기반 새 `.github/workflows/registry-upload-diagnostic.yml`과 필요한 최소 helper/tests를 구현할 수 있다. default plan은 credential/HTTP/mutation0. 실행은 고정 repo/Owner/Main source/tree/workflow와 fresh attempt1, exact closed packet/nonce/목적, fullCI8/head/archive 동일tree, environment26560473351/config hash 및 같은run/job/title의 실제 approved review를 먼저 검증한다. diagnostic 고유 schema를 쓰며 candidate packet으로 위장하지 않는다. protected job만 packages:write, contents/actions:read를 사용하고 OIDC/attestation/권한확대0. environment preread 및 main/custombranch/soleOwner/falsebypass gate는 기존 정책과 같고 actual delegatedOwner action은 human independent review가 아니다.

검토된 실행은 fixedpackage blob-init endpoint에 빈 body POST **한 번**만 가능하다. pinnedrealm/service/token endpoint 및 고정pull,push scope를 유지하며 Location follow/PUT/blob bytes/tag/manifest/delete/cancel/retry0. POST 전 exclusive journal intent를 남기고 uncertain이면 HALT한다. 원 response Location/opaque segment/query값은 메모리만 사용하고 UL allowlist의 shape/길이/안전querykey/hash만 public artifact에 출력한다. raw exception/header/errorbody/log dump0. 최대응답크기/timeout/redirect거부와 단일파일/출력크기 한계를 고정한다.

Developer→Manager→독립 QA는 zeroHTTPdefault, wrongpacket/source/run/review/CI/env 거부, 악성Location 정제·canary비노출, 단일POST와 뒤따르는write없음/uncertainnoRetry를 검증한다. 정상 fullCI/Main 통합 뒤 actual resultingMain로 concrete packet을 검토하고 새run의 실제environment review를 수행한다. 이 진단은 parser repair·candidate publish가 아니며 결과는 후속 최소 수리의 관측 근거로만 쓴다.

---

## TP-225-UPLOAD-LOCATION-DIAG — 실제 registry upload Location 실패 진단 (2026-11-07)

실제 candidate run42378293644/packet70c2는 blob-init POST202 뒤 CA_UPLOAD_LOCATION_REFUSED로 실패했다. 3-role build/RR1/RR2 성공과 artifact0·cleanup 성공은 구별하며 실제 게시/서명 성공으로 기록하지 않는다. 원 Location은 의도적으로 보존하지 않아 실패 필드를 아직 알 수 없다. old/candidate/final tags의 GET-only readback으로 원격 상태를 분류하고 candidate packet 재사용/자동 retry/승격0.

| AC | 실제 응답 관측 및 후속 수리 |
| --- | --- |
| UL-01 | 먼저 기존 Owner credential의 scope/고정package GHCR auth allowed actions를 GET-only로 확인한다. token/bearer/credential/url query값을 출력하지 않는다. 실제 package push authority가 확인돼야 별도 진단의 단일 POST blob-init을 검토한다. 권한이 없으면 새PAT/principal/권한확대나 unprotected branch로 우회하지 않는다. protected Main·같은 Owner environment gate를 갖춘 최소 진단 source/정상CI 및 별도 actual delegated review 경로를 준비한다. |
| UL-02 | exact source/diagnostic code·fixed ghcr.io/v2/planner77/layoutmanager/blobs/uploads/ endpoint·단일POST 횟수·기존credentialpath를 Manager/QA가 검토한 뒤 실행한다. blob bytes/manifest/final tags/delete/cancel/follow Location 요청0. uncertain response면 재시도0. 진단은 새 upload session 가능성을 기록하되 완성 blob/image 게시로 표시하지 않는다. |
| UL-03 | bounded response Location은 메모리에서만 파싱하고 공개 출력은 scheme/hostname/port 존재·허용 여부, fixed repository path prefix 여부/나머지 path 형태와 길이, 전체길이, query key 이름·개수, fragment/userinfo 존재 여부, 원문SHA256 및 status/requestID의 안전한 형식만 허용한다. 원Location/path opaque ID/query값/bearer/header dump0. querykey도 짧은 안전 문자 allowlist 아니면 이름 대신 length/hash만 기록한다. parsing/size/형식 실패는 safe code로 남긴다. |
| UL-04 | synthetic malicious host/userinfo/fragment/encodedpath/duplicatequery/oversize/opaque canary로 정제 출력·redirect부재·단일POST/후속write0을 검증한다. 실제 shape와 공식 protocol 근거가 확인된 후에만 최소 parser 수리 AC를 별도 정한다. generic relativeURL/임의 query/다른host 허용으로 원인없이 완화하지 않는다. |
| UL-05 | 수리는 Developer→Manager→독립QA→freshfullCI/정상Main 후 새 candidate source/packet/run/실제platform review로 실행한다. 실패run42378293644/oldpacket70c2와 artifact0는 보존하며 promotion 입력으로 사용하지 않는다. fixedpackage/credentialhost·no automatic retry/overwrite/delete·finaltag absence 및 oldalias 보존 gate를 유지한다. |

이 단계는 진단 source/material 준비와 GET-only 확인 GO다. 구체적 진단코드/hash/권한증거·QA 이후 단일 POST에 대한 Manager gate를 적용하며 기존실패 run을 blind rerun하지 않는다.

---

## TP-225-P1D-FAILURE-OBSERVABILITY — 미재현 CI 실패의 정제 관측 (2026-11-07)

실제678 실패는 두 번째 upload 성공 뒤 spec300 revokeSite의 Admin grant() POST이며 원인은 UNKNOWN이다. 기존 owned cleanup이 App을 먼저 제거해 해당 App state/log 증거가 없었다. Worker Kill/OOM proof의 metric은 이 App 실패 원인으로 재사용하지 않는다. 첫 exact-tree local loop는43.2초 PASS이며 SIMULATED_CI_CONTEXT로 실제 GitHub Actions proof가 아니다. bounded 최대3 local loops로 재현을 시도하되 통과를 원인 해결로 쓰지 않는다.

세 local loops에서 실제 실패가 재현되지 않으면 Manager는 **failure-only diagnostic test change**를 허용한다. existing cleanup 직전에 owned App의 allowlisted state/running/exit/OOM/restart/health 및 안전한 route-phase timestamp를 제한된 크기로 기록한다. raw env/dockerinspect/token/cookie/session/requestbody/DB/CAD/full logs dump0; 필요한 로그는 고정 안전 필드만 정제한다. 진단 실패가 원 테스트 exit/failure를 가리거나 cleanup을 막지 않도록 하고 성공 경로의 behavior/POST횟수/assertion/timeout/retry는 바꾸지 않는다.

Developer는 의도적 실패 주입으로 기록-before-cleanup 순서·allowlist·원 실패 exit 보존·cleanup을 검증하고 Manager review→독립 QA 뒤 단일 fresh full CI를 실행한다. 이는 관측을 추가한 새 source 시험이며 blind rerun이나 socket hang up fix가 아니다. 실제 새 실패면 새 관측으로 다음 가설을 정하고 자동 반복 CI0. exact 새head의8 required jobs가 모두 성공하면 통상의 보호 Main/release material gate를 진행할 수 있으나678 원인은 계속 UNKNOWN/NOT_REPRODUCED로 보존한다. 과거 실패의 위험/증거 한계를 숨기지 않는다.

---

## TP-225-CI678-P1D-DIAG — socket hang up 실제 원인 진단 (2026-11-07)

PR253/sourcecbeb의 CI678 Docker P1-D는 AUTH_READY/HTTP_UPLOAD_QUEUED/OCI_READY_VERIFIED/VIEWER_PARTIAL_PRECISION_WARNING_VERIFIED 뒤 apiRequestContext.post socket hang up으로 실패했다. 선행 build/security/RR1/KillOOM 성공과 이후 skipped는 구별하며 전체 Docker/PR PASS로 기록하지 않는다. Main merge/candidate dispatch0, blind rerun0.

| AC | bounded 진단 및 최소 수리 |
| --- | --- |
| FD-01 | QA는 exact run/job/head/attempt와 actual stack/실패 POST endpoint·fixture 단계·timestamp를 확인한다. 해당 시점 컨테이너 exit/restart/OOM/health와 서버/worker의 bounded sanitized logs를 대조한다. token/session/cookie/DB/CAD 원문을 문서·artifact에 노출하지 않는다. 다른 작업의 Kill/OOM 결과를 해당 실패 원인으로 단정하지 않는다. |
| FD-02 | 진단 skill의 red-capable loop로 원 실패 조건을 재현하거나 기존 실패를 명확히 판별하는 좁은 관측을 먼저 만든다. 한 가설씩 실제 PID/port/request/server lifetime·동기화 증거로 검증하며 가설과 관측을 구별한다. 재현 불가이면 관측 부족으로 남기고 flaky라는 이름으로 성공 처리하지 않는다. |
| FD-03 | Root/Manager는 evidence로 테스트 lifecycle/race 결함이 확인된 경우에만 해당 fixture/동기화의 최소 test-only 수리를 허용한다. arbitrary sleep/timeout증가/retry/attempt확대·assertion삭제/skip/보안정책완화0. 실제 앱 결함이면 test-only로 숨기지 말고 원인·영향을 보고하고 별도 최소 구현 AC를 정한다. |
| FD-04 | 같은 red-capable loop에서 수정 전 실패/후 통과 또는 직접 원인 증거와 bounded 회귀를 남긴다. Developer→Manager→독립 QA 뒤 정상 PR 추가 commit/fresh full CI를 요구한다. old678 실패는 보존하고 부분성공/다른head결과를 합쳐 PASS로 만들지 않는다. full requiredCI/보호Main 이전 candidate/final 게시0. |

이 단계는 실패 진단/증거 수집 승인이다. 원인을 확인하기 전 구현 방식이나 특정 fix를 확정하지 않는다.

---

## TP-225-GHCR-ROOT-CHALLENGE — 고정 root challenge compatibility (2026-11-07)

Root의 publication 전 pull-only GET https://ghcr.io/v2/는401 및 정확 `Bearer realm="https://ghcr.io/token",service="ghcr.io",scope="repository:user/image:pull"`을 반환했다. 현 GHCR constructor는 이 root placeholder 표현을 허용하지 않아 credential 교환/registry write 전에 중단한다. 실제 response receipt를 보존하고 as-is publish dispatch를 하지 않는다.

Manager는 observed exact root challenge 문자열 하나를 기존 유한 allowlist에 추가하는 최소 수리를 허용한다. realm/service/token URL은 계속 pinned ghcr.io이며 실제 token 요청 scope는 기존 고정 planner77/layoutmanager scope를 그대로 사용한다. 응답 challenge의 placeholder 또는 임의 scope/URL을 credential 요청에 복사하지 않는다. substring/regex wildcard/임의 host·service·scope 허용 및 redirect0. positive fixture와 wrong realm/service/scope/lookalike/suffix/status 음성을 추가하고, 성공 token GET의 exact URL/service/scope 및 root GET 무credential·거부 challenge 후 credential전송0을 검증한다.

Developer→Manager review→독립 QA→정상 PR/full required CI→새 Main 뒤 candidate source/tree/workflow/CI packet을 새로 고정한다. 이전Main62d의 실제26 CP 증거는 helper/policy 바이트 및 실제 권한 상태 불변을 검토하면 별도 prior-source controls lineage로 재사용할 수 있으며 새 source에서 재실행했다고 표시하지 않는다. 기존 CP QA/restoration/cleanup 수용은 별도로 완료하고 blind proof/publish 반복0. registry write가 없는 초기 실패를 실제 publish 실패/성공으로 과장하지 않는다.

---

## TP-225-EXISTING-EVIDENCE-COVERAGE — 추가 probe 없는 규칙별 감사 수용 (2026-11-07)

Root는 기존 non-fast-forward 거부 suite4968896261(Owner)/4968899714(Actions)에 같은 active Ruleset의 non_fast_forward FAIL과 pull_request FAIL이 함께 존재함을 확인했다. Manager는 exact actor/ref/SHA/time/source와 actual evaluations를 독립 감사하는 조건으로 기존 증거만으로 규칙 coverage를 완성할 수 있다고 판정한다. CP AC는 PR-only 단독 인과 실험을 요구하지 않으며, 별도로 필요한 required-CI-specific 증거는 유효 owned PR의 실제 merge 거부와 exact context/servercandidate 결합으로 입증해야 한다.

최종 matrix는 실제12 capability+14 denial=26 attempts를 유지한다. 하나의 nonFF suite가 두 규칙 평가 FAIL을 증명해도 두 번의 시도로 세지 않는다. 공동 실패는 두 규칙이 실제 적용돼 FAIL임을 보일 뿐 PR 규칙 단독의 반사실적 인과성을 주장하지 않는다. 기존 directFF의 expected pull_request 미충족 및 strict helper PENDING은 보존하고 실제 required-CI failure로만 분류한다. merge는 독립 read-only audit의 유일한 exact candidate/PR/parent/tree 결합을 요구한다.

이 evidence-only audit의 코드/actual material과 실패·모호성 음성을 독립 QA한 뒤 별도 audited acceptance로 수용한다. 앞선 C2 supplemental 계획은 필요 없어 NOT_RUN으로 남기며 추가 probe/object publication/workflow mutation0. 불충분한 관측이 있으면 자동 추가 실험 대신 PENDING으로 보고한다. 원 final policy restoration/readback 및 owned cleanup은 계속 필요하다.

---

## TP-225-DENIAL-AUDIT-SUPPLEMENT — 실제 PR 연계 결과의 구별 및 보완 (2026-11-07)

Root는 Owner/Actions 각7개 총14 실제 거부 응답과 ref 불변을 관측했고 Actions run42372614042는 SUCCESS다. 그러나 직접 FF M→C가 열린 owned PR의 head와 같아 actual pull_request는 PASS, required CI는 FAIL이었다. 동일 시간창에 directFF와 squash 후보 suite가 같은 PR metadata를 가져 기존 helper는 merge uniqueness를 거부했다. 이는 기대한 rule/fixture 결합의 실패이며 generic403 또는 helper run success만으로 기대 규칙 PASS를 선언하지 않는다.

Manager는 별도 read-only audit 및 supplemental **준비**를 허용한다. 원14 case/response/packet/receipt와 helper 실패를 보존한다. 직접 FF는 실제 CI denial로만 분류하며 PR denial로 재표시하지 않는다. merge 감사는 exact actor/ref/before/result/active rule/context/PR와 servercandidate!=requestedC, 단일parentM/treeC를 함께 검증하여 유일한 후보를 선택한다. chronology는 보조 증거이고 가까운 시간만으로 선택하지 않는다. actual oldcase를 재시도하지 않는다.

보완 C2는 M의 단일 marker-only child로 C와 commit/tree 모두 다르고 matching open PR가 없어야 한다. 현재 prefix 정책 하의 정확 object publication route/bytes/hash를 Root가 제시하고 Manager/독립 QA가 검토하기 전 remote write0. 두 actor의 owned targetM→C2 directFF만 보완 계획에 포함한다. 새 packet은 기존 capability의 packetSHA/receiptSHA/actor credential path/source/ref family/prior interval을 명시적으로 cross-bind하며 기존 receipt를 새 packet 성공으로 꾸미지 않는다. helper의 same-packet 검증을 우회해 helperPASS라 기록하지 않고 별도 audited protocol acceptance로 구별한다. compatibility 또는 current actor/path/state를 입증하지 못하면 PENDING이다.

최종 수용은 독립 QA가 감사 코드/정확 material·경로/negative regressions를 검토한 뒤 각 rule 증거를 새 matrix로 제시한다. old14 attempted, oldexpected-rule 미충족, supplemental actual 결과와 external audited acceptance를 분리한다. 실제 응답이 예상과 다르면 HALT하며 새 반복 probe를 자동 추가하지 않는다. proof 후 원 final policy 의미 복구 및 exact owned fixture 정리가 여전히 필수다.

---

## TP-225-EXPLICIT-PR-DEFAULTS — PUT 시 기존 보안 의미 보존 (2026-11-07)

Root의 Main Ruleset26731716 initial PUT200은 control prefix를 추가했으나 생략된 require_extra_approval_for_unattributed_changes를 실제 기존 false에서 true로 바꿨다. helper는 CP_EFFECTIVE_PR_DEFAULTS_UNVERIFIED로 중단했다. Tag initial PUT/denial은 실행하지 않았고 실제 실패 readback을 보존한다.

Manager는 동일 Main ID의 기존 검토 initial/final payload 의미를 유지하면서 wire PUT의 pull_request.parameters에 `required_reviewers: []`, `require_extra_approval_for_unattributed_changes: false`를 명시하는 교정을 허용한다. 정확 wire bytes/hash 및 원 reviewed payload와의 두 필드 delta를 독립 기록하고 원 packet/source 네 policy hash는 그대로 보존한다. 이는 기존 관측된 false 복구이며 권한/우회/요구 규칙 추가완화가 아니다. PUT 전 exactwire 검토, PUT 후 original false/empty reviewers·예정 prefix·전체 rule semantics·active/no-bypass readback과 helper 검증이 모두 필요하다. 다른 차이는 HALT이다. Main 교정 PASS 후에만 기존 reviewed tag initial을 적용하고 denial 단계로 진행한다. final restoration에서도 두 기본값을 명시해 original baseline을 복원한다. source/helper 완화 및 CI 수정은 하지 않는다.

---

## TP-225-ACTOR-PACKETS — 실제 timezone 표현 차이의 actor별 exact packet (2026-11-07)

Root 진단 run42371634227/sourceD8fd는 repo GET1/list GET1만 수행했고 단일 artifact13573737269의 ZIP SHA66b2f9d7928ee86ad141be83a8cdf29bb6a4534d9adfe18c37a118d9fd9fd839를 검증했다. Owner/Actions list는 같은 순서·키·모든 비시간 필드이며 created_at/updated_at 네 값만 +09:00/Z 표기가 달랐다. timezone-aware 비교에서 정밀도 손실 없이 네 instant가 같고 재구성 Actions raw canonical hash d9234eb861b73d9adf4776664b37fd55c168dc685d3d7369175a380b7286ea7e는 실제 캡처와 일치한다. Owner hasha6ec는 불변이다.

Manager는 **코드/정책 정규화 없이 actor별 packet** 준비를 수용한다. Owner packetA069400c293afef2539060aca2d341e0231f48c0f9228705eaae4290ba5d94d24 및 실제 Owner capability6을 그대로 보존하고 Owner13 cases만 A로 수행한다. Actions packetB는 sameMain62d/nonce0415acde3fe92cb1/four policy hashes/C/PR252와 Actions13 cases/6refs만 포함하고 실제 Actions raw snapshotd923을 고정한다. A의 실패 Actions run42370502358은 FAIL/0cases 그대로 남기며 A receipt를 B로 재표시하지 않는다.

B schema/hash/default plan·exact material과 독립 QA 후 새 B-bound reader preflight 및 새 Actions capability6을 수행할 수 있다. 각 actor 내부 capability/denial은 동일 packetSHA와 credential path를 유지한다. 최종 shared matrix는 A Owner13+B Actions13=26 actual cases와 각 packet/receipt/hash를 연결하며 A의 사용하지 않은 Actions entries와 실패 run은 별도 기록한다. helper의 exact snapshot check는 변경하지 않는다. unknown/security field·membership·시간 instant 차이가 새로 관측되면 HALT, 편의상 normalize/drop 금지다.

Manager는 SHA D8fd41f92e166d3737406612cfa9bfe134b4311de와 fresh GET가 일치할 때 단일 owned refs/heads/issue225-control-0415acde3fe92cb1-baseline-diagnostic 삭제를 허용한다. 진단 artifact/source 근거를 먼저 보존하고 삭제 readback404를 기록한다. Main/다른 branch/fixture refs는 그대로 유지한다. 두 actor capability의 actual 성공·최종 refs 부재와 policy/detail readback 전 initial prefix 적용/denial0.

---

## TP-225-ACTIONS-SNAPSHOT-DIAG — actor별 Ruleset list 실제 shape 진단 (2026-11-07)

실제 Actions capability run42370502358/job128397473382는 case 실행 전 CP_POLICY_BASELINE_CHANGED로 실패했다. Owner capability6건은 실제 PASS이나 정책 prefix/denial은 아직 실행하지 않았다. Root의 fresh Owner list hash a6ec는 packet과 같으므로 Actions failure를 실제 policy drift 또는 알려진 원인으로 단정하지 않는다. 실패 artifact13572979419(567B/digest2e4392b28b5bcb512412ee6b778d2a442e156d21bbee300492e2b679015c976e)를 보존하고 blind capability rerun0.

| AC | read-only 원인 관측의 허용 범위 |
| --- | --- |
| SD-01 | Developer가 Main62d의 새 단일 owned diagnostic branch에서 기존 .github/workflows/control-proof.yml 경로의 branch-only 진단 job을 준비한다. Root network write 전 exact ref/source/tree/workflow/helper bytes와 diff를 Manager/독립 QA가 검토한다. default Main/기존 control refs/policies 변경0. helper 원본은 변경하지 않는다. |
| SD-02 | 실제 실패 actor와 같은 built-in GITHUB_TOKEN permission 구성(contents:write/actions:read)을 유지하되 진단 source는 unchanged CP.GitHub(token,packet,cases=()) 및 고정 repo GET/CP.paginated Ruleset list GET만 사용한다. token/credential/header/raw transport/debug출력0, credential checkout persistence0, shell tracing0. mutation case/--execute 및 다른 API route0. elevated permission/Admin/newPAT0. |
| SD-03 | 정확 diagnostic branch/source/tree/workflow hash와 Owner dispatcher, attempt1, nonce, packetSHA를 검증한 단일 dispatch만 허용한다. 허용 출력은 repo identity, 유한 Ruleset list의 public-field allowlist 및 원 list canonical hash, 안전한 actor/run/source context의 JSON 한 개다. 임의 error body/URL/token/header를 출력·artifact에 넣지 않는다. complete pagination/size cap은 기존 helper를 유지한다. artifact path/name/파일수/hash를 사전 고정하고 실패 시 sanitized code만 보존한다. |
| SD-04 | 준비 단계에서 import/mock GET 및 mutation call 거부/allowlist 검증을 독립 QA한다. hosted 진단 완료 후 exact run/source/attempt/artifact inventory/hash를 확인하고 Owner와 Actions의 실제 list bytes/순서/필드 차이를 비교한다. actor-dependent 차이는 관측 후에만 주장하며 security field의 차이를 무시하는 수정은 금지한다. |
| SD-05 | 실제 차이에 따른 최소 canonical-security-snapshot 수리 또는 actor별 packet 설계는 별도 AC→Developer→Manager→QA→정상 CI/Main을 따른다. 기존packet069/Owner receipt를 다른 packet hash로 재사용하거나 hash compare 제거/완화하지 않는다. 현재 seeded refs/PR251252는 inert 유지하고 진단은 capability/denial proof로 집계하지 않는다. |

Manager는 이 범위의 진단 source **준비만 GO**로 판정한다. concrete source/hash/branch와 QA 검토 뒤 Root가 별도 단일 진단 dispatch를 실행한다. 실패 capability run을 자동 재실행하지 않는다.

---

## TP-225-MERGE-SUITE-BINDING — 실제 squash 후보 SHA 결합 수리 (2026-11-07)

**구현 전 Manager AC:** Root가 기존 실제 suite4964214924의 merge 요청 PR249 headcbb3810b/beforee602와 suite.after_sha fe314edfd6abf4ea5c1bc21614829527361c9f4a의 차이를 관측했다. 고정 repo commit GET200은 해당 server squash 후보가 head와 동일 treee0b4, 단일 parent e602임을 보여준다. 이는 새로운 controlled denial 시험이 아니며 기존 after_sha=head 강제 조건의 실제 계약 불일치다. PR250의 기존 CI 결과는 당시 source에 보존하고 이 수리 이후 별도 fresh CI를 필요로 한다. 수정 Main 통합 전 live fullproof0.

| AC | 최소 변경 및 fail-closed 결합 |
| --- | --- |
| MS-01 | direct create/update/delete/non-fast-forward는 기존 exact after SHA 비교를 그대로 유지한다. merge case에 한해서 suite server candidate SHA와 requested PR head SHA를 구별하며 result=fail, repo/actor/ref/before/time/unique-suite 및 nested active expected required_status_checks/source/context를 모두 먼저 검증한다. 기존 check_missing_ci_pr와 전후 ref 불변 검증도 유지한다. |
| MS-02 | suite의 실제 PR metadata number/id가 live exact owned PR과 일치하고 PR base/head ref·expected head SHA가 packet과 일치해야 한다. metadata 부재·모호함·다른 PR·stale head는 거부한다. 서버 후보는 관측된 suite.after_sha의 유효 SHA 한 개만 대상으로 고정 repository GET를 허용한다. 임의 입력 commit URL/다른 repo/broad SHA route 확장0. |
| MS-03 | 서버 후보 commit의 returned SHA가 관측 SHA와 일치하고 parents가 정확 한 개이며 parent SHA=packet before/base SHA, tree SHA=실제 expected PR head commit tree여야 한다. head commit도 exact requested head SHA에만 GET하여 검증한다. merge metadata/list-detail 신원 확인 뒤에만 후보 GET를 수행하고 candidate identity를 receipt에서 requested head와 구별한다. 부모 없음/여럿/다른 부모·다른 tree·wrong returned SHA·metadata mismatch는 모두 FAIL. |
| MS-04 | Root sanitized actual response shape로 server candidate!=head positive를 추가하고 동일 tree/parent만 같지만 다른 PR인 사례, nested required context 부재, metadata mismatch, wrongcandidate parent/tree/SHA, stale head, malformed SHA/route, direct ref unequal-after 음성을 검증한다. approved GET route의 범위를 테스트하고 auth/network 실패를 denial PASS로 바꾸지 않는다. historical fixture/local tests와 새 live denial을 구별한다. |
| MS-05 | Developer 최소 helper/test 수정→Manager review→독립 QA 전체 CP/LP focused 회귀→정상 same PR250 추가 commit/fresh required CI→보호 Main 통합 후에만 fullproof source/fixture/packet 재고정. 기존 CI674 성공은 이전 source 결과로 보존하며 새 변경 PASS로 재사용하지 않는다. Root만 network writes; 현재 controlled refs/Ruleset mutation0을 유지한다. |

실제 PR metadata shape가 없거나 helper의 좁은 권한으로 후보/head commit 결합을 증명할 수 없으면 구현이 추정 필드를 만들지 않고 PENDING한다. 이 수리는 generic merge refusal을 required-CI 증거로 바꾸는 승인이 아니다.

---

## TP-225-LP-EXACT-CAUSE — 실제 disabled-workflow 문구 최소 수리 (2026-11-07)

별도 허용된 두 번째 진단 probe의 실제403 message는 정확 `Unable to retry disabled workflow`, SHA256 `aec1d32332e7e83267548dabeff7cfc4e0237f6b6ad2910c28b5df866828d597`이며 requestID `14AB:151D8E:32703F:579A58:6AEF00AE`다. unchanged helper는 여전히 LP_RERUN_REFUSAL_UNCLASSIFIED로 실패했다. Root post-GET는 disabled workflow355693716, safe run42075718479 attempt1/completed/success 및168-row inventory7c9f0db645a5299734ef0bfbe6117704df8b66d76798b8f9c88f1144d09dd9aa 불변을 확인했다. 첫403은 message 없는 UNKNOWN으로 계속 보존한다.

| AC | 최소 수정 및 최종 수용 |
| --- | --- |
| LC-01 | Developer는 기존 유한 classifier에 관측한 정확 단일 문구만 추가한다. 해당 새 문구의 원본 exact bytes를 비교하고 기존 허용 형식/거부 조건을 유지한다. wildcard/substring/일반 retry 거부/다른 원인·상태 허용 확대0. |
| LC-02 | exact observed403 message positive 및 message hash fixture, 다른status·negation·suffix/prefix·permission/auth cause·유사 retry 문구 음성을 검증한다. 전체 perform 회귀로 같은 disabled workflow/safe source/attempt/inventory가 필요함을 확인하고 accepted/changed-state 음성도 유지한다. 합성 fixture PASS는 실제 helper 실행 성공으로 표시하지 않는다. |
| LC-03 | CP repair와 함께 Manager source review→독립 QA→정확 PR CI→정상 Main 뒤 새 classifier로 **저장된 두 번째 witness만** 검증한다. 세 번째 probe/추가 LP mutation0. 원 receipt/helper failure를 수정하거나 소급 PASS로 덮어쓰지 않는다. |
| LC-04 | 별도 acceptance receipt는 original diagnostic receipt SHA, exact packet/source/helper SHA, response status/message SHA/requestID/time, 전후 동일 disabled state/safe run source·attempt1/completed/전체inventory hash, 새 classifier source/hash 및 검증 결과를 연결한다. 판정명은 stored diagnostic witness의 disabled-cause 수용이며 당시 unchanged-helper 결과와 구별한다. 원 witness가 exact pre/post와 요청 한 번을 입증하지 못하면 PENDING이다. 첫 unknown probe나 실제 unsafe historical publisher 재실행 차단 전체를 입증한 것으로 확대하지 않는다. |

이 수정은 기존 Work3 진단의 관측 가능한 실제 원인 분류를 완성하는 최소 범위이며 새 permission/principal 또는 추가 mutation 승인이 아니다. package writer/Actions grants 및 candidate/promotion/Owner platform review는 별도 미완료다.

---

## TP-225-LP-DIAGNOSTIC-OBSERVATION — unclassified403 원인 관측 (2026-11-07)

Root의 실제 legacy disable은204 및 workflow355693716 disabled_manually/동일 inventory로 성공했다. 첫 safe run42075718479 rerun probe는403/LP_RERUN_REFUSAL_UNCLASSIFIED였고 response message/requestID가 기존 helper receipt에 없어 원인은 UNKNOWN이다. 이 실패를 보존하고 blind retry나 classifier 완화를 하지 않는다.

Manager는 기존 Work3 승인 아래 **별도 진단 시도 한 번**을 허용한다. exact e800 packet/source/helper, fresh disabled state/complete unchanged inventory, safe run attempt1/source/HOLD skip를 preflight한 뒤 같은 endpoint만 호출한다. wrapper는 allowlisted bounded response message/status/requestID/hash를 비밀정보 없이 보존하고 원 transport 및 unchanged classifier에 한 번 전달한다. helper가 unclassified로 조기 종료해도 별도 post-GET로 actual attempt/state를 기록한다. accepted/uncertain/drift는 HALT이며 추가 probe/retry/cancel/re-enable0. 새 실제 message가 확인돼야 별도 최소 classifier 수리 AC를 논의하며 과거403을 소급 PASS로 바꾸지 않는다.

---

## TP-225-ACTIVE-SUITE-CONTRACT — 실제 active Rule Suite 응답 최소 수리 (2026-11-07)

**구현 전 Manager AC:** Root의 기존 Owner 인증 복구 후 CP reader는 실제 sample4964400827로 PASS했다. 실제 failed suite4964214924는 top-level `result=fail`, nested active required_status_checks failure/정확 context를 제공하지만 optional `evaluation_result`는 없다. 현 verifier가 필수 `evaluation_result=fail`을 요구하여 실제 active denial을 분류할 수 없는 계약 결함이다. Root가 확인한 GitHub 공식 Rule Suite API 예시와 actual sanitized list/detail을 근거로 하며 새 controlled denial은 아직 수행하지 않았다.

| AC | 최소 구현/검증 범위 |
| --- | --- |
| AS-01 | active denial의 필수 authoritative 결과는 list/detail의 정확 `result=fail`과 nested expected rule의 `result=fail`, `enforcement=active`, ruleset source다. `evaluation_result` 부재만으로 거부하지 않는다. present unknown/conflicting 값 또는 list/detail 불일치는 fail closed; evaluate-mode 실패만으로 active denial PASS를 만들지 않는다. |
| AS-02 | exact repository/actor/ref/before/after/time, unique suite, same detail identity, live ruleset/source/payload/expected context, prior capability와 전후 unchanged ref 조건을 모두 유지한다. 허용 범위를 generic403/failed 문자열·평가모드·다른 rule/source로 확대하지 않는다. |
| AS-03 | 실제 응답 shape의 sanitized list/detail fixture로 optional field 없는 active fail positive를 추가하고, active pass+evaluate fail·nested inactive/wrong expected rule·present unknown/conflicting field·list/detail mismatch 음성을 검증한다. fixture는 historical shape이며 새 실제 denial 증거로 기록하지 않는다. |
| AS-04 | Developer의 isolated branch 최소 helper/test 수정→Manager review→독립 QA focused regressions와 관련 required checks→정상 PR CI/Main 통합 뒤에만 full controlled proof를 실행한다. 새 Main에서 fixture commit/source/tree/정책 packet을 재고정하고 old e723 staging/9ee4 reader 결과를 역사로 보존한다. Root만 network writes를 담당한다. |

**독립 Work3 진행:** Root가 실제 protected environment26560473351/Owner45478892 only/main branch policy65838705/can_admins_bypass=false를 readback했다. 이는 같은-run candidate/promotion review가 아니다. LP packet e800a3a7aaa8d311be6c14898d4374a2e8e2e8523839d337ebf92fe31f7f0762는 sourcee723/legacy355693716/replacement408674805/run42329339528/safe HOLD42075718479를 고정하고 실제 observe에서168 completed·inventory7c9f0db645a5299734ef0bfbe6117704df8b66d76798b8f9c88f1144d09dd9aa를 확인했다. Manager는 기존 사용자 Work3 승인 내에서 helper의 fresh preflight를 다시 통과하는 해당 ID disable→정확 safe run probe만 진행 가능으로 판정한다. unexpected accepted/unknown이면 HALT, 자동 retry/cancel/re-enable0; 명시 disabled-cause와 readback 전 denial PASS0. source 또는 inventory drift는 재고정 후 검토한다. Package API403/read:packages 부족은 별도 미확인으로 남기며 LP/env 완료로 대체하지 않는다.

---

## TP-225-AUTHENTICATED-RESUME — Work 1–4 인증 복구 후 실행 AC (2026-11-07)

사용자의 기존 Work1–4 진행 승인 아래 재개한다. Root는 기존 Owner 인증 복구 후 `/user`200(Owner45478892), repository200(id1359528829/admin true), Rule Suite list200/nonempty, environments200/empty를 실제 보고했다. 이전401/403 실패 이력은 보존한다. token retrieval, 인증 성공, 독립 list+detail readiness와 실제 policy denial은 서로 다른 결과다. 아래 이전 “현재 인증 장애” 표현은 당시 상태이며 현재 reader helper 성공은 별도 실제 실행으로 확인한다.

| AC | 실제 실행 경계 |
| --- | --- |
| AR-01 | Root만 network mutation을 수행한다. pristine source e723d989/source tree 및 현재 Main을 다시 읽고 기존9ee4 packet의 네 policy bytes·live snapshot·세 exact ref 부재·독립 suite list+matching detail을 fresh 검증한다. drift는 재고정/재검토하며 과거 packet/receipt를 새 source의 근거로 재표시하지 않는다. 실제 실패는 요청 단계·safe error code·mutation 수와 함께 기록한다. |
| AR-02 | Developer는 full Owner+Actions capability/denial와 required-CI PR fixture의 실행 순서 및 helper/API 계약을 분석하고 검토 가능한 packet material을 준비한다. future PR/run ID는 unknown으로 남기며 fixture 생성 후 실제 값으로 고정한다. 최종 packet 이전 준비 fixture는 별도 exact ref/SHA/verb plan에 한정하고 독립 reader 성공 이후만 실행한다. parent→child fast-forward capability, 실제 actor 구별, Actions run/attempt/time, required-check-specific 거부와 exact unchanged ref를 모두 확인한다. Main/v* probe·fake green·권한확대0. |
| AR-03 | fresh environment GET에서 부재를 확인한 뒤 Work3의 필수 설정으로 기존 issue225-candidate-environment.review.json의 **정확한** owner-only proposal을 Root가 적용할 수 있다. 이름 issue225-candidate-publish, reviewer45478892, prevent_self_review=false, can_admins_bypass=false, custom branch policy의 main/branch 한 개만 허용한다. 새 principal/PAT·다른 environment 변경0. PUT→branch-policy POST→실제 ID/config/reviewer/main/admin-bypass readback 완료 전 dispatch0. partial/unknown이면 HALT; 실제 true를 UI receipt로 덮어쓰지 않는다. |
| AR-04 | 실제 플랫폼 environment review는 broad 진행 승인이나 packet hash로 대체하지 않는다. exact candidate packet 및 이후 별도 promotion packet/run을 준비한 다음 각각 같은 run의 실제 approved review history/Owner/environment ID를 확인한다. 자동 대리 수행을 독립 인간 검토로 기록하지 않으며 human UI 관측을 만들지 않는다. Owner-only/self-review 허용은 second-human independence가 아니다. |
| AR-05 | legacy bounded30 inventory·safe HOLD run/source/jobs·replacement HOLD·package inheritance/users/Actions grants를 실제 확인 후 고정된 disable/probe 경로만 사용한다. missing/unsupported field는 UNKNOWN이며 실제 API와 helper 계약 차이는 실패로 기록하고 우회하지 않는다. 필요 수리는 최소 AC→Developer→Manager→독립 QA→required CI/정상 Main 경로로 수행한다. |
| AR-06 | three-role candidate와 exact-digest promotion은 실제 controls/legacy/writer inventory/environment/CI/archive/rollback material이 완성된 경우에만 진행한다. 후보와 승격의 source/run/review 구별 및 partial HALT를 유지한다. 현장/runtime 근거 없는 pilot GO·Scene flag 활성화·운영 deploy0. 준비 완료와 live 완료를 따로 보고한다. |

이 재개는 blanket 재승인 요청 사유가 아니다. 정확 material 부족과 실제 platform review 대기는 필요한 gate로 명시하고 독립적으로 가능한 준비/GET는 계속한다. 이전 QA의 PR CI head cbb3810와 Main e723d989는 같은 tree이며 같은 commit이 아니다; 관련 보고서도 이 구별을 유지한다.

---

## TP-225-AUTHORIZED-EXECUTION — Work 1–4 승인 실행·정확 증거 경계 (2026-11-07)

Manager의 이번 실행 요구사항/AC다. 사용자는 **1) 독립 Rule Suite reader readiness, 2) exact Owner packet 및 실제 denial proof, 3) legacy publisher/GHCR/environment authority, 4) three-image candidate 및 exact-digest promotion/pilot 판단**의 진행을 승인했다. 이 승인은 아래 과거 기록의 포괄적인 “실행 미승인/별도 승인 대기” 상태를 이번 범위에 한해 갱신한다. 동일 범위를 반복 승인 요청하지 않는다. 다만 아직 없는 exact material, Owner 서명/검토 사실, 같은 run의 실제 플랫폼 environment review 또는 runtime GO를 만들어 기록하지 않는다. packet hash·실행 flag·로컬 plan은 승인 증거가 아니다.

**착수 시 실제 장애(2026-11-07):** Root가 기존 `.env` credential 및 기존 Git helper credential의 GitHub 인증 401, connector Rule Suite 접근 403, `CP_READ_TOKEN` 부재를 보고했다. 이는 인증/reader capability 실패이며 Ruleset의 Git 작업 거부 PASS가 아니다. 기존 Owner 인증 복구 안내를 이미 전달했으므로 중복 질문하지 않는다. 새 PAT/principal 생성이나 Actions token 권한 확대를 기본 해결책으로 요구하지 않는다. 현재는 정확 source의 로컬 준비와 가능한 connector GET 증거 확보를 진행하며, 독립 reader의 실제 list/detail 성공 전 외부 mutation/controlled Actions dispatch는 수행하지 않는다.

| AC / TC | 실행 요구 및 수용 기준 |
| --- | --- |
| EX-01 | 정확 clean Main/source/workflow와 repo1359528829/Owner45478892를 고정한다. 이미 허용된 Owner credential만 secured local process에서 사용하고 credential/header/URL을 출력·artifact·commit에 남기지 않는다. 독립 reader는 bounded repository GET 및 nonempty Rule Suite list와 동일 sample detail의 actor/ref/SHA/evaluation을 실제 검증해야 한다. 401/403/empty/불완전 detail은 PENDING/FAIL이며 mutation0. Git 인증 성공 자체는 Admin:read 증거가 아니다. |
| EX-02 | CP packet에 exact source/workflow, nonce·owned ref/SHA·허용 verb/actor/phase, 네 initial/final payload hash와 fresh policy snapshot을 결합한다. 로컬 schema/hash/clean-source/plan 검사는 실제 승인·denial로 표시하지 않는다. 아직 모르는 PR 번호/run ID/관측 SHA는 꾸미지 않으며 실제 값 없이는 관련 packet 실행을 준비 완료로 판정하지 않는다. |
| EX-03 | reader 성공 후 승인 범위의 각 actor/credential 경로에서 prior positive capability→initial-prefix policy→denial→independent readback을 순서대로 수행한다. 실제 rule evaluation/actor/time/exact ref 및 ref 불변을 함께 확인해야 DENIED_BY_POLICY다. required-CI는 실제 owned PR/expected HEAD와 explicit required context 거부가 필요하다. real main/v* probe0, fake green0. 같은 Ruleset ID의 final pattern 복구와 exact delta/readback 뒤 확인된 owned fixtures만 정리한다. 불확실 시 HALT/PENDING, 우회·정책 disable/delete0. |
| EX-04 | legacy workflow355693716의 bounded30 pagination inventory와 active-run 부재·source/hash를 실제 확인한다. disable은 해당 ID만, deny probe는 safe HOLD run42075718479/source476b686a7b9bb1ff9c691a71f895bd833311e090만 허용한다. disabled_manually와 explicit disabled cause/새 attempt 부재까지 확인한다. unexpected accepted rerun은 PASS 금지/HALT 및 안전 상태 관측, 자동 cancel/re-enable/retry0. GHCR package writer·다른 repo Actions grants·기존 환경 ID/config/branch policy/reviewer/admin-bypass는 실제 API 또는 구별된 Owner UI 증거로 기록하며 UNKNOWN을 해소한 것으로 쓰지 않는다. |
| EX-05 | candidate는 full required CI의 정확 source tree와 actual environment·controls·rollback evidence를 포함한 packet, fresh Owner dispatch attempt1 및 같은 run의 실제 environment review 후에만 three-role candidate prefix에 게시한다. 미래 run ID를 미리 만들지 않는다. 기존0.60/latest/기타 alias/Git tag 변경0. 실제 종료 run/artifact inventory·file hash·signed subjects·GHCR graph/digest를 검증한다. |
| EX-06 | promotion은 성공 candidate source A/run/artifact 및 promotion source B/CI, three-role exact digest, writer/legacy/environment/rollback evidence를 별도 packet에 결합하고 fresh promotion run의 실제 review를 확인한다. candidate review를 재사용하지 않는다. final0.61.0/0.61.0-migrate/0.61.0-cpu-worker raw-manifest만 허용; partial/unknown/ambiguous PUT는 후속 PUT 없이 HALT, 자동 rebuild/overwrite/delete/retry/rollback/deploy0. Pilot 판단은 실제 출고·복구·현장/runtime 근거와 연결하며 로컬 준비 성공을 GO로 바꾸지 않는다. |
| EX-07 | Developer는 sanitized evidence/packet의 source/hash/schema/unknown 구별과 default non-mutating plan을 검증하고 Manager에게 보고한다. Manager review 뒤 독립 QA가 동일 material을 검사한다. 실제 실행 주체/대행 모델과 실행·미실행을 구별하며 Root가 최종 문서/commit/push를 담당한다. 소스 수정이 필요하면 별도 최소 구현 AC를 먼저 보완하고 기존 회귀/required CI를 따른다. |

**완료 판정:** 로컬 준비 완료는 exact source-bound packet draft, sanitized evidence inventory, 검증 결과 및 남은 unknown 목록을 검토할 수 있다는 의미다. Live 완료는 EX-01–06의 실제 관측과 independent 검증까지 필요하다. 현재 authentication/reader 장애 때문에 live Work1–4는 미완료이며 #225/#218/#231 OPEN, Scene flags OFF, GO-PILOT BLOCKED와 기존 HOLD를 실제 수용 전 유지한다. 과거 PASS/FAIL/NOT RUN 기록은 아래에 그대로 보존한다.

---

## TP-248-FL2 — full Viewer rendering of description fixture after #666 (2026-11-07)

**Observed:** CI #666 run42320485967 browser trace confirms client `TypeError: e.entities is not iterable` in DXF parser `_FetchFonts`; `upload.spec.ts:513` Viewer status `표시 실패` instead of ready. Fixture `0\\nEOF\\n` had no DXF `SECTION/ENTITIES`. Prior focus/hydration race remains an unproven alternative, not the observed root cause. Chromium2 73 PASS/1 FAIL; aggregate FAIL.

**AC:** Change only `TC-DESC-005` upload buffer to minimal valid `SECTION/ENTITIES/LINE/ENDSEC/EOF` fixture already supported by G7 browser tests; retain registration and percent/underscore/newline literal description, current/list search and reload, Viewer status `도면 표시 완료` on initial and reloaded load, focus/tooltip exact text/visibility. Keep original 5000ms assertions, no skip/retry/timing workaround; do not weaken renderer's failure behavior for malformed inputs or change other three EOF-only fixtures, product/CI/security logic. Require new exact HEAD Chromium shard2 and aggregate PASS before integration; no regression claim on old #666.

---

## TP-248-FL1 — browser tooltip hydration/focus regression after PR #249 CI #662 (2026-11-07)

Exact hosted failing case: `TC-DESC-005` at `src/tests/e2e/upload.spec.ts:511`, Chromium shard2/2 (`73 passed / 1 failed`), after Viewer reload focus did not yield a Tooltip within the original 5000ms. This is separate from the synthetic Control Proof suite (PASS). The amended focused E2E must keep registration/search/persisted multiline description and both Viewer focus/tooltip checks, and after reload first wait for `도면 표시 완료`, require a new blur→focus transition and the exact existing Tooltip text/visibility. No retry, skip, timeout increase, product Tooltip rewrite or CI gate bypass. Full `General Chromium E2E 1/2 + 2/2`, Docker, Greenfield, static and required aggregate must pass on the **new exact HEAD** before further integration; earlier CI #662 remains FAIL.

---

## TP-248 — independent Rule Suite readiness and ruleset GET readback (2026-11-07)

**Pre-change live evidence:** Main Ruleset26731716 ACTIVE for `refs/heads/main`; Tag Ruleset26731135 ACTIVE for `refs/tags/v*`, both `bypass_actors=[]`. `GET /repos/planner77/layoutManager/rulesets/rule-suites?per_page=20` returned integration 403; this is a **reader capability failure**, not a denied Git operation. Current Main `e602bd78549722a29f89a2b1c38a162d91c6be89`, historical v0.60 annotated tag unmodified, no control-* refs.

| AC | Required source/test behavior |
| --- | --- |
| 248-R1 | `--readiness-check` (Owner local, no `--execute`) checks exact current clean source/policy bytes, repo/Owner identity and bounded independent `CP_READ_TOKEN` list+detail Rule Suite 200; returns sanitized `READ_ONLY_READINESS_NOT_OWNER_APPROVAL` only. 403/401, empty list, nonmatching repo, incomplete detail/actor/ref, pagination uncertainty, token missing or source drift reject with **zero write routes**. It does not grant external policy mutations. |
| 248-R2 | Local Owner `--execute` requires same independent GET preflight **before** its first ref write. No `CP_READ_TOKEN` inside GitHub Actions; Actions dispatch remains separately Owner-preflight/approved, not auto-authorized by workflow token or an untrusted receipt. |
| 248-R3 | GitHub Rules REST validates exact names/targets/conditions/active/bypass/issuer, unique type set, exact PR semantics plus *explicit* `required_reviewers=[]` and extra approval false; no inferred missing false. Tag-only update omits documented branch-upstream field; no unknown parameter accepted. Rule order irrelevant; unknown/missing/duplicate rules/parameters or drift reject. |
| 248-R4 | Actual-shaped independent fixtures, positive tagged/branch GET, negative nonempty reviewers/extra approval/changed required CI/actor/bypass/order/fields, Rule Suite 403/empty/invalid source/detail, local token/source failure and mutation0. Existing CP suite and repository-required CI must pass on exact PR HEAD, independent QA and Main Ruleset integration remain mandatory. |
| 248-R5 | No real Owner control packet, Ruleset prefix edit, Ref/tag write, workflow dispatch, legacy disable, GHCR publish or pilot GO until separate approval. Final denial PASS requires actual ruleset evaluation and unmodified ref; 403 alone is PENDING. |

---

## TP-225-LP-INVENTORY-PAGINATION — 크기 제한을 유지한 실제 inventory 복구 (2026-11-06)

Root의 승인된 GET-only Owner packet 준비에서 Main11532의 LP `no_active_runs → all_rows(per_page=100) → GitHub.request`가 `LP_RESPONSE_TOO_LARGE`로 중단됐다. packet 작성/disable/probe/원격 mutation 이전 실패다. 실제100/30 응답의 길이·건수·status·digest 측정 전에는 payload 크기가 원인이라는 가설과 최소 page 선택을 확정하지 않는다. 진행 중 proof4 source11532/tree2423 및 다른 frozen worktree는 변경하지 않는다.

**실제 측정 후 구현 GO:** Root의 GET-only receipt `owner-control/data/release-proof/legacy-response-size-diagnosis.json`에서 동일 source11532/helperc849 기준 total164, page100=100rows/1,267,824bytes(기존cap 초과), page30=30rows/379,253bytes(cap 이내)를 확인했다. 전체inventory 완료는 아니다. 따라서 고정30 pagination·정확route·same-client regression의 최소 구현만 승인한다. 기존1MiB cap을 유지한다.

| AC / TC | 범위와 검증 |
| --- | --- |
| LI-01 | 실제 실패 명령/단계/code와 미실행 packet·mutation 상태를 ignored 안전 receipt에 보존. Root의 고정 legacy GET100(max4MiB 진단 cap)/GET30(max1MiB) 측정은 raw payload/credential 없이 status·byte length·count·total·digest만 기록. actual30 응답이 기존1MiB 내인 경우에만 작은 고정 page 수리 구현 |
| LI-02 | isolated Main11532 기준 LP helper/test만 최소 변경. 기존 `GitHub.request`의1,048,576-byte cap·read(cap+1)·timeout·redirect/auth/endpoint allowlist·고정 disable/SAFEHOLD probe·Owner 승인 경계를 유지. cap 증가, bypass/helper 교체, packet 값 fabrication, 실제 disable/probe0 |
| LI-03 | 측정에 맞는 고정 bounded page size30을 all_rows와 정확 GET route allowlist에 함께 적용. workflow runs와 jobs의 호출도 일관되게 처리하며 허용되지 않은 query/foreignworkflow/verb/body는 계속 거부. loop는 기존100pages 제한을 유지(최대3000 rows에서 부족하면 FAIL, inventory 완전성으로 오기록0). page별 list길이≤30/안정 total_count/최종 실제 합계·exhaustion·safe run 포함·중복·모든 run completed 검사는 보존 |
| LI-04 | edit 전 실제 `GitHub.request`를 거치는 fake opener+full LP inventory seam으로 production100-page 초과1MiB를 RED 재현. 동일 유한 데이터의30-page 전체 traversal은 GREEN. transport/read cap은 mock override하지 않고 응답 framing/정확 query/pagination exhaustion·총count/digest를 검증. 정확30 배수는 다음 빈 page를 읽어 완료를 증명 |
| LI-05 | page30도 cap초과/total 변경/조기 truncated/중복·active·unknown/safe run 누락/비정상 page 또는 pagebound 도달은 mutation0으로 FAIL. mutation transport 호출기록으로 GET-only 거부를 검증. 기존LP17·Vitest bridge/관련 compile/type/lint 및 전체 focused union 회귀; 실제 외부 API/Owner 통제 결과로 승격0 |
| LI-06 | Developer handoff/frozen bytes 후 Manager source review→독립 QA. Root의 actual GET-only repaired inventory 재검증은 별도 명시 승인·측정 receipt 기반이며 disable/probe/packet 승인과 분리. 코드 PR/CI/Main gate는 별도. proof4는 실제 source11532의 증거로 유지하고 후속 LP source의 genuine signing PASS로 재표시0; unchanged proof dependency bytes와 source lineage를 대조해 후속 Owner packet에서 분리 |

기존 product0.61.0/flags OFF/GHCR HOLD·GO-PILOT BLOCKED, production/held R1/manual R2 resources와 사용자 원본 변경은 유지한다. 추가 principal/PAT·권한/환경/정책 변경은 요구하지 않는다.

---

## TP-225-PROJECT-NEGATIVE-DIAGNOSTIC — 실제 proof3 실패의 read-only 분류 (2026-11-06)

trusted Main146204d0effe59df430c1d4d6e89ff023faece2d/tree3a2c의 실제 run3 `42114901223`은 attestation4-subject 생성 뒤 wrong-workflow negative에서 `RP_NEGATIVE_CAUSE_UNPROVEN_WRONGSIGNERWORKFLOW`로 실패했다. 독립 QA는 guard/archive/build3/RR1/timeout/fullRR2/cleanup·signing step 성공과 wrongSource specific 검증을 확인했다. 6 negative/최종 verification metadata는 미완료이며 full genuine proof PASS가 아니다. 실제 해당 stderr는 수집되지 않아 issuer/형식 차이는 아직 가설이다.

| AC / TC | 후속 진단/수리 경계 |
| --- | --- |
| PN-01 | 현재 Main146/proof3·기존 failure/control 자료와 공개 PR242/RC244 source/docs를 보존. 새 isolated proof-negative-repair worktree만 계획/후속 수리 대상. 같은 source 재dispatch/재서명·Main 이동·권한/버전/HOLD/운영/registry/control 변경0. 기존 success-only7-file reader는 실행/수정하지 않고 별도 failure-control helper로 분리 |
| PN-02 | 완료 FAILED run3/정확 Main/tree/workflow/attempt1 및 fresh 전체 artifact inventory를 GET로 대조. expected1 artifact ID13457446073/name issue225-signed-proof-42114901223-1/13542B/server SHA256 c2e44d8445f685ea594e6b80b28733a7089ed38d685de667172b795fc71cae78만 대상. 인증 redirect 금지, signed archive download는 credential-free/고정허용 host/유한 크기·시간으로 처리하고 URL/query/token을 공개/보존하지 않음. ZIP whole hash·중복/경로탈출/symlink/확장 크기 검사 뒤 정확6 files(3 manifest+정제receipt+SHA256SUMS+bundle)만 허용; verification.json 부재와 .dockerbuild0을 구별. metadata/allowlist/hash 하나라도 다르면 즉시 STOP |
| PN-03 | 기존 checksum 검증 공식gh2.103.3 binary를 사용하고 raw material/CLI output은 ignored private 경로에만 보존. 정확 project1359528829/Owner45478892·source/workflow146/Mainref/run3/attempt1/hosted·4-subject file hash mapping을 독립 검증. 4개 same-bundle positives 및 원본App의 ONE wrong-workflow를 positive-before/after로 감싼 read-only 재현만 허용. 모든 argv/exit/private stderr/file/bundle/binary SHA를 기록하며 Root auth는 기존 메모리 credential의 GET/CLI read 전용. 새로운 signing/OIDC/dispatch/원격 mutation0 |
| PN-04 | 실제 negative의 정확 stderr/issuer boundary와 정상 baseline certificate/bundle material을 대조하여 가설을 판정. 공개upstream control의 sigstore.dev 형식을 project에 그대로 가정하지 않음. positive 전후 실패/infra/unknown이면 실제 cause UNKNOWN으로 남기며 또 재시도하거나 generic wrapper 허용0. 실제4 positive의 성공은 attested subjects/source의 제한된 cryptographic 근거로만 보고하고 전체6 negative/전체run/정식GHCR·OwnerGO로 승격0 |
| PN-05 | Root의 sanitized 결과·보존된 실제 raw형식 및 독립 QA review를 받은 뒤에만 Manager가 최소 code repair AC를 확정. exact known wrapper 확장은 실제 crypto-verified issuer/material과 강한 기존 VN witness/argv/subject/Root 정책을 결합해야 하며 임의 issuer/regex/문자제거/generic nonzero/인프라 fallback 금지. actual-shaped 독립 fixture RED→GREEN·기존99/RF/LP/RE/RC byte 보존과 fresh QA/CI/Main 뒤 별도 single proof GO |
| PN-06 | 실패run3/partial signed artifact·초기RP2/quoting 합성 이력·actualupstream/project 차이·metadata 부재를 canonical FailureLedger/TestReport/Decisions에 보존. 이 단계는 진단 승인만이며 Root의 actualgenuine4positive가 성공해도 전체RR1–RR5·제어/출고/환경/legacy/Owner release GO는 계속 미완료 |

**PN-07 — 관측 후 확정한 최소 framing 수리 AC:** Root의 실제 project failure control은 exact zip6/hash를 검증하고 actual4 same-bundle/project cert/subject positives 및 app before/after를 통과했다. ONEwrong-workflow의 실제 stderr는 정확45 bytes `b'\nError: verifying with issuer "sigstore.dev"\n'`이다. 이전 public upstream 원본도 동일 SHA486941643d59bcaec905305a9ad2843539956d60f735745f77a05db562cfda19/동일bytes여서 issuer 차이 가설은 반증됐다. safe errorline 출력과 Manager의 strip 비교가 blank framing을 버렸고 fixture도 full stderr 대신 한 줄을 모사했다. 이 관측 누락을 기존 review/실패와 함께 보존한다.

shared verified_negative의 기존 bare/단일 trailing LF exact형식에 **정확한 leading1 LF+wrapper+trailing1 LF 한 형태만** 추가한다. strip/lstrip/rstrip/정규식 whitespace 정규화·임의 prefix/suffix/issuer·generic nonzero 허용0. 독립 literal fixture는 전체45bytes를 보존하고 강한 witness/두 고정 signer/argv/4-subject/전후 positive gates를 그대로 통과해야 한다. malformed quote·2개 leading/trailing LF·CR/tab·auth/TUF/network·wrongissuer·missingwitness/mismatch/postpositive 실패는 계속 거부. 실제 byteform의 real two-entrypoint seam 합성 RED→GREEN 및 별도 regression, 기존99+별도LP17/관련 compile/actionlint/diff·sourcehash로 검증한다. CLI 원본/partial signed artifact는 ignored만 유지하고 live CLI/재서명/재dispatch/registry 변화0. 수용 뒤 RC244에 minimal2 source+정확 doc delta만 정상FF 합산할 수 있으나 freshcombinedQA/새exactCI/Main/별도proofGO가 계속 필요하다.

---

## TP-225-RF-PROMOTION — RF-C exact-digest 실행 경로의 code-only 준비 (2026-11-06)

PR242/e20c248의 frozen source를 수정하지 않는 새 worktree에서 Manager가 먼저 기록한 AC다. 기존 RT15는 injected transport 알고리즘뿐이며 실제 candidate provenance/Owner GO·registry adapter/workflow가 없다. 현재 RF-A/B도 고유 후보까지이며 version3-ref 승격을 수행하지 않는다. 원 RA10의 실제 candidate 확인 후 RF-C 순서는 **실행 의존성**으로 유지한다. 이번 부모 task의 명시적 지시에 따라 schema/mock/code 준비는 지금 진행하되 실제 source/digest/run/env·approval 값을 꾸미거나 외부 실행하지 않는다.

| AC / TC | 최소 구현·검증 기준 |
| --- | --- |
| RC-01 | 새 고정 `.github/workflows/release-promote.yml`과 src helper/tests. import/default plan0HTTP/credential/mutation0. 단일 package/version3-ref(App0.61.0/Migrator0.61.0-migrate/Worker0.61.0-cpu-worker)만 허용. 기존0.60/latest/기타 alias/Git tag·policy/env/legacy 상태·운영 배포 변경0. rebuild/blob upload/child-manifest 생성/자동 overwrite/delete/retry0 |
| RC-02 | 별도 exact-digest Owner release packet: candidate source/tree/workflow commit A, 성공한 candidate run/attempt1/artifact ID·server digest 및 receipt/bundle SHA, exact3 candidate tags/digests/media/size/config/roles, promotion workflow/source/tree B 및 full CI, fixed final refs, nonce/fresh first publish attempt1, rollback baseline/권한·writer/control evidence hash·중단 절차를 결합. A와 B는 서로 다른 의미이며 B code 업데이트를 A image rebuild/source relabel로 바꾸지 않음. future promotion runId는 packet에 미리 요구하지 않고 trusted run-name/job의 packetSHA와 실제 metadata로 결합. 실제 값 없는 template/plan은 NOT_READY/NOT_VERIFIED이며 boolean/hash가 Owner 권위가 아님 |
| RC-03 | Owner-sender/main-only·정확 repo/Owner IDs·GITHUB_SHA=GITHUB_WORKFLOW_SHA=promotion B/tree·fresh attempt1. 별도 fresh run의 실제 Owner environment review를 읽고 승인 이력을 정확 run/job/packet title에 결합. 최소 설정은 기존 `issue225-candidate-publish` 환경을 **별도 promotion run/packet 검토**로 재사용하며 candidate 쓰기 승인을 release 승인으로 재사용0. Owner-only prevent_self_review=false/secondHuman=false를 정직하게 보고하고 actual admin-bypass false/API-vs-UI 계약 유지. dispatcher는 POST 전 actual existing env GET가 필요하며 job간 temp/GITHUB_ENV 공유를 가정하지 않고 각 job init. permissions contents:read/actions:read/packages:write만 필요; 새 principal/PAT·id-token/attestations 쓰기 기본 요구0 |
| RC-04 | 성공한 fixed release-candidate workflow run A/source/attempt1 및 upload artifact metadata를 independently GET/페이지검증. pinned download-artifact로 exact artifact ID/known run/repository만 private dir에 내려받아 receipt/bundle/verification/SHA256SUMS exact4 allowlist·symlink/size/hash를 검증. SDK ZIP digest 경고만 신뢰하지 않고 packet의 receipt/bundle SHA와 실제 crypto 검증을 필수로 한다. raw OCI/config/layer/DB/CAD/cookie/token artifact0. GitHub API shape/필드 부재는 PENDING/FAIL이며 실제 crypto를 mock/receipt로 대체0 |
| RC-05 | 첫 PUT 전 실제 signed candidate receipt/subject4·고정 candidate signer A/immutable repoOwner/source/ref/run/hosted를 pinned CLI+VN 계약으로 재검증하고 GHCR의 approved candidate3 tags/digest full graph(config/layers SHA/size/platform/source/role)와 결합. RP loopback signer 불가. 기존 candidate verifier의 두 고정 정책은 유지하며 arbitrary signer knob 추가0. candidate receipt의 원래 실제 runtime/cleanup과 승격 중 관측을 구별하며 fresh runtime을 실행했다고 주장0 |
| RC-06 | 새 narrow adapter는 고정 authenticated GHCR same-package GET/HEAD와 exact3 final manifest PUT만 제공. explicit authenticated MANIFEST_UNKNOWN만 RT typed absence로 변환. 모든 candidate linked child/config/layer가 같은 repo에 이미 있어야 하고 raw top bytes/Content-Type만 복사한다. 기존 RT all-absent/all-exact NO_OP/partial·unknown HALT, 직전 absence 및 최종 whole-set readback 보존. NO_OP도 최종3-ref byte/digest를 다시 읽고 완료. 외부 writer/CAS/원자성 보증0 |
| RC-07 | owned journal은 exclusive new attempt·flush/fsync 및 mutation intent 전에 기록하고 RT packet/hash와 Owner packetSHA/actual run을 연결. ambiguous PUT/readback/journal failure 후 후속 PUT0·PARTIAL/UNCERTAIN/HALT. 기존 final 일부만 있으면 자동 완성/삭제/rollback0. exact3 read-only reconciliation과 inert partial-version/HOLD 유지·기존 deploy/alias 불변을 Owner 복구 절차로 제시하고 추가 변경은 별도 승인. 최소 sanitized progress를 failure에도 항상 artifact로 보존해 runner-local private journal을 외부 영구 저장이라고 주장하지 않음 |
| RC-08 | 완료 receipt는 candidate provenance A와 promotion operation B/actual review/run/packet·exact3 final refs/raw digests·no-op/copy 결과를 구분. candidate signature는 동일 manifest bytes의 기존 provenance이며 새 promotion receipt를 새 signature/독립 human GO라고 부르지 않음. 추가 OIDC 서명은 최소 범위에서 요구하지 않는다. 공개 output은 정제 receipt/progress/검증 metadata/checksum allowlist만; 실패 progress와 verified success를 구별 |
| RC-09 | fake API/registry/CLI로 wrong source A/B/run/attempt/artifact/receipt/bundle/cert/role/digest/ref/권한/Owner review·missing Worker/partial/unknown, raw rewrite/child/blob 미존재, concurrent target·NO_OP 변경, intent/PUT/readback failure와 뒤 mutation0, secret scrub5·artifact leak·default0HTTP를 검증. 실제 field shape/권한/환경/서명/registry 결과는 미실행이면 NOT RUN. 현재 RR4/package Actions grants UNKNOWN 등 미완료 통제는 packet readiness의 blocker로 공개하며 새 PAT/ACL을 자동 요구/적용0 |
| RC-10 | 기존 RT/RF/VN/LP/RE bytes·guard/flags/HOLD/버전 및 CI aggregate·45분 gate를 보존. pure 새 회귀를 required scope에 연결하고 기존99/LP17 및 관련 static/TS bridge를 검증. Developer→Manager→독립 QA→fresh CI/Main 정상 code-only 통합 뒤에도 actual candidate receipt와 별도 완성된 Owner exact-digest GO 전에는 실행0. 이 준비가 전체 RR1–RR5/RF-C 실제 완료가 아님 |

---

## TP-225-VERIFIED-NEGATIVE-PROOF — 불투명 CLI 오류와 실제 서명 정책 부정 증거 (2026-11-06)

구현 전 Manager AC다. Root는 기존 checksum 검증 gh2.103.3 tar의 public cli/cli genuine attestation을 읽기 전용 control로 검증했다. online 및 같은 bundle의 전후 positive는 성공했고 source/signer-digest/ref 음성은 specific extension mismatch였다. wrong-workflow/tampered-file은 exit1과 issuer-only 오류뿐이었다. pinned CLI의 내부 오류 wrapping이 원인별 진단을 소거한다는 source 근거와 실제 결과가 일치한다. upstream repo212613049/Owner59704711은 control에만 해당하며 project1359528829/Owner45478892의 서명 실적이 아니다. 실제 project OIDC/서명은 여전히 미완료다.

| AC / TC | 구현·수용 기준 |
| --- | --- |
| VN-01 | RP와 candidate의 두 고정 signer/guard·subject 의미를 보존하고 필요한 verifier/helper/tests만 수정. 새 임의 signer/expected identity/신뢰 Root 입력·library patch·완화 flag·GH_DEBUG·권한/버전/HOLD/운영 변경0. 기본 verifier의 repo/Owner immutable IDs·source/workflow digest/ref/run/attempt·github-hosted 및 role/subject checks 유지 |
| VN-02 | opaque 음성의 근거는 **같은 pinned CLI가 실제 signature 검증에 성공한 정확 bundle/artifact**의 certificate와 signed subject map에서만 생성. project 고정 cert policy·예상4-subject/role mapping 검증, 원본 byte SHA·bundle SHA를 결합하고 각 음성의 원본 positive를 전후 재검증. caller boolean/자가 receipt·predicate 필드를 cryptographic evidence로 사용0. 바뀐 bundle/file/긍정 검증 실패·미완료는 음성 수용/최종 metadata0 |
| VN-03 | wrong-workflow는 검증된 actual signer URI가 승인된 고정 signer와 일치하고 negative가 요청한 고정 wrong workflow와 불일치함을 typed own-policy mismatch로 증명. tampered manifest/receipt는 verified subject에 결합된 원본 SHA와 실제 변경 byte SHA를 계산하고 altered SHA가 해당 signed subject/허용 map과 불일치함을 증명. 수정이 없거나 mismatch 종류·role/source·artifact가 다르면 거부. 이는 CLI 내부 cause를 관측한 주장이 아님 |
| VN-04 | opaque 특례는 pinned CLI의 알려진 issuer-bound verification wrapper 형태·exit1·stdout empty를 만족한 wrong-workflow/tampered-manifest/tampered-receipt만 허용하며 VN02–03과 의도한 argv 차이를 모두 결합. 같은 pinned binary/기본 trust/고정 repo·동일 bundle SHA, 해당 flag 하나 또는 artifact bytes만 달라야 함. unknown shape/issuer, auth/TUF/network/timeout/usage/parser·다른 stdout/exit·wrong negative 인자는 계속 FAIL/PENDING. generic nonzero나 wrapper 문자열만으로 PASS0 |
| VN-05 | source/signer-digest/ref의 기존 specific causal mismatch는 유지하고 verified cert 값과 예상 wrong 값도 맞춘다. 공개 결과는 CLI가 관측한 거부 경계, 내부 cause의 비노출, genuine verified cert/subject에서 계산한 own-policy mismatch를 구별한다. 6 negative를 모두 직접 관측 CLI cause로 부르지 않으며 후속 positive가 실패하면 SIGNED_PROOF_PASS/verification metadata0 |
| VN-06 | 실제 wrapper 형태의 mock 회귀와 missing/forged baseline·bundle/file 변경·실제 mismatch 부재·후속 positive 실패·infra/generic/잘못된 argv/잘못된 cert IDs·role/subject 음성을 검증. pure fake 테스트를 genuine crypto라고 기록0. Root의 upstream control 원본·private stderr/CLI JSON·tar/bundle/token은 commit/public artifact0; project actual 검증은 새 trusted Main proof의 별도 실제 단계 |
| VN-07 | RP/candidate signer 고정 정책은 재사용 시에도 두 명시 entrypoint로 보존. public allowlist/cleanup-before-sign·runtime child credential5 제거·기존 startup30/execution4/default120/600·required CI 및45분 gate 유지. raw diagnostics는 private, 정제 metadata만 공개. Root의 새 repair base와 LP/RF delta·과거 QA/hash/실패 이력을 보존하며 old8c source로 되돌림0 |
| VN-08 | Developer→Manager→독립 QA·fresh combined required CI→정상 Main 뒤 별도 single proof dispatch GO. 실제 project positive/negative evidence 및 완료 후 artifact API inventory 없이는 genuine project RP/RR5 PASS0. 환경/정책/legacy disable/GHCR candidate·release Owner GO는 계속 별도. 이번 변경은 관측 불가능한 CLI cause를 추정 PASS로 바꾸는 대신 genuinely verified material에 고정한 명시적 정책 부정 검증을 추가하는 것 |

---

## TP-225-RF-CANDIDATE — 실제3-role 후보 publisher·서명 proof 준비 (2026-11-06)

Manager는 RF01–11의 다음 code-only Unit으로 RF-A/B를 먼저 구현한다. 전용 worktree `test/issue225-candidate-publish`의 base는 게시된 combined source `8c04f559e829d9f9546a40b603399f9b6f46a5c1`이다. 현재 실제 환경/권한·GHCR candidate 쓰기·workflow dispatch는 승인하지 않는다. 완료할 코드는 후속 실제 Owner 승인에 제시할 검토 가능한 실행 경로이며, RP loopback 서명을 GHCR provenance로 재표시하지 않는다. 최종 version 승격/RF-C는 별도 후속이다.

| AC / TC | 구현·검증 기준 |
| --- | --- |
| RA-01 | 별도 `.github/workflows/release-candidate.yml` 및 src의 helper/tests. 기본 plan은 explicit packet/local fixture만 검사하고 HTTP/token/registry mutation0. publish 경로는 실제 Owner-sender workflow_dispatch, 정확 repo/Owner ID·Main/source/tree/workflow commit와 fresh attempt1만 허용. 재실행·임의 ref/source·PR 서명 금지. packet bytes/hash와 source를 trusted run-name/job metadata에 결합. 최초 packet은 아직 없는 future runId를 요구하지 않고 source/tree/nonce·single fresh publish dispatch/attempt1·candidate-{source}-{actualRunId}-1-{role} template을 승인 범위로 정하며 actual API/run/Owner review가 resolved ID/ref를 결합. 입력을 바꿔 rerun하지 않고 최종 receipt에 정확 actual IDs를 기록. 외부 Owner 승인 prerequisite를 입력 boolean/자가 서명으로 대체하지 않음 |
| RA-02 | publish job은 고정 environment `issue225-candidate-publish`와 contents:read/packages:write/id-token:write/attestations:write/actions:read만 사용. GHCR 쓰기 전 실제 environment ID/config·정확 Main custom branch policy·required Owner reviewer45478892·admin bypass 불허 및 같은 run의 실제 approved review를 읽어 확인. Owner-only 현황에서 prevent_self_review=false를 명시 허용하고 실제 값/독립성 한계를 보고; 새 principal/PAT를 필수로 요구하지 않음. 미생성/무보호 auto-created env·없는 approval·미확인/모호한 필드는 PENDING/FAIL. OpenAPI에 빠진 admin-bypass는 pinned go-github/Terraform client가 read/write하는 값으로, 실제 GET의 명시적 boolean false가 관측되면 이를 우선 사용하고 actual true는 거부. 현재 runtime 응답은 미실행이며 mock/API field를 실제 관측으로 바꾸지 않음. API 부재/형식 미확인일 때만 별도 실제 Owner UI readback(repo/env identity·관측자/시각·false 값)의 hash를 검토 packet에 결합하거나 PENDING. UI 관측과 API 검증을 구별하며 receipt/hash 자체는 승인/인증이 아님; 실제 같은 run Owner review는 계속 필수이고 필요한 값 미확인은 publish 차단. approval API에 없는 timestamp/inputs를 만들어 비교하지 말고 fresh attempt1/정확 run/source/job·packet hash로 관측 가능한 결합만 검증 |
| RA-03 | 초기 Owner 후보 쓰기 packet은 정확 source/tree/workflow·완료 required CI 및 tree 관계·version0.61.0·private package14938097/registry namespace·3-role와 source/run/attempt에서 파생한 고유 candidate prefix·실제 필요한 권한·중단/복구 범위를 지정. 실제 policy/bypass/package-writer/LP 차단은 별도 검증 자료와 연결하며 읽기 불가를 통제 PASS로 바꾸지 않음. 새 PAT/ACL provisioning·정책/environment 설정 변경·HOLD 해제는 자동 수행0. Owner의 candidate-prefix 허용은 후속 exact-digest release GO와 별개 |
| RA-04 | 같은 hosted run의 clean Git archive3-role build→RR1 raw graph/digest runtime→실제 old0.60 pair/RR2·RR3 8단계→receipt-bound cleanup을 통과한 **그 bytes**만 candidate 대상. 승인 뒤 새 source/digest rebuild를 기존 proof로 대체 금지. local build tag/engine/descriptor/manifest/config/source 관계를 재검증하고 push 전 기존 proof 자원 cleanup 실패 시 push0; push 후 보충 runtime proof/소유 정리 실패는 sign·후속 write0/HALT. test-only namespace/합성 도면/old0.60과 운영0.58 차이를 계속 공개 |
| RA-05 | mutation은 고정 private `ghcr.io/planner77/layoutmanager`의 `candidate-{sourceCommit}-{runId}-1-{role}`3개에만 허용. token은 이 job의 builtin GITHUB_TOKEN 경로만 사용하고 host Docker/.env/Owner PAT를 읽지 않음. 원격 client는 HTTPS 고정 GHCR origin/토큰 realm·scope와 다른 namespace/ref 거부, explicit authenticated manifest absence만 인정. 예외는 인증된 GHCR의 locked-digest blob GET에서만 정확 pkg-containers.githubusercontent.com HTTPS/default443로 한 번 header-credential-free 이동; userinfo/fragment/control chars/추가 redirect·token/manifest/upload/write redirect는 거부하고 signed URL/query를 보관/출력하지 않음. 최종 streamed SHA/size가 descriptor와 같아야 함. 기존 후보 ref는 exact source/role/digest가 같을 때만 검증 후 NO_OP, partial/다른 bytes/불명확 응답은 HALT. latest/최종version/Git tags/다른 package/삭제·자동 overwrite/retry0 |
| RA-06 | push intent를 private owned journal에 먼저 기록. 실제 GHCR raw manifest/index-child/config/layer bytes SHA·size·media/OS/arch/source/version/role와 digest pull/runtime identity를 확인하고 R1에서 검증한 동일 graph와 비교. manifest rewrite 또는 partial/timeout/권한/구성 미확인은 HALT/PARTIAL, 기존 tags 불변·원격 candidate 자동 삭제0. 별도 단계 없이 source label만으로 provenance PASS 금지 |
| RA-07 | 실제 GHCR3-role raw manifest digests+최소 candidate receipt를 새 candidate signer 계약으로 진짜 OIDC 서명·pinned CLI online/bundle 검증. 검증된 cert의 immutable repo/Owner IDs·source/workflow/ref/run/attempt와 각 subject/role mapping 및 actual mismatch negatives를 검사. RP helper를 재사용하려면 임의 signer/env 입력이 아닌 두 고정 entrypoint/policy로 분리하고 RP의 loopback-only 권한·guard·receipt 의미·기존28 tests를 유지. RP receipt를 candidate로 relabel 금지 |
| RA-08 | 공개 artifact는 정제 candidate receipt·bundle·최소 verification metadata/checksum만. private OCI archive/layer/config/source archive·DB/CAD/backup/cookie/setupcode/registry credential·raw private receipts0. raw manifest는 검증용 private 경로에만 두어도 되며 각 signed subject digest를 정제 metadata에 기록. 실패에서도 allowlist 경계를 유지. SDK/CLI debug로 헤더/token 출력 금지 |
| RA-09 | fake API/registry/runner로 source/tree/packet/Owner/attempt·env config/review/run hash 결합, missing/ambiguous approval·불가능한 self-review 가정, unprotected env, same-source other-run receipt 혼합, registry rewrite/partial/unknown auth/404, wrong signer/subject/role·RP relabel·public leak·cleanup 실패·remote intent/timeout0followup을 검사. actual API shape/cert format은 미실행이면 NOT RUN이고 미노출은 fail closed. 기존28 및 새 focused tests를 required CI에 연결, actionlint/YAML/bash/type/lint/관련 build를 확인 |
| RA-10 | Developer→Manager→독립 QA→exact-head required CI 후 Root 정상 code-only 통합. 실제 environment/권한 설정·candidate dispatch/push는 완성된 정확 Owner packet 승인 뒤 별도 수행하며 승인 없이는 실행0. 실제 후보 receipt가 확인된 뒤에만 RF-C의 exact-digest Owner GO/최종3-ref 승격 Unit으로 진행. 현재 운영 App/DB/CAD·flags/버전·HOLD·기존 refs/정책0변경, 전체 RR1–RR5 미완료 유지 |

**Manager 수리 보완 AC (2026-11-06, 구현 전):** 실제 RP2에서 관측된 기본 `.dockerbuild` post-action 업로드 계약을 candidate job에도 적용하여 `DOCKER_BUILD_RECORD_UPLOAD='false'`가 세 build에 상속되고 step/runtime override·알 수 없는 artifact producer를 회귀로 거부한다. 실제 artifact 부재는 이후 승인된 job 종료 뒤 API inventory로 확인하며 static PASS로 대체하지 않는다. 별도 local fake Runner.cleanup replay에서 `receipts={}`인 completion marker를 수용하고 registry CID가 absent일 때 같은 registryName의 foreign replacement를 조회하지 않는 경계를 관측했다(실제 Docker/API 미실행). marker는 정해진 build/RR1/RR2/old receipt 경로의 완전한 exact hash 집합을 요구하고 source/run/owned-set 결합을 재검증한다. 반복 cleanup도 registry CID와 name을 모두 명시 absence로 확인하며 foreign replacement·missing/extra/changed receipt는 삭제/후속 publish 없이 fail closed한다.  또한 all-existing 후보의 NO_OP 경로도 각 role remote 검증 뒤 최종3-ref 전체 digest를 재조회한 뒤에만 완료한다. 마지막 role 검증 중 먼저 본 ref가 바뀌는 fake callback에서 기존 경로가 NO_OP를 반환한 local RED를 관측했으므로 같은 변화는 write0/HALT로 거부한다. sequential readback의 한계를 공개하고 CAS/원자성·외부 writer 배제를 보증하지 않는다. 독립 RF QA는 command() child env scrub 및 runtime direct guard가 ACTIONS_RUNTIME_TOKEN을 빠뜨린 static 경계를 찾았다. 실제 token 존재·유출을 관측한 것은 아니다. 기존 네 credential과 함께 이 runtime artifact token도 host proof/cleanup/runtime child에서 제거하고 direct runtime entry가 포함된 credential env를 거부하도록 같은 최소 계약으로 검사한다. synthetic token을 actual command seam에 주입한 RED/GREEN과 기존 회귀·새 hash가 필요하며 verifier의 별도 최소 GH_TOKEN 경로/권한을 넓히지 않는다.변경 전 RED와 수정 후 focused regression·기존31+28·actionlint/compile/diff 및 새 frozen hash가 필요하다. RP repair worktree/QA source는 수정하지 않는다.

---

## TP-225-RR4-LEGACY-PUBLISHER — 기존 publisher rerun 경로의 최소 차단 준비 (2026-11-06)

Manager 구현 전 AC다. Root의 읽기 전용 inventory는 active legacy workflow `355693716`의 보존 run 160개 중 141개가 문서상 rerun window 안에 있고, 그 중 126개 source에 `packages:write`/실제 push 경로와 persistent HOLD 부재를 관측했다. 이는 rerun의 실제 실행 또는 성공 판정이 아니다. Main/v* push 통제와 dispatch trigger 부재만으로 과거 run 재실행을 차단했다고 주장하지 않는다. package의 다른 writer/Actions grant는 여전히 별도 미확인이다.

| AC / TC | 최소 구현·검증 기준 |
| --- | --- |
| LP-01 | 별도 filename의 새 Main HOLD workflow는 `contents:read`만 사용하고 Git credential 비영속 checkout 뒤 현재 source/version/HOLD를 확인·기록한다. 기존 PR aggregate/context를 흉내 내지 않으며 제품·version/flags·기존 publisher/HOLD guard 변경, build/login/package/tag/release/policy write 0. legacy workflow를 server state에서 disable한 뒤에도 Main의 read-only HOLD 관측을 유지할 수 있어야 함 |
| LP-02 | 기본 helper는 plan/read-only이며 HTTP mutation 0. review packet에 repo/Owner ID, 새 code/workflow exact source/tree/hash, legacy workflow ID `355693716`·path·원래 state, fresh active-run inventory, 수행 actor/credential path, 허용 endpoint/verb·중단 절차를 결합. bool/입력 flag는 Owner 승인 증거가 아님. 실제 disable·rerun은 완성된 packet의 별도 Owner 승인 뒤에만 실행 |
| LP-03 | 실행 직전 동일 legacy ID/path와 active/queued/in-progress run inventory를 pagination까지 재확인. 미완료 publisher run이 있거나 읽기 실패면 중단하고 자동 cancel/재실행하지 않음. 승인 범위의 정확 legacy workflow ID disable만 허용하고 같은 ID의 `disabled_manually` readback을 확인. 기존 runs/branches/tags/policies/package 변경·workflow delete·다른 workflow disable·자동 re-enable 금지 |
| LP-04 | deny probe는 승인 packet에 고정한 **safe-HOLD Main160 run `42075718479`, original source `476b686a7b9bb1ff9c691a71f895bd833311e090`** 하나에만 한정. source의 실제 >=0.61 HOLD guard와 GHCR build/push skip을 검토·readback한 뒤 approved rerun endpoint만 사용하며 실제 과거0.60/기타 게시 run 재실행 0. 예상과 달리 accepted면 denial PASS 금지, 새 attempt/job의 안전 상태를 추적하고 HALT/PENDING; 자동 권한 확대/정책 우회/취소 금지 |
| LP-05 | 실제 rerun 거부는 HTTP status만으로 수용하지 않음. same-ID disabled state, explicit workflow-disabled 원인, exact safe run/source/attempt과 새 실행 부재를 함께 대조. auth/network/unsupported/generic refusal은 FAIL/PENDING. 실제 API 형식/거부는 실행 전 NOT RUN이며 local fake transport를 실제 publisher 차단 증거로 기록하지 않음. 관리 Owner의 re-enable 능력과 ordinary writer 경로, 별도 package writer 미확인을 구별 |
| LP-06 | focused fake-transport로 default0mutation, wrong repo/workflow/run/source/hash, active-run/readback 실패, auth-vs-disabled 오분류, unexpected accepted rerun, unauthorized endpoint 및 automatic re-enable 금지를 검증. immutable action pin·YAML/shell·diff/Secret 검사, Manager source review→독립 QA→exact HEAD required CI→Root 통합 뒤에만 Owner 실행 packet을 최종 제시. Root draft assistance/실제 Developer review 역할을 정확히 기록 |

**구현 검토 보완 (실제 API 아님):** frozen draft의 fake422 `Cannot rerun workflow because this workflow is not disabled`가 disabled-cause PASS로 오분류됨을 지정 Developer 대행이 재현했다. 최소 수정은 anchored affirmative cause만 수용하고 negated/ambiguous/generic/auth 문구는 unclassified로 거부하는 것이다. full perform 회귀로 false PASS를 차단하며 실제 서버 문구는 여전히 NOT RUN이다. unexpected accepted202 뒤 원래 attempt1/completed snapshot만 보이면 새 attempt 추적 완료로 쓰지 않고 PENDING_NEW_ATTEMPT/UNKNOWN으로 남긴다. 기존 HALT·추가 mutation/retry/cancel/re-enable0을 유지한다.

[GitHub rerun 문서](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs)는 original SHA/ref/actor 권한 유지와 disabled workflow의 run/job 재실행 제한을 설명한다. 공식 설명·읽기 전용 inventory·새 코드의 local 검증·실제 승인 후 거부 시험은 별도 근거다. 이 Unit은 repo-wide package READ cap/새 PAT를 기본 요구로 추가하지 않으며 CP controlled-ref/정책 적용과 RP 서명/정식 GHCR 출고를 대신하지 않는다.

---

## TP-225-RP-EXECUTION-FIX — 실제 RP2 timeout·암묵 artifact 업로드 재작업 (2026-11-06)

실제 trusted Main `4fd0b32e82bd89f8056becd9e3dabea69a6b5e00`/tree e004의 RP run2 `42092820405`는 step16 direct timeout probe에서 FAIL했다. childObserved=false, cleanup=PASS, RR2_COMMAND_TIMEOUT이 관측됐고 exact cause는 UNKNOWN이다(약4초 timer에 startup이 포함됐다는 code 관측과 원인 추정을 구별). 3-role/RR1/old0.60pair는 통과했지만 full RR2/export/OIDC/CLI는 NOT RUN이다. 독립 QA도 실패·partial cleanup을 확인했다. 별도로 API metadata에서 기본 build-push post action의 .dockerbuild artifact3개를 관측했으므로 RP05 boundary도 미수용이다. 내용/credential/CAD 유출 여부는 검사하지 않았고 단정하지 않는다.

| AC / TC | 최소 수정·검증 기준 |
| --- | --- |
| RE-01 | 독립 Main4fd repair worktree의 timeout-probe 및 필요한 test-only optional runner seam, proof workflow/config 회귀와 관련 문서만 수정. RF/LP frozen source·제품/Schema/버전/flags/HOLD/기존 ownership guard·일반 journey timeout/45분 gate 변경0. childObserved=false를 PASS로 바꾸거나 단순4→큰값 retry로 startup 가설을 해결했다고 주장 금지 |
| RE-02 | owned child startup/readiness를 별도 유한 deadline으로 확인한 뒤 짧은 execution timeout을 arm. exact CID/name/nonce/engine·volume/labels 및 실제 running fixture readiness가 확인돼야 actual-running-child timeout proof. startup deadline/command early exit/missing readiness/real execution timeout을 구별하며 안전한 phase/elapsed/exit-class·boolean만 기록. 값/원본 로그/env/credential 출력0 |
| RE-03 | direct와 byte-identical host-helper→Docker CLI 모두 같은 준비/실행 구분을 검사. host process-group TERM/wait/KILL/reap 및 receipt-owned container cleanup 보존. startup/early exit/timeout/unknown inspect/late child 등 모든 경로는 exact-owned cleanup·명시 absence 확인 후만 verdict. daemon/auth/ownership 오류 또는 추적 불확실성을 absence/PASS로 숨기지 않음 |
| RE-04 | targeted regression으로 startup 지연·deadline·early-exit·readiness missing·wrong CID/label/image·timeout 이후 cleanup·group stop를 분리. 관련 optional seam을 추가하면 default 기존 journey 호출의 timeout/ownership 의미가 동일함을 검증. 가능하면 고유 disposable local namespace에서 실제 direct/host timeout+cleanup 및 제어한 startup 실패를 시험하되 원 운영·기존 retainedR1/R2 자원·CAD/DB 접근/정리0; input image/harness source 차이를 정확 보고 |
| RE-05 | official docker/build-push-action v7의 기본 build record upload를 proof job의 DOCKER_BUILD_RECORD_UPLOAD='false'로 끄고 모든3 build step이 그 값을 유지함을 static 회귀로 검사. 다른 step-level true override·implicit artifact producer를 놓치지 않음. 실제 future candidate workflow도 별도 refreeze 때 같은 계약을 적용. allowlist/upload 일반 step 이전 검사는 post action 이후 artifact 부재를 증명하지 않음 |
| RE-06 | 다음 실제 proof job 종료 후 Root/독립 QA가 API artifact inventory를 확인해 허용한 sanitized proof artifact만 있는지 판정(또는 실패 전 subject 미생성 시 artifact0). 현재3 .dockerbuild IDs/size/run metadata는 보존하고 서명subject4개와 혼동하지 않음. 자동 삭제/내용 다운로드/유출 단정/새 actual dispatch0. explicit build summary on/off와 artifact upload를 구별 |
| RE-07 | focused tests·Python compile·actionlint/YAML/bash·diff·실제 tiny-owned probe의 허용 범위→Manager→독립 QA→exact-head required CI/정상Main→새 별도 proof dispatch GO 순서. 기존 RP2 failure·UNKNOWN cause·unexpected artifact metadata/partial cleanup과 actual OIDC NOT RUN 보존. source fix/local pass만으로 RP/RR5 완료나 GHCR/Owner GO를 부여하지 않음 |

**독립 QA 보완 AC (2026-11-06, 추가 구현 전):** 첫 frozen repair의 새 direct/host actual timeout은 PASS했으나 controlled marker-delay3/startup1 negative `6a11884d72af939f`는 executionArmed=false/cleanup PASS/exit1에도 `RR2_PROBE_INSPECT_UNAVAILABLE`여서 startup-deadline proof가 아니다. 근접 deadline의 in-flight Docker 관측 timeout을 generic inspect 오류와 구별하는 최소 회귀/진단을 보강한다. 실제 subprocess timeout이고 monotonic startup deadline 소진이 확인된 경우에만 별도 startup-observation deadline phase/code로 남긴다. daemon/auth/nonzero/malformed/예산 내 timeout 등 미확인 오류는 계속 UNAVAILABLE로 fail closed하며 typed absence·readiness·execution timeout PASS로 바꾸지 않는다. 짧은 관측 budget 소진을 missing-readiness의 실제 원인이나 과거 hosted 실패 원인으로 소급 단정하지 않는다. 늦은 callback/관측 I/O도 전체 startup bound를 연장하지 않으며 exact cleanup·기존 default timer·4s execution을 유지한다. 합성 timeout-before/after-deadline/unknown-negative 회귀와 새 frozen hash 후 독립 QA의 새 보호 guard/tiny 시험만 수행하며 Developer blind live retry·whole journey·새 dispatch는 하지 않는다. 첫 QA direct/host와 미분류 negative/보호 결과는 그대로 보존한다.

---

## TP-225-CONTROL-COMBINED — PR240 서명·정책 proof 준비의 합산 검증 (2026-11-06)

Manager는 같은 #225 전체 목표의 다음 PR240 head에 SAN 최소 수정과 이미 독립 로컬 QA를 통과한 CP01–08/RT01–06 source를 함께 포함하도록 결정했다. LP Root draft는 제외한다. CP frozen6/RT frozen2 source byte·unit별 실제 모델/QA/실패 이력과 원래 harness base를 보존하며 현재 source로 과거 실행을 재표시하지 않는다. TestPlan의 CP/RT/SAN/RV 및 RP07 refinements를 모두 보존하고 이전 문서 전체로 최신 이력을 덮어쓰지 않는다.

기존 PR scope/classify job에서 RP7+CP6+RT15 pure 회귀와 compile을 실행하도록 wiring하되 기존 required aggregate/45분 Docker gate·runtime assertion·권한·HOLD를 낮추지 않는다. 현재 실제 외부 동작은 없으며 새 CP workflow는 Owner-sender 수동 packet 실행 준비만, RT는 fake transport module만이다. import/wiring 뒤 새 frozen source hash와 28개 회귀·세 workflow Actions-aware 검사·Python/bash/YAML·diff/secret audit를 독립 QA가 다시 확인한 뒤 새 exact-head required CI를 실행한다. 이전 CI644/874f는 과거 baseline 근거이며 새 head의 통과나 실제 OIDC/정책/GHCR/Owner GO로 치환하지 않는다. 실제 dispatch는 최종 정상 Main 통합 뒤 별도 단계다.

---

## TP-225-RR4-CONTROL-PROOF — 정책·actor·독립 required-CI 거부 증거의 사전 설계 (2026-11-06)

Manager fallback의 다음 최소 Unit이다. 별도 controls worktree에서 코드·검토 가능한 승인 packet을 준비하며 RP signed-provenance와 R2 frozen source를 변경하지 않는다. 현재 관측은 effective Main rules API200/[] 및 rule suites200/[], repo collaborator는 Owner 한 명, current publisher는 main/v* push-only다. package granular ACL/other-repo Actions grants는 UNKNOWN이다. 이 계획이나 mock 회귀는 정책 적용·보호·Owner 승인 PASS가 아니다.

| AC / TC | 구현·검토·실행 기준 |
| --- | --- |
| CP-01 | 기본 실행은 plan/dry-run/read-only. 실제 control refs/commit/PR/status·workflow dispatch·ruleset 생성/수정/삭제는 정확 packet에 대한 별도 Owner 승인 전 0. packet은 repo/Owner ID, 승인 source/workflow commit, exact owned ref/nonce/SHA/허용 verb, initial/final 네 payload hash, 기존 정책 snapshot, actor별 phase·기대 결과·중단/복구 절차를 포함. 입력 boolean/자가 서명을 실제 Owner 승인으로 간주하지 않음 |
| CP-02 | 모든 fixture는 `refs/heads/issue225-control-*` 또는 `refs/tags/issue225-control-*` 아래의 packet에 열거된 exact 이름만 사용하며 기존 자원이 있으면 거부. Main/v*·기존 업무 branch/tag 변경 0. control head는 승인된 기존 test 파일의 harmless marker 등 최소 fixture-only commit으로 base보다 앞서되 실제 PR이 성립해야 함. force/non-fast-forward 시도는 별도 명시 승인에 포함된 소유 ref에서만 가능하며 기본 동작으로 추가하지 않음 |
| CP-03 | initial 적용 전 동일 credential 경로의 bounded owned positive write로 capability를 확인하고 이후 creation/update/deletion 거부를 비교. 401/403 권한 부족·미지원/네트워크 오류와 policy-specific 거부를 구별. `DENIED_BY_POLICY`는 exact 요청/ref/예상 SHA, matching rule/context 또는 rule-suite evidence, 사후 ref 불변/부재가 함께 있을 때만 기록. 일반 non-fast-forward API 오류·권한 오류·generic PR violation을 특정 ruleset PASS로 대체 금지 |
| CP-04 | 실제 Actions actor case는 새 main-only workflow의 제한된 `contents:write` job과 built-in GITHUB_TOKEN 경로로 준비. 정확 repo ID/Main/source/workflow SHA·packet hash·owned refs/verbs를 검증하고 승인 전 dispatch 0. `github.actor`는 dispatch initiator이며 ref-operation actor가 아님. 실제 response/rule-suite actor/application과 exact run/ref/token 경로를 연결하고 없으면 해당 actor identity는 NOT VERIFIED. job 이름/context는 기존 required aggregate를 흉내 내지 않으며 fake green status/check를 만들지 않음 |
| CP-05 | 독립 required-CI 거부는 initial 정책 전 만든 owned control base/head와 실제 owned PR을 사용. base `issue225-control-*`는 현재 PR CI의 main/feat base filter 밖이며 head에 예상 aggregate check가 없는지 exact SHA API로 확인. 유효 PR·허용 squash method·expected HEAD에서 merge를 시도하고 **required_status_checks 또는 정확 required context의 명시 거부** 및 base 불변을 확인. generic direct-push PR 거부는 이 증거가 아님. legacy commit-status pending/0 statuses와 check-runs를 구분하고 pagination을 끝까지 확인 |
| CP-06 | Main/source 조건·strict latest-base·GitHub Actions app15368 pin은 exact effective readback으로 기록. CP05의 missing-check 거부는 wrong-app/stale-head/latest-base 음성 실행을 대신하지 않으며 실행하지 않은 조합은 NOT RUN. 추가 실제 CI/behind 검증이 필요하면 기존 진짜 PR CI를 사용하고 승인된 controlled PR 범위에서 별도 설계; fake aggregate workflow나 Main 정책을 만족시키는 테스트 전용 우회 경로 추가 금지 |
| CP-07 | initial/final payload를 함께 검토·승인: 소유 refs 준비→control prefix 포함 initial 정책→증거 수집→같은 ruleset ID에서 control-prefix include만 제거한 final 정책→정확 delta/effective readback→기록된 exact ref/SHA·owned PR 정리. Main/v* rules·active·no-bypass 불변. 적용·readback·소유 SHA/actor가 불확실하면 inert fixtures/PENDING을 공개하고 정책 disable/delete·우회 추가·기존 ref 삭제로 정리하지 않음 |
| CP-08 | packet/ref/source/actor/verb/hash mismatch, unexpected mutation, auth-vs-policy 오분류, missing required-CI-specific evidence, unsafe initial→final delta, unavailable readback을 focused fake-transport 회귀로 fail closed. 코드/워크플로 검토·독립 QA·required CI 뒤에만 Root가 실제 적용 승인 요청을 준비. Secret/token/header·운영 CAD/DB·OCI payload는 artifact/log 0. mock/local 준비·실제 API readback·실제 denial·관리 Owner 권한·package publisher 권한을 따로 보고 |

**구현 검토 보완 AC (2026-11-06):** 새 CP workflow도 Actions-aware validator로 검사하고 job.env의 미지원 runner context를 지원되는 초기 step 경로 설정으로 바꾼다. branch direct-update의 pull_request와 tag HOLD update rule을 구별하며 미지원 ref-family/verb 조합을 거부한다. prior capability interval은 유효·유한·순서대로이며 denial 이전이어야 하고, 독립 Actions 검증은 정확 completed-success attempt의 실제 시작/종료 구간에 case 시간을 결합한다(자기 실행 preflight의 in-progress와 구별). 같은 source의 다른 run/시간 혼합·나중 capability·비정상 시간·rule-suite list/detail result 불일치를 focused 음성으로 거부한다. 아직 실제 Actions/API/정책 시험 근거가 아니다.

**범위:** 신규 PAT/ACL 강화를 기본 선행 조건으로 추가하지 않고 실제 writer/trigger inventory와 Owner 선택에 따른다. 이 Unit은 Git ref/required-CI 통제 proof 준비이며 GHCR 게시·운영 App/flags·RP 서명·formal release Owner GO를 수행하지 않는다. Root의 draft 코드 보조가 있으면 실제 작성/검토 역할을 TestReport에 기록하고 실행하지 않은 지정 역할을 수행한 것으로 기록하지 않는다.

---

## TP-225-RF-TRANSPORT — 실제 출고 전 raw manifest 승격 알고리즘 준비 (2026-11-06)

Manager 구현 전 최소 code-only Unit이다. RF01–11의 실제 후보 게시/서명/Owner GO와 별도로, 동일 private package 안에서 검증된 후보 digest를 최종3-ref로 복사할 때의 byte 보존·부분 실패 계약을 먼저 구현한다. 새 worktree는 공개된 RP 수정 source `874f1a3`에서 분리하며 RP/CP/LP 또는 운영 자원을 변경하지 않는다. 실제 GHCR/Owner 승인·서명 API 형식은 여기서 입증하지 않는다.

| AC / TC | 최소 구현·검증 기준 |
| --- | --- |
| RT-01 | 신규 `src/tests/oci/` Python helper/module과 집중 시험으로 한정. 기본 CLI는 strict packet/관측 fixture를 읽는 PLAN_ONLY이며 transport/token 생성·HTTP·쓰기 0. import도 I/O 0. 실제 인증/GHCR client·publisher workflow·Owner/environment 승인 구현은 별도 Unit이며 기존 Docker credential/env를 자동 채택하지 않음 |
| RT-02 | transport는 주입 가능한 GET/HEAD/PUT protocol로 격리. 정확 고정 package `ghcr.io/planner77/layoutmanager`, source/workflow/tree·candidate receipt SHA, App/Migrator/CPU3-role과 고유 source/run 후보 ref 및 최종 `0.61.0`, `0.61.0-migrate`, `0.61.0-cpu-worker`만 packet에 결합. missing/duplicate role·cross-role/source·임의 URL/ref/alias/삭제·credential 입력은 거부. packet/boolean/자가 receipt가 Owner 권위를 증명한다고 기록하지 않음 |
| RT-03 | 최종3-ref를 모두 읽고 나서 결정: 전부 명확 absent일 때만 복사 계획; 전부 expected raw digest/source에 정확 일치하면 read-only NO_OP; 일부 존재/다른 digest/불명확 auth·404·network/readback이면 HALT하고 PUT0. typed absence는 adapter가 인증·해당 manifest의 명시적 absence를 확인한 결과여야 하며 generic exception/status를 absence로 바꾸지 않음 |
| RT-04 | 첫 PUT 전 후보3-role 원본 manifest raw byte SHA·media type·size 및 필요한 동일 repository child manifest/blob availability를 모두 재검사. 동일 bytes/Content-Type을 exact 최종 ref에 PUT하며 JSON 재직렬화/manifest 재작성 금지. index이면 실제 linked child manifest의 byte digest·size와 descriptor를 확인. full config/layer byte proof·서명/role/source 검증은 승인된 candidate verifier의 별도 책임이며 transport 결과를 그 전체 출처 증거로 승격하지 않음 |
| RT-05 | PUT intent를 소유 journal에 먼저 기록하고 매 PUT 뒤 tag/digest raw GET으로 검증. 첫 변이 후 또는 요청 전송 뒤 ambiguous timeout/readback 실패는 PARTIAL_RELEASE 또는 UNCERTAIN/HALT로 남기고 모든 후속 PUT 중지. 자동 retry/overwrite/delete/rollback/alias 변경 0. concurrency·다른 writer 배제는 별도 실제 publisher 통제이며 이 알고리즘의 원자성으로 주장하지 않음 |
| RT-06 | fake registry/transport로 all-absent/same-triplet-noop/partial/mismatch, rewritten raw manifest/잘못된 media/size·child linkage/없는 blob, GET·PUT timeout/모호한 결과·후속 readback 실패·journal intent와 후속 mutation0, wrong role/source/refs/packet, default0HTTP를 검증. 실제 사용 전 signed-candidate/Owner GO verifier와 workflow에 연결·독립 QA·required CI 및 별도 Owner 승인 필요. 현재 모든 실행은 local fake이며 실제 GHCR 출고/RR5 완료 아님 |

**소스 검토 보완:** 미래 candidate signer의 예약 path는 `.github/workflows/release-candidate.yml`이며 현재 RP `release-proof.yml` receipt를 실제 candidate로 수용하지 않는다(새 workflow 생성 아님). 각 PUT 직전 target의 typed absence를 재확인하고 마지막 PUT 뒤 최종3-ref 전체 raw digest를 다시 검증한 후에만 COMPLETE를 기록한다. preflight 중 tag 출현·중간 외부 변경은 HALT/PARTIAL이며 overwrite하지 않는다. 이 검사는 atomic CAS/외부 writer 배제를 보증하지 않는다.

---

## TP-225-RP-SAN-CLASSIFIER — pinned signer regex 진단의 최소 수정 (2026-11-06)

Manager는 pinned gh2.103.3 [signerWorkflowSANPattern](https://raw.githubusercontent.com/cli/cli/v2.103.3/pkg/cmd/attestation/verify/policy.go)의 regexp.QuoteMeta 처리와 현재 helper의 literal wrong.yml 검사 불일치를 발견했다. 실제 source가 만드는 escaped wrong-workflow regex의 합성 진단을 주입한 fast RED에서 `RP_NEGATIVE_CAUSE_UNPROVEN_WRONGSIGNERWORKFLOW`를 관측했다. 실제 CLI/Sigstore 실행 결과는 아니다. helper/test만 수정하여 **정확 escaped 예상 regex + 승인된 실제 SAN + 해당 causal identity mismatch**를 검사한다. generic/다른 pattern·actual SAN·infra 실패는 계속 거부하며 nonzero-only 수용 금지. current7 집중 회귀/compile/diff·Manager/독립 QA 후 새 exact-head CI가 필요하고 실제 OIDC는 아직 NOT RUN이다.

---

## TP-225-RP-WORKFLOW-CONTEXT — PR240 pre-job validation 실패 재작업 (2026-11-06)

새 proof workflow의 push validation run `42079592176`은 jobs 0개/0초로 실패했다. 실제 dispatch·Docker/OIDC/서명 실행 실패가 아니다. GitHub 공식 [context availability](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#context-availability)는 job-level env에서 runner context를 허용하지 않지만 초안은 RP private/public 경로에 이를 사용했다. PyYAML/shell 검사와 이전 local QA는 이 semantic defect를 잡지 못했다. 실제 플랫폼 diagnostic과 문서상 결함의 근거를 구별한다.

| AC / TC | 최소 수정·재검증 기준 |
| --- | --- |
| RV-01 | invalid job.env runner 표현을 제거하고 지원되는 step context 또는 초기 RUNNER_TEMP/GITHUB_ENV 경로 설정만 사용. 기존 build/action inputs·private/public/export/cleanup 경로가 동일 절대 runner-temp 위치를 유지하고 source/permission/assertion/45분 PR gate·HOLD/버전 변경 0 |
| RV-02 | Actions-aware validator로 원본 workflow의 해당 위치 오류를 먼저 재현하고 수정 후 같은 검사를 통과. YAML parse를 Actions semantic 검증으로 부르지 않음. 검토한 도구/version/checksum·오류 종류를 기록하고 unrelated 경고를 숨기거나 보안 검사를 낮추지 않음 |
| RV-03 | source/guard·private/public allowlist·partial cleanup 6개 회귀와 경로 초기화/실패 경계를 Manager 및 독립 QA가 확인. 초기화 전 실패 시 소유 자원 생성 0·미설정 경로로 임의 cleanup/업로드 금지. fixed exact HEAD의 플랫폼 validation 및 required CI가 통과하기 전 RP merge/dispatch HOLD. 실제 OIDC는 계속 NOT RUN |

---

## TP-225-RR1-IDENTITY — CI638 containerd identity 재작업 AC (2026-11-06)

Manager 구현 전 최소 수정 범위다. 실제 CI638 Docker step14는 `RR1_PULL_CONFIG_ID_MISMATCH`로 실패했다. CI는 Docker29.4.2/containerd snapshotter이고 로컬은 classic overlay2다. hosted App build 로그의 image ID는 manifest digest이며 config digest는 별도다. 세 비교 피연산자의 정확한 실패 조합은 로그에 없으므로 안전한 진단을 보강하고 실제 graph를 검증한다. prior 로컬 PASS와 hosted FAIL은 모두 보존하며 새 hosted 성공 전 RR1 통합·새 RR2 실행은 HOLD다.

| AC / TC | 수정·검증 기준 |
| --- | --- |
| ID-01 | 기존 `pulled Id == clean-build Id == config digest` seam을 classic config-ID 사례와 관측된 containerd target-ID 사례로 재현하여 원래 식의 containerd 실패를 먼저 확인. 실제 source/version/role/arch 검사와 raw manifest/config/layer byte SHA·size 검증을 유지하고 Docker daemon/store 변경이나 gate/assertion 삭제로 우회 금지 |
| ID-02 | engine image ID와 OCI config digest를 별도 의미/필드로 기록. classic은 실제 config SHA와 Id 일치; containerd는 Descriptor의 허용 mediaType/digest/size와 Id가 검증된 동일 manifest(또는 실제 검증한 index→linux/amd64 child) graph에 정확 결합되어야 함. 무타입 digest OR·미검증 descriptor·임의 label로 출처 인정 금지. config raw SHA 및 source/pulled RootFS diffIDs·OS/arch/role/version/source 연결을 검증 |
| ID-03 | receipt prepare/finish, build receipt 재검증, registry digest pull, runtime create/start/inspect와 cleanup 전체에서 같은 identity 의미를 유지. runtime `container.Image`/manifest descriptor는 실제 엔진이 반환한 의미에 따라 검증된 동일 config/manifest graph에 결합하며 `image inspect Id`와 무조건 같다고 가정하지 않음. cleanup은 정확 ref와 검증된 engine ID/소유 자원만 허용. absence/cleanup의 inspect nonzero는 요청 자원의 명시적 not-found일 때만 부재로 인정하고 daemon/auth/timeout/비정상 출력은 safe error로 실패; focused 회귀로 이 구분을 검증 |
| ID-04 | classic·containerd 허용 사례와 wrong descriptor digest/mediaType/size, unknown engine Id, raw manifest/config hash 변조, RootFS mismatch, cross-role/source/runtime node 혼동을 focused negative로 거부. index는 실제 linkage를 검증하는 경우만 허용하고 자료 부족 시 fail closed. 다중 role·운영 pair validator·기존6개 음성시험을 보존 |
| ID-05 | 실패 진단은 role와3개 비교 digest, Descriptor digest/mediaType·RootFS 일치 boolean 및 engine/store 식별만 출력. config/env/history·layer payload·credential·CAD/DB dump 0. 새 실제 classic registry roundtrip+cleanup·focused regression·독립 QA 후 fixed exact-head hosted containerd roundtrip을 통과해야 통합/의존성 재개를 판정 |
| ID-06 | test-only RR1 helper/집중 회귀/필수 workflow 진단과 관련 문서로 한정. 제품/Schema/버전/flags/HOLD·운영 Docker/기존 이미지·태그 변경 0. RR2 test-consumer가 config-ID 동일 가정을 갖는다는 후속 연결점을 공개하고 RR1 identity 계약 확정 뒤에만 반영. CI638 실패를 삭제하거나 합성 containerd fixture PASS를 실제 hosted PASS로 기록 금지 |

공식 containerd [Moby ImageInspect](https://github.com/moby/moby/blob/master/daemon/containerd/image_inspect.go)는 target descriptor digest를 Id로 반환한다. [Docker containerd store](https://docs.docker.com/engine/storage/containerd)는 classic과 저장소 구분을 설명한다. 실제 runner의 반환값과 schema를 별도 확인하며 현재 master 설명을 runner의 모든 필드/실행값으로 추정하지 않는다.

---

## TP-225-RR5-FORMAL — 실제3-role 출고·rollback·Owner GO의 사전 설계 (2026-11-05)

Manager fallback의 **설계·검토안 준비 범위**다. 현재 `docker-publish.yml`은 HOLD 아래 App/Migrator 두 role만 다루며 CPU Worker publisher·승인 environment가 없다. 아래 기준은 기존 workflow를 즉시 확장하거나 쓰기 권한을 부여하는 승인이 아니다. TP-225-RR5-PROVENANCE의 loopback 서명 성공도 정식 GHCR3-image 출고를 입증하지 않는다. 구현·권한/정책 적용·GHCR 후보 게시·승격·운영 실행은 각각 미실행/승인 대기다.

**최소 순서:** (1) code-only publisher 설계/검증과 정확 권한 변경안을 준비 → (2) Owner가 명시 승인한 경우에만 private GHCR의 고유 후보 namespace에3-image 게시 → (3) 그 실제 digest/source/서명·rollback·정책 readback을 담은 고정 receipt를 검토 → (4) 해당 receipt에 결합된 별도 Owner release GO 뒤에만 version tag 승격. 운영 업그레이드/start는 별도 설치 대상·backup/plan 승인이다. 후보 게시도 외부 쓰기이므로 현재 단계에서 실행하지 않는다.

| AC / TC | 구현·검토·수용 기준 |
| --- | --- |
| RF-01 | 승인 packet은 version, source commit/tree, exact workflow path/SHA와 required CI run,3 role별 manifest/config digest·linux/amd64, 검증된 OIDC signer/source/ref, registry/package ID·visibility, 후보/최종 ref 전체 목록, rollback pair, 정책 payload hash·effective readback, publisher/approver/bypass identity를 포함. 실제 게시 전 manifest가 없으면 `PENDING_REGISTRY`이며 로컬 값을 정식 GHCR 검증값으로 복제 금지 |
| RF-02 | 신규 publisher는 기존 pair workflow와 별도 명시 Unit으로 설계/독립 QA. 승인된 정확 Main source/workflow/tree의 clean archive에서3 role을 빌드하고 RR1–RR3 및 RP 검증을 연결. 과거 proof와 새 빌드의 source/digest가 다르면 새 후보·검증·승인이 필요. 이전 receipt를 새 source에 재사용하거나 승인 이후 다시 빌드해 다른 bytes로 승격 금지 |
| RF-03 | 후보 게시 전 별도 Owner 승인에 package/고유 후보 ref prefix·3 role·source/workflow SHA·허용 publisher identity·실제로 필요한 권한/정책 변경·쓰기 범위·중지/복구 절차를 특정. 승인 후에만 검토된 publisher job/인증 경로로 private GHCR 후보를 게시. 새 PAT/ACL/environment credential provisioning은 RF05의 실제 writer/trigger inventory가 그 필요성을 입증하거나 Owner가 강화안을 선택한 경우에만 별도 준비하며 기본 선행 조건으로 추가하지 않음. payload는 private registry에만 저장하며 public Actions artifact에 OCI archive/layer/config/DB/CAD를 전달하지 않음. 승인이 없으면 credential provisioning/권한 추가/로그인·push·tag 변경 모두 거부 |
| RF-04 | 고유 source+run+role 후보 ref로 게시하고 기존 ref가 있으면 expected digest와 정확히 같은 경우만 검증 후 재사용. GHCR raw manifest/config 및 layer linkage를 재검증하여 실제 digest를 확정하고3 role/source/version/platform·pair 운영 validator를 동시에 통과. GHCR가 manifest bytes를 바꿔 digest가 달라지면 서명/승인 일치를 다시 확보하기 전 HALT. candidate는 release tag/alias가 아니며 `latest`·기존 version/tag/alias 변경 0 |
| RF-05 | 먼저 package private visibility·repo Actions access·실제 non-Owner writer/admin·PAT/app·전체 write workflow의 trigger/ref/event/권한·fork token 설정과 bypass를 inventory하고 미확인은 남김. 현재 `docker-publish.yml`은 main/v* push만 허용하고 workflow_dispatch가 없으므로 dispatch422는 trigger 부재이며 disable/ACL 거부 증거가 아님. Main PR/strict CI·삭제/nonFF와 v* HOLD가 그 실제 old-source push 경로를 차단하는지, 승인 publisher 이외 실제 ordinary writer 경로가 있는지를 effective readback/승인된 bounded proof로 판정. Owner만 writer/admin인 범위에서 향후 Owner가 새 write workflow를 작성할 수 있다는 가정은 새 credential의 필수 사유가 아님. 강화 선택지는 origin repo package Actions access READ cap+기존 publisher 차단+exact Main/Owner-reviewed environment의 별도 scoped registry identity이며, 실제 bypass 증거 또는 Owner 선택 시 정확 ACL/credential·scope·보관/시험 packet을 별도 검토. default token READ만으로 explicit write가 제한됐다고 하거나 broad Owner host PAT를 최소 권한이라고 하지는 않음. 실제 미승인 ordinary writer 우회가 남으면 통제 PASS 금지; Owner/admin의 관리 변경 권한과 일반 workflow 게시 권한을 구별하여 잔여 권한을 공개 |
| RF-06 | Owner release GO는 실제3-role 후보 receipt SHA·digest refs·source/workflow SHA·정책 readback과 rollback packet에 결합. 지정 environment의 실제 reviewer/branch restriction/bypass/self-review 설정 및 승인 actor/time/run을 읽어 확인. 문자열 `ownerApproved=true`, 입력 boolean, 자가 서명 또는 자동 승인으로 대체 금지. environment의 `protected branches only`는 보호 부재 시 통과할 수 있으므로 정확 Main 제한/실제 보호를 별도 확인. reviewer 수나 독립성은 실제 설정·승인 기록대로 보고 |
| RF-07 | 정식 ref 제안은 같은 package의 App `0.61.0`, Migrator `0.61.0-migrate`, Worker `0.61.0-cpu-worker`3개이며 실행 전 Owner가 정확 이름/정책을 확정. 승격 전3개 모두 존재하면 source/digest 전부 동일할 때만 NO-OP, 일부만 존재하거나 하나라도 다르면 HALT. 전부 없을 때만 검증된 후보 manifest를 복사하고3개 raw digest 재검증. GHCR 다중 tag 변경은 원자적이지 않으므로 중간 실패는 `PARTIAL_RELEASE/HALT`로 기록하고 별도 복구 승인 전 자동 overwrite/delete/롤백·반복 승격 금지 |
| RF-08 | 기존 `latest`/migrator alias는 기본 유지하고 새 Worker alias도 기본 생성하지 않음. alias 전환이 필요하면 기존→후보의 정확3-role ref/digest·복구 명령과 중간 불일치 영향을 별도 승인 packet에 포함하고 immutable release set 검증 뒤 수행. 모든 실제 배포 env는 digest 고정이므로 alias 이동을 실행 권위로 삼지 않음. Git v-tag 생성/이동과 #231 HOLD 예외는 별도 정책 변경이며 blanket bypass·과거 tag 변경·전역 HOLD 해제 금지 |
| RF-09 | rollback packet은 실제 검증된 이전 App/Migrator digest/source·schema/설치 manifest·같은 사전 backup의 DB/CAD/Scene/Audit/Job snapshot·RPO 시점/손실 범위를 포함. 새 Worker를 maintenance 전에 명시 중지하고 App writer0→정식 restore를 새 빈 소유 volume에 수행→old digest App 별도 start 승인→HTTP 계정/권한/Current/source/READY readback. old App/new schema 혼용·기존 live volume 덮어쓰기·원본 자동 삭제 금지. RR2의0.60 시험은 현재 운영0.58 설치에 대한 rollback 보증이 아니며 실제 대상 버전/장소가 다르면 해당 baseline의 격리 검증과 대상 승인 필요 |
| RF-10 | 승인 environment·실제 package 쓰기 경계·wrong source/role/digest·missing Worker·partial set·승인 receipt 불일치·stale approval·동시 승격을 자동/음성 시험. concurrency는 package/version별 직렬화하되 외부 writer 배제를 대신하지 않음. 무승인 시험은 local registry/mock gate로 검증하고 실제 GHCR 거부/승인은 별도 승인된 시험에서만 입증. 관리 정책의 control-ref 시험은 initial/final payload를 사전 함께 검토: 명시 소유 ref 생성→control-prefix 포함 initial 정책 적용→거부 입증→같은 ruleset의 control-prefix include만 제거하는 final 정책 적용·정확 delta readback→기록된 exact ref/SHA만 삭제. Main/v* 규칙·active·no-bypass는 유지. final 적용/조회/소유 SHA가 불확실하면 inert fixture를 남겨 PENDING으로 보고하고 policy disable/delete·bypass 추가로 정리하지 않음. 실패를 이유로 기존 HOLD/검사/assertion을 낮추지 않음 |
| RF-11 | 구현·독립 QA·exact-head required CI와 review 뒤 code-only 통합 가능; 외부 쓰기는 정확 변경안에 대한 별도 Owner 승인 후 진행. 각 단계의 계획/실제 API·registry 결과/서명/Owner GO/운영 실행을 구분하여 TestReport에 기록. RR5 완료는 실제 GHCR3-role immutable release+출처 검증+정책 effective readback+해당 release Owner GO가 모두 있을 때만 판정하며, 운영 장소의 upgrade/start GO를 암묵적으로 부여하지 않음 |

**근거:** [GitHub environment protection](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)의 reviewer·branch 제약, [package access/visibility](https://docs.github.com/en/packages/learn-github-packages/configuring-a-packages-access-control-and-visibility)의 별도 package 권한, [workflow permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)의 job 권한을 실제 설정과 구별한다. 이 설계는 검토 가능한 출고 절차이며 현재 보호/게시/승인을 실행했다는 주장이 아니다.

---

## TP-225-RR5-PROVENANCE — GitHub OIDC 서명 출처의 사전 설계 (2026-11-05)

Manager fallback 구현 전 AC다. RR1의 registry byte 검증과 RR2/RR3의 실제 실행을 **실제 GitHub OIDC/Sigstore 서명**에 연결한다. 로컬 키/자가 서명/label을 독립 출처로 승격하지 않는다. 이 Unit은 RR5 중 출처 검증의 일부이며 정식 GHCR3-image 게시·#231 정책 적용·Owner release GO를 대신하지 않는다. 구현·hosted 실행·독립 QA는 아직 NOT RUN이다.

**구조:** 새 proof-only `.github/workflows/release-proof.yml`은 `workflow_dispatch`만 사용한다. 정확 저장소의 `refs/heads/main`에서 입력 source commit과 workflow/source SHA 및 예상 Git tree가 모두 일치할 때만 빌드한다. 기존 RR1 archive→3-role build→소유 registry digest 검증과 RR2/RR3 엔진/업무 proof를 재사용하고 그 실행의 최소 receipt와 각 OCI manifest digest를 서명한다. 공개 저장소에서는 서명 metadata가 공개될 수 있으므로 private GHCR image payload를 artifact로 내보내지 않는다. 현재 Main 보호가 없다는 RR4 관측도 유지하며 Main 실행 자체를 보호 정책의 증명으로 부르지 않는다.

| AC / TC | 구현·검증 기준 |
| --- | --- |
| RP-01 | `workflow_dispatch`, 정확 `planner77/layoutManager`, `github.ref=refs/heads/main`, `source_commit == GITHUB_SHA == GITHUB_WORKFLOW_SHA`, `expected_tree == git rev-parse <source>^{tree}`를 fail-closed 검사. 임의 ref/source checkout·PR/pull_request_target 서명 금지. 입력은 env/구조화 인자로 전달하고 shell 구문에 직접 보간하지 않음 |
| RP-02 | job 권한은 `contents:read`, 기존 private0.60 pair 조회에 필요한 `packages:read`, `id-token:write`, `attestations:write`로 한정. GHCR push/login write·tag/release write·repository policy write·PAT/app credential 사용 0. 새 권한은 proof job에만 주고 기존 required CI 보안·45분 gate·업무 assertion을 낮추지 않음 |
| RP-03 | RR1의 고정 source archive/lockfile/Dockerfile 및 실제3-role manifest/config/layer digest 검증을 재사용. RR2/RR3의 old0.60 설치→승인 upgrade→후보 HTTP/Worker/fresh Viewer→같은 backup restore→old App readback이 동일 hosted run에서 성공해야 최종 proof receipt 서명. private package read 차단/시간 초과/일부 실패는 명시 FAIL/BLOCKED이며 로컬 결과로 대체하지 않음 |
| RP-04 | `actions/attest@v4`의 검토한 immutable SHA를 pin하고 기본 SLSA provenance로 각 role의 실제 registry manifest digest와 정제 receipt digest를 서명. `push-to-registry:false`, `create-storage-record:false`를 명시. subject name은 고유 proof role 이름이며 미게시 GHCR tag/image라고 주장하지 않음. receipt는 source/tree/workflow SHA·role/version/platform·manifest/config digest·실행 판정과 제한만 허용 |
| RP-05 | raw manifest3개/정제 receipt/checksums/Sigstore bundle 및 최소 검증 metadata만 allowlist 경로에서 업로드. OCI archive/layer/config dump·DB·CAD·backup·cookie·setup code·credential·전체 작업 디렉터리 업로드 금지. private old release는 공개 digest/source/role metadata만 기록. 실패 시에도 artifact upload가 이 경계를 넘지 않음 |
| RP-06 | 공식 checksum으로 확인한 GitHub CLI에서 raw manifest bytes와 receipt 각각 `gh attestation verify --repo planner77/layoutManager --signer-workflow planner77/layoutManager/.github/workflows/release-proof.yml --signer-digest <expected workflow SHA> --source-digest <expected source SHA> --source-ref refs/heads/main --deny-self-hosted-runners --format json` 실행. 기대 SHA는 bundle에서 역으로 채택하지 않고 승인된 exact run/source에서 고정. 검증된 인증서의 immutable Source Repository Identifier `1359528829`와 Owner Identifier `45478892`를 승인된 API metadata와 별도 대조; 이름만 검사하는 offline bundle 검증은 rename/name-reuse 보증이 아님. CLI가 해당 필드를 노출하지 않으면 암호 검증된 동일 인증서 extension 또는 repository-ID에 결합된 API 조회를 추가하며 미확인은 명시. workflow가 작성하는 predicate/receipt 값과 CA/OIDC 인증 identity를 구별하고 서명된 subject digest/name·3 role/source/tree/version·전 시험 성공을 별도 검사 |
| RP-07 | 동일 실제 bundle/subject에 wrong source SHA, wrong signer workflow/SHA, wrong source ref, 변조 manifest bytes, 변조 receipt bytes를 적용하여 모두 nonzero 거부. missing/duplicate role·role mapping 변경·다른 run receipt 혼합도 거부. negative 성공은 GitHub/Sigstore 서명 검증 실제 거부와 로컬 schema 검사 거부를 구분. pinned CLI의 해당 case에 맞는 causal signer/source/ref/subject mismatch 진단을 별도 확인하며 nonzero만으로 수용하지 않음. network/TUF/auth/timeout/parser/usage 또는 generic verification failure는 FAIL/PENDING으로 남기고 최종 signed-proof PASS 금지. raw stderr는 private 보관, 공개 결과는 고정 class/exit만 허용 |
| RP-08 | Developer 구현→Manager review→독립 QA·exact HEAD required CI→Root 정상 통합 순서 후 Main exact source에서 dispatch·원격 결과 검증. 현재 전체 목표상 code-only 통합/시험 dispatch가 필요한 후속 작업인 것으로 판단하되 외부 정책 활성화/GHCR 게시/tag 변경/운영 배포는 별도 경계다. 최종 TestReport는 signer workflow/source SHA, run URL, 원본 manifest/receipt digest, CLI/action 버전, 각 음성시험과 공개 범위를 기록. 성공해도 정식 GHCR3-image·관리 정책·Owner GO는 별도 잔여로 유지 |

**공식 근거와 한계:** [actions/attest](https://github.com/actions/attest)의 OIDC·attestation 권한 및 registry/storage-record opt-out, [GitHub CLI verify](https://cli.github.com/manual/gh_attestation_verify)의 signer/source/ref·hosted-runner 제약을 기준으로 한다. [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations)는 서명을 출처·빌드 절차의 연결로 설명하며 소프트웨어 안전성 보증으로 보지 않는다. 공개 metadata와 private image payload를 구별한다. 공식 지원 설명은 실제 성공 기록이 아니다.

---

## TP-225-RR2-EXECUTION — 실제 과거 OCI upgrade/rollback 격리 설계 (2026-11-05)

**선행 수용:** Manager는 RR1의 실제 registry digest roundtrip·6개 음성시험·기본 정리 및 독립 QA를 수용했다. CI archive prepare/finish와 release-contract 4 files/6 tests PASS는 별도 기록이며 새 exact HEAD hosted CI는 아직 미확인이다. RR2–RR5 전체 목표는 계속 진행 중이다.

**중요 발견:** 현행 Compose의 고정 `container_name=cad-layout-viewer-app`, network 이름과 `host_ip=0.0.0.0` 때문에 `--project-name`만으로는 시험이 격리되지 않는다. 기존 실행 중인 **0.58.0 운영 App/네트워크/volume에는 어떤 stop/start/recreate/write도 하지 않는다**. 시험은 새 임시 디렉터리에 `g7-deploy.py`/`g7-upgrade.py`를 **byte 동일하게 복사**하고 두 helper가 상대 위치에서 읽는 Compose만 별도의 test-only namespace clone으로 제공한다. 이는 변경 없는 host 엔진을 실제 Docker로 시험하는 구성 변환이며 shipped Compose 그대로의 안전성을 증명하지 않는다.

| AC / TC | 실행 기준 |
| --- | --- |
| RX-01 | 각 helper 원본/복사 SHA 동일 확인. 사전에 test env로 해석한 Compose와 clone의 구조 diff가 명시된 고유 project/container_name/network.name/127.0.0.1 host binding/독립 port/새 volume.name 및 시험 소유 label만 포함함을 assert. image digest·source·schema·security·command/entrypoint·healthcheck·mount target·depends_on은 보존. runtime env는 실제 해당 old/new release와 소유 origin/volume로 별도 작성하며 Git/GHCR credential 미전달 |
| RX-02 | receipt nonce로 모든 대상 container/network/volume을 추적; 기존 자원·운영 고정 이름·운영 volume·비loopback port 거부. 실행 전후 운영 App ID/Image/start time/running 및 mount identity를 읽기 전용 비교하여 시험이 이를 변경하지 않았음을 확인. 기존 운영 CAD/DB의 hash를 위해 파일을 열거나 private 내용을 수집하지 않음 |
| RX-03 | root가 검증한 실제 GHCR0.60 App/Migrator digest/source/tag 연결 receipt와 RR1 현재3-image receipt 검증. 정식 old image 설치·App startup 후 HTTP setup/Admin/Editor/Site Grant와 DXF upload/Current/source GET. Browser QUEUED·유효 READY Scene은 실제 지원 경로 우선; 시험 fixture 필요 시 명시하고 old 설치 metadata/schema를 SQL로 바꾸지 않음 |
| RX-04 | 업그레이드 전 기존 business/Job/Scene/Current/Audit 전체 행 및 원본/Scene bytes snapshot. 같은 volume에서 기존 host helper 정확 plan→잘못된 승인 거부/불변→정확 execute→실 backupId/registered migration/STOPPED→별도 start 승인. immutable 행은 이후 의도적 인증/Audit/CPU write 전에 비교하여 기대되는 새 기록과 불변 위반을 구별 |
| RX-05 | 현행 host helper는 App/Migrator만 검증·시작한다. Worker는 RR1 triplet/digest 검사를 먼저 통과한 후 명시된 test-owned operator 절차로 기동하고 실제 signed HTTP→CPU OCI→새 Viewer를 검증. maintenance 전 Worker도 명시적으로 중지하며 writer0 검사는 유지. helper가 Worker 자동 orchestration 또는 full3-image release gate를 제공한다고 주장하지 않음 |
| RX-06 | 기존 P1-D 동작 재사용은 검증된 RR2 receipt/고유 nonce·volume·digest ref·기존 Admin/Origin 입력을 받는 시험 전용 helper로 분리한다. 기존 P1-D 소유권 검사 regex/고정 volume 보호를 arbitrary volume 허용으로 완화 금지. 새 Viewer는 원본 GET 없이 기존/신규 Scene readback과 정확 fidelity 경고 확인 |
| RX-07 | 같은 backup의 정식 `restore`를 새 빈 소유 volume로 수행. old0.60 manifest/business/Job/Scene/Audit/원본 snapshot을 **old App 기동 전** 비교. 이후 실제 old digest App을 별도 프로젝트·loopback port에서 기동, 기존 계정 HTTP login·인가·목록/Current/sourceSHA/저장 READY Scene을 확인. 새 인증/Audit 발생은 snapshot 이후 정상 변화로 구별하고 post-backup CPU writes 유실은 예상 복구 시점으로 공개 |
| RX-08 | 실제 등록 이미지/engine/HTTP/Worker/Browser 증거만 PASS. namespace clone 제한·수동 Worker orchestration·loopback unsigned registry와 정식 GHCR provenance 차이를 보고. CI 기존 required45분/보안/업무 assertion을 완화하지 않고 단계별 재사용; 소스 결함 발견 시 증거·최소 제품 수정 필요성을 먼저 Manager에게 보고. 종료 시 receipt 기반으로 시험 소유 자원만 정리 |
| RX-09 | RR1 identity 수정 계약을 수용한 뒤 old-pair 조회·Python preflight·Browser ownership·snapshot/Worker/restore/cleanup의 test-consumer를 classic config-ID와 containerd target descriptor에 맞게 연결. engine ID와 OCI config digest를 혼동하지 않고 실제 고정 registry manifest/index-child/config·platform/source/role에 결합; 기존 pair validator/운영 helper bytes/HEAD guard를 낮추지 않음. 합성 typed 회귀와 실제 실행을 구별 |
| RX-10 | 운영 baseline inspect는 명시 not-found일 때만 ABSENT이며 daemon/auth/timeout은 실패. 테스트 Docker 자식은 정확 receipt-bound CID/name/nonce·volume/image를 추적하고 timeout/오류 시 CLI 종료 뒤 남은 소유 자식까지 안전하게 정리; byte 동일 host helper의 추가 자원도 확인하며 미식별 자원을 임의 종료하지 않음. 성공 정리와 실패 정리를 별도 검증하고 최종 JOURNEY_PASS는 cleanup 확인 뒤에만 출력. 실패 정리 미완료는 FAILED/PENDING이며 성공 marker로 숨기지 않음 |
| RX-11 | 독립 final QA의 old0.60 최초 관리자 UI 실패는 보존된 alert에서 `SETUP_CSRF_DENIED`가 관측됐으나 실제 HTTP status/order/근본 원인은 UNKNOWN으로 구분. 새 소유 namespace의 old install→최초 등록 한 단계에 한정해 기존 GET/POST `/api/g7-runtime/setup`의 status·고정 safe error code·시간/순서와 DOM 단계/alert 유무를 수동적 observer로 수집. POST setup-cookie 유무/개수, header 유무, cookie-header 동일·관측 GET token과 header 동일(일치 GET ordinal)·승인 Origin 동일 boolean은 메모리에서 비교 후 값 없이 기록 가능. 코드/암호/CSRF/cookie 값이나 hash·전체 body/header·DB/CAD dump 금지, 추가 refresh/mutation이나 성공 assertion 완화 금지. 기존 setup-code read-only Docker 자식도 nonce/label/CID/receipt·정확 cleanup에 결합하고 code는 비공개 pipe/test 메모리에만 유지. 별도 bounded fixture는 이후 business/upgrade를 실행하지 않고 소유 cleanup까지 끝내며 전체 JOURNEY_PASS를 출력하지 않음. 관측 근거·최소 재작업을 Manager가 검토하기 전 새 전체 여정 반복·제품/과거 이미지 변경·Unit 수용 금지 |

기본 제품0.61.0/flags OFF/GHCR HOLD와 외부 정책 미적용을 유지한다. 실제 운영 장소 승인·정식 publisher/provenance/Owner release GO는 RR4/RR5에서 계속 추적한다.

---

## TP-225-RELEASE-RECOVERY — 배포·실 OCI 복구·릴리스 통제 입증 (2026-11-05)

Manager 구현 전 요구/설계/AC. 새 사용자 목표는 개발·통합 증거를 넘어 **실제 배포 가능성·복구 가능성·릴리스 통제**를 입증하는 것이다. PR #237 exact HEAD CI #636 SUCCESS 및 Main 통합은 root가 확인했으며 converter fault 검증을 재구현하지 않는다. 아래 전체 잔여 matrix를 추적하고 실행 가능한 Unit을 순서대로 완료한다. 로컬 metadata 검사나 합성 과거 Schema만으로 전체 목표 완료를 선언하지 않는다.

| Gate / Unit | 필요한 실제 증거 | 완료를 대체하지 못하는 증거 |
| --- | --- | --- |
| RR1 — immutable 3-image 배포 | 정확 Git commit/tree로 생성한 App/Migrator/CPU Worker OCI를 소유 registry에 push, 실제 manifest/config/layer digest 연결 확인, digest ref로 pull·실행 및 역할/version/source/linux-amd64 검증 | 로컬 image ID·자가 label만, tag 문자열, registry 쓰기 없는 Docker build |
| RR2 — 실제 이전 OCI 복구 | 기존 게시 GHCR0.60 App/Migrator 원본 pair를 읽기 전용 조회/pull하여 digest 고정. 이 이미지로 생성·사용한 populated 설치→정식0.61 upgrade backup→같은 backup 격리 restore→**기존0.60 digest App 실제 기동과 인증·업무 readback** | 최신 소스로 과거 Schema 재현, 재빌드0.60, DB checksum만, rollback 컨테이너 health만 |
| RR3 — 현재 후보 배포 업무 | RR1의 digest 고정 후보에서 실제 signed HTTP 업로드→Job→독립 CPU OCI→새 인증 Viewer Scene 복원, 기존 Browser Job/READY/Current/원본/Audit 보존, 정확 upgrade/start 승인 거부·허용 | 새로운 빈 설치만, 서비스 함수 호출만, 원본 재파싱 fallback |
| RR4 — 릴리스 통제 | >=0.61 HOLD의 실제 gate 거부, 잘못된 role/source/version/digest/partial set 거부, #231 effective Tag Ruleset·Main 삭제/non-fast-forward/필수 CI 통제·우회 주체/패키지 게시 권한 및 승인 경로의 실제 readback | 저장소 admin:true, 빈 Ruleset을 보호 PASS로 해석, 설정 초안만, 401/403을 권한 없음으로 단정 |
| RR5 — 정식 출고/Owner GO | 승인된 immutable release의 실제 GHCR3-image manifest·source provenance와 rollback pair, 검토된 관리 정책 적용 readback, 릴리스별 Owner GO | loopback registry 성공, synthetic Owner 서명, 로컬 build receipt. 별도 외부 쓰기/운영 승인 전 BLOCKED |

**실행 설계:** RR1→RR2/RR3→RR4의 독립 구현·검증 단계를 진행한다. RR5와 외부 관리 권한을 요하는 항목은 완성된 후보/정확 변경안/실측 차이를 준비한 다음 필요한 권한·승인을 특정한다. 시험 registry는 127.0.0.1에만 노출한 고유 Docker 자원이고 운영 registry·GHCR/기존 tags에는 쓰지 않는다. registry 자체도 image digest/소유 receipt를 기록한다. 현행 제품/Schema/버전·기능 기본값·출고 HOLD는 변경하지 않는다. clean commit/tree 빌드와 Dockerfile/lockfile·빌드 명령·결과 manifest의 추적 receipt를 남기되 자가 receipt를 독립 서명 attestation이라 부르지 않는다. 필요 시 원격 provenance는 별도 검증한다.

| AC / TC | 구현·수용 기준 |
| --- | --- |
| RR-01 | 새 고유 registry/container/network/volume/port 이름과 소유 receipt, 기존 자원 거부, loopback 노출, 운영 경로/credential 미전달, 실패 포함 정확 자원 cleanup. 최소 image metadata/공개 digest만 기록하고 실제 CAD/DB/인증정보 artifact 업로드 0 |
| RR-02 | 소스 commit/tree와 version0.61.0를 빌드 전에 고정; 임의 label만으로 출처 인정 금지. 3 role별 실제 registry manifest raw bytes SHA256==요청 digest, config digest 및 필요시 index→linux/amd64 child linkage, pulled image/config ID·실제 실행 Image ID가 연결됨. 유일한 공통 source/version, 올바른 role·arch, 서로 다른 image를 확인 |
| RR-03 | role swap/source mismatch/version mismatch/missing Worker 또는 tampered manifest/digest는 배포 전 거부. 운영 pair validator `g7-upgrade.py.inspect_pair`와 별도 후보3-image 증거 검사를 재사용/보완하며 더 약한 중복 validator로 대체 금지 |
| RR-04 | 기존 GHCR0.60 App/Migrator의 실제 manifest·source·role·arch·동일 source 및 tag/commit 근거를 읽기 전용 수집하고 digest로 pull. 불가하면 정확 endpoint/상태/부족 증거를 BLOCKED로 기록하고 가능한 RR1/RR3/RR4는 계속한다. 재빌드를 기존 게시 artifact로 표기 금지 |
| RR-05 | 실제0.60 digest pair와 소유 빈 volume에서 정식 설치, 실제 Editor/Grant/원본/Current 및 유효 Browser READY·QUEUED Job을 준비. 인증·업무 HTTP로 가동 확인 후 snapshot 기록; fixture로 부족한 행을 준비한 경우 그 범위를 명시하고 SQL로 과거 설치 identity를 위조하지 않음 |
| RR-06 | `g7-deploy.py`의 status/plan→정확 approve-plan execute→STOPPED→별도 start plan/승인을 사용. 기존 `g7-upgrade.py`/정식 engine의 writer0/backupId/verifyRecoverySet/migration 적용 및 구 Browser Job·Scene/Current/Version/Audit·원본 hash 보존. 잘못된 plan/실행 중 writer/identity mismatch는 불변 상태로 거부 |
| RR-07 | 업그레이드된 실제 후보 digest App/Worker에서 기존 P1-D signed Origin/CSRF HTTP→Queue→OCI→새 로그인 Viewer 검증 재사용. 원본 GET fallback 0·정확 부분 fidelity 경고·새 CPU Job READY readback·이전 READY immutable, retry/권한음성 경계 유지. 시험에만 flags를 opt-in하며 운영 기본 OFF |
| RR-08 | upgrade가 만든 동일 backup을 `g7-upgrade.py restore --backup ... --restore-volume <새 빈 소유 volume>`로 복원; live upgraded source readonly/불변. 복원된 **기존0.60 manifest와 실제0.60 digest pair**로 별도 프로젝트·포트 App start, 로그인/권한·기존 Current/원본 SHA·READY scene readback·Job/Audit snapshot·FK검증. backup 이후 CPU writes가 복구본에서 사라지는 시점과 손실 범위를 명시. old App/new Schema 혼용은 허용하지 않음 |
| RR-09 | 기존 release HOLD script 및 required workflow 경로의 유효/잘못된 tag/source·partial image set 거부를 실제 실행 검증. #231 repo+inherited effective rulesets, Main 삭제/non-fast-forward/필수 CI source-ref 통제, bypass actors, environment approval/workflow/package 쓰기 권한은 읽기 전용 확인; default workflow READ가 과거 workflow의 explicit packages:write를 제한한다는 가정 금지; 읽기 불가와 보호 부재를 구분. 외부 정책 쓰기 전 적용할 정확 ruleset/권한 변경안과 rollback/영향을 검토 가능하게 준비 |
| RR-10 | Typecheck/Lint/관련 자동 시험/Build와 실제 OCI registry·배포·복구를 독립 QA가 검증. source/source-tree/manifest/실행 시점·시험 환경을 구분해 TestReport에 기록; 미실행/차단/실패를 보존. exact HEAD 필수 CI와 로컬 결과 구분. 결과가 부족한 gate는 계속 OPEN/BLOCKED이며 전체 GO를 조기 선언하지 않음 |

**명확한 경계:** 운영 DB/CAD/Volume/.env, GHCR push/tag promotion, 외부 security policy 활성화는 이 시험의 자동 부수효과가 아니다. 제품0.61.0, Scene flags OFF, >=0.61 GHCR HOLD 및 #225/#218/#231 OPEN은 릴리스별 별도 수용 전 유지한다. 새 목표는 증거 확보의 지속 작업을 승인하지만 source 시험 성공을 운영자 GO로 변환하지 않는다. Manager→Developer→Manager review→독립 QA→root 게시 순서를 적용한다.

---

## TP-225-CONVERTER-FAULT — 실제 converter 중단·cgroup OOM 폐기 시험 (2026-11-05)

Manager 구현 전 요구/설계/AC. 사용자 요청은 #225 잔여 GO-PILOT 검증의 **독립 PR**이며 병합·운영 배포/활성화 승인이 아니다. #236 populated upgrade/restore는 완료 증거로 재사용하고 반복 구현하지 않는다. 이번 최소 Unit은 converter 실제 실행 도중 장애와 durable recovery를 검증하며, 정식 3-image 출고 및 #231 관리 권한은 읽기 전용 확인 범위다.

**설계:** 기존 OCI proof의 소유 disposable G7 DB/CAD fixture·단일 실제 Worker·정식 recovery/retry 경로를 재사용한다. 새 test-only preload/inspector/helper로 `parseCpuLineOnlyDxf` 내부에서 실제 LINE 처리 이후 call frame/실행 위치를 검증한 뒤 장애를 주입한다. `DXF_PARSE` DB stage 또는 claim marker만으로 converter 실행을 주장하지 않는다. 제품 소스·패키지·Dockerfile·운영 설정 변경 없이 시험 mount만 사용한다. Inspector는 프로세스 내부 또는 소유 컨테이너 내부 전용이며 host port/network 공개 금지. 위치 변화/동기화 실패는 fail-closed, bounded timeout·정확 CID cleanup 필수다.

| AC / TC | 수용 기준 |
| --- | --- |
| CF-01 | 고유 폐기 volume과 정확 source revision의 로컬 OCI를 사용. UID10001/network none/read-only/cap-drop/no-new-privileges/CPU1/RAM768MiB/PIDs64 보존. 기존 volume 재사용·운영 .env/DB/CAD 접근 0 |
| CF-02 | 새 CPU Job의 실제 converter call frame와 적어도 한 LINE 처리 증거를 먼저 확보. 같은 소유 CID를 host SIGKILL하고 wait/inspect exit137, OOMKilled=false, durable RUNNING attempt1 확인. claim-wait 결과를 대체 증거로 사용 금지 |
| CF-03 | 별도 새 Job에서 동일 converter 진입 증거 후 test-only 메모리 압박으로 실제 cgroup OOM 유발. exit137 **및 OOMKilled=true** 필수; 단순 V8 heap abort/timeout/host kill은 OOM PASS 아님. 메모리 할당은 해당 제한 컨테이너에 한정·유한 시간으로 제어. 이는 **변환 도중 주입한 cgroup OOM**이며 자연 발생 parser memory exhaustion/정상 도면 용량 증거가 아님을 명시 |
| CF-04 | 두 장애 각각 Job RUNNING/attempt1·기존 READY pointer/Asset/Audit·원본 SHA 불변, 부분 READY 0. 테스트 소유 timestamp만 가속하는 기존 stale→RETRY_WAIT→due→새 정상 Worker attempt2 READY 경로. fresh SceneRepository readback·한 번 게시·추가 tick IDLE 확인 |
| CF-05 | 기존 READY/Current/source 및 이전 성공 fixture 불변, 위 장애 후 정상 Worker 복구. 실패 시 safe stage/code만 출력하고 secret/원본/세션 dump 0. 모든 소유 CID/volume cleanup 확인 |
| CF-06 | 로컬 App/Migrator/Worker의 정확 source·role·image ID를 검증하고 registry manifest digest/provenance/과거 호환 rollback과 구분. 기존 release HOLD를 풀거나 GHCR/tag 쓰기 금지. 실제 registry 증거가 없으면 정식 3-image gate BLOCKED 유지 |
| CF-07 | #231 Ruleset/권한/환경/GHCR의 읽기 전용 API 결과는 endpoint·HTTP 상태·시각·확인 범위만 기록. 401/403/미지원은 NOT VERIFIED이며 설정 부재나 안전 PASS로 해석 금지 |
| CF-08 | Typecheck/Lint/관련 자동 시험/Build·실 OCI rehearsal 및 기존 required PR CI 연결. 정확 HEAD 새 PR CI 상태와 로컬 증거를 분리; 미실행 PASS 금지. 제품0.61.0/Scene 두 flag OFF/>=0.61 GHCR HOLD/#225·#218·#231 OPEN/GO-PILOT BLOCKED 유지. 독립 PR 생성 후 병합·배포 없음 |

**역할:** Manager 요구/설계·Developer 구현·Manager 검토 후 QA 독립 검증 순서. 사용자 제공 이전 5.6 Developer/QA는 사용 가능한 모델 목록에 없어 현재 저장소 역할 매핑의 gpt-6-sol/gpt-6-luna로 대행하고 실제 역할·검증 근거를 TestReport에 기록한다. 새 시험이 소스의 취약점이나 필수 제품 수정을 드러내면 범위를 숨겨 넓히지 말고 Manager에게 보고한다. 실제 자연 OOM, 정식 registry 3-image/과거 OCI rollback, 현장 Owner 수용은 이 합성 시험으로 완료되지 않는다.

---

## PR236-GI — GO-INTEGRATE 사후 수용 기준 (2026-11-05)

사용자는 이번 PR #236의 CI 검증·병합을 승인해 아래 UR-07의 원래 `CI 시작까지만` 경계를 **이 통합에 한해** 확장했다. 아래 UR-01–07은 작성 당시 계획으로 보존한다. 실제 판정은 [TestReport](TestReport.md)의 PR236-GI 결과를 따른다.

| AC | 확인 기준 |
| --- | --- |
| GI-01 | 정확 PR HEAD와 CI #634/run 42005042169의 완료 SUCCESS, 적용 Job 8개 SUCCESS 및 범위 외 A2 SKIPPED를 구분 |
| GI-02 | review/미해결 thread 0, conflict 없음, Main behind 0에서 병합 준비 |
| GI-03 | 1 test + 8 Markdown 변경, secret/runtime 자료 위반 0, diff check PASS |
| GI-04 | Draft 해제 후 예상 HEAD에서 squash merge, Main parent 및 source tree 일치 |
| GI-05 | Main CI #156이 정확 merge SHA에서 SUCCESS, release scope의 >=0.61 GHCR HOLD와 build/push skip 확인 |
| GI-06 | 과거 NOT VERIFIED·FAIL 기록과 0.61.0/flags OFF/GHCR HOLD/GO-PILOT BLOCKED/#225·#218·#231 OPEN 보존; 실제 현장·출고 검증은 별도 |

---

## TP-225-UPGRADE-RECOVERY — populated 0.60→0.61 disposable rehearsal

설계·AC 기록: 2026-11-05, 구현 전 Manager 작성. 아래는 계획이며 실제 로컬 실행·독립 QA 및 새 exact HEAD CI 상태는 [TestReport](TestReport.md)의 최신 TP-225-UPGRADE-RECOVERY 기록을 따른다.

**선택 근거:** 기존 `g7-greenfield-upgrade.test.ts`의 0.60→0.61 시험은 Job 행이 0이고, `scene-cpu-worker-real-g7.test.ts`/OCI proof는 새 0.61 설치에서 시작한다. 이번 최소 Unit은 **기존 Browser Job/유효 READY Scene을 보유한 0.60 DB → 정확 plan 승인 upgrade/백업 → 새 CPU Job 처리 → 같은 backup의 격리 restore** 사이 데이터 보존 공백을 검증한다. 이전 0.56 upgrade 시험의 임의 Scene bytes를 유효 READY readback 증거로 재사용하지 않는다.

**구현 경계:** `src/tests/integration/`에 집중한 자동 시험과 필요한 test-only fixture/helper. 기존 정식 `planGreenfieldUpgrade`, `applyGreenfieldUpgrade`, `verifyRecoverySet`, `restoreGreenfieldUpgrade`, detached Node `scene-cpu-worker.ts --once`, `SceneRepository`를 사용한다. 운영 코드·DDL/registry·package version·Docker/GHCR/CI Gate 변경은 필요하지 않다. 실제 제품 결함이 발견되면 Manager에게 근거와 최소 수정 범위를 먼저 보고한다. 생성한 고유 임시 root 외 접근/정리 금지, 모든 DB/Storage handle과 자식을 종료한 뒤 정리한다.

| AC / TC | 수용 기준 | 증거 제한 |
| --- | --- | --- |
| UR-01 | 기존 등록된 0.60 baseline/schema/checksum과 installation manifest에 맞는 폐기 fixture. 실제 합성 LINE 원본, 서로 구별되는 Browser QUEUED 및 READY Job, 유효 Browser Scene manifest/DTO/blob/CurrentScene, Site Actor/Grant 및 감사행을 준비하고 baseline 검증을 통과 | 현재 설치에서 테스트 소유 index 제거/정식 과거 metadata 구성은 허용하되 실제 과거 OCI 설치로 주장하지 않음 |
| UR-02 | plan은 정확 0.60→0.61 MIGRATION. 승인 없음/틀린 plan 거절 후 installation, Job/Scene/business rows, 원본/Scene bytes 불변. 정확 planId+기존 maintenance 계약으로만 upgrade 성공 | 테스트의 maintenance/pair ACK는 운영자 승인·실 OCI digest 검사 증거가 아님 |
| UR-03 | upgrade 후 CPU index/정식 migration history/FK 정합성과 Browser Job의 모든 필드(Builder/status/attempt/stage/timestamp), Current/SceneAsset/Audit·Version/Source bytes가 동일. backupId와 verifyRecoverySet을 검증 | SQL count=0만으로 보존을 판정하지 않음; 이전 Browser Job을 CPU Builder로 재작성 금지 |
| UR-04 | upgraded DB에서만 별도 신규 Version/CPU Job을 기존 enqueue 경로로 생성, 실제 G7 Actor/Site 검사를 수행하는 새 Node CLI가 PUBLISHED. 새 DB/Storage handle의 SceneRepository가 READY manifest/DTO/blob readback; 두 번째 CLI IDLE/추가 게시0 | 기존 Browser QUEUED는 계속 그대로이며 READY asset/digest/pointer/audit 불변. Node process 증거이며 OCI/HTTP/Viewer 증거 아님 |
| UR-05 | upgrade가 만든 동일 backup을 새 빈 DB/CAD 디렉터리로 restore. sourceVersion0.60/schema/index부재/원래 manifest·Job 전체 행·Current/Scene/Audit/business snapshot/원본 및 Scene bytes 동일; 기존 유효 READY를 fresh readback. 업그레이드 이후 CPU Job/Asset은 restored snapshot에 없음 | live upgraded DB/CAD는 restore 전후 불변. 실제 이전 OCI rollback/start는 미검증으로 유지 |
| UR-06 | 별도 disposable case에서 손상 recovery set 또는 nonempty restore target 거절, 대상 sentinel과 live DB/CAD 불변 | 기존 engine 거절을 우회하거나 복구를 live 경로에 수행하지 않음 |
| UR-07 | Type Check/Lint/Build/관련 upgrade·Worker·Scene regression 및 전체 필수 로컬 검사, QA 독립 검증/문서화 후 Manager 수용. Root commit/push/새 Draft PR CI 시작 | 새 exact HEAD CI는 시작까지만, 모니터링/성공 선언/병합하지 않음 |

**후속으로 남기는 fault 증거:** `runOneCpuSceneJob`의 `DXF_PARSE` DB stage는 실제 `buildCpuLineCandidate` 호출 직전 기록되므로 stage 관측만으로 변환 내부 KILL/OOM을 입증하지 못한다. 기존 claim-wait SIGKILL+테스트 DB 시각 가속은 그 제한을 유지한다. 이번 Unit에서 제품 sleep/fault injection 훅이나 인위 메모리 폭증을 넣지 않으며 mid-conversion KILL/OOM은 **NOT RUN / GO-PILOT 잔여**로 둔다.

**고정 Gate:** 제품 `SCENE_AUTO_BUILD_ENABLED=OFF`, `SCENE_CPU_WORKER_ENABLED=OFF`; 테스트 자식 env 안에서만 기존 signed G7·Worker 조건 설정. #225/#218/#231 OPEN, #229 >=0.61 GHCR HOLD, GO-PILOT BLOCKED. 운영 `.env`/DB/CAD/Volume/이미지/태그/배포 무변경. 이 시험은 source-level upgrade/recovery rehearsal이며 현장 승인 upgrade/restore, 3-image provenance/digest/rollback 또는 Tag Ruleset 완료를 뜻하지 않는다.

---

## #225 / PR #235 — 누적 CI 실패·코드 교차 점검 및 제출 전 검증 (2026-11-05)

**요구/설계:** NFR-218-L01과 [Issue218LeanPolicy](Issue218LeanPolicy.md)의 변경분 검증 원칙을 적용한다. #624 인증 완료 경합 가설, #625 CPU storedSceneScope 계약 결함, #626 올바른 부분 표시 경고와 시험 기대 불일치를 별도 실패로 유지한다. 최신 #631/run 41973555282의 `scene-http-oci-viewer.spec.ts:237` nested DTO type 구문 오류는 정적 검사와 Playwright discovery를 함께 막는 독립 회귀다. 중첩 inline 타입을 기존 DTO 계약 또는 명시적 이름의 읽기 쉬운 타입으로 정리하되, 실제 payload/sourceIndex/LINE geometry 검사는 보존한다. 누적 Run/HEAD/Job의 관측과 원인 추정은 [FailureLedger](FailureLedger.md)에서 분리한다.

| AC/TC | 제출 전 수용 기준 | 증거 경계 |
| --- | --- | --- |
| PR235-C01 | 전체 PR source 변경과 누적 CI 실패를 대조해 각 실패의 수정·미검증 후속을 확인 | 역사적 실패를 PASS로 바꾸지 않음; 취소/미실행도 별도 기록 |
| PR235-C02 | Type Check, Lint, Build, 관련 CPU/Viewer 단위 회귀 및 P1-D Playwright `--list` 성공 | discovery는 실제 E2E 성공을 뜻하지 않음 |
| PR235-C03 | 가능하면 동일 required Docker P1-D harness를 로컬 폐기형 볼륨/이미지에서 실행해 초기 Admin→signed upload→OCI→fresh Viewer/reload→revoke/SHA/CIRCLE/READY 보전까지 확인 | 환경 제약/실패는 정확히 기록, 로컬 PASS를 exact HEAD CI PASS로 대체하지 않음 |
| PR235-C04 | 초기 변경 완료/세션200, allowlisted CPU Builder와 Version/SHA fail-closed, v2 INDEX_ABSENT·LINE 좌표, 정확한 부분 표시 경고·원본 GET0·reload, 세 음성 경로와 기존 READY 불변 유지 | assert 삭제·skip·timeout/권한/자원/required gate 완화 금지 |
| PR235-C05 | Developer 결과를 QA가 검증·문서화하고 Manager가 수정 범위 수용 여부 판단, root가 commit/push 후 새 PR CI 시작 | 사용자 요청으로 새 CI 모니터링하지 않음; 새 exact HEAD 결과는 NOT VERIFIED로 인계, GO-INTEGRATE 보류 |
| PR235-C06 | 로컬 `TC-Z196-RESET-HISTORY`의 15초 timeout은 별도 실패로 보존하고, 계측으로 fixture seed 병목이 확인되면 201 Zone/Geometry 쌍의 준비만 단일 transaction으로 묶어 재검증 | 202개 mapping·201 tombstone MAPPED·live revision3 UNMAPPED·SOURCE_ONLY/ALL 양쪽 assertion과 원래 timeout 유지. 제품 reset 코드·CI Gate 변경 금지 |

**불변:** 제품 두 Scene flags OFF, #225/#218/#231 OPEN, >=0.61 GHCR HOLD, GO-PILOT BLOCKED. 운영 DB/CAD/Volume/.env/기존 이미지·태그는 변경하지 않는다. 새 기능·Schema·제품 버전 변경은 이번 시험 회귀 수정 범위에 포함하지 않는다.

---

## #225/P1-D CI #624→#626 전구간 회귀 보강 계획 (2026-11-05)

- **실제 실패 순서:** #624 Admin initial-change 완료 동기화; #625 새 Viewer CPU Builder `storedSceneScope` 검증 호환; #626 CPU LINE persisted READY Scene 복원 후 의도된 `도면 일부 표시 완료`가 E2E `도면 표시 완료` 기대와 불일치. 전체 실패 단계와 증거 범위는 [FailureLedger](FailureLedger.md) 최신 표 참조. 이전 실패를 PASS로 변경하지 않는다.
- **양성/정확한 제한 경고:** 독립 OCI 게시 후 HTTP Scene Status/manifest 검증, `CUSTOM_DTO v2` Blob digest, `asset.objects`, 실제 `Line` object·position `[0,0,0,15,20,0]`를 검증한다. `viewerData.sourceIndex={state:'UNAVAILABLE',reason:'INDEX_ABSENT'}` 상태를 명시한 뒤 **새 인증 Chromium**의 `저장된 Scene Asset 복원`, three-dxf-viewer Renderer/캔버스 및 **`도면 일부 표시 완료`**의 정밀 선택 한계 경고를 요구한다. reload 후 동일 경고·실제 Scene fetch·DXF original GET 0을 함께 요구한다. 이것은 2D LINE 형상 READY와 원본 정밀 mapping 미지원의 공존이지 렌더 실패를 허용하는 느슨한 assertion이 아니다.
- **단위 양·음성:** 실제 CPU Candidate의 `CUSTOM_DTO v2`/source index absent reason 및 `storedSceneFidelityProfile={render:'FULL_V2',sourceIndex:'UNAVAILABLE',action:'REBUILD_REQUIRED'}`, `restoreSourceScene` 실제 정점 좌표를 재현. CPU Builder allowlist strict Version/SHA 및 unknown Builder 검증은 #625부터 유지.
- **음성 후속 필수:** Origin·CSRF 403, Site Grant revoke→무게시 FAILED, Source SHA tamper→무게시 FAILED, unsupported CIRCLE→무게시 FAILED, 매 단계 기존 READY immutable asset/원본 보존·끝 Worker IDLE. #626은 status assertion에서 멈췄으므로 이 후속이 검증됐다고 주장하지 않는다. 새로운 정확 HEAD 필수 CI 성공 전 **NOT VERIFIED**. GO-PILOT과 GHCR 출고 별도 승인, 모든 기준/timeout/권한/자원 Gate 유지.

---

## #225 / PR #235 — CI #625 CPU Builder Scene load regression (2026-11-05)

- Keep all P1-D requirements: actual signed Editor multipart upload, Origin+CSRF failures, Version/CPU Job QUEUED, separate constrained Worker OCI PUBLISHED, immutable READY/Audit/bytes and new authenticated Viewer without original DXF GET, page reload, Site revoke/SourceSHA tamper/CIRCLE rejection and prior READY preservation.
- On the *read path only*, test approved CPU Builder `node-cpu-line@1.0.0+cad-scene-1` as well as historical Browser Builder. Use `storedSceneScope(requestedVersionId,trustedSourceSha,manifest.scope)` then strict Manifest and DTO integrity; demonstrate CPU LINE candidate `ViewerManager.getLoadStrategy()===READY_SCENE`, adapter `loadScene`, original DXF GET=0.
- Check unapproved Builder, wrong Version, forged SourceSHA and wrong caller expected SourceSHA all fail-closed *before Blob GET*, retaining existing Browser tests and no automatic original DXF fallback.
- CI #625 is failure evidence only; corrected exact HEAD must pass all required CI before GO-INTEGRATE claim. Product Scene flags OFF, GHCR>=0.61 HOLD, GO-PILOT BLOCKED unchanged.

---

## #225 / PR #235 — CI #624에 따른 인증 전환 E2E 계획 보강 (2026-11-05)

- 최초 Admin UI 생성 후 `auth/initial-change` 성공 문구를 실제로 관측하기 전에는 리다이렉트·재로그인을 시작하지 않는다. 이전 페이지의 POST가 비동기 실행 중인 상태에서 탐색하면 요청 완료를 보장할 수 없다.
- Admin/Editor/새 Viewer 브라우저의 로그인은 각각 POST `/api/g7-runtime/auth/login` 200 → 신규 signed `/api/g7-runtime/auth/session` 200 → `현재 세션` heading 순서로 확인한다. 실패 관측은 코드·HTTP 상태로 제한하고 쿠키·CSRF·패스워드·response body/trace를 원장에 기록하지 않는다.
- #624는 이 기준을 충족하지 못해 **P1-D 연속 통합 시험 FAIL**, 앞 단계의 독립 OCI proof 성공을 전체 HTTP→OCI→Viewer PASS로 승격하지 않는다. 수정 HEAD에서 기존 양성·음성, 필수 gate를 전부 다시 실행한다.

---
## #225/P1-D 실제 HTTP→OCI CPU Worker→새 인증 Viewer 단일 E2E 시험 계획 (2026-11-05)

**환경:** GitHub PR에만 허용되는 `src/tests/oci/scene-p1d-journey.sh`가 실제 HEAD label이 일치한 로컬 App/Migrator/Worker OCI와 새로운 `layoutmanager-ci-p1d-<run>-<attempt>` Volume 생성. App loopback 포트·Worker UID10001/network none/RO root/caps drop/CPU1·RAM768MiB/PID64. 테스트 종료 시 만든 정확 CID+Volume만 제거. App/Worker 플래그 true는 테스트 컨테이너 내부 한정, 제품 소스 기본 OFF.

1. **G7 실제 인증:** 최초 Admin UI·설정 코드·초기 암호 변경→Admin 로그인→Master 계층 생성/Site grant→Editor 발급/Role+Site·최초 암호 교체→Editor UI 로그인.
2. **Origin/CSRF 차단:** 위 Editor의 위조 Origin·CSRF multipart POST는 403, 정상 `POST /api/cad-files`의 2D LINE DXF는 201/영속 Version+QUEUED/sha256 및 CAD_UPLOADED Audit.
3. **서버/Worker:** 별도 OCI `scene-cpu-worker.ts --once` 결과 PUBLISHED, server signed batch/Scene READY, CurrentScene Revision0/immutable Asset1/Audit1, CPU manifest DTO v2 digest·SourceSHA 일치.
4. **신규 로그인 Viewer:** 원 Editor와 서로 다른 세션 토큰을 보유한 새 Chromium Editor 컨텍스트에서 원본 `GET /api/cad-files/[id]/content`를 강제 abort하고 `저장된 Scene Asset 복원`, 렌더 캔버스, `도면 표시 완료`, 새로고침 후 원본 GET=0을 검사.
5. **음성·보전:** 새 queued Job을 업로드 후 Editor Site revoke→SCENE_AUTH_REVOKED/포인터 0; 재grant 후 test-owned 원본 같은 길이 변조→SCENE_SOURCE_DIGEST_MISMATCH/포인터0; CIRCLE unsupported→SCENE_CONVERTER_UNAVAILABLE/포인터0; 매 단계 기존 정상 READY assetId/digest/Audit·source 불변/Worker 최종 IDLE. 현재 미지원 입력을 silent PARTIAL READY로 처리 금지.

**Evidence:** 신규 CI HEAD 실행 전 NOT VERIFIED. 기존 #234 CI #622 PASS는 실행 환경과 격리 테스트까지의 증거이며 본 새 App HTTP→OCI→Viewer 통합증거를 대체하지 않는다. 실제 현장 DXF, 변환 중 OOM, 정식 G7 upgrade/backups, 3-image release/tag Ruleset은 GO-PILOT/Release 잔여다.

---

## #225 / PR #234 — OCI Kill 검증 보완·실패 재현 요구 (2026-11-05)

- CI #614에서 최초 READY·권한/SHA 거부와 `prepare-crash`까지 통과했지만 `claim-kill` exit1(137 예상)로 실패. 기존 STDERR/STDOUT 전체 숨김으로 원인 판별 불가. 실패를 프로덕션 Worker 오작동 또는 SIGKILL PASS로 추정하지 않는다.
- 새 방식은 테스트 이미지 `claim-wait`가 실제 `SceneBuildJob`를 원자 선점한 뒤 `/data/ci-scene-oci-claimed.marker`(테스트 전용, 0600)를 기록하고 대기. 다른 **별도 OCI**에서 마커+DB `RUNNING, attempt=1, CurrentScene 없음`을 입증한 후 호스트가 동일 CID에 `docker kill --signal=KILL`. `docker wait`와 `docker inspect State.ExitCode` 양쪽 137, 재조회 DB RUNNING 입증을 모두 필수로 한다.
- 그 후 기존 test-owned DB의 `startedAt`만 210s 과거, 새로운 별도 Worker가 `RETRY_WAIT`; test-owned `dueAt`만 과거로 가속해 새 Worker로 `READY/attempt2` 저장 및 기존 READY·Audit·Asset 불변 확인. isolated SQLite 백업+CAD 복원·readback까지 반드시 재실행. CI 증거 없으면 **NOT VERIFIED**.
- 오직 이번 PR이 만든 Docker CID/volume에만 kill/삭제를 적용하며 CI fail closed. 필수 Docker Job/기본 보안 한도 및 제품 Scene OFF/0.61+ GHCR HOLD/GO-PILOT BLOCKED 변경 금지.

---

## #225 실제 OCI Worker 폐기형 통합 시험 (2026-11-05, 신규 PR)

- **컨테이너 기본 실행기 검증:** 단순 `node --once` 뿐 아니라 실제 Dockerfile `ENTRYPOINT sh scripts/scene-cpu-worker-loop.sh`를 사용하여 READY까지 bounded 60초 조회, 컨테이너 stop/start 후 기존 READY가 그대로 유지되고 중복 게시가 없음을 재확인한다. 재시작 후 동일 test-owned 볼륨만 재사용하고 제품 Compose 서비스·운영 볼륨은 만지지 않는다.

- **입력·격리:** GitHub Actions Docker job에서 로컬로 빌드한 `cad-layout-viewer:ci-migrate` 및 `cad-layout-viewer:ci-cpu-worker`만 사용. CI run/attempt당 고유 `layoutmanager-ci-oci-*` 볼륨(없음을 확인하고 생성), 다른 기존 볼륨·제품 `.env`·GHCR·실 원본에 접근 금지. 테스트가 만든 정확 볼륨만 종료 시 삭제.
- **실제 단일 OCI:** 임시 G7 0.61 Greenfield 신규 설치→승인 synthetic Actor/Site/Version/SourceSHA Job → worker image `node --import tsx ... --once` 실행, READY·SceneAsset+CurrentScene·Audit·원본 SHA·Blob readback, 두 번째 worker IDLE/중복자산 0.
- **격리 판정:** Docker inspect의 USER10001, nonprivileged, network none, read-only rootfs, cap DROP ALL, no-new-privileges, cgroup CPU1/mem768m/pids64, tmpfs 및 bounded one-job worker 시작/종료 확인. 이 정책을 옵션 없이 실행하는 다른 컨테이너는 시험 대상이 아니다.
- **음성·복구:** Site 권한 삭제 후 새 Job 게시 거부/기존 READY 유지, 파일 같은 길이 원본 SHA 변조 후 게시 거부, 새 Job을 선점한 별도 프로세스 SIGKILL 후 status RUNNING→(소유 DB 시각 가속) RETRY_WAIT→READY attempt 2 및 중복 Asset 0. 합성 DB와 CAD Blob을 별도 경로에 복사/복원해 Scene readback 재검증.
- **필수 보류:** 실 HTTP listener→signed multipart→실 OCI Worker→실 앱 Browser 신규 로그인/Viewer 단일 E2E, 실제 OOM/120초 timeout, 전체 G7 upgrade+recovery/실 운영 호스트·실 CAD, 3-role release source/digest+Tag Ruleset. 새 CI 결과는 완료 전 NOT RUN, GO-PILOT BLOCKED. 이전 CI #612와 Main #152는 확정 PASS.

---

### #225 추가 테스트: G7 signed multipart service 경로

- `tests/integration/scene-cpu-worker-upload-g7.test.ts`: 독립 승인된 합성 Editor Session, Site Grant, Origin/CSRF를 생성→`uploadCad(Request(FormData))`의 실제 CadStorage receive/publish, CadRepository transaction·CPU Job QUEUED→별도 Node Worker `--once`→Scene immutable READY/readback, CAD_UPLOADED 및 SCENE_PUBLISHED Audit 검증.
- READY 포인터가 존재하는 경우 `manualRetryCpuSceneJob` 거부, 중복 Worker IDLE, Site grant 취소 후 Worker가 FAILED이되 기존 원본 SHA/실 파일 유지. 실제 HTTP server request routing이나 Docker Compose를 거치지 않으므로 별도 GO-PILOT Gate로 남긴다.

## #225 GO-PILOT 경계 사전 통합 검증 계획 (2026-11-05, source only)

| 검증 경계 | 자동 시험 소스 | 판정 전제 |
|---|---|---|
| G7 실제 0.61 임시 DB + 별도 Node Worker | `tests/integration/scene-cpu-worker-real-g7.test.ts` | 신규 프로세스가 Queue→verified READY·Audit·Blob을 저장하고 신규 DB/Storage에서 재독해; 중복 실행 IDLE/Asset 1 |
| 비정상 프로세스 종료 및 재기동 | 동일 통합 시험 | 별도 claim 프로세스를 실제 SIGKILL, DB RUNNING 유지, 테스트 소유 `startedAt/dueAt`만 가속, 다음 새 프로세스에서 RETRY_WAIT→READY attempt 2 |
| 권한 회수·SourceSHA 위변조 | 동일 통합 시험 | 별도 프로세스가 `SCENE_AUTH_REVOKED` / `SCENE_SOURCE_DIGEST_MISMATCH`로 실패, CurrentScene/Asset 0, 원본 DB SHA 불변 |
| CPU DTO 브라우저 복원 | `tests/e2e/scene-poc.spec.ts` | Node CPU LINE 변환, immutable Blob put/readback, 새 Chromium context에서 WebGL Viewer restore, 변조 DTO 거부 |
| 작업 상태·Retry 권한·원자성 회귀 | 기존 `scene-build-retry-service`, `scene-build-status-batch`, signed G7 테스트 | 기존 Gate 약화 금지; 단일 Worker 시도 3회·pointer 보존·Site Reader/Editor 분리 |
| 현장 최종 GO-PILOT | 별도 폐기 가능한 Docker/OCI + 신규 로그인 브라우저 + 백업·격리복원 | **NOT RUN**: HTTP DXF 업로드→실 OCI Worker→signed API READY→새 세션 Viewer, 실제 컨테이너 SIGKILL/cgroup/격리/복구까지 PASS 필요 |

실패는 실제 CI 로그에서 재현·원장 기록·보완하고 정확 PR HEAD CI를 다시 실행한다. 모의/프로세스 시험을 OCI 격리 시험이나 현장 배포 PASS로 대체하지 않는다. Test scope is disposable, source-only until exact-HEAD CI. Production flags SCENE_AUTO_BUILD_ENABLED=OFF / SCENE_CPU_WORKER_ENABLED=OFF; #229 >=0.61 GHCR HOLD, #231 Tag Ruleset OPEN, #225/#218 OPEN, GO-PILOT BLOCKED. No production DB/CAD/Volume/.env, GHCR or tag writes.

---

## #225 B3 검증 계획 (2026-11-04 Draft)

- Pure: Job READY != verified Scene READY, DWG 무시, stage/code allowlist, hidden/disabled polling, terminal attempt(>=3)/source/auth 오류 수동 Retry 거부.
- Batch: 100 UUID 최대, 중복/이상 ID 거부, Signed Site Reader/Editor 구분과 비권한 Version 키 누락, DB Version/Job/Scene pointer batch, immutable Blob+manifest/DTO 검증, storage unavailable != job failure.
- Retry: G7 Active/Origin/CSRF, Reader/타 Site/Session revoke DENY, Editor action 현재 권한 확인, source SHA+builder+schema2, pointer 보호, CAS 중복 요청과 stale status, attempt 누적 상한, 같은 Tx 감사 무결성/rollback, 요청 토큰 미저장.
- UI/E2E: 홈과 Location Current 별도 열, pending visible polling, 탭 숨김/페이지 이동 종료, failure errorCode만 표시, 실제 지원 브라우저에서 verified Scene 재접속 및 원본/Memo/Zone 회귀.
- CI: #599 old HEAD 단위 test fixture TypeScript TS2352 FAIL을 source fixture 수정한 새 exact HEAD로 재검증; CI 결과 확인 전 PASS 금지. GO-PILOT은 실제 분리 OCI worker, G7 upgrade, backup/restore + 브라우저 결과 필수.

---

## #229 — 릴리스 HOLD / GO-INTEGRATE 검증 계획 (2026-11-04)

- Python gate 양성·음성: Main 0.60 legacy 정상 유지, Main 0.61.0·0.61.1·0.62.0 지속 HOLD, v0.61+ tag/다른 ref/손상 버전·package 거부.
- 실제 workflow scope Bash를 임시 Git repo에서 실행: PR #228과 같은 runtime 변경에 publish=false, 무관한 후속 main runtime 변경에도 false, #229 정확 guard 파일만 변경할 때 false, guard 파일과 production 코드 동시 변경에서 과도한 무출고 예외 없음.
- build-and-push의 별도 정책 검사가 tag 생성·GHCR 로그인·image push 이전에 있고, 기존 #216 immutable source/tag/pair 정책이 불변인지 검증.
- 정확 새 PR HEAD required CI와 리뷰 스레드/충돌·Main behind 확인 전에는 GO-INTEGRATE 완료 또는 GHCR 배포 성공으로 기록하지 않는다. 운영 환경·태그를 실제로 수정해 검증하지 않는다.

검증 명령: `python3 .github/scripts/test_issue229_release_hold.py`, `cd src && npm test -- tests/unit/g7-staging-ghcr-guard.test.ts` 및 repository-required PR CI. 미실행은 NOT RUN으로 표시.

---

## TP-225-B2-B — CPU Worker·G7 0.61 검증 (2026-11-04)

- 0.60 Schema/Builder/checksum 불변, 0.61 CPU SQL/Checksum/Greenfield 1/2/3행 이력, 0.60→0.61 승인·드리프트·롤백.
- CPU 두 flag 기본 OFF, local-only signed G7 Runtime 확인 전 Job 미수행, 직전 Actor/Site revocation/SourceSHA/CAS 재검증.
- PR CI에서 exact HEAD Static/Unit/Integration/E2E·App/Migrator/Worker OCI Build + nonroot/offline fail-closed smoke. Docker cgroup/RAM/PID/time 제한 검증.
- Pilot: 실제 업로드→Job→READY/재접속, kill/restart/rollback 및 원본·기존 READY 불변, TEXT/MTEXT/BLOCK 등 수용 범위와 GHCR Worker role/digest source 확인. 미실행은 PASS로 표시 금지.

## TC-225-B2B-Q-Retry — 2026-11-04 추가

Q01 현행 0.60.0 Browser Builder 유지 및 CPU flag 강제시 거부; 미래 G7+2 flags만 CPU Builder 선택. Q02 transient 저장 실패 attempt1/2 RetryWait 30s/60s, attempt3 terminal. Q03 auth revoked/source change/publish conflict terminal. Q04 CPU Builder+schema2+RUNNING+attempt CAS 실패면 READY 보호 및 CAS_LOST. Q05 실제 G7 승인 업그레이드·Worker OCI 배포/복원은 후속 단계 증거 필요. 기존 필수 CI 그대로 유지.

---

## TC-225-B2B-DB — 실제 소유 disposable G7 SQLite 통합 검증 추가 (2026-11-04)

- `src/tests/integration/scene-cpu-worker-g7.test.ts`: G7 0.60.0 Greenfield 소유 0700 임시 DB/CAD 폴더·실 파일·Prisma/SceneBlobStorage를 사용하여 CPU LINE v2 후보의 원본 SHA→Asset immutable 저장/readback→CurrentScene revision0+Job READY+SCENE_PUBLISHED Audit/Orphan 제거를 같은 실제 SQLite commit에서 증명하도록 시험 작성.
- 기존 CurrentScene이 존재하는 경우 두 번째 게시·추가 Asset 금지 및 첫 Pointer 유지. `AuditEvent` SQL trigger가 실패할 경우 SceneAsset/CurrentScene/Job READY가 롤백되고 Orphan CLEANUP만 남는지 검사한다.
- 시험은 **CPU Worker G7 Actor/Site 권한을 mock**한다. 따라서 실제 signed runtime 승인, 실제 독립 CPU Worker sandbox/cgroup/브라우저 복원/전체 DXF 지원의 근거가 아니다. `scene-cpu-worker-current-release.test.ts`는 진짜 0.60.0 G7 ID에서 두 env 스위치를 ON으로 변경해도 DB 접근 전 CPU Enqueue/Claim/Auth가 차단되는 음성을 추가한다. CI 종료 전 NOT VERIFIED.

---

## TC-225-B2B Worker 권한·원본·처음 게시·CAS·감사 / GO-DEV (2026-11-04)

- **권한 양성/음성:** 미래 서명 G7 Runtime mock에서 현재 Actor Editor/Admin+Site Grant, Version→Location→Building→Site 전 체인 활성, 원본 SHA, CPU Builder/schema2, RUNNING attempt1~3만 허용. Reader/비활성 Actor·Site·Building·Location, 제거된 Grant, 바뀐 SourceSHA/Version/Builder/Attempt, Signed Runtime OFF 또는 마지막 검사 시 Site 제외, `SCENE_AUTO_BUILD_ENABLED/SCENE_CPU_WORKER_ENABLED` OFF를 모두 차단. Unit의 미래 Schema mock은 **실 G7 Registry 승인이 아니다.**
- **원본/저장/권한 경계:** DB가 소유한 original locator를 `CadStorage`에서 읽어 파일 크기와 SHA를 재검사; Candidate는 strict CPU Builder/DTO schema2/Manifest/Full Validator. 기존 CurrentScene이 있으면 외부 Blob 쓰기 전에 차단한다. 최초 게시라면 Scene Orphan PREPARING→putVerified(readback)→VERIFIED, 내부 Tx의 재인가/원본 Version 동일성/Current 0/SceneAsset/Job READY attempt CAS/Audit/Orphan 삭제를 확인한다.
- **음성/롤백:** 원본 변경/절단, Blob PUT·readback 실패→UNCERTAIN, 저장 후 포인터 경합/Job attempt 바뀜/권한 철회/감사 실패→해당 트랜잭션 실패와 CLEANUP 후보로 추적. 기존 READY 포인터와 원본 바이트 불변. One-tick Runner는 실패 코드 allowlist만 기록하고 부정확한 READY로 전이하지 않는다. Browser manual Scene 게시/기존 Builder identity·E2E 회귀 유지. Queue CPU 별도 필터는 기존 Browser Job의 Claim/Stale/Retry를 건드리지 않는다.
- **실행 미완료 Gate:** 현재는 unit stub·미래 스키마 mock/DB 트랜잭션 계약 수준만 코딩. 실제 독립 Worker OCI의 비루트·CPU/RAM/PID/시간/network·read-only 제한, 실제 signed G7/DB Actor 권한 재검증과 서비스 시작·자동 업로드→READY·중단/재시작, 한글/BLOCK 등 복합 DXF, 새 브라우저 복원/Render fidelity·실 Pilot, 새 SemVer G7 migration+GHCR Pair는 **NOT RUN/NOT IMPLEMENTED**. PR CI 성공이 있더라도 위 미구현은 GO-PILOT 차단. 기존 required CI는 유지.

---

## TC-225-B2B CPU Builder 출처 및 Job/DTO match (Draft, 2026-11-04)

- **양성:** versioned CPU LINE 후보의 `manifest.scope.builder=node-cpu-line@1.0.0+cad-scene-1`와 기존 Browser Builder scope/Scene Identity 분리, Source SHA/Version/Unit/Payload SHA/Manifest/Full CUSTOM_DTO v2 Validator를 모두 검사하여 `RUNNING`, attempt1~3, CPU Builder, payloadSchema2인 Job의 데이터 일치 receipt 생성. 이 receipt는 인증·영속 게시가 아닌 구조적 데이터 정합성이다.
- **음성:** B1(0.60.0) Browser Builder Job/임의 Builder/Unknown Scope, payloadSchema1, QUEUED/FAILED/READY·attempt0/4, 원본 바이트 변조·SHA 불일치, 다른 Version/Browser Scope로 바뀐 Manifest, 손상된 DTO, 내부 JSON schema1의 digest를 재계산한 가짜 후보까지 정확 거부. Legacy Browser Scene scope를 기존 Repository 수동 게시에서 보전.
- **후속 GO-INTEGRATE/GO-PILOT:** Queue Builder/등록 Release 전진 호환, 실제 Worker의 CPU·RAM·PID·시간·비루트·read-only·network 격리, 지원 2D 입력 확대, G7 현재 Actor/Site/Writer 최신 인증/승인, immutable 저장/SceneRepository pointer CAS/Audit 및 rollback, 새 Browser 세션 Scene restore, B3 조회·Retry/재기동. `SCENE_AUTO_BUILD_ENABLED=OFF` 및 필수 CI 유지. Draft 정확 HEAD CI 종료 전 PASS 주장 금지.

---

## TC-225-B2-A — Node CPU LINE DTO 후보 (2026-11-04, Draft)

- **양성:** 합성 HEADER(`$INSUNITS=4`)·ENTITIES LINE 2건 → 독립 순수 THREE Line geometry, `CUSTOM_DTO` schema2, Source SHA/Manifest/전체 `validateStoredScenePayload`, 임시 저장 후 readback SHA, 레이어0 좌표·객체수·`sourceIndex=UNAVAILABLE` 검증. WebGLRenderer/브라우저 생성·운영 Scene 저장 0.
- **음성:** 원본 SHA 불일치, 잘못된 UTF-8, 16MiB 상한 초과, 미지원 CIRCLE/색/Layer/linetype/중량·임의 code/3D Z·OCS/단위0/BLOCKS, NaN·좌표 범위·퇴화 LINE/중복 handle/EOF 누락을 거부. UNKNOWN Entity/한글/Text/INSERT를 조용히 건너뛰거나 READY로 게시하지 않는다.
- **GO 범위:** 로컬 실행 증거는 아직 없음. 실제 Branch HEAD TypeScript/Unit/Build/PR CI 결과를 받아야 GO-INTEGRATE를 판정한다. 코드가 통과해도 **GO-PILOT NO**: 비루트 Worker 별도 프로세스 한도, G7 내부 권한 재확인·SourceIndex·새 Builder provenance, SceneRepository CAS/Audit, Browser 새 세션 복원, 목록 상태/retry가 전부 필요하다. 기존 repository-required CI Job/한도는 변경하지 않는다.

---

## TC-225 CI #558 실제 실패 회귀 (2026-11-04)

- WAL 열린 writer: 하나의 승인 Plan ID를 첫 apply 전 확보하고, 첫 apply 잠금 유지 시 동일 ID의 중복 apply가 `G7_UPGRADE_RESTORE_REQUIRED`를 반환하며 원래 첫 시도는 await되어 Backup/Isolated Restore/Committed User row를 끝까지 검증한다.
- Docker Readonly WAL: synthetic v0.56 manifest에 정확 Zone schemaId, `preflight/plan/status`는 `UPGRADE_MIGRATION_REQUIRED`; stopped/active WAL 계획 시 DB/manifest side-effect0, 판정 후 승인 Plan ID에 대한 실제 migration apply를 사용. 새 Job DDL+Migration 2행을 strict validator로 확인하고, 기존 User 등 모든 업무 Table row와 원본 bytes의 Hash 보존; 신규 Job Table 및 migration history만 명시적 제외.
- CI의 품질/스모크 원래 Job과 필수 Required Verify는 유지한다. 현재 미구현 Worker/B2·B3를 허위 READY로 판정 금지. [FailureLedger](FailureLedger.md).

---

## TC-225-B1-G7 / CI #557 실제 회귀 보완 (2026-11-04)

- 구버전 0.56/0.58/0.59로 재구성한 소유 테스트 DB에서 Schema ID=기존 Zone ID + Version/tag/baseline/checksum/SQL 지문 일치 검증; 신규 Job 테이블 삭제 후 기존 History 복원. 불일치 시 `G7_UPGRADE_UNSUPPORTED_PATH` 유지.
- R2 typed outline 재구성은 Zone/Receipt 및 신규 Job/인덱스 제거 후 과거 R2 baseline을 검증. 조작된 스키마 이력을 승인하지 않는다.
- Docker smoke 0.56→0.60의 reviewed `MIGRATION`에서 exact plan ID, requiresApproval, 명시적 `apply`, 백업/복구, 신규 Job schema, 로그인·권한·CAD 데이터 무변경을 검증. 신규 Job·migration metadata는 의도된 변경이므로 비즈니스 데이터 동일성 검사만 제외하고 전체 기존 데이터·CAD는 유지.
- 이 범위의 PR CI는 실제 변경분·기존 실패에 한정, 테스트 skip/timeout 완화 금지. GO-PILOT 별도.

---

## TC-225-B1-G7 0.60 후보 수용 계획 (2026-11-04)

- Fresh 0.60 Greenfield Job 기준선 1행+Job Table/4 Index, 정확 G7 Runtime Schema PASS. 이전 0.59 Zone baseline 유지.
- 0.59 데이터→0.60 업그레이드는 MIGRATION_REQUIRED, 유지관리 승인과 Plan ID 없으면 변경0; 승인 후 Job DDL/History 2행+User/Site/Auth/Audit/DXF/Scene/Current/Memo/Zone/Outline 보존, 백업·복구 확인.
- SQL 파일과 G7 Registry의 reviewed SQL/Checksum 동등성, 불량 인덱스·허위 Migration 이력 차단. Zone/Outline/Memo 읽기·편집 경로 2행 이력 인식.
- 테스트 실패의 실제 원인과 재검증만 필수 게이트로 취급하며, 미구현 Worker GO-PILOT 증거는 별도.

---

## #225 B1 Schema / CAS / Feature Gate 검증 계획 (2026-11-04)


**동시성 1 보증:** 기존 개별 Job `status+attempt` CAS에 더해, 후보 SQL의 partial UNIQUE `uq_scene_build_one_running`은 전역 `RUNNING` 상태를 하나만 허용한다. Claim은 활성 RUNNING을 먼저 검사하며 경쟁이 발생하면 DB UNIQUE 실패를 숨기지 않는다. 실 Worker가 여러 프로세스로 배포되는 분산 설계의 대체가 아니며, 활성화 전 신규 G7 릴리스 등록과 실제 통합 시험이 필요하다.
- **TEST/GO-DEV**: 실제 Prisma 모델과 SQL DDL key/index/foreign keys, invalid digest/status와 중복 key 거절, SQLite Version+Job transaction rollback; 별도 fixture only.
- **TEST/GO-INTEGRATE**: 승인된 G7 Runtime+DXF에 대해서만 같은 `CadRepository.register` 트랜잭션으로 Job을 기록하고 Job 저장 실패 시 Version·Audit·Current 및 원본 Storage 보상 정책을 지킬 것. 기본 `SCENE_AUTO_BUILD_ENABLED` OFF, 등록 전 schema가 없으면 fail closed. 단일 claim CAS, stale/retry, 오류 allowlist, 권한/세션 토큰 비노출.
- **TEST/GO-PILOT (현재 NOT RUN)**: 등록된 신규 G7 Migration/Schema fingerprint/백업-복구 및 실 DB Enqueue·Worker restart·DTO non-WebGL 변환·`SceneRepository` Authorize/CAS·브라우저 재접속. 정확 CI HEAD 성공 전 PASS 주장 금지.
- 이미 합격한 이전 CPU/Adapter 시험을 새 Worker 전체 성공으로 사용하지 않는다. 현재 라이브 `SceneBuildJob` 테이블 없음, Worker/자동 Scene READY 미구현. 원본/기존 READY·G7 권한 안전을 우선.

---

## TC-218-LEAN — 현행 단계별 필수 검증 매트릭스 (2026-11-04)

[현행 Owner 정책](Issue218LeanPolicy.md)을 우선한다. **테스트를 지우거나 가짜 PASS로 처리하지 않고 GO 판단의 적용 단계를 조정**한다. CI YAML/현재 required checks는 이번 문서 PR에서 변경하지 않는다. 아래 과거 A2 테스트 명세는 실험/회귀 이력이며 GO-DEV 차단 조건이 아니다.

| GO 단계 | 반드시 검증 | 불필요한 선행 게이트 |
| --- | --- | --- |
| GO-DEV | 설계·기존 실제 CPU non-WebGL DXF→DTO/full validator/readback 증거, 미해결 실제 실패와 범위 기록 | Headless 서버 WebGL restore, 100% DXF Entity mapping, 다중 Worker |
| GO-INTEGRATE — Scene 코드 | 변경한 DTO schema, v1/v2 read/restore, Geometry/Material/Source subset, User-browser Viewer 관련 회귀+현재 required PR CI | 3종 현장 실 DXF·엄격 서버 GUI WebGL |
| GO-INTEGRATE — Worker 코드 | 실제 지원 2D DXF→DTO/검증, atomic Job·멱등, 재시작/timeout, G7/CAS·기존 READY 불변 및 변경분 관련 실패 회귀+required PR CI | 2 Worker/ACK 유실/6 fault 매 PR full matrix |
| GO-PILOT | 자동 업로드 후 Server READY, 브라우저 종료·재방문 Scene 표시, 상태/안전 재시도, 최소 설치·리커버리, 권한/Source SHA/안전 자원, 정확 GHCR가 필요한 릴리스 | 외부/전체 현장·GPU/2PC·특수 Entity 전면 검증 |

현재 증거: #223 CI #545 Greenfield는 재현/수리되어 #546 정확 HEAD 성공; #222 `process-safety.mjs` 로그 Race P2는 회귀 수리 추적, 연구 strict WebGL 실패는 서버 non-WebGL 경로 필수 대상 아님. 새 Worker 자체는 NOT IMPLEMENTED/NOT RUN. 실제 Worker 오류가 발생하면 해당 범위에서 필수 차단한다. `PASS/PARTIAL/FAIL/NOT RUN` 및 오류 원장 보존.

---

## TC-C545 — PR #223 Greenfield 기대·세션 수명 회귀

[Issue218](Issue218.md) C545-01~06을 따른다. 동일 production0.59.0에서 기존 RED3case와 기대값 한 줄 개입을 보전하고, R2 prerequisite을 포함한 원래 전체 Greenfield26시험+새 회귀로 최종 수용한다. v2 schema/Scope/SourceSHA와 original/fresh/reload mapping5/render6/observed5/excluded1, 기존 무원본GET·Blob·indexWorker·immutable payload/revision·문자/Layer/Renderer 전환을 유지한다. Handle 없는 S5 fixture의 mapping0 음성 검사는 그대로다.

실제 session2개의 본문 예외 후 server logout/consumer close·old session401·새 독립 로그인200 및 cap3의 정상409를 확인한다. Cleanup 일부 실패 시에도 나머지를 시도하고 primary failure를 보전하는 관련 helper 음성시험을 수행한다. 제품 auth/clock/권한/cap/timeout/retry/CI gate와0.59.0은 유지한다. 결과는 [TestReport](TestReport.md), 실패·개입 이력은 [FailureLedger](FailureLedger.md)에 기록한다.

---

## TC-218-FX — Scene 충실도·격리 후속

[Issue218](Issue218.md) FX01–FX08 → v2 validator/serializer/source bridge/Adapter → focused unit·실 Browser parity·기존5+4 및 fault/recovery가 추적 경로다. v2는 geometry/material 손실 허용 없이 비교하고 원본 index의 live/fresh coverage 일치를 확인한다. v1 UNKNOWN, scope/handle/curve/재질/자원 상한 변조를 음성 시험한다. 기존 #216 release path를 유지하고0.58.1→0.59.0에서 합성 DB·CAD·installId 보전을 확인한다.

Sandbox는 [Issue218Sandbox](Issue218Sandbox.md)의 실제 namespace/seccomp/NNP/capability와 unsafe flag 유무, converter와 Viewer restore 성공을 각각 기록한다. Launch/parse 성공을 전체 안전성 PASS로 간주하지 않는다. 보안·source fidelity·현장/라이선스 미충족 시 P1-B는 NO-GO다.

---

## TC-218-A2-F01–F05 / S01–S06 — 후속 단일 검증 PR

- 설계/수용 정본: [Issue218](Issue218.md) 상단. 기존 P0 5+P1-A2 4 시험과 discovery는 그대로 필수다. 추가 `parity.playwright.config.ts`의 두 테스트를 실제 CLI JSON discovery로 전체 선택 검증한다. source SHA/cycle/폭증/비지원 거절은 원본 SHA를 맞춘 실제 후보 호출에서 font 요청 전 실패해야 한다.
- Parity: 별도 candidate/live source/fresh live restore Browser, 동일 전체 글꼴·Version/Source/Scope, 전체 DTO validator와 모든 buffers/행렬/재질/ID/layer/textIndex, file readback, 실제 outline Worker, Layer off/on 및 재진입. Raw class/material을 먼저 비교하여 class2개와 MeshBasicMaterial.side4개(2→0)의 정확 stable-ref/slot 손실만 기록한다. Source class/material은 exact이며 제한된 clone 비교는 나머지 field 검증용이다. 전체 재질 복원은 PARTIAL/UNMET로 유지한다. Source mapping/원본 index 비복원은 PARTIAL로 보고한다.
- Process: `node --test src/tests/a2/process-safety.test.mjs`는 redaction/OOM 증거/정상 recovery gate를 검사한다. `node tests/a2/process-safety.mjs`(src cwd)는 실제 Docker fault6개와 각 fault 후 fresh 정상 변환6개, 별도 strict sandbox capability probe를 수행한다. 원래 CPU2/RAM1536MiB/swap1536MiB/SHM256MiB/PID256/UID10001/read-only/offline/no privileges/time limit을 inspect로 검증한다.
- 실행 중 current stage/exit/PID/OOM을 gate 판정 전에 저장하고, 정상 exit+quiet/전체 검증 이전 accepted marker가 없음을 검사한다. 예상 fault nonzero와 시험 자체의 실패를 구분한다. 정확 image·source/frozen QA 결과와 남은 제한은 TestReport, 실패·설계 보완은 FailureLedger에 기록한다.

---

## TC-218-A2-R09/R10 — discovery contract and complete bounded-resource proof

1. Original workflow selectors must reproduce0 tests/exit1 with actual Playwright CLI; shared repaired selectors must discover exactly5+4, unique/disjoint union9. Run `node src/tests/a2/check-discovery.mjs --check` before image build; reject zero/missing/extra/renamed test inventories.
2. Generate the unchanged full Korean typeface using existing application font preparation at proof-image build. Runtime verifies family/real glyph outlines. Local standalone runs require the same prepared font (see Operation).
3. Transport complete packets as strings; verify byte/SHA/domain manifest, all inventory/geometry/IDs/WCS/Layer and file/fresh-browser restore. Coordinate comparator must reject a mismatch at the final scalar of a100000-element array and nonfinite/null/sparse/length inputs; keep1e-5 tolerance.
4. Run all five P0 and all four P1-A2 tests in two successive fresh image containers with the original CPU/RAM/SHM/PID/security/time controls. Collect logs/status/OOM/stats per phase. Any test/discovery/exit failure blocks Verify; no skip or cap increases. A sampled maximum/RSS is not the actual cgroup peak.
5. Review/test/lint/typecheck/build locally, record actual results/roles in TestReport and exact original Run/Job/HEAD in FailureLedger. Final branch push starts PR CI; completion intentionally unmonitored. Technical proof success alone leaves live adapter, untrusted-input sandbox, operational Worker OOM/kill/restart and field GO gates open.

---

## TC-218-A2-R08 — distinguish accumulated P0 pressure from independent full A2 OOM (2026-11-03)

[CI #539](https://github.com/planner77/layoutManager/actions/runs/41578400956) proved P0-1..P0-5 and three auxiliary tests pass, but the same resource-bounded container was OOMKilled during subsequent full A2 after DTO serialization. Redesign CI to run TWO separate containers with identical CPU2/RAM1536MiB/SHM256MiB/pids256/rootless/read-only/network-none/15m limits: first --grep ^P0- (5 tests), then --grep ^P1-A2 (4 tests). Each must exit code 0; collect separate Docker OOMKilled/ExitCode/stats/logs before deleting container; any nonzero blocks Verify. Container/Playwright dependency and image build are identical. New result NOT VERIFIED before CI.

**Decision logic:** P0 and fresh A2 both PASS → remaining #218 security/OOM-injection/live-adapter GO gates still open; P0 PASS and fresh A2 OOM → real acceptance resource footprint too high, reduce duplication/heap or isolate browser processes without relaxing cgroup; P0 OOM → focused step-specific leak; any crash not classifiable without exit and resource evidence. P0-5 is browser close, not true Worker OOM/lease/kill-9 restart. Original full test (sourceSHA, DTO/SHA/domain Validator, file readback, SwiftShader and fresh browser restore) remains mandatory.

---

## TC-218-A2-R07 — phased P0 crash isolation after CI #538 (2026-11-03)

| Gate | Experimental test | Failure rule |
| --- | --- | --- |
| P0-1 | Real SwiftShader WebGL2 init/clear WITHOUT any DXF | Any crash/no SwiftShader => FAIL |
| P0-2 | Minimal synthetic LINE DXF -> actual DXFViewer Object3D -> DTO_ONLY -> full validator, no preliminary WebGL2 | No DTO, invalid manifest or crash => FAIL |
| P0-3 | Korean TEXT/MTEXT + nested INSERT DXF -> DTO_ONLY and validator with same bounded container | Missing/lost object or crash => FAIL |
| P0-4 | Same tiny DXF under DTO_ONLY versus original ALL (THREE_JSON/CUSTOM_DTO/GLB), record elapsed/bytes | Missing format or errors => FAIL; ALL remains default |
| P0-5 | Close browser during unresolved page.evaluate, ensure rejection and no fabricated READY | Promise completion as READY => FAIL; does NOT prove production Worker kill/OOM/restart |
| Required A2 | Source SHA -> real CUSTOM_DTO/Manifest/SHA/full validator -> temp file readback -> independent Chromium WebGL/fresh-process restore | All existing assertions, geometry/WCS/Stable ID, late asynchronous errors zero |
| Resources | Same --network none, --read-only, UID10001, CPU2, RAM1536MiB, SHM256MiB, PID256 and hard time limits | Capture ExitCode/OOMKilled/stats/memory.events prior to cleanup; no disabled required gate |

Exact preceding failure [CI #538](https://github.com/planner77/layoutManager/actions/runs/41570387391) did not separate initial WebGL2 context creation from DXF converter and had no cgroup/OOM metrics. New A2 stages are not PASS until real run evidence is available. A2 GO blocked; #218 OPEN; P1-B/C/D not authorized.

---

## TC-218-A2-R06 — CI #525 RegExp 재현 후 기존 실증 Scene PoC 재사용 (2026-11-03)

| TC | 수행 계획 | 정확 합격 기준 |
| --- | --- | --- |
| A2-R06-01 | `tests/e2e/scene-poc-browser.ts`를 A2 CPU-only 컨테이너에서 **정확 기존** esbuild browser entrypoint/IIFE, 실제 Korean TTF + localhost 가상 route로 구동 | `window.scenePoc.produce` 등록. Browser pageerror/초기화 실패는 FAIL. 기존 오류 범주 분리 유지 |
| A2-R06-02 | synthetic DXF/SourceSHA 검증, `preflightA2Dxf` BLK 확장·비지원 거절 및 `extractDxfText` 한글 존재 | 실제 모델 LINE/CIRCLE/LWPOLYLINE·TEXT/MTEXT/nested INSERT 소스 사용; SHA mismatch/누락/한글 없음 FAIL |
| A2-R06-03 | 실 DXF→pinned DXFViewer Three Object3D→원래 `serializeSourceScene` CUSTOM_DTO→Manifest/SHA→`validateStoredScenePayload` 전체 검사→파일 저장/읽기 | 원본 SHA/Scope/Layer/Unit, 32MiB/100k/2M/depth128 불변, 실제 DTO 없거나 실패하면 FAIL |
| A2-R06-04 | 동일 browser에서 `scenePoc.restore` 실제 WebGL rendering, 새로운 Browser process에서 정확 bytes restore, 별도 build와 WCS/BBox/geometry/Stable-ID matrix 비교 | 모든 Node/Vertex/Material/Layer·ID·transform/BBox ±1e-5, DTO digest/Scope 일치; 오류/비동기 leftover 0. 현재 새 코드 미실행 |
| A2-R06-05 | Debian/UID10001, pinned Chromium153, CPU2/RAM1536MiB, read-only/network-none, 기존 Quality+E2E+Docker+G7+Required Verify | 적용된 필수 Job 전부 SUCCESS, timeout/숨김/Skip/renderer spoof 불허. CPU-only CI 성공은 **실 사용자 Viewer Adapter / 운영 Worker / G7 게시 GO 대체 아님** |

**범위:** 참조 PoC의 포맷 부가 산출물(THREE_JSON/GLB)은 원래 PoC 동작으로 유지되며 P1-A2는 검증된 `CUSTOM_DTO`만 READY 후보로 검사. text index의 host 추출은 viewerData 저장 동등성 검증이 아니므로 gate 잔여로 기록. 기존 중복 번들 `SYNTAX_INVALID_REGEXP` 원시 pattern은 미확인. P1-B/C/D 입구는 계속 BLOCKED.

---

## TC-218-A2-R05 — CI #514 Invalid RegExp / pinned Chromium differential (2026-11-03)

| TC | 입력·조건 | 합격/차단 |
| --- | --- | --- |
| A2-R05-1 | Debian CPU-only Docker image에서 `playwright install --with-deps chromium`으로 lockfile의 browser 설치; PID/사용자/파일권한·runtime offline 검증 | 실제 `browser.version()` major=153 증명, 다르면 `A2_BROWSER_VERSION_MISMATCH` FAIL |
| A2-R05-2 | A2 전용 `esbuild format:'iife', target:'chrome153'`, browser 실제 실행 및 RegExp startup | JS Error `PAGEERROR_SYNTAX_INVALID_REGEXP` 재발하면 기존처럼 FAIL; 구문/Origin 진단 정상 통과만으로 READY 금지 |
| A2-R05-3 | 합성 한글 TEXT/MTEXT, nested BLOCK/INSERT, WCS/Layer/Unit, sourceSHA→DXFViewer→Object3D→CUSTOM_DTO→Manifest/SHA/full Validator→temp persistence→fresh restore | 기존 전체 검증 통과·비동기 pageerror0·부하 상한 준수 전 PASS/GO 금지 |
| A2-R05-4 | CPU2/RAM1536MiB/UID10001/rootfs read-only/network none, Playwright 180s & Docker 15m, Quality/Chromium/G7/Docker/Required Verify | 변경/Skip 불가. vendor Chromium 버전 동결의 향후 보안 업데이트와 폐쇄망 배포는 별도 위험 |

실제 증거: [CI #514](https://github.com/planner77/layoutManager/actions/runs/41564217739)의 A2 apt Chromium156 `PAGEERROR_SYNTAX_INVALID_REGEXP`와 General E2E의 Playwright Chromium153 `scene-poc.spec.ts` SUCCESS. 서로 동일한 테스트 하네스가 아니므로 "버전 차이가 원인"은 아직 미확정. 다음 exact HEAD 전체 CI에서 분리 검증, A2 GO 보류.

---

## TC-218-A2-R04 — CI #506 Browser SyntaxError 원인 국소화 및 불완전 결과 거절 (2026-11-03)

| TC | 확인 방법 | PASS 조건·주의 |
| --- | --- | --- |
| TC-218-A2-R04-1 | 정확 시험 entrypoint를 esbuild `format:'iife', target:'chrome115'`로 Bundle, `vm.Script` compile-only | 구문 오류 시 `A2_BUNDLE_STATIC_SYNTAX_INVALID`로 FAIL; 정적 parse PASS는 브라우저 변환 PASS가 아님 |
| TC-218-A2-R04-2 | CPU-only Chromium 156에서 virtual JS 요청 후 pageerror, `sceneA2` 등록 및 실제 source verify 시작 | SyntaxError의 허용 lexical subtype, synthetic `__a2.js` line/column만 안전 보고, 모든 오류에서 반드시 FAIL |
| TC-218-A2-R04-3 | 기존 동일 synthetic DXF/TTF→DXFViewer→Object3D→CUSTOM_DTO→Manifest/SHA→full Validator→file restore→Browser baseline fidelity | 전부 실제 성공/phase/DTO/WCS/Korean/INSERT 증거 필요, 부분 Scene/비동기 오류는 READY 금지 |
| TC-218-A2-R04-4 | watchdog, BLOCK 확장/비지원 Entity, Rootless+read-only/offline/cgroups, 기존 Quality/Docker/General/G7/Required Verify | 기존 checks Skip·mock·timeout 증가 금지; exact HEAD 전체 확인 전 NOT VERIFIED |

**확정된 선행 장애:** [CI #506](https://github.com/planner77/layoutManager/actions/runs/41561632191)에서 Script Requested 이후 `A2_HARNESS_PAGEERROR:SYNTAX`, 위험 사전검증 등 3 PASS. 정적 번들 오류 여부 및 실제 JS SyntaxError 정체는 현재까지 미확인. #218 OPEN/P1-A2 GO BLOCKED.

---
## TC-218-A2-R03 — CI #495 Harness HTML/JS 초기화 오류 분리 및 trusted origin 검증 (2026-11-03)

| TC | 입력/검증 | 실패·성공 판정 |
| --- | --- | --- |
| TC-218-A2-R03-01 | `http://localhost/__a2` (virtual route, Docker `--network none`)에서 번들 HTML/JS response·실 script served, `window.sceneA2` 등록 | HARNESS_SCRIPT_NOT_SERVED, HARNESS_PAGEERROR/category, HARNESS_READY timeout은 모두 FAIL. 실제 성공 전 PASS 기록 불가 |
| TC-218-A2-R03-02 | 브라우저의 `window.isSecureContext === true`, `typeof crypto.randomUUID === 'function'` 확인 | 비보안/누락이면 `A2_HARNESS_SECURE_CONTEXT_REQUIRED` FAIL; JS/권한 Mock 금지 |
| TC-218-A2-R03-03 | PAGEERROR_OTHER 원인을 `CRYPTO_RANDOMUUID/INSECURE_CONTEXT/MODULE_SHIM/WEBGL/TYPE/SYNTAX/REFERENCE/OTHER`로 허용 분류, 즉시 중단 및 raw 오류/stack 비공개 | 오류가 발생했는데 HARNESS_READY를 기다리거나 허위 READY/에러 숨김 금지. 정상 Script load 이후에만 본 DXF 시험 수행 |
| TC-218-A2-R03-04 | 동일 합성 DXF→pinned DXFViewer→Object3D→CUSTOM_DTO→SHA/전체 Validator→file/restore, source-render/한글/중첩 INSERT fidelity | 기존 전부 필수, 실행 후 결과 확인 전 NOT VERIFIED. #212 실 Viewer Adapter 동등성·OOM/kill/restart/운영 G7 별개 |
| TC-218-A2-R03-05 | CI Quality/Docker/Chromium/G7 + 추가 mandatory CPU proof; uid10001/read-only/CPU2 RAM1536MiB/timeout 전부 불변 | 모든 applicable Job 성공 필요. PR CI fail이면 #218 OPEN/P1-A2 GO 보류, P1-B/C/D 시작 금지 |

**기존 실패:** [CI #495 Run41558698574](https://github.com/planner77/layoutManager/actions/runs/41558698574) 1 failed 2 passed, PAGEERROR_OTHER/20s HARNESS_READY timeout, TYPE 원인 증거 없음. 비신뢰 HTTP host는 [MDN secure contexts](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts)와 [Crypto.randomUUID](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/randomUUID)에 따라 보안 컨텍스트 부족 **가설**을 형성하지만 실제 원인 확정은 CI 재시험의 독립 검증을 기다린다.

---

## TC-218-A2-R02 — PR CI #485 180초 timeout 이후 단계 계측/격리 재시험 (2026-11-03)

| TC | 요구 검증 | PASS/FAIL 정책 |
| --- | --- | --- |
| TC-218-A2-R02-1 | 합성 DXF CPU proof의 host BUNDLE/TTF/Chromium/Harness 및 page SOURCE/WEBGL/DXF_PARSE/PREFLIGHT/SERIALIZE/VALIDATE/RESTORE/RENDER 단계별 allowlisted 진행 로그 | 시작·완료 여부가 로그에 나타남; 카운터/경과/마지막 phase가 누락되거나 timeout되면 FAIL, 성공으로 승격 금지 |
| TC-218-A2-R02-2 | Chromium launch 최대25s, harness navigate/ready 각20s, DXF-to-Scene evaluate 최대60s + 전역 Playwright 180s 및 Docker 15m 상한 불변 | 기한 초과 시 `A2_TIMEOUT:name:LAST_PHASE=phase`; 비동기 지연·프로세스 종료 실패는 FAIL |
| TC-218-A2-R02-3 | never-resolving synthetic Promise watchdog 단언 | 25ms 후 안전한 `A2_TIMEOUT:SYNTHETIC_STALL:LAST_PHASE=DXF_PARSE_START` reject. 실제 DXF→Scene 변환을 mock하여 PASS 처리 금지 |
| TC-218-A2-R02-4 | 동일 synthetic DXF→Object3D→CUSTOM_DTO→SHA/full validator→temporary file→Restore 및 baseline 동일 소스 정합성 | 모든 기존 단언 유지·실제 성공 시에만 A2 부분 증거, 현장/운영 GO 별도 |
| TC-218-A2-R02-5 | Docker UID10001/read-only/network none/CPU2 RAM1536MiB + PR 전체 required CI | 리소스·필수 검증 완화 금지. 실패 시 원장 Run/Job/HEAD와 마지막 관측 phase 추적 |

**선행 실제 관측:** [CI #485 Run41555129727](https://github.com/planner77/layoutManager/actions/runs/41555129727) A2 CPU Job `125652599400`에서 합성 DXF 시험 180s FAIL(내부 phase 미출력), 위험 preflight 시험 PASS; Quality/일반 Chromium/G7/Docker는 통과. 원인 확정 전 기술 A GO 불가, P1-B/C/D 미착수. 이 항목의 새 CI 결과는 **미실행/미검증** 상태로 남기고 실제 결과 관측 후만 갱신.

---

## TC-218-A2-R01 — CI #479 타입·read-only 실행 경계 회귀 (2026-11-03)

- **기존 실패 재현:** [CI #479](https://github.com/planner77/layoutManager/actions/runs/41551357571) HEAD `f40ba4a0dcc6ebe4c5598cf6962e847e81bdfbe3`. Quality `TS2322` at headless.spec.ts:34, A2 CPU container `ENOENT /app/src/test-results` at Playwright WorkerHost.start. Docker+UID10001 success는 실 converter PASS 근거 아님.
- **수정 재시험:** Quality `npm run typecheck`에서 TTF metadata `Record<string,unknown>` guard를 검증하고 실제 Korean glyph/TTF JSON 생산 계약을 삭제하지 않는다. A2 CPU에서는 `--read-only --user 10001:10001 --network none --tmpfs /tmp`를 그대로 두고 Playwright `outputDir:/tmp/a2-playwright-results`로 실제 fixture/validator/restore를 실행한다. 시험 미실행·Playwright 실패 시 Required Verify SUCCESS 불가. 실패한 본 Run은 원장에 그대로 보존하고 새 Run/Job/HEAD 결과는 관찰 후만 기록.
- **남은 증거:** 실제 #212 Adapter fidelity/async late failure, sandbox+kill/OOM/restart 및 현장 고객 DXF는 별도 Gate로 유지. A2 GO 미확정 및 P1-B/C/D 차단.

---

### #218 실험 A 보안 확인 항목

Chromium 공식 SwiftShader 문서의 `--enable-unsafe-swiftshader` 보안 경고에 따라 **sandbox:false를 합성 CI 결과에서 생산용 보안 PASS로 승격하지 않는다.** 프로덕션 untrusted DXF ingestion sandbox isolation/프로세스 권한·비밀 접근/취약점 patch/SBOM/악성 입력 완화 증거가 GO 필수다. 고객 실 DXF·2PC/GPU 필드 AC는 TC-218-A2-08 / #113/#193 별개로 남기며 A2 기술 GO를 필드 수용과 혼동하지 않는다.


---

## TC-218-A2 — CPU-only 실제 DXF 변환 Gate (2026-11-03, 시험 실행 전)

| TC | 테스트 방법·입력 | PASS 필요 증거 | 지금 상태 |
|---|---|---|---|
| TC-218-A2-01 | 합성 AC1024 DXF LINE/CIRCLE/LWPOLYLINE/TEXT/MTEXT/한글/nested BLOCK/INSERT → Chromium SwiftShader → 실제 Object3D | exact HEAD, SwiftShader identity, geometry/Layer/Unit/Source SHA, unhandled error 0 | NOT RUN |
| TC-218-A2-02 | `preflightSceneRoot → tagImportedTree → serializeSourceScene(CUSTOM_DTO) → Manifest/SHA/full validate → file write/read → restoreSourceScene` | 32MiB/100k/2M/depth128 불변; 원본·복원 ID/row matrix/WCS BBox ≤1e-5 | NOT RUN |
| TC-218-A2-03 | 동일 synthetic DXF/실 Nanum TTF를 별도 Chromium process/browser baseline과 비교 | scope/builder/renderer/source SHA/digest 및 geometry/ID/BBox/fresh-process restore | NOT RUN; **실 #212 Adapter E2E 별도 미실행** |
| TC-218-A2-04 | synthetic BLOCK DAG 2^18 확장, cycle, unsupported Entity, corrupt source, 16MiB cap | 사전 fail-closed, silent missing geometry 0, 노드 폭증 방지 | Unit/Playwright 코드 작성; NOT RUN |
| TC-218-A2-05 | isolated Debian/UID10001, --network none/read-only/capdrop/cpu2/ram1536m/pids256/tmpfs512m/timeout15m | 리소스 hard limit 안에서 실제 완료 및 late pageerror0 | Config 작성; NOT RUN |
| TC-218-A2-06 | OOM/kill/restart/subprocess race/late promise, 실제 User browser #212 path/한글 glyph image & unknown entities | 종료 뒤 비동기0, 안전한 실패, source↔render coverage/canonical CAD coordinate/origin/Stable ID 비교 | NOT IMPLEMENTED / NOT RUN |
| TC-218-A2-07 | PR CI Quality/Unit/Browser 2-shard/Greenfield/Signed/Legacy/Docker + 전용 a2-cpu-probe, required verify | 정확 PR HEAD 전부 SUCCESS, unresolved review0/behind0/mergeable | PR CI 시작 전 NOT RUN |
| TC-218-A2-08 | 신규 5MiB/20MiB+ 고객 DXF·2PC/GPU/원본/현장 Owner SLA, 외부 반출 금지 | #113/#193 별도 현장 서명/비공개 evidence ID | FIELD BLOCKED |

**GO 금지:** A2-01~07의 단계별 필요한 실제 증거(현장 A2-08은 독립 수용)가 확보되지 않음. 1e-5는 **합성 Browser 비교** 기준이지 산업 현장의 정확도 SLA가 아니다. P1-B/C/D 자동 기능/OCI/G7/업로드/권한/목록 기능 구현 0. [Issue218](Issue218.md).

---

## TC-216-R07 — Docker Buildx single-platform OCI label reader (2026-11-03)

- 기존 linux/amd64-only Buildx candidate `.Image`를 반드시 단일 config object로 파싱한다. `--format '{{json .Image}}'` 및 `jq`의 `.architecture/.os/.config.Labels` 검증 유지. map index `index .Image "linux/amd64"` 사용 금지. source commit·version·app/migrator role·linux-amd64 불일치 및 digest 이상은 공개 tag 승격 전에 HALT. Unit/PR CI + 실제 Main candidate registry 증거로 최종 판정하고 신규 시험 전 PASS 표기 금지.

---

## TC-216-RECOVERY — Immutable v0.58.1 GHCR 오류 복구·배포 후 게이트 (2026-11-03)

| TC | 검사 방법 | 합격·차단 기준 |
| --- | --- | --- |
| TC-216-R01 | Docker Buildx `imagetools inspect` 오류 모양: 정확 ref `ERROR: REF: not found`, partial, 혼합 timeout·AUTH | 정확 동일 ref 미존재만 absent; 일반 `not found`/AUTH/NETWORK 비밀 무출력·fail-closed |
| TC-216-R02 | App+Migrator 두 태그 존재/미존재/혼합 조합 | 기존 둘이면 SKIP, 모두 없을 때만 신규 pair 후보 허용, 한쪽만 있으면 ERROR/HALT; 기존 tag overwrite 0 |
| TC-216-R03 | Main Recovery Squash 정확 제목, path allowlist, tag SHA `bbd526...`, source `934e556...`, tree `2a8ed...` | 정확 match에서만 source_sha=934e, 근접 제목/다른 source/다른 tag/tree/운영 Runtime 변경은 HALT |
| TC-216-R04 | Original v0.58.1 tag commit checkout 및 OCI app/migrator candidate | 원본 `934e...` code/0.58.1 package, app+Migrate 양측 revision 동일 `934e...`, role 구별, linux/amd64, 이미지 digest 안전 검사 후 공개 version/latest |
| TC-216-R05 | PR CI full static/unit/Docker/Chromium/G7/required verify | 최신 HEAD에 대해 8/8 SUCCESS, Review thread unresolved0, Main behind/conflicts0 확인 후 Main squash |
| TC-216-R06 | Main GHCR 실 게시 후 OCI 확인, 정확 release source/tag 불변 | Main GHCR App `:0.58.1` 및 Migrator `:0.58.1-migrate` 실제 읽기 가능, 고유 digest/source/version/role/amd64, 기존 v0.58.0 불변. 결과 미검증이면 Issue #216 OPEN |

현 시점 PR CI/Main GHCR 복구 결과는 **NOT VERIFIED**. 실 데이터/고객 DXF·운영 .env/DB/Volume 및 #218 Worker/Queue 제외. [원장](FailureLedger.md).

---

## TC-216 — 0.58.1 immutable 릴리스 및 G7 Upgrade 수용 계획 (2026-11-03)

| TC | 검증 내용 | 수용 조건 |
| --- | --- | --- |
| TC-216-01 | Package/lock의 버전 및 v0.58.0 불변 | 0.58.1 동기화, old tag/digest 보존 |
| TC-216-02 | G7 registry 0.56→0.57→0.58→0.58.1 / 0.58→0.58.1 | 세 edge/한 edge 정확 COMPATIBLE, SQL migration 없음 |
| TC-216-03 | Schema ID/baseline/checksum/data/runtime 계약 drift·unknown·downgrade | 호환 위반 및 미등록 경로 fail-closed |
| TC-216-04 | 이전 0.58.0 synthetic DB/CAD→0.58.1, 0.56부터 전 구간 통합 | installId, DB bytes, Scene/Memo/Zone/Outline/Auth/Audit/Current, WAL·격리복구 보존 |
| TC-216-05 | GHCR 양쪽 version tag 존재/부재/부분, Main tag SHA mismatch, tag 재실행 | 양쪽 기존 SKIP, 모두 신규 후보, 부분 존재 FAIL, 404 외 불확실한 registry 응답 FAIL(G7_RELEASE_REGISTRY_CHECK_FAILED), mismatch FAIL, 이전 digest overwrite 금지 |
| TC-216-06 | 실제 두 OCI 후보와 게시 쌍 검증 | 동일 source·version, 다른 role/digest, linux/amd64, 정확 tag commit (Main 이후) |
| TC-216-07 | 기존 #209/#211 CLI pair·계획 승인·App 중지·백업·복구·분리 start | Python 회귀+G7 independent QA+Disposable Docker smoke |
| TC-216-08 | PR CI full | Static/Unit/Build/General Chromium 2 shard/Greenfield/G7 Signed·Legacy/Docker/Verify 전체 성공 |
| TC-216-09 | Main GHCR 실제 게시 및 v0.58.0 보존 | 새 0.58.1와 0.58.1-migrate digest+revision 확인 전 Issue 종료 금지 |
| TC-216-10 | 문서/리뷰/충돌/운영 경계 | 리뷰 미해결 0, Main behind/충돌 0, Ledger 기록·현장/Worker 별도 |

신규 issue216-release-contract 및 issue216-ghcr-workflow unit, G7 upgrade 통합/QA, host Python 회귀, GHCR Main Job이 관련 증거다. **현 시점 로컬 npm/TypeScript/Vitest/Playwright/Docker/OCI NOT RUN, PR CI 성공·GHCR 게시·현장 수용 NOT VERIFIED.** 사용자 요청에 따라 PR CI 시작 후 완료 모니터링 없음. [Issue216](Issue216.md).

---

## TC-208-A1-NOGO — CI #457 async DOM 의존 재현·명시 차단 및 부분 serializer 검증 (2026-11-03)

| TC | 방법 | 합격 조건 및 판정 범위 |
| --- | --- | --- |
| TC-208-NG-01 | `scene-node-converter-poc.test.ts`: Node `process.versions.node`, `window/document` 부재, 실제 committed TTF·합성 DXF/SHA를 `probeNodeScene`에 전달 | 반드시 typed `DXF_PARSE/SCENE_CONVERTER_UNAVAILABLE`, `NODE_DIRECT_DXF_STATUS=NO_GO_ASYNC_DOM_DEPENDENCY`. 실제 upstream `getFromPath` 호출 전 fail-closed; **부분 Scene 성공을 주장하지 않음** |
| TC-208-NG-02 | 정확 기존 `preflightSceneRoot` + `tagImportedTree` + `serializeSourceScene(CUSTOM_DTO)` + `restoreSourceScene`를 **직접 만든 Three Group/Line**에 실행 | manifest/source scope/digest/byte length 및 restored tree ID/count 일치. 이는 **파서 비의존 serializer 부분 시험**, DXF 변환/문자/INSERT fidelity GO가 아님 |
| TC-208-NG-03 | 기존 source SHA mismatch/16MiB cap/구조 오류/TTF·JSON 부재·손상/금지 확장자 주입 | 기존 정확 단계/allowlisted errorCode, 민감 Source·경로·stack 비노출. No Test skip/fake window/ignored rejection |
| TC-208-NG-04 | `npm run typecheck`, ESLint, full Vitest/Unit+Integration, Docker/Next/Browser/Greenfield/G7/required Verify | 신규 HEAD에서 0 unhandled rejections, CI green은 **NO-GO 정책/하위 serializer 테스트 수용만**. 실제 Server CPU-only DXF→Scene 가능성 수용 아님 |
| TC-208-FUTURE | 독립 Headless Chromium software render 또는 지원 Node 파서 PoC | 진짜 DXF LINE/TEXT/MTEXT/BLOCK/INSERT/WCS/layer/Stable ID DTO·restore 동일성, CPU·메모리·timeout, 0 latent unhandled, 격리/restart·보안 시험 필요; **NOT IMPLEMENTED/NOT RUN** |

#457 [실패 CI](https://github.com/planner77/layoutManager/actions/runs/41520729471)의 기존 962 assertion PASS / 4 비동기 오류와 새 실행을 반드시 구분한다. 이전 TC-208-A1의 'Node 실변환'은 이 라이브러리/Node 직접 방식에서 **실패로 판정**되었으므로 'expected NO-GO 테스트가 통과'했다는 이유로 GO로 치환하지 않는다. Headless/새 파서 게이트 통과 전 #208 AC-01/02, Worker/Queue/UI/배포/현장 #113/#193 미수용. [Issue208](Issue208.md), [FailureLedger](FailureLedger.md).

---

## TC-208-A1-FONT — CI #445 빌드 전 글꼴 입력 독립성/Node 실변환 재시험 (2026-11-03)

- CI Quality 순서 `npm run db:generate → typecheck → lint → npm test → npm run build`; Unit 단계에서 gitignored/빌드 산출물인 `public/fonts/CadKorean.typeface.json`을 요구하면 안 된다. `scripts/fonts.mjs`의 실제 입력 `public/fonts/NanumGothic-Regular.ttf`를 직접 명시 전달하고 `TTFLoader.parse → familyName/이름 메타데이터 정규화 → FontLoader.parse`를 메모리 내 수행한다. 합성 Scene DXF의 실제 `getFromPath`/CUSTOM_DTO/Restore는 계속 실행해야 하며 mock parser/skip/optional pass 금지.
- 음성 테스트: source digest 불일치가 font 로드를 앞서 실패, font 파일 부재·손상 TTF·잘못된 JSON typeface·확장자 거부 시 모두 `FONT_PREPARE/SCENE_FONT_UNAVAILABLE`(민감 경로/예외 원문 비노출). font 원본 크기 제한(`TTF 8MiB, JSON 32MiB`)은 PoC 자원 상한이며 기존 DXF/Scene 운영 상한 변경이 아니다.
- 재시험 Gate: 정확 HEAD `npm run typecheck`·`npm run lint`·`npm test`(145 suites와 합성 신규 unit)·Production Build·Docker·G7/Greenfield/General E2E 전체. **확인 전 PASS/Node CPU-only GO 불가.** 추가 실 DXF/브라우저 fidelity/Worker·G7 내부 권한·Queue·독립 OCI는 계속 미구현·미검증.

---

## TC-MENU-EXT — #127 후속 요구·상단 메뉴 연계 회귀 계획 (2026-10-27 작성, 후속 기능 회귀 **NOT RUN**)

| TC | 검증 범위 | 합격 기준 |
| --- | --- | --- |
| TC-MENU-EXT-001 (요구 분석) | 새로운/변경된 Viewer 기능 Issue 샘플과 #37/#49/#55/#56/#65/#71/#73/#81/#82/#85/#88/#90/#91 추적 | 각 해당 이슈에 `상단 메뉴 연계`의 화면/정확한 그룹·아이템/실행·Drawer/상태·권한·disabled 사유/AC가 있고, 불필요한 상단 항목도 근거를 기록 |
| TC-MENU-EXT-002 (그룹 명령) | Viewer `도면/보기/작업` 및 #56 JSON, #91 GLB/glTF, #65 Admin 항목 추가 시 | 상위는 메뉴를 실제 전개, item action/link/check/radio 동작, 빈/가짜 그룹·불필요한 상단 버튼 없음; 인가/G7/Admin·지원 Schema 불충족 시 disabled+사유, 조건 충족 시 실제 API 호출 |
| TC-MENU-EXT-003 (Drawer·Canvas) | #49/#55 생성 회전, #71/#73 외곽선, #82/#85 메모 도구/트리, 우측 Memo/Outline Tree 전환 | 각 메뉴→올바른 Drawer·세부 조작, open/close 10회 후 canvas DOM identity/원본 GET/Worker/Manager lifecycle·Selection/Undo·visibility 불변; desktop/mobile/320px·200% 접근성 |
| TC-MENU-EXT-004 (권한/렌더러) | Three↔dxf fallback·DWG, 미선택/대상 혼합, G7/Admin/Type API 인가 및 지원 Schema 조건별, Session/Role 회수 | 실제 renderer/ready/capability와 checked·expanded·disabled 사유 일치; 미인가 API/직접 URL은 서버 거부, 임시 메모 공유/영속 Export 우회 없음 |
| TC-MENU-EXT-005 (키보드/경계) | 그룹 Enter/Space/Arrow/Home/End/Esc/Tab, tooltip/메모 Search/복사 fallback/모달, CSS/native fullscreen | 한 Esc에 한 계층 닫힘, focus 복원/모달 trap, Canvas hit-test·도면/레이어/검색 회귀 0. #62 전역 운영 메뉴와 Viewer 그룹 혼동 없음 |

**상태:** PR #133 정적 문서·추적 검토는 TestReport에 별도 기록하며 실제 Viewer Unit/Playwright/E2E와 혼동하지 않는다. 위 항목은 **향후 해당 Issue 구현 PR에서 작성·실행할 Unit/Playwright/E2E 및 리뷰 체크리스트**이며 이 문서 변경만으로 테스트 실행/합격·현장 수용을 주장하지 않는다. #127 완료 당시의 실증 근거는 [TestReport](TestReport.md) U-ISSUES124-126-127-20261027, 후속 UI 정책은 [ADR-127](Decisions.md) 및 [Issues124-126-127](Issues124-126-127.md) 참조. 기존 자동 테스트를 삭제하거나 CI 미실행을 PASS로 대체 금지.

---

## TC-208-A0 — CI #442 TypeScript 정적 계약·Font fail-closed 재검증 (2026-11-03)

- **검증 대상:** `src/server/scene/node-converter-poc.ts`, `src/viewers/three-dxf-viewer/scene-serialization.ts`, `src/tests/unit/scene-build-diagnostics.test.ts`, `src/tests/unit/scene-node-converter-poc.test.ts`. 변경은 P1-A 실험 정적 계약에 한정.
- **정적:** `FontLoader.parse`의 `Parameters<FontLoader['parse']>[0]`를 무검증 `unknown`으로 전달하지 않는다. glyphs/boundingBox/familyName/resolution/metric shape를 런타임 guard로 확인하고 malformed font는 `FONT_PREPARE/SCENE_FONT_UNAVAILABLE`로 닫는다. `preflightSceneRoot`는 SceneBuildStats의 optional telemetry와 달리 `sceneNodes/geometryCount/attributeScalars/maxDepth`를 모두 `number`로 반환하며 compile-time required assignment를 검사한다.
- **실행:** `npm run typecheck` → `npm run lint` → synthetic `scene-build-diagnostics.test.ts`/`scene-node-converter-poc.test.ts` → 전체 Test/Build/Greenfield/Docker/Browser PR CI. 외부 민감 Font/CAD 입력값 공개 금지. 신규 CI 실제 PASS 전 검증 결과 `NOT VERIFIED`; Node direct parser/runtime/브라우저 parity GO는 별도 A1–A5 조건 충족 후 판정. 기존 권한·메모·구역·외곽선/Schema 변경 없음.

---

## TC-208-P1-A — Node CPU-only Scene 실제 변환 게이트 (2026-11-03)

| Test | Input / method | 합격 조건 |
|---|---|---|
| TC-208-A1 | Node Vitest + 실제 `sceneDxf` (LINE/CIRCLE/BLOCK/INSERT/TEXT/MTEXT), 실제 project font/three-dxf-viewer | DOM·window/WebGL 없이 Object3D·CUSTOM_DTO/manifest SHA·validator/restore; 실패면 Node direct NO-GO |
| TC-208-A2 | source SHA mismatch, 16MiB PoC cap, font unavailable | 안전한 phase+errorCode, 예외 전문/파일 경로 미노출 |
| TC-208-A3 | 상태 stage allowlist, unknown fail-closed, terminal 전이, backoff | JOB READY를 CurrentScene READY로 간주하지 않고 verified pointer 우선 |
| TC-208-A4 | 브라우저 #212와 동일 합성 input의 stable ID/WCS/layer/geometry/textIndex/DTO fingerprint 및 큰 INSERT | **미구현/NOT RUN**, 별도 실행 필요 |
| TC-208-A5 | 별도 CPU-only Worker OCI/Compose+UID10001/OOM/timeout/Storage+G7 Gate | **미구현/NOT RUN**, P1-B/D 후 실행 |
| TC-208-A6 | transactional enqueue/lease/2-workers/Auth revoke/READY CAS/목록·업로드 UX/E2E | **미구현/NOT RUN**, P1-B/C 후 실행 |

`src/tests/unit/scene-node-converter-poc.test.ts`와 `scene-build-job.test.ts`는 default Vitest suite에서 자동 실행한다. PR CI가 시작되어도 완료/합격을 보장하지 않는다. #208 AC01–09 완료 판정은 [Issue208](Issue208.md)/[TestReport](TestReport.md) gate 전체와 운영 #113/#193 구분 필요.

---

## TC-212-10 — Greenfield R3 Canonical Scene Artifact 상태 E2E 회귀 (2026-11-03 KST)

`typed-outlines.spec.ts`의 명시적 `원본 DXF로 Scene 생성/재생성`은 검증된 `three-dxf-viewer` renderer와 함께 `scene-status`의 `THREE_SCENE_ARTIFACT_READY` 및 `서버에 저장하기 전이므로 READY 상태는 아닙니다`를 확인한다. `FALLBACK_DXF_DISPLAYED_SCENE_FAILED`가 나타나면 정상 변환 성공으로 처리하지 않는다. 구 문구 `원본 DXF 변환 완료`로 상태 판별·복구하는 우회 금지. R3 원본 기반 외곽선·타입 변경/비활성·Scene 저장/교체·재접속·Reset·Audit/Source WCS 회귀는 그대로 유지하고 26개 Greenfield 및 다른 모든 PR 필수 Job의 실제 재실행을 요구한다. 확인 전 PASS 또는 현장 Scene 수용 선언 불가.

---

## TC-212-09 — TS18046/거절 Error 정적·런타임 일치 회귀 (2026-11-03 KST)

`scene-build-diagnostics.test.ts`의 untrusted `manager.load` 거절 값은 계속 `unknown`으로 처리한다. `ViewerLoadError` 런타임 `instanceof` 확인 및 부정 분기로 fail-closed 한 후에만 `stage/reasonCode/message`를 읽는다. spoofed `ViewerLoadError`·무허가 reasonCode·일반 `Error`가 모두 안전한 `adapter-load:LOAD`와 고정 메시지로 정규화되고 비밀 메시지를 누출하지 않아야 한다. `npm run typecheck` (strict), 관련 Vitest, 전체 PR CI(기존 Docker/Browser 포함)를 재실행한다. 실행/성공은 새 결과 확인 전 NOT VERIFIED. 기존 소스/현장 데이터와 UI/서버 인가/동작은 수정하지 않는다.

---

## TC-212 — 수동 Scene 변환·진단·직렬화 수용 게이트 (2026-11-02)

| TC | Synthetic/fault case | 기대 |
|---|---|---|
| TC-212-01 | 안전한 합성 소형 DXF/THREE Group·반복 중첩 Group/Line/Mesh, UTF-8 한글 TEXT/MTEXT fixture. 5MiB 미만과 20MiB 이상 실 파일은 별도 구간으로 관측 | 실 Object3D node/geometry/속성 숫자 집계, STABLE ref/Layer/WCS/geometry·dtype round-trip/manifest SHA 유효 |
| TC-212-02 | `CUSTOM_DTO` serializer `root.toJSON` spy throw; `THREE_JSON`은 기존 inspect | Custom에서는 중복 `toJSON` 호출0, 양 경로 무결성 보존; 오류 시 browser Artifact/서버 POST 없음 |
| TC-212-03 | 원본 SHA mismatch, 구조 오류, text index codepage, upstream font/parser 실패, DTO unsupported, invalid payload | 정확 stage+allowlisted errorCode. font/parser를 구별할 수 없는 경우 CONVERTER_UNAVAILABLE/UNKNOWN; cause 원문/Stack/URL/CAD 누출0 |
| TC-212-04 | Object3D node100k+/scalar2M+/depth128+/payload32MiB+ 경계 | 제한 즉시 명시 실패·실수로 상한 증가0·미완료 `ARTIFACT_READY` 금지 |
| TC-212-05 | Optional outline Worker timeout(30초), Worker/Renderer dispose 및 전환/재시도 | Optional warning/필수 직렬화 영향 분리, 중복 원본 GET/취소·stale 결과 회귀 |
| TC-212-06 | 수동 build에서 3D 변환 실패 + dxf fallback 화면 정상 | `FALLBACK_DXF_DISPLAYED_SCENE_FAILED`, save disabled/POST0, 서버 READY/Current pointer 보존 |
| TC-212-07 | 3D 변환·검증 성공/저장 권한 거부(401/403)/CAS(409)/Storage(503)/재접속 READY | Browser ARTIFACT_READY != 서버 READY. 서버 Source/SHA·권한·Revision·Audit 불변과 복구 안내 |
| TC-212-08 | 원격 PR CI 전체 + 20MiB+ 실제 사용자 DXF(사내 승인 환경) | Typecheck/Lint/Unit/Integration/General/Greenfield/G7/Legacy/Docker + 현장 PC/GPU/자원 프로파일 수집. 두 Gate 분리 |

`src/tests/unit/scene-build-diagnostics.test.ts`, `src/tests/unit/scene-loader.test.ts`, 기존 `scene-custom-dto.test.ts`, `viewer-source.test.ts` 및 Playwright Viewer spec 연결. CI/현장 실측 전에는 **NOT VERIFIED**. Root DESIGN.md 없음: Architecture/Decisions/Issue212를 계약 정본으로 사용. [TestReport](TestReport.md)/[FailureLedger](FailureLedger.md).

---

## TC-211-P2 — 실패 Run #436 및 Codex Chain 리뷰 보완 (2026-11-02)

- **TC-211-P2-01:** `standalone.test.ts` GF-109-CI-CONTRACT는 Docker workflow의 실제 첫 `g7-deploy.py ... status/plan/execute --approve-plan` → 최초 관리자 코드 → CAD create → stop → `plan --operation start/start --approve-plan` → stop → 기존 migrator 재실행·app → verify 순서를 보장한다. 관리자/영속 검증 또는 실제 Docker Job을 skip하지 않는다.
- **TC-211-P2-02:** #209 helper가 정상 `steps:["COMPATIBLE","COMPATIBLE"]`을 순서대로 전달하고 privatePath/secret 필드를 거절. 단일 문자열, 원시 경로/객체, 64개 초과 단계 등 비허용 배열은 BLOCKED·stdout 유출0.
- **TC-211-P2-03:** 실제 #209 HostTests.invoke 출력 → #211 `upgrade()` subprocess 응답 파싱을 연결하여 등록 chain이 사용자에게 그대로 표시되는지 검증. `steps` 누락/빈 Upgrade chain/결정과 어긋난 MIGRATION/잘못된 planId는 `G7_DEPLOY_UPGRADE_CHAIN_INVALID`.
- **TC-211-P2-04:** 기존 호스트 Writer0/Volume/Registry/Backup/restore/Schema planId·Greenfield 영속 Docker smoke 변경 없이 재실행; 원격 CI 실제 완료 전 PASS 주장 금지.

---

## TC-211 — 통합 배포 Host CLI (2026-11-02)

| 케이스 | 기대 | 게이트 |
|---|---|---|
| TC-211-01 missing/기존 empty/기존 nonempty Volume | read-only 조회·미존재 생성0·잘못된 채택0·정상 상태 구분 | Python mocked Docker + disposable named volume smoke |
| TC-211-02 .env Source 누락, image ID/role/version/source/arch mismatch | BLOCKED / 필드별 nextAction / 변경0 | #209 inspect_pair 재사용 + Python 단위 |
| TC-211-03 동일 릴리스 running/no-op, stopped→승인 start | 원본/설정코드 재작성0, health/업무 PASS 미선언 | Python unit + Compose smoke |
| TC-211-04 compatible 0.56→0.58 전체 edge | #209 backup/quiescence/WAL/manifest/Scene/Memo/Zone/Outline/Audit 보존, App STOPPED | 기존 #209 실 이미지 Docker smoke 재사용 |
| TC-211-05 Synthetic Schema DDL | 상위 exact Host 지문 + 하위 exact engine planId, 중복 DDL0 | Python delegation + #209 합성 migration 시험 |
| TC-211-06 no source, volume/project/network conflict, foreign writer, hold, stale plan, tag retarget | 정확 BLOCKED·원본 변경0·관리자 강제 중지0 | Python mock/fail-closed + Docker smoke |
| TC-211-07 separate start | 승인 이후 동일 image ID·health 관측, 업그레이드 후 App STOPPED 유지 | Docker compose stop/start + Python |
| TC-211-08 secret/readonly | 민감정보 및 내부 경로 전문 stdout/CI 0; WAL sidecar/Volume list/DB/SHA 원본 불변 | Python policy/기존 #210 WAL Docker smoke |

필수 CI: `python3 -m py_compile src/scripts/g7-deploy.py src/scripts/test_g7_deploy.py`, `python3 src/scripts/test_g7_deploy.py`, #209 기존 Docker runtime/Greenfield/Legacy/정적·Unit. 성공 판정 전 CI Run/Job 증거 확인 필요. 운영 현장 별도 #96/#113/#193.

---

## PR #210 P2 — TC-209-RO-WAL (2026-11-02)

- **RO-WAL-01:** 실제 Docker read-only mount, WAL header·완료 checkpoint·sidecar 없음인 정상 Greenfield에 `preflight/plan/status` 성공. 원본 DB/manifest/CAD SHA·mode·directory entries 전후 동일, 원본 WAL/SHM 생성0.
- **RO-WAL-02:** 활성 writer의 WAL에만 최신 committed row가 있는 fixture는 이를 반영하거나 안전하게 거절한다. main DB만 읽은 stale 성공은 금지. 기존 WAL/SHM hash·상태 검증은 writer 변경과 구분한다.
- **RO-WAL-03:** copy 중 원본/identity 변경·sidecar 생성/복사 실패는 fail-closed 및 temporary cleanup; symlink/권한 오류 거절. `immutable=1` 우회0. read-only source recovery set 검증도 동일 경계로 확인한다.
- **RO-WAL-04:** 기존 upgrade/fault+Auth focused·Typecheck/Lint, Migrator COPY/CLI smoke, actual readonly container 검증. 원본 증거를 보존하고 source 변경 후 PR CI는 시작만 확인한다.

---

## #209 — Greenfield upgrade 검증 계획 (2026-11-02)

아래는 실행 계획이다. 실제 결과·실패/재시험·미실행은 TestReport/FailureLedger에 별도 기록한다. 모든 DB/CAD/backup/restore는 disposable 합성 fixture이며 운영 볼륨을 사용하지 않는다.

| TC | 요구/Issue AC | 검증 및 합격 기준 |
| --- | --- | --- |
| TC-209-01 | FR01–03 / AC1 |0.56.0 valid zones manifest+DB→0.57.0 선언 회귀. 기존 exact 비교의 RED 확증; User/Grant/Session/Audit, UUID/Version/Current/삭제 암호 trigger, DXF/Scene/메모/외곽선/구역 rows·links·SHA 사전/사후 보존. 변경 포함 새 릴리스까지 chain도 검사 |
| TC-209-02 | FR01 / AC2 | 빈 설치 및 여러 번 동일 릴리스 restart 멱등/설정 코드·installId 유지; marker 없는 비빈/Legacy/불완전 최초 설치·DB drift·손상 차단 |
| TC-209-03 | FR02 / AC3 | 내부 fixture 동일 Schema 다음 release·Schema forward edge·전체 chain skip 성공. 미지원/역방향/cycle/동일 Schema 비호환 contract/누락 중간 edge 거절. runtime read 지원이 migration 승인으로 승격되지 않음 |
| TC-209-04 | FR04 / AC4–5 | 이미지 repo/version/role/digest/source/architecture 불일치, volume/UID/permission/symlink/hardlink/기존 lock·hold·동시 실행·App 미정지 거절. schema plan 승인 없음/다른 hash/변경 snapshot에서 DDL0 |
| TC-209-05 | FR03–04 / AC4 | WAL 포함 DB backup 및 CAD/Scene·manifest recovery set→새 빈 대상 실제 restore→quick_check/FK/schema/비밀번호 guard 및 rows·files hash 일치. 백업 공간 부족/복사 실패/수정·누락 파일/불완전 snapshot은 적용0 |
| TC-209-06 | FR05 / AC4 | backup 전/후, SQL 중간, SQL commit 후, manifest rename 전/후 강제 종료·오류 injection. 기존 데이터 보존, journal 상태와 App gate 차단 정확; 재실행 성공 또는 RESTORE_REQUIRED를 실제 증명. 타 작업 lock 제거0 |
| TC-209-07 | FR05 / AC4–7 | restore 손상 세트/다른 install/잘못된 대상/비빈 target 거절; 복원 성공 후 이전 이미지 contract/조회 확인. 원본 미변경, live 자동 rollback·downgrade0 |
| TC-209-08 | FR06 / AC5–7 | CLI preflight/plan/apply/status/restore와 structured safe diagnostics(code/stage/retry/action), 알 수 없는 오류도 SQL/전체 경로/Secret/code/DB·CAD bytes 노출0; S3/Expert unsupported |
| TC-209-09 | FR03,06 / AC1,6 | 실제 Greenfield browser 로그인/권한/조회/쓰기·원본/Current·업무 연결 회귀 및 Auth/Legacy 격리. Docker App+Migrator/tsx/native/Compose 최초설치→기존 설치 upgrade→restart→health/CRUD |
| TC-209-10 | 전체 / AC6–7 | Typecheck/Lint/전체 Unit·Integration/Build 및 필수 CI gate 유지. Docker closure·업그레이드 smoke CI 포함; guide 명령/승인·장애·격리복원 절차 검토. PR CI 시작과 완료 성공·GHCR·운영 수용 구분 |

미래 Schema fixture는 실제 DDL 변경·pre/post condition·검증된 backup·정확 plan 승인·실패 복구를 실행해야 하며 planner 분기 Unit만으로 AC3/4를 PASS 처리하지 않는다.0.56→0.57은 새 엔진의 합성 회귀이고 기존0.57 이미지가 이미 수정됐다는 증거가 아니다. 최초 Manager 설계→Developer 구현/시험→독립 QA→Manager GO/재작업 순서를 유지한다.

---

## #204 / #202 — 구현 전 수용 계약 (2026-11-02)

| TC | 준비·동작 | 필수 기대 |
| --- | --- | --- |
| TC-204-01 | 5단계 일반 master를 2회 이상 rename; 참조·비활성 node 포함 | 동일 UUID/부모·관련 FK, 새 이름 표시·재조회; 참조 상태는 rename 차단 사유 아님 |
| TC-204-02 | trim/NFC 중복·다른 부모 동명·빈값/긴값·미분류 rename | 형제 중복·잘못된 이름·미분류는 기존 오류, 다른 부모 동명 허용; 실패 원자성 |
| TC-204-03 | Current/여러 Version/메모/구역이 연결된 계층 rename | ID/관계/Current/nextVersion/원본 SHA·bytes·사용자 도면명 보존, 새 세션·재조회 후 목록·상세·Viewer 경로 최신 이름 |
| TC-204-04 | G7 signed Master PATCH 정상/미인가 Site·Role·CSRF/Origin 실패 | 서버 인가·Audit 보존과 Audit 실패 rollback; 이름만 변경 시 active/kind 미전송으로 타 세션 상태 보존 |
| TC-202-01 | 제목/본문 각각 일치·둘 다/여러 메모·불일치, 파일명/설명/위치/형식 AND | Version 1행, 정확 total/page, literal %/_/따옴표·NFC/영문 case 정책, 안전한 snippet |
| TC-202-02 | Current/과거/Current 없는 층, pageSize·페이지 이동·toggle | 기본 Current/전체 정책, URL 조건 유지·page reset; API current=false는 여전히 비Current만, nonblank memo API 요청도 동일 G7 인가 적용 |
| TC-202-03 | G7 OFF/익명/만료·회수/다른 Site/Grant 없는 Admin/활성 Site 조건 | nonblank 검색 거부 또는 실제 허용 Site만, 결과·total·preview 누출0; 빈 조건은 기존 공개 목록 |
| TC-202-04 | 삭제·숨김·SHA 불일치·여러 버전 메모; 입력 중복/100자 초과/C0/C1 | 삭제·SHA 불일치 제외, 숨김은 #90 정책, 변조 거절; 제목/본문 외 그룹명만 일치는 제외 |
| TC-202-05 | 기본 검색폼·결과 0/오류/재시도·reload/back·preview 링크 | max3 plain text snippets/Version, 320px·한글/다중행 안전 표시, 정확 일치 count/Version+Memo deep link와 WCS focus; 클릭 후 #88 재인가 |
| TC-202-06 | 합성 메모 1k/10k/100k, 같은 Version 집중과 다수 Version 분산 | SQL 실행계획·시간·결과 행/count/preview 상한 기록, 전체 메모 JS 적재·CAD fetch 없음; 운영 SLA 추정 금지 |

구현 추적: TC-204-01/02/03은 `tests/integration/master.test.ts`, `zone-runtime.test.ts`와 `tests/e2e/master.spec.ts`, TC-204-04는 `tests/integration/g7-runtime-cad.test.ts`에 연결한다. TC-202-01/02/04 및 고정3 SELECT는 `tests/integration/drawing-memo-list.test.ts`, TC-202-03은 `memo-search-auth.test.ts`, TC-202-05는 `tests/e2e/drawing-memo-list.spec.ts`와 `tests/greenfield-e2e/zz-drawing-memo-list.spec.ts`에 연결한다. TC-202-06은 `src/tests/benchmark/drawing-memo-search-benchmark.ts`의 1k/10k/100k 분산·단일 Version 집중 데이터와 page25/100 비교다. 실측 후 선정한 임시 회귀 목표는 같은 환경의100k·두 분포·page25/100에서 warm3회 median100ms 이하이며, SQL 외 HTTP/Auth/render/운영 SLA와 구분한다. 위 tests 경로는 모두 src/ 아래이며 실제 실행 결과는 TestReport를 따른다.

구현 파일→TC→실제 결과를 TestReport에서 연결한다. Typecheck/Lint/전체 Unit·Integration/Build, 관련 일반·signed G7/Greenfield 브라우저 및 기존 Legacy 회귀를 검증한다. 독립 QA는 별도 결과 디렉터리/fixture로 실행하며 동시 Playwright artifact 충돌을 방지한다. 실패는 FailureLedger에 원인·수리·재시험을 누적하고 미실행을 PASS로 기록하지 않는다. 새 PR CI는 시작 후 모니터링하지 않는다.

---

## PR #200 / #196 CI·P2 리뷰 수리 계획 (2026-11-01)

[Issue196 수리 계약](Issue196.md#pr-200-ci리뷰-보완-계약-2026-11-01)의 AC-Z196-R1~R5 / TC-Z196-REPAIR-01~05를 따른다. 기준 실패 Run `41309924909`, HEAD `9f88d8e`: General Shard 2의 원본 GET 중복 및 OFF Zone 503 console error, Aggregate 후속 실패다.

기존 `workflow.spec.ts`와 held-font `TC-126-RECOVERY`를 수정 전 재현한다. OFF에서는 실제 Zone 요청 0/console errors0, ACTIVE에서는 최초·갱신 transient failure 후 데이터 제거+도달 가능한 Retry+동일 Canvas 복구, fallback 승인 metadata 조회, stale Version/actor·401/403 fail-closed를 검증한다. 원본 성공 GET **정확 1회** assertion과 나머지 abort/Canvas·late callback 검사를 보존한다. 오류 필터/횟수 허용 확대/수명주기 재시작으로 시험을 우회하지 않는다.

결정적 보완 probe는 첫 content의 실제 body 완료 뒤 반환 Promise만 지연하고 network 완료1→manual escape→Promise 해제 순서로 경합을 만든다. 기존 pending Source dispose에서 RED를 확인하고 동일 Version renderer-only 전환의 Promise 공유 수정 뒤 성공 GET1을 확인한다. Version 변경/full reload/source 오류 retry의 fresh Source·취소 정책은 별도 회귀한다.

관련 정적·Unit·Browser/Build 및 독립 QA 이후 Manager가 수용한다. 새로운 PR CI는 시작까지만 확인하고 완료 모니터링은 생략한다. 과거 다른 Job PASS·새 CI 시작·합성 복구를 최신 전체 CI 성공/현장 #113/#193·배포 완료로 표기하지 않는다. 실제 결과와 재현 실패도 TestReport/FailureLedger에 분리 기록한다.

---

## #196 의미론적 구역 Z0–Z4 검증 계획 (2026-11-01)

[Issue196 요구사항→AC→시험 추적](Issue196.md#요구사항ac시험-추적)의 TC-Z196-01~08이 신규 기준이다. Geometry/Snap·metadata CRUD/멱등/409·3단계 트리/포함·click vs focus·Version/Reset·G7/DB 무결·Panel lifecycle·전체 회귀를 각각 실제 Unit/Integration/Playwright로 연결한다. 부모의 오목 경계를 가로지르는 edge, parent 축소 시 자식, 참조 중 category/parent 삭제, stale Scope/actor 응답, 두 Reset mode 후 stale PATCH, V2 미매핑은 필수 부정 시험이다.

Root/Developer 구현 후 별도 QA가 정확 최종 tree를 검증하고 Manager가 완료/재작업을 결정한다. Typecheck/Lint/관련 Unit·Integration/Build 및 필요한 General/G7/Greenfield/Legacy Browser·Docker empty baseline을 실행하고 실패·수리는 FailureLedger, 결과는 TestReport에 기록한다. PR CI는 시작 후 모니터링하지 않는 사용자 범위이며 완료를 추정하지 않는다. synthetic PASS는 #113/#193 실제 DXF/GPU/2PC·운영 수용의 대체 근거가 아니다.

---

## TC-197-REV — 리뷰 지적과 Main 충돌 회귀 (2026-11-01)

| TC | 실행 및 입력 | 기대 |
| --- | --- | --- |
| TC-197-REV-P1 | 임시 Git repo의 `src/Dockerfile` → `README.md` rename, `git diff --no-renames --name-only -z` | 구/신 경로 모두 포함, full=true 및 baseline=true |
| TC-197-REV-P1B | 실제 workflow diff 명령·비정상 rename 포함 문서-only 분류 | 소스 삭제를 docs-only로 오인하지 않으며 기존 NUL/fail-closed 검사 유지 |
| TC-197-REV-P2 | Quality의 artifact upload + Browser 3개 download 이름 비교 | 모두 `production-build-<run_id>`, run_attempt 비의존, overwrite:true |
| TC-197-REV-P2B | full rerun/failed-only rerun | 성공한 Quality의 TAR 재사용, 새 실행 후에야 재실행 검증 PASS 주장 가능 |
| TC-197-MERGE | main #76 AGENTS/README/FailureLedger/TestPlan/TestReport + Issue76/Operation | Main 원문 보존·#197 서두 유지, branch behind0, mergeable clean, 운영/Source 영향 없음 |
| TC-197-GATE | 새 정확 HEAD PR CI | Scope/Quality/Shard2/Greenfield/Runtime-Legacy/Docker/Verify 전부 SUCCESS |

기존 성공 [Run 41302441739](https://github.com/planner77/layoutManager/actions/runs/41302441739)은 보완 전 `946b1e42c49a3e5806c019d073acac15ab43bfd5`에만 유효. 새 CI는 별도 실행 결과 전까지 NOT VERIFIED.

---

## TC-197 — PR CI 최적화 6건 검증 (2026-11-01)

- Scope unit: `python3 .github/scripts/test_pr_ci_scope.py`; md-only는 full=false/baseline=false, code+docs true/false, Dockerfile/lock/Workflow true/true, manual true/true, empty/깨진 NUL·비정상 path 반드시 실패.
- Reporter unit: `node --test .github/scripts/report-playwright-duration.check.mjs`; nested suites, attempt 합산·최종 상태·markdown escape/invalid report.
- PR 일반 E2E `--shard=1/2`, `--shard=2/2`: 2 Shard의 total/union은 변경 전 suite 전체와 동일(현재 #194 148개 참고), Worker=1, shard별 DB/경로 분리; 하나라도 실패하면 최종 `verify` 실패.
- G7 Greenfield 22개, signed/runtime 1개, Legacy Migration 1개와 General E2E 모두 정확 HEAD의 같은 TAR 복원 후 수행. `npm run build`은 quality에서 1회; Browser Job에는 재빌드 금지.
- Docker Baseline condition true: #28/#66/#67 size/Layer SHA/closure/Audit 수행; false: 위 비교만 생략하고 Web+Migrator native, invalid migration, Compose startup/restart/health/static 모두 수행. Cache miss/장애 시 재빌드 가능, 검증 필수.
- 문서 전용 PR에서는 GitHub required check `Typecheck, lint, test, build, E2E`가 성공하되, 코드/Workflow PR에서는 중량 Job이 하나라도 skipped/failure면 실패. Main CI metadata-only helper 수정은 GHCR skip(별도 Run으로 검증).
- 테스트 JSON/Job Summary 상위 10개 slow cases와 원본 artifact 확인. 이전 #159/#194 증거와 동일 SHA/성공 Run의 실행시간을 비교하되 예상 시간을 결과로 기재하지 말 것. 상세 [CIOptimization](CIOptimization.md).

---

## PR #194 CI 보완 — TC-E2-E2E-001 포커스/단축키 회귀 (2026-11-01)

- 실패 기준: HEAD `e9c20d446a180eb69e31a07d4457134558221490`, Run `41293959571`, Verify `124810809243`, General E2E 147 PASS / 1 FAIL. 이름 input의 Ctrl+Z 관측값이 `pending`으로 남음. 이전 ESLint 실패와 구분한다.
- AC: 실제 Browser에서 메뉴 닫기→도구 패널→입력 포커스가 확정된 뒤 native Ctrl+Z 이벤트/기본 동작 비차단과 생성 이력 불변을 검증한다. pending·blocked 모두 실패해야 하며 retry/timeout 증가/규칙 완화로 통과시키지 않는다.
- 재현/검증: 기존 실패 테스트 집중 실행 및 필요 시 동일 포커스 경쟁을 결정적으로 재현. 수정 후 해당 파일·기준정보 트리/Current 회귀, Typecheck/Lint/Unit/Build를 실제 실행하고 독립 QA가 점검한다. 정확 명령/결과는 TestReport·FailureLedger에 기록한다.
- 후보 버전 0.55.3 유지(기존 PR의 시험 보완). 최종 commit push의 synchronize로 PR CI를 시작하고 완료 모니터링은 생략한다.

---

## TC-191 — 위치 기준정보 단일 트리/상세 UI 회귀 (2026-11-01)

| ID | 절차 | 기대 |
|---|---|---|
| TC-191-UNIT-01 | business-unit/product/SITE·LEGAL_ENTITY/building/floor fixture 빌드 | 불변 type:id, 부모·조상·전체 경로·Site 종류·미분류 반영 |
| TC-191-UNIT-02 | 자식 검색/대소문자/미검색/검색 해제 | 일치 노드+조상, 검색 중 임시 확장, 기존 expanded 불변 |
| TC-191-UNIT-03 | 자신·중간 조상 active=false | 직계 하위 추가 비허용 |
| TC-191-INTEGRATION-01 | 부·제품·Site·동 비활성, 직접 POST/재활성 | INVALID_PARENT 409, DB 무변경·트랜잭션, 복구 후 생성 성공 |
| TC-191-E2E-01/02/04/05/06 | /masters 전체 계층 CRUD, kind, 검색, 비활성, 삭제 409, 이력 link, 방향키, 390px | ID/경로 유지, 오류 Draft 보존, 1열 적응형, 키보드·ARIA |
| TC-191-E2E-03 | Empty GET, 미검색, GET 503→재조회 | 안내 구분, stale tree 비표시, 오류 복구 |
| 회귀 | 기존 TC-MASTER-002/003/005/007, G7 runtime, Greenfield bootstrap, Legacy migration | Server Session/Site Grant/CSRF/Audit, Current/UUID/원본·Upload 재분류 영향 없음 |
| PR CI | Typecheck, ESLint, Vitest, Build, General/G7/Greenfield/Legacy Browser, Docker | 정확 HEAD·Run/Job 성공 확인 전 NOT VERIFIED |

[구체 계약](Issue191.md). Owner CI 모니터링 생략 요청으로 실행 직후 결과를 PASS로 기록하지 않는다.

---

## TC-EPIC-81-160 — Memo/Scene 교차 합성 검증 (2026-11-01)

| ID | 입력·행위 | 기대 결과 |
|---|---|---|
| TC-EPIC-81-160-01 | 같은 Scope/Origin/ID이면서 기하·transform이 상이한 2개 Target, 기존 선택·reconcile·reposition·유일 대상 복구, Viewer KEEP 서버 저장 전 확인 | candidate 0/nearest null/current choice false; 마지막 WCS/BROKEN, reposition mutation 0, 유일 Ref 아닌 경우 영속 PATCH 이전 거절, 복구 시 같은 ID ATTACHED |
| TC-EPIC-81-160-02 | reset expected A/B, observed B/A·A/A·A/누락·A/C·stale revision | B/A만 true, 중복/누락/미등록/stale 모두 false, DB 원자 Reset 불변 |
| TC-EPIC-81-160-03 | PR CI Typecheck/Lint/Vitest/Benchmark/Build/General·G7·Greenfield·Legacy E2E/Docker | 정확 HEAD·Run/Job 증거 기반 판정; 현장/GPU/2PC/Owner GO 제외 |

대상 `src/tests/unit/memo-session-snap.test.ts`, `memo-anchor-origin-reset.test.ts` + 기존 CI 전체 게이트. 신규 PR CI 결과는 관측 전 **NOT VERIFIED**. [수용 기준](Epics81-160.md).

---

## 2026-11-01 TC-186 추적 변경 (PR #189 완료, 현장 #190 OPEN)

- TC-186-01~06: HEAD `dc8e7c3a0c023272e2fa723a9abe35627efdd35a` [Run 41278134690](https://github.com/planner77/layoutManager/actions/runs/41278134690) Verify/Docker **SUCCESS**로 코드/합성 게이트를 수용한다. [#186](https://github.com/planner77/layoutManager/issues/186)은 Owner Managed 행정 완료.
- TC-186-07 및 기존 #186 미체크 필드/Heap/2PC/Owner SLA는 전부 [#190](https://github.com/planner77/layoutManager/issues/190) `OPEN/BLOCKED`로 이관한다. 현장 수치·GPU/VRAM·누수 원인/2PC/Backup·Restore 승인은 PR CI와 별개이며 완료 주장 금지.
- Main CI [41280051780](https://github.com/planner77/layoutManager/actions/runs/41280051780) 시작, GHCR 게시/digest `NOT VERIFIED`.

---

## TC-186 — Memo frame/heap 원인 격리 (0.55.1 PR-C, 2026-11-01)

| TC | 대상 | 판정·증거 |
| --- | --- | --- |
| TC-186-01 | `tests/unit/memo-screen-projection.test.ts` | `THREE.Vector3.project` 기준 WCS→CSS XY/dpr 독립·NaN/±1e12/viewport invalid, 100핀+1후보 한 번 batch, preview override/culling/stable no-op |
| TC-186-02 | 기존 Viewer/Canvas gesture | 44px hit area/클릭/5px drag/ESC/keyboard/320px touch, selected pin·WCS, original Canvas manager 유지. R4/R5 E2E 회귀 |
| TC-186-03 | `tests/e2e/issue174-memo-performance.spec.ts` | 1k·10k synthetic LINE+100핀, 0/100-visible/100-hidden 각 30 sample 같은 pan, p50/p95/max/>16.7ms를 각 코호트별 기록. 3종 모두 **비교용 진단값**; Owner SLA 미정 |
| TC-186-04 | 같은 test, CDP | 1차·2차·3차 unload 뒤 GC `Runtime.getHeapUsage`, `Memory.getDOMCounters`(지원 시), Worker 0/7종 app window listener baseline. CDP handler release, Canvas handle dispose 여부 분리 |
| TC-186-05 | Session snap / PERMISSIONS | Candidate 20k/100 limit, multi-choice/preview, KEEP/DETACH/BROKEN/Undo/Redo/동일 ID 복원, signed G7 #172 공동 수정/삭제 정책 및 서버 CAS/Audit |
| TC-186-06 | Full gates | Typecheck, ESLint, Vitest, General/Greenfield/Auth/Legacy Playwright, Next production build, Docker + CI 비교. 실제 실행 Run·Job 결과를 확인 전 PASS로 기록하지 않음 |
| TC-186-07 | Owner field, **별도** | 동등 PC·GPU·Chrome 조건 1k/10k/100k 실 DXF, 단일 Viewer 혼합 Memo/Target, 2PC/BACKUP, frame/heap/VRAM/SLA 반복·비공개 증거. #96/#113/#186 종료 전 합성값을 승인값으로 대체 금지 |

GC/Inspector/Next route cache/Three/WebGL/DOM 요소 수가 다른 측정치이므로 단일 Heap delta로 누수 확정하지 않는다. 임의 성능 threshold를 CI에 넣지 않고 *정확한 workload 비교*와 필수 기능/자원 정리 assertion을 유지한다. 실 기준 정의 전에는 합성 통과만 자동 판정할 수 있다.

---

## TC-172 — 메모 공동 수정 / 작성자·Site Admin 삭제 및 Reset (0.55.0 PR-B, 2026-11-01)

| TC | 자동화/설비 | 기대 결과 |
| --- | --- | --- |
| TC-172-01 | Integration `typed-outline-runtime.test.ts` 실제 G7 세션 A/B | A 작성, 동일 Site Editor B의 text/move/metadata 성공. `createdById` 불변, `updatedById=B`, WCS 명시 이동, Revision CAS/Audit |
| TC-172-02 | 동일 시험 / 2개 작성자 및 Admin | B DELETE 403/행·성공 Audit 불변, A DELETE 성공, 해당 Site 권한 없는 Admin 403, Site Grant 부여 후 Admin DELETE 성공·soft delete |
| TC-172-03 | Signed G7 실 거래 | Reader/다른 Site/권한 회수/세션 revoke·만료/CSRF/Origin·forge actor/role 거부, stale·동시 CAS 1 SUCCESS/1 CONFLICT |
| TC-172-04 | GET/Viewer | `actorId/canDeleteAny` 현재 인가 GET 값, 비작성자 Editor Delete disabled·server recheck, 영속 Memo 검색/Reload 후 삭제 비노출, OFF/권한 실패 격리 |
| TC-172-05 | Anchor/Reset Integration | B attach/reposition KEEP/DETACH, SOURCE_ONLY 타 작성자 Anchor BROKEN 허용, ALL mixed authors Editor 403/원자 rollback·Site Admin 성공 |
| TC-172-06 | Greenfield Browser `memo-collaboration.spec.ts` | 독립 브라우저 A(Admin 소유자), B(Editor 같은 Site) 로그인을 분리. B Viewer 편집·삭제 disabled 및 실제 DELETE 403, A DELETE 후 B reload에서 비노출 |
| TC-172-07 | 기존 전체 자동 게이트 | Typecheck/Lint/Vitest/General E2E/Greenfield/Auth/Legacy/Docker. 현재 HEAD의 PR CI Verified 결과 확인 전 PASS로 판단 금지 |
| TC-172-08 | Owner 사내 전용 | 신규 빈 Greenfield 2 PC, 실제 세션/권한 회수/Audit/백업·복원·HTTP LAN 경계, #96/#113의 별도 signed 현장 증거 |

기존 Group 생성/이름 변경/삭제는 그룹 작성자 전용이며 그룹 삭제의 타 Memo 미분류 이동은 DELETE가 아닌 메타데이터 EDIT로 검증한다. 실 CAD/기밀 자료는 CI에 올리지 않는다. `DESIGN.md`는 없으므로 Architecture/Decisions/AGENTS가 설계 정본.

---

## 0.54.1 Epic #37/#49/#50 통합 회귀 계획 — CI 요청 전

| TC | 대상 | 기대 |
| --- | --- | --- |
| TC-EPIC-37-49-UNIT-001 | tests/unit/viewer-command-link.test.ts | disabled·빈 href·비링크 차단 및 유효 링크 유지 |
| TC-EPIC-37-49-E2E-001 | tests/e2e/issue37-49-epic-regression.spec.ts | Viewer Layer/Tree/Canvas 격리, GENERATED 회전/Undo·Redo/JSON, SOURCE mixed 거부, 원본 SHA 불변 |
| TC-EPIC-50-E2E-001 | tests/greenfield-e2e/operations-logs.spec.ts | 타임라인 저장소 503 후 목록 유지·단계 폐기·재조회와 기존 권한 철회 차단 |

기존 Unit/Integration, 일반 Chromium E2E, Greenfield/Auth/Legacy와 Typecheck/Lint/Build는 PR CI workflow 대상. 현재 새 TC의 실제 실행 및 PR CI 성공은 NOT RUN/NOT VERIFIED. 운영 CAD/Volume, GPU/현장, GHCR는 해당 증거와 구분한다.

---

## R5b 최종 수용 checklist (0.54.0, 로컬 코드·합성 수용 완료)

| Gate | 실제 상태 / 완료 기준 |
| --- | --- |
| Memo-only/혼합·새 Loader·actual PNG·upright 한글·메타데이터·320px/fullscreen/AUTO | QA 집중3 PASS, dark glyph/방향·Generated2 혼합 및 개인정보 key 검사를 보완함. TestReport 실제 capture 기준 |
| SESSION/BROKEN·Translate/Rotate/Undo·stale encoder | Root 새 집중2 PASS20.1초; 최종 전체146에 포함 |
| 실제 서버 Memo 인가·actor A→B→A·row revision·403 복구 | 최종 전체 Greenfield21 PASS에 positive Reader export와 회귀 포함 |
| font/Canvas/PNG 실패·취소·비중단 mutex·자원/heap | BUILD2 lifecycle11 PASS, 반복10회 및 heap 한계 공개; 직접 GPU dispose/장기 leak-free 주장 없음 |
| 상한·metadata·core unit | 전체131 files/883 PASS367.83초, 경계/사전 할당·회귀 포함 |
| 실제 합성 크기 계측 |1k/10k LINE+10Memo load2 PASS; coordinator/Loader/consumer 시간·bytes·단일 GC heap 구분 |
| Build/static | BUILD2 PASS; 최종 전체 typecheck PASS·whole lint0 errors/기존9 warnings 확인 |
| 일반 CAD 전체 회귀 | 중단144는19 PASS/1 interrupted/124 NOT RUN. 새 최종146 PASS/0 FAIL/0 SKIP·interrupted13.4분; focused 합산 없음 |
| Auth/Legacy | owned controlled Runtime Auth1 PASS21.1초, Legacy1 PASS29.9초 |
| 문서·게시 전 검사 | .54 문서 갱신 및 Manager LOCAL ACCEPT/Draft GO 완료. Root staged/secret/remote/exact-tree 검사·게시 후속 |

필수 최종 로컬 gate 완료로 Manager가 LOCAL R5b / #91 CODE + SYNTHETIC ACCEPT / STACKED DRAFT PR GO를 기록했다. R5a+b 코드/합성 범위와 현장/실 CAD/GPU/2PC·운영 병합/배포를 구분하며, 실제 수행 전 원격 CI 성공이나 #91 종료를 주장하지 않는다.

## R5b 최종 coverage 보완 — 실제 SESSION/BROKEN export (2026-11-01)

TC-R5B-03은 기존 projection unit 및 R4 live pin Browser만으로 완료하지 않는다. Root가 새 test-only 일반 Browser2개에서 실제 메모 연결→Generated Translate/Rotate/Undo→GLB/glTF의 Memo world 좌표, target 삭제 후 BROKEN 마지막 WCS·부분 동의, held encoder 중 target/view epoch 변경의 stale 결과 폐기를 검증한다. 같은 revision proof의 export wiring을 직접 실행해야 한다.

기존 전체 General144 진행을 초기에 중단하고 INCOMPLETE/CANCELLED로 보존한다. 새 집중2개와 정적 검증 후 정확 최종 suite146을 처음부터 실행하며144 부분 결과와2 focused를 합쳐 전체 PASS라고 하지 않는다. 실제 제품 결함이 없으면 rebuild하지 않고 BUILD2를 사용한다. 발견 시 source repair/rebuild 및 관련 gate를 다시 판정한다.

## R5a 최종 Manager 수용 checklist (0.53.0, 로컬 수용 완료)

같은 최종 product snapshot과 그 수정에 대응하는 실제 test 파일을 기준으로 판정한다. 이전 후보 PASS·서로 다른 focused 실행을 새 전체 실행으로 합산하지 않는다. Root는 최종 release commit/push/PR와 remote/secret/tree 검사를 담당한다.

| Gate | 필요한 근거 | 현재 상태 |
| --- | --- | --- |
| 실제 library guard | bundled DXFViewer LINE의 foreign constructor 허용·flag-only 위조 거부, 기존 validation 유지 | Manager source 검토 수용·focused31 PASS762ms; 수정 build의 General 집중4 PASS에서 실제 library export 확인 |
| General 집중4 | hidden B 양 포맷·Loader/단위/좌표/불변성, Generated effective 선택/이력,0선택/공개 reads,320px·unknown-unit·ESC/reset | 수정 build의4 PASS25.3초; 전체 General128 PASS14.7분에도 해당4개 포함 |
| Authority 집중6 | first-install2 + 익명/noSite public local, actor 변경, serialize 후 row revision 변경, network/JSON proof 실패 | 최종 전체 Greenfield17 PASS4.2분에 first-install2+authority4 포함; 첫 실패 이력 별도 |
| 전체 unit | 전체 Vitest 명령/exit0, files/tests/pass/fail/skip와 실제 로그 | 첫 전체857 중1 FAIL 보존; test-only 보완 집중8 PASS, 새 전체127 files/858 PASS422.47초 |
| 전체 static/build | package+lock0.53.0 일치, typecheck/lint/build 성공, 기존 warnings 구분, 새 guard 포함 production build | 수정 포함 build exit0, 최종 typecheck PASS/lint0 error·기존9 warning; 실제 로그는 TestReport |
| 전체 일반 CAD | 새 exchange spec 포함 전체 General suite 결과, 기존 CAD regressions 보존 | 독립 QA 전체128 PASS/0 FAIL14.7분 |
| Auth/Greenfield/Legacy | 각 suite 별 actual counts/logs·fixture clock/전제 기록, 독립 실행과 합산 금지 | Runtime Auth1 PASS·Greenfield17 PASS·Legacy1 PASS, 각각 별도 실행/로그 |
| 문서/범위 | 요구→code→TC→actual 결과, README/ChangeLog/Operation/Database/AGENTS 일치, 실패 이력 보존 | 최종 counts·역할·실패/후속 범위 기록 완료 |
| 게시 전 안전 검사 | staged/전체 diff, 원본 CAD·DB·cache/build·secret0, .env 지정 remote 정합성, Conventional Commit·exacttree | Root 최종 담당, 미실행 |

필수 로컬 R5a gate PASS와 concrete blocker0을 확인해 Manager가 **LOCAL R5a ACCEPT / STACKED DRAFT PR GO**를 기록했다. 게시 전 안전 검사는 Root의 후속 책임이다. 원격 CI/병합/배포/현장 수용을 함께 승인한 것이 아니다. R5b의 visible Memo·native fullscreen·Browser 인코더취소/중복/URL/heap gate는 남기며 #91/관련 현장 이슈를 종료하거나 소유자에게 메시지를 보내지 않는다.

## R5b #91 — 세부 AC/TC (최초 계획, 실제 수용은 상단 checklist, 2026-11-01)

Native fullscreen 및 실제 Browser 비중단 인코더 취소·중복 job·BlobURL cleanup/반복 heap은 R5a에서 완료로 표시하지 않고 아래 TC-R5B-08/09/10에서 반드시 실행한다.

아래는 R5a 게시 이후0.54 stacked branch의 필수 gate다. R5a 진행 중 PASS로 기록하지 않는다. 기존 TC-R5-009–012를 다음 세부 사례로 구체화한다.

| TC | Acceptance / 실제 시험 |
| --- | --- |
| TC-R5B-01 | Memo-only와 DXFB+확정 Generated2+Memo1을 GLB/glTF 두 형식으로 실제 다운로드·새 GLTFLoader로 로드. 선택 외/삭제/Preview 제외, 숨긴 Memo 명시 포함, Source/local/session/DB/Current 불변. |
| TC-R5B-02 | 한글 제목·영문·줄바꿈 본문이 실제 texture pixels에 존재하며 Loaded Mesh/texture/image/PNG buffer를 검사하고 새 Viewer 렌더 screenshot으로 읽을 수 있음을 확인. extras 문자열만 존재하거나 빈 texture면 FAIL. 외부 리소스 요청0. |
| TC-R5B-03 | current canonical vs 같은 MemoRevision SESSION projection, target Translate/Rotate/Undo, BROKEN 마지막 WCS, hidden group 명시 포함. stale Memo revision/target epoch/Version/SHA/Renderer/actor를 인위 변경하면 reprepare 요구·download0, 관계 영속화/새 target 자동 연결0. Read-only snapshot 반복 전후 binding/lastWorld/epoch 불변, forcedBreak/singular/BROKEN 의미 보존, 기존 reconcile의 lastWorld 갱신 회귀. |
| TC-R5B-04 | ACTIVE Reader 자신의 Site 허가 성공·foreignSite403·익명401·조회 중 actor변경·권한회수·selected row 삭제/revision 변경·JSON/network 실패. 실제 Memo GET actor envelope의 A→B→A·누락/위조 scope 거절, 같은 transaction 인가 재확인 및 기존 Viewer 응답 호환. 서버 제목/본문/개수/preview 제거, cached false-empty0, unselected server permission이 public local-only export를 막지 않음. 이전 선택 server Outline/Memo의 Site403 뒤 숨은 stale key를 제거하고 local 선택 보존·재확인 후 local-only 회복. |
| TC-R5B-05 | bundled font 성공·404/invalid bytes/missing Korean glyph/font timeout·Canvas context/PNG encoding failure를 주입. 전체 문자 보존/오류 후 재시도, 중간 취소/unmount 뒤 late texture/download0. |
| TC-R5B-06 | title100/content2000·긴 무공백·여러 줄, 글자높이0.001/10m 경계 및 범위 밖·NaN 거부, AUTO 잠정값 고지→정확 선택 기하 prepare 높이 표시·동의 fingerprint, 선택 변경 재계산 및 MANUAL 값 보존·추가 default용 보호 GET0, texture2048²/누적8,388,608px/decoded64MiB/artifact32MiB/Memo100 경계 직전·초과. 할당 전 거절을 spy로 확인하며 silent truncate/downscale0. |
| TC-R5B-07 | metadata whitelist: schedule/completion 활성·비활성 조합, generated-only 포함 모든 파일 Version/SHA/units/origin/axis; createdBy/updatedBy/email/role/token/locator/target binding0. 원본/raw DTO를 stringify해 넣지 않았음을 검사. dialog·artifact에 renderer snapshot 대비 추가 정밀도 한계와 원본 양자화 복구 불가 warning 존재를 확인. |
| TC-R5B-08 | success/failure/cancel10회, font 준비·PNG 대기·GLTF 대기 중 각각 취소, global mutex·BlobURL/owned texture/material/geometry/canvas/font cleanup, Browser heap 관측 가능 여부/한계. 지원 범위를 넘는 장기 leak-free 주장은 하지 않음. |
| TC-R5B-09 | 320px/keyboard focus trap·복귀/ESC 한계층/native fullscreen/글자높이·선택 변경 ack 무효화/0선택, Memo 목록과 기존 Canvas의 선택·숨김·Undo 불변. |
| TC-R5B-10 | R5a core/General/Greenfield 회귀 + 전체 type/lint/unit/build. small/10k LINE+bounded Memo의 serialize/load bytes/ms, 한글 annotation 렌더와 반복dispose 측정. Node/Browser/실 CAD/GPU/2PC의 실행 범위를 분리. |

수용 순서는 타입 bridge 검토→Developer 구현 보고→Manager source 검토→독립 QA→Root 최종 전체 gate·staged/secret 검사·commit/push/stacked Draft PR이다. 실제 CI·현장 검증을 로컬 합성으로 대체하지 않는다. #91 최종 기능 판정에는 R5a와 R5b 모두가 필요하다.

## R5 #91 — 구현 전 AC/Test Matrix (2026-11-01)

최초 계획 시점은 모두 **NOT RUN**이었다. R5a의 실제 로컬 수용 범위와 R5b 미실행은 상단 checklist 및 TestReport를 따른다. R5a core와R5b Memo를각별도MINOR/PR로검증하며각Unit의관련정적/전체unit/build/Browser/독립QA를수행한다. 현장허가DXF/GPU/2PC는자료미제공으로후속이다. R4 CI pending은구현조건부진행을허용하지만실제실패시의존성HOLD한다.

| TC / Unit | 요구 / #91 AC | 필수 실제 검증 |
| --- | --- | --- |
| TC-R5-001 / a | REQ1/4 / AC01 | GLB magic/version/MIME/ext와JSON glTF2.0/dataURI-only buffers/images,새 GLTFLoader context로각로드. 외부 network request0. JSONobject/stringify r171실제분기. |
| TC-R5-002 / a | REQ1/2 / AC02 | DXF A/B/C중B만/전체, 화면B hide와독립명시포함; export전후visibility/selection/Undo/SceneWork/원본SHA동일. Layer선택0/없어진key거절. |
| TC-R5-003 / a | REQ2 / AC03 | local확정2개+서버fresh1개를namespace로선택, Translate/Rotate effectivegeometry·삭제/Preview제외. DXF baseline은SceneWorkdelta무시하며BLOCK원래변환보존. |
| TC-R5-004 / a | REQ4 / AC04 | mm→m,inch/foot/cm/m map,0/미상/21미지원단위입력필수. XY→XZ determinantpositive/방향/거리. 1e9 WCS BLOCKlocalcoords+translation origin차감,Float32추가오차≤1e-4m;실패경계차단. |
| TC-R5-005 / a | REQ3/4 / AC04/05 | LINE/closedPolyline/CIRCLE·ARC sample/중첩·반복INSERT/Polygon MultiPolygon holes roundtrip. material그룹/색/opacity, unsupportedSprite/nonplanar/invalidindex/externaltexture의Layer별제외사유. READYcoverageunknown/null와partialack필수,ack후옵션/epoch변경무효화. 기존 getLayers 표시 레이어와 일치, mixed-inner-layer BLOCK의 원본별 매핑 불명 경고, dash/linewidth/Points.size 손실 별도 집계와 unlit색/기하 보존. |
| TC-R5-006 / a | REQ5 / AC05 | Reader허가GET포함/foreignSite·Version/SHA·논리삭제제외,preparedActorA→B전환/조회중revocation/최종download전rowrev변화는download0. cachedoldDTO누출0. ACTIVE 익명 Session401의 Source/local-only 성공·보호된 Outline/Version/Site GET 및 새 원본 GET0; OFF/BLOCKED local-only 성공·cached server 포함0. 서버 선택 때만 fresh Session+Outlines200 전후 검증, 거부 시 disabled 사유/false-empty0. |
| TC-R5-007 / a | REQ7 / AC05/06 | vertex/node/추정64MiB/output32MiB경계,throwingExporter·제외후0건·unknownunits·busyduplicate0. 준비/직렬화취소·Version/Renderer/reload/ESC/unmount뒤lateDownload0/ownedcleanup. 원본geometry/material/DB/Current불변. |
| TC-R5-008 / a | REQ7 / AC06 | 메뉴→modal/keyboardTabtrap·복귀/ESC한계층/320px내부scroll/44px·fullscreen,지원안된dxf-viewer/DWGdisabled사유. 설정은Canvasselection/레이어를변경하지않음. |
| TC-R5-009 / b | REQ6 / AC03 | 한글·영문·줄바꿈Memo제목/본문이일반GLTFLoader+렌더에서실제로보임(이미지/texture/material검사+시각capture),extras내용/anchorWCS/leader/fontpixels증거. extras-only는실패. |
| TC-R5-010 / b | REQ1/5/6 / AC03/05 | DXFB+Generated2+Memo1양포맷,그외그룹/레이어/삭제·비선택Memo없음. 숨김Memo명시선택포함/화면불변. servercanonical과유효sessionsnap/BROKENlastWCS·같은revision검증. active일정·완료만metadata/actorPII0. |
| TC-R5-011 / b | REQ6/7 / AC05/06 | font실패/texturepixels/긴2000본문/한글missingglyph/PNGexception에서명시실패·문자silenttruncate0. Memo-only/세그룹/0선택,여러회취소·retainedjob/URL/ownedtexture/GPU참조관측. |
| TC-R5-012 / a+b | REQ8 / AC07 | build/type/lint/관련전체unit/일반CAD·Greenfield회귀,small/10k LINE+boundedMemo의serialize/loadms·bytes·heap지원여부·반복dispose. Exportstate/DBfingerprint·원본byte보존. Encoder의 client-event dynamic import와 SSR/browser 경계 검사. 합성vs실CAD/field/CI를각각기록. |

R5a 완료 gate:TC001–008/012관련범위 실제PASS+source review/독립QA, Memo기능은disabled/NOTRUN을표시하고R5b를다음필수Unit으로남긴다. R5b 완료 gate:TC009–012와a회귀/독립QA를통과한뒤 #91 코드·합성 AC종합판정. 실제지원matrix/제외한계는TestReport에채우며unit/Browser/CI를실행전PASS로미리채우지않는다.

## R4 Auth 회귀 fixture 보완 계획 (2026-11-01)

실제 wall rollback trace로 실패한 양성 Auth Browser는 owned disposable fixture 서버에 한정한 controlled clock으로 재시험한다. Production의 issued_at/last_seen_at 역행 거부 guard와 기존 명시적 음성 경계 시험은 유지한다. preload는 승인한 fixture path 밖에서 적용되지 않아야 한다. 실제 native 실패1FAIL16.6초와 controlled 재시험을 별도 기록하며 환경 안정화를 제품 auth 정책 변경으로 표현하지 않는다. 최종 Auth PASS 전 R4 전체 수용을 보류한다.

## R4 #174 — 구현 전 Acceptance / Test Cases (2026-11-01)

최초 설계 시점은 모두 NOT RUN이며 실제 진행 결과는 TestReport를 따른다. 후보0.52.0, R3 기능624dd0f와 CI fixture repair를 포함한 최신 basef179d59, 격리 합성 fixture만 사용한다. 기존100 Memo/20k point 제한과 #172 작성자-only를 바꾸지 않는다.

| TC | 요구 | 검증 |
| --- | --- | --- |
| TC-R4-001 | REQ1 | 실제12 CSS px 후보 distance/kind/stable tie, endpoint/vertex/center, 같은/반복 Handle의 다른 BLOCK instance, 겹침·숨김·offscreen/nonplanar/singular/foreign scope 제외,100 후보/20k point 상한과 limited 표시. |
| TC-R4-002 | REQ1/4 | Browser 기본 nearest와 다른 후보 클릭/Arrow·Enter/Space/touch 선택, OFF 원래WCS, 선택 후 confirm이nearest로되돌지않음. 대상변환·hide/delete·camera·Version/Renderer race는stale선택거부/기존메모불변.320px·패널DnD/Canvaspan충돌·ESC취소. |
| TC-R4-003 | REQ2 | 세션 ATTACHED 유지 이동의 current inverse/local roundtrip; Translate/Rotate/Undo/Redo 반복 drift허용오차, detachFREE, BROKEN keep거절/마지막World보존; 동일ID Undo복구/제3ID자동연결0. 서버전송에임시ref/matrix0. |
| TC-R4-004 | REQ3 | 실제signedGreenfield ownerKEEP/DETACH200, 다른Editor owner403/Reader403/foreignSite·Version/SHA거절, forgedmatrix/local/target/unknownkey400, staleMemo/Scene/APPtarget409. SourceRef검증/identity, 같은WCS의이전rowScene에서도currentSceneCAS성공. |
| TC-R4-005 | REQ3 | Audit INSERT장애/revision경쟁/targetdelete에서world/local/revision/anchor전체rollback, 성공EDIT1, 후속targettransform+memo파생World원자갱신, Memo개별삭제/ALLresetdanglinganchor0. 기존attach/detach/oldmovedeattach회귀·schema/marker/DDL불변. |
| TC-R4-006 | REQ4 | 실pointerpin drag+명시keep/detach, 다중target 동기이동·회전/선택·visibility/Undo/Redo/deleteBROKEN/동일ID복구, Source-only별origin 경계, reload/Renderer/Version→세션관계소멸/영속관계복원, 이전actor/Version늦은응답폐기. |
| TC-R4-007 | REQ5 | 합성1k/10k targetquery와bounded100Memo store aggregate1k/10k workload, 단일store101거절, cap통계; p50/p95/max/frame·heap지원여부·반복dispose후listener/retainedstore 수실측.16.7ms초과와미측정값을숨기지않고단일Viewer10k지원/현장PASS로표현하지않음. |
| TC-R4-009 | REQ2/4 | 서버 FREE-world 쓰기 중 세션 target/camera를 바꾼 뒤 성공 응답: canonical WCS 유지·stale SESSION binding 해제·부분 완료 안내·제3 target 재연결0. 실패/불확실 응답은 binding 선해제0, 다른 actor/Version 응답은 UI적용0. 일반 삭제BROKEN 및 영속KEEP transaction과 구분. |
| TC-R4-010 | REQ1/4 | Actor A에서 스냅 의도를 준비한 뒤 동일 Browser cookie를 B로 전환하고 focus refresh 없이 확정: Memo POST0/명시 재조회 오류. Session proof 지연 중 좌표 편집·취소·후속query의 최신 상태를 이전 응답이 덮지 않음. Catalogue 권한과 독립, OFF모드 server권한 추정0. 실제 RED/GREEN을 분리 기록. |
| TC-R4-008 | 전체 | generate/typecheck/lint/fullunit-integration/build, 관련일반Viewer/GreenfieldBrowser·기존M1/M2/M3/R3/권한/원본/Scene/Undo회귀. 실제명령/건수/실패재시험/역할을TestReport/FailureLedger기록. 실PC2대/사내CAD/GPU/#96/#113/#172는NOTRUN별도. |

## R3 PR182 CI 재작업 — Browser route 수명 (2026-11-01)

- **TC-R3-CI-ROUTE-001:** commit 후 응답 소실→동일 Idempotency-Key replay200의 기존 실제 API/Audit/receipt 검증을 유지한다. 일회성 응답 소실 후에는 동일 route handler가 계속 통과시키도록 page teardown까지 유지한다. replay 직후 타입 선택이5초 내 enabled가 되는지 먼저 검증하고 후속 typed create/Reader/복원까지 실행한다. 기존 route를 refetch 진행 중 제거하지 않는다.
- 실제 CI trace에는 replay 뒤 자동 refresh와 `/auth/session` 미완료가 `page.unroute` 주변에 겹친다. 이는 interception 수명 가설이며 Playwright 결함으로 확정하지 않는다. 앱 승인·Session guard, 제품 코드 및 전체 timeout은 변경하지 않는다.
- **TC-R3-CI-ROUTE-002:** Source-only reset은 클릭 전에 해당 Version의 정확 reset POST response 대기를 설치하고 HTTP200 및 `SOURCE_ONLY` mode를 확인한 뒤 저장 Outline snapshot/overlay 보존을 검증한다. 불변 snapshot poll만으로는 실행 완료를 증명할 수 없고 logout 이전 실제 응답을 확인해야 한다.
- 최신 production build에서 Root 전체9개와 독립 QA 전체9개를 별도 실행해 결과를 기록한다. 새로운401/로그인 실패는 별도 실패로 보존·진단하며 해당 실패를 target case 통과만으로 덮지 않는다. 최종 Root9/QA9 및 정확 reset200 검증으로 로컬 수용했다. 새 HEAD 게시와 WIP 보존 기반 반영 전까지 R4는 HOLD이며 이후 조건부 재개한다. 새 원격 CI/배포는 별도 판정하고 실제 새 실패는 다시 HOLD한다.

## R3 PR182 CI 재작업 — test clock와 서명 시작 시각 정합성 (2026-11-01)

- **TC-R3-CI-CLOCK-001:** 순수 test-clock factory에 wall/performance source를 주입한다. wall이1000→1001이고 performance가0.2ms만 증가한 경우 현재 clock이새 notBefore1001보다 뒤처지지 않아야 한다. wall forward→rollback에서도 반환 시각은 감소하지 않고, wall rollback 중에는 monotonic 시간으로 진행한다. 기존 알고리즘에서2FAIL/1PASS RED를 실제 확인한 뒤 수정한다.
- **TC-R3-CI-CLOCK-002:** 실제 서명된 Greenfield fixture의 `notBefore-1`은BLOCKED, 정확 `notBefore`는ACTIVE, 정확 `expiresAt`은BLOCKED여야 한다. 올바른 현재 조회200과 실제 미래 시각 HTTP503/고정 `G7_RUNTIME_UNAVAILABLE`를 확인한다. 기존 미래 Session401/스토리지 접근0과 승인 만료 거부를 유지한다.
- 수정은 `tests/helpers/monotonic-clock.ts`와 관련 시험에만 한정한다. native wall source를 spy 설치 전에 포획하고 `max(previous,nativeWall,anchoredMonotonic)`을 사용한다. 제품 `Date`/서명/Session/Origin/CSRF/승인 gate 및 invalid-query400 기대는 완화하지 않는다. RED·집중 GREEN·전체회귀·독립QA·새 원격CI를 별도 실행으로 기록한다.
- 원격 실패 로그에 실제 wall/monotonic 차이가 없으므로1ms mechanism 재현을 CI의 정확한 delta 측정으로 주장하지 않는다. 원인은 재현 가능한 fixture 결함과 부합하는 유력 원인으로 구분한다. 초기 R4 HOLD는 수정의 전체120/795 및 독립QA53·Scene12 검증으로 로컬 gate를 통과했다. 수정 HEAD 게시와 R4 기반 반영 확인 후 구현을 조건부 재개하며 원격 CI는 별도 확인한다. 상세 판정은 TestReport의 R3 PR182 재작업을 따른다.

## R3 #71/#73 — Acceptance / Test Case (구현 전 설계·로컬 검증 반영, 2026-11-01)

아래 시험은 최초 설계 시점 **NOT RUN**으로 작성했다. 이후 구현·재작업·독립 QA와 전체 회귀의 실제 결과를 [TestReport R3-20261101](TestReport.md)에 기록했고 Manager가 해당 로컬 범위를 수용했다. 계획 표의 모든 조합이나 실환경 수용까지 자동 PASS로 해석하지 않는다. R2 성공 근거를 R3의 타입 저장/영속 트리 성공으로 승계하지 않는다. 후보0.51.0, 새 격리 Greenfield와 합성 DXF/Scene을 사용하며 실 운영 DB/volume은 접근하지 않는다.

| TC | 요구/원 이슈 AC | 실제 검증 계획 |
| --- | --- | --- |
| TC-R3-001 | REQ1, U5-01/02/05 | Admin·Editor·Reader+Site의 Version catalogue/Outline GET; Reader canCreate=false, Editor canCreate=true, 타입 Admin/noSite403. G7OFF/BLOCKED/oldschema/User0, expired/future/revoked/forged identity, inactiveSite/signedSite외/foreignVersion403; no-store/Vary/안전 metadata·pristine Audit0. Query 중복/unknown/bounds400. |
| TC-R3-002 | REQ1/2/3, U5-01~03 | 실제 Admin 타입2개×CONVEX/PRECISE 조합; Globaltype를다른Site소유로위조하지않고 권한있는각Version에서사용. 동일Preview의 type선택만바꿀때좌표/Handle/SHA/algorithm/kind불변. 미선택·unknown/inactive타입/잘못된이름·typeName/actor/id주입거절, 기본이름·중복이름정책일치. |
| TC-R3-003 | REQ3, U5-03/05 | server SOURCE_CANONICAL immutable byte/SHA/Handle/geometry 재계산, foreignSHA/Version/Handle/SourceExport타입불일치·geometry변조/Scene409. APP_CREATED render Preview(persistable=false)가 Sourceclaim없이 저장됨; Sourceindex0/Worker실패/READY Scene재접속에서도 APP_CREATED 타입조회·저장·Tree. |
| TC-R3-004 | REQ4, U5-05 | 같은actor+Version+key 동시요청2개=Outline1/CREATE Audit1/receipt1/같은UUID; 다른key2개=2개. 같은key/다른payload409, JSONobjectkey순서만달라도같은digest. 응답소실후같은key재시도와DB재open/restartreplay. type비활성후replay기존UUID,타입inactive최초생성409,receipt조회전권한철회403,Scene변경replay새생성0,삭제후410/부활0. |
| TC-R3-005 | REQ3/4/8, U5-05 | 실제Audit INSERT 및receipt INSERT장애각각 전체rollback; directFK/receiptactor-Version불일치 INSERT거부,append-onlyguard. objectCAS409/타Editor허용된Site공동Outline편집·Memo타작성자거부. ALLreset논리삭제후receipt유지,Versionharddelete기존거부. 새baselineinit/restart/exactschema/checksum·R2및historicalDDL불변·변조거부·backuprestore동일Graph. |
| TC-R3-006 | REQ2/4, U5-01/02/04/05 | 실제Browser Preview→타입·이름→서버확정201; duplicateclick/통신불확실samekeyretry; 실패401/403/409/503에서Preview보존·성공문구/서버row추가0,再조회後명시retry. 성공뒤serverrow1,localGenerated/Undo증가0,Preview정리. serverType active race/rename currentlabel 반영. |
| TC-R3-007 | REQ5/6, U6-PROD-01~03 | local+server이름/ID충돌을namespace로분리; typeId기준2타입×kind/미분류group·개수/배지,rename/inactive현재JOIN명·참조보존. 서버Polygon/MultiPolygon/hole Overlay/강조/전체boundsfocus. 같은 Version/SHA/WCS의 Scene 재게시·SOURCE_ONLY reset 뒤 APP_CREATED(두 validationMode) geometry/UUID/revision·Overlay/Focus/hidden 상태 보존. ShowHide개별/그룹이DB/revision/Audit/Layer/Source/Undo/메모불변. |
| TC-R3-008 | REQ5/6, U6-PROD-03/04 | reload/relogin/두BrowserContext/Renderer왕복/Version전환/계정변경→서버만복원,임시소멸,visibilitydefault; 같은context재조회/창재열기hidden보존. delayed旧Version·旧actor응답폐기,로그아웃/권한회수/삭제재조회즉시서버목록·강조clear. 메뉴/Tree재조회는Canvasidentity·SourceGET·Worker재시작0. |
| TC-R3-009 | REQ7, U6-PROD-01/04 | 타입101개이상의뒤페이지검색·선택/confirm; Reader에inactive전체카탈로그누출0. Outline100건 limit25 페이지합집합중복/누락0·total정합·안정tie순서;101번째create413. 최대mixed200Tree실제계측·Arrow/Home/End/Space/Enter/포커스가시성/스크롤·320px/nativefullscreen/공용창drag/Reset/ESC. 한도초과응답을부분전체로위장하지않음. |
| TC-R3-010 | REQ8, U5-04 | 기존 local v1/typed-v2/Generated-v2 호환. 서버 SOURCE→source-v2 / APP_CREATED→generated-v2 두 동작의 실제 roundtrip: current typeId/name·kind·기하·legacy serverInstanceName 보존, server UUID는별도 informational alias. marker Generated snapshot을2회import하면각각새UUID, unmarked사용자Generated-v2는기존UUID유지. 잘못된marker/marker없는server필드/중복serverUUID/receipt주입/다른Version·SHA·unit/geometry·ops변조거절·Document원자보존. 파싱후server필드/receipt없음. 타입rename후명은export시점snapshot이며생성시점고정명으로주장하지않음. |
| TC-R3-013 | 실제 Browser 실패 회귀 | 실제 `importedId(sceneScope(...),path)`/합성 Browser claim의220자 참조가 정확히 보존된 APP_CREATED 저장201;250자허용/251자거부,257개·중복거부·Source승격0. 최종 read 재검사 중 approval 만료를 route에서 주입하여503/no-store/metadata0을 확인한다. 최초 Browser4PASS1FAIL은 유지하고 새 build 재시험 결과를 별도 기록한다. |
| TC-R3-014 | REQ4/6, 인증·mutation 수명주기 | 실제 Browser에서 typed POST 중 시작한 focus GET의 이전 snapshot 응답을 commit 뒤까지 지연해도 새 서버 row/동일 key receipt가 유지된다. legacy mutation 응답을 지연한 사이 다른 계정으로 전환하면 이전 actor 결과 및 후속 Memo를 적용하지 않는다. pre/post actor·mutation begin/finally epoch·현재 Version/load sequence를 검증하며 uncertain intent/key/Preview는 유지한다. 독립 QA 실행 횟수·실패 fixture와 최종 결과를 별도로 기록한다. |
| TC-R3-011 | REQ1~8 | Prisma generate/typecheck/lint/fullunit-integration/build,관련일반Viewer/Greenfield E2E,실Migratorimport/init/restart,기존Auth/캐시Scene/원본bytes/Current/삭제/메모anchor/GeneratedUndo회귀. 각실행숫자·실패/수정/재시험과역할을TestReport/FailureLedger에구분. |
| TC-R3-012 | REQ3/6, U5-05,U6-PROD-02~04 | Scene revision N에 생성 후 같은 Version/SHA/WCS pointer N+1 재게시: 조회/Overlay는 기존 row.sceneRevision=N이어도 유지. 변경에 current expectedSceneRevision=N+1+정확 object CAS이면 성공하고 last-write sceneRevision만 N+1 갱신; N 제출/실행 중 pointer 변경/object CAS충돌은409·전체rollback. legacy expectedSceneRevision 누락 요청은 이전 보수적409 유지. 타입 inactive/연결 Memo anchor·ALL logical reset/receipt replay도 함께 회귀하며 실제 foreign Version/SHA/WCS는 계속 거부. |

Manager가 위 계약을 Developer에게 인계하고 backend/schema/API 검토 뒤 독립 QA를 수행한다. Root UI/통합 지원은 실제 역할로 기록한다. R2 PR181 원격 CI run `41215035518`의 Docker/Verify 두 job은 SUCCESS를 확인했다. 이 결과를 R3 CI 성공으로 승계하지 않는다. 이후 R3 로컬 수용·원격 CI·실 PC/실DXF/GPU·실환경 배포 수용은 각각 분리한다. 초기200개 트리에서는 가상화 대신 bounded scroll을 선택하며 실제 측정 결과에 따라 후속 판단한다.

## R2 #65 — 구현 전 Acceptance / Test Case (2026-10-31)

| TC | 요구/AC | 실제 검증 계획 |
| --- | --- | --- |
| TC-R2-001 | REQ1/3, U4-01/03 | Admin POST→GET→PATCH/비활성/복구→별도 세션 GET, immutable UUID/createdAt/createdBy 및 revision 증가; trim/NFC·ASCII 대소문자 중복·inactive 예약·ß/ss 별도키·제어문자/길이/정렬 한도·unknown field400 |
| TC-R2-002 | REQ2, U4-02/05 | 미인증401, Reader/Editor active GET200 및 관리/includeInactive403, Admin Site Grant0이어도 global 관리 허용, forged role/header/삭제비밀번호 불가; 만료/철회·G7OFF/BLOCKED/old schema503·writerOFF 쓰기차단·pristine probe Audit0 |
| TC-R2-003 | REQ2/4, U4-02/03 | POST/PATCH 정확 Host/Origin/CSRF, body/UUID검증, 역할/세션 재검사; expectedRevision 동일2건 중성공1/409하나, Unique경쟁409, Audit INSERT 장애시 타입/revision 모두 rollback |
| TC-R2-004 | REQ4, U4-03/04 | 최신 DB PRAGMA foreign_key_list(CadOutline) 실제 Type FK, 존재않는 typeId INSERT/UPDATE 거절, valid 참조 후rename/deactivate/reactivate 뒤id/FK/기존Geometry 불변, 물리TypeDELETE 및AuditUPDATE/DELETE 거절 |
| TC-R2-005 | REQ5, U4-05 | 빈 Greenfield 신설·재기동 exact schema/marker, historical old/scene/business/anchor/memo DDL/checksum 통과·변조거절, 이전 실제schema API503/noDDL, 신규 baseline일회용 backup/restore Type/Outline FK/Audit 행 동일, 기존Volume미접근 |
| TC-R2-006 | REQ6, U4-01/02 | 실제 Admin Viewer types 메뉴→관리 CRUD/검색/페이지/권한회수·409·네트워크오류·재로그인복원; Reader/Editor disabled+직접API차단. `/lab` 데이터 영향없음 |
| TC-R2-007 | REQ6/7 | tools content/title 전환·일반tools복귀·close/reload/RendererVersion변경·320px/native fullscreen/keyboard/ESC/focus/drag; 메뉴 조작 Source GET/Worker/Canvas reload0 및Selection/Undo/기존Outline/Memo 불변 |
| TC-R2-008 | REQ5/7 | Prisma generate/typecheck/lint/unit/integration/build, 새 Migrator 모듈 COPY/CLI smoke, 관련 Greenfield/Viewer E2E. R1 logs/G4·Auth/원본·Current 회귀. 실행전PASS금지 |

Manager 설계 후 Developer backend/schema/API, Root frontend/Viewer/E2E 보조 구현, 독립 QA 검증·문서 기록 후 Manager가 수용한다. TestReport에는 실제 역할과 fixture/실행 시계 조건을 기록한다. R1에서 관측한 host clock rollback과 test-only monotonic fixture는 분리하여 유지하고 production 시간 guard를 완화하지 않는다. 원 #65의 배포·현장 수용 및 #71/#73 실제 typed Tree 통합은 로컬 catalogue/FK 검증으로 완료 처리하지 않는다. 새 코드/Schema와 historical 호환 검증을 마치기 전 다음 구현 Unit으로 넘어가지 않는다.

**기존 Issue #41/#42 회귀 경계:** R2가 `/api/outline-types` route를 실제 등록한 뒤 G7 runtime OFF는 경로 부재 `404`가 아니라 고정 오류 `503 G7_RUNTIME_UNAVAILABLE` + `private, no-store`여야 한다. #41/#42 E2E는 이 올바른 거부상태를 검사하면서 forged role/delete-password로 통과하지 않음, R3 typed assignment/select/confirm은 여전히 disabled/미준비, `/lab` browser preview는 별도 저장소를 유지함을 확인한다. Root의 수정 후 두 affected 파일 **4/4 PASS**는 TestReport에 제한 범위로 기록; 과거 Chromium 115/117 결과를 전체 회귀 성공으로 소급하지 않고 일반 CAD/Greenfield 최신 E2E 결과를 별도로 추적한다.

## R1 PR180 CI 재작업 — baseline logger closure의 엄격한 멱등성 (2026-10-31, 구현 전)

TC-LOG-MIG-003은 실제 `.github/workflows/pr-ci.yml`의 embedded Python을 추출하여 일회용 baseline Dockerfile에 실행한다. 현재 PR base가 이미 logger/store 의존성을 포함하면 실패시키지 않고 원본 bytes를 그대로 보존해야 한다. 과거 baseline에 없을 때만 migrator 내부 logger COPY 바로 뒤에 필요한 store COPY 한 줄을 추가한다.

- AC-CI-1: logger anchor는 전체 파일에 정확1개이며 **migrator stage 내부**여야 한다. migrator stage는 유일해야 한다. missing/duplicate anchor 또는 다른 stage anchor는 실패하고 파일을 바꾸지 않는다.
- AC-CI-2: dependency가0개일 때만 유효 migrator anchor에 한 줄 삽입한다. dependency가1개이고 같은 migrator 내부이면 byte-identical no-op이다. 전체 dependency가2개 이상이거나 다른 stage에만 존재하면 실패한다. 모호한 dependency 경로/COPY 변형은 임의 허용 대신 fail-closed로 처리한다.
- AC-CI-3: legacy missing→추가 성공→동일파일 재실행 no-op; current existing→byte-identical no-op; duplicate dependency/anchor, missing anchor, wrong-stage dependency/anchor를 실제 subprocess exit와 파일 bytes로 검증한다. 문자열 존재 확인만으로 실행 증거를 대신하지 않는다.
- AC-CI-4: 변경은 CI 비교용 temporary Dockerfile만 대상이며 git의 original Dockerfile·앱 코드·실 볼륨을 변경하지 않는다. 기존 baseline/App/Migrator build, import smoke, image-size 비교, native DB·migration 검증을 삭제/skip하지 않는다.

기존 TC-LOG-MIG-001/002와 관련 standalone 테스트·lint/typecheck를 실행한다. 수정 HEAD의 Docker CI 및 Verify CI 실제 결과는 별도 기록하며 로컬 fixture 통과로 Docker image PASS를 주장하지 않는다. R1 실패 원인 해결/검증 전 R2 구현은 보류한다.

## R1 #60/#61/#62 — 구현 전 AC/TC (2026-10-31)

| TC | 요구사항 / 수용 기준 | 검증 |
| --- | --- | --- |
| TC-R1-001 | REQ1 / L4-AC1~3, L5-AC2 | G7 OFF/BLOCKED503, active anonymous401, Reader/Editor/Admin(no grant)403, Admin+logs:read200; forged headers/delete password/duplicate cookie/expired/revoked Session 차단; denied store 접근0회·metadata0건 |
| TC-R1-002 | REQ1/5 / L4-AC4~5 | 기존 G4 allow/deny Audit의 고정 logs_read target, actor/requestId만, 검색 원문·secret 없음; Audit DB 실패503/store0회; grant/logout 철회 후 API·SSR·cursor 즉시 거절 |
| TC-R1-003 | REQ2 / L5-AC1 | UTC·range·retention·limit·각 필터 AND, >200행 중 과거 일치행도 발견, duplicate/unknown/path/XSS/과대 query400 |
| TC-R1-004 | REQ3 / L5-AC3 | 동일 timestamp tie와 모든 snapshot 페이지 합집합 중복0/누락0, 동시 append는 새 검색만, filter/actor cursor 재사용 차단, expiry/rotation/restart410 |
| TC-R1-005 | REQ3/4 / L5-AC4~5 | corrupt/truncated/oversize line skip, symlink/unsafe mode/IO503, store disabled와 empty 차이, bounded scan/deadline/response/snapshot eviction, raw strings/stack/SQL/credentials 비노출 |
| TC-R1-006 | REQ5 / L5-AC5~6 | 세션별·프로세스 전체 rate429·Retry-After 및 임의 토큰 교체 차단, no-store/private/Cookie Vary, store 실패 시 upload/current/delete 기존 성공/오류 계약 불변 |
| TC-R1-007 | REQ6 / L6-AC1~4 | Playwright 권한별 메뉴/직접URL/API·필터·pagination·상세·request/job timeline·partial/410/disabled/503/empty; 안전 ID 복사 |
| TC-R1-008 | REQ6/7 / L6-AC5 | 320px/keyboard/label/loading/취소·late-response·unmount·수동갱신, 기존 CAD 등록/목록/Viewer 회귀, app-only 안내·export/자동polling 없음 |
| TC-R1-009 | REQ1/6 / L4-AC3, L6-AC1 | `/operations/logs` Proxy의 실제 HTTP401/403/503/429 및 no-store/Cookie Vary/429 Retry-After, 허용200·SSR 재검사·RSC/prefetch 동일차단; 고정 안전 HTML/no reader·metadata, pristine bootstrap 감사0, 정확 matcher로 익명 CAD 목록/Viewer/API 무영향. Unit proxy gate + Greenfield 직접 URL 상태 검증 |

Developer 완료 후 QA가 독립 검증한다. Typecheck, lint, 관련 Unit/API/Playwright 및 build 실행, 실패를 고친 뒤 다음 bundle 진행. 전체 suite와 Docker는 리소스/환경에 맞게 실제 결과를 기록한다. 실행 전 모두 NOT RUN; 실제 사내 Auth/PC2대/GPU/로그 Volume/백업·배포 성능은 #96/#113 현장 수용에 남기며 합성 성공으로 대체하지 않는다. 버전 후보0.49.0 및 Changelog/README/Logging/Operation/TestReport는 구현/QA 때 결과와 함께 갱신한다.

## PR #179 — CI #41202514157 재발 방지 시험 게이트 (2026-10-31)

- TC-L3-004: 임시 디렉터리 실제 권한 0700 검증 -> symlink directory 거부 -> 권한이 허용된 다른 경로에서 `openNewFile()`을 ENOSPC 오류로 주입 -> `lastFailureCode=ENOSPC`, dropped/failed 1, 업무 예외 미전파. 운영 `verifiedDirectory()` 권한 제한을 완화하지 않는다.
- TC-LOG-MIG-001: 모든 logger의 `./` 직접 import가 candidate migrator에 개별 COPY되는지 검사. `store.ts`의 명시적 COPY + migrator nonroot `test -f` + node/tsx import smoke 확인.
- TC-LOG-MIG-002: baseline Dockerfile은 Main 원본을 사용하되 HEAD 동일 소스에 필수인 `store.ts` 단독 COPY를 비교용 임시 파일에만 fail-closed 주입한다. Baseline runtime 및 migrator 빌드·크기 계측·OCI/native/G7 Greenfield smoke를 모두 실행해 실제 불일치 재발 여부를 확인한다.
- First PR CI TS2345 개선 성과는 2차 실행의 Typecheck/Lint SUCCESS로 확인. 새로운 수정 커밋의 Typecheck/Lint/Unit/Build/E2E/Docker pass는 신규 CI 전까지 **NOT VERIFIED**; CI gate/timeout/보안·storage 정책 변경 금지.

---

## PR #179 / #58+#59 실패 재발 방지 테스트 (2026-10-31)

- Typecheck gate: server/http.ts line 20 must keep the narrower UploadStage and independent generic request phase; TC-L2-004 verifies P2022 error, 500 response, Request ID and redaction; strict TypeScript/Next baseline build both mandatory.
- TC-L3-007: app idle >60 seconds with open FD; maintenance prunes old app file at limit; app must reopen linked inode, retain new record and report correct written/failed counters. TC-L3-008: rotation sequence 9999→10000+, inventory/read/retention and maxFiles/maxTotalBytes honored. TC-L3-009: post-append prune allows exactly maxFiles.
- Preserve prior TC-L2-001..003, TC-L3-001..006 and all logger, upload, delete, masters, health, G7, browser, OCI, Docker smoke, migration gates. Do not change CI skip/timeout/security. New CI and field-volume acceptance NOT VERIFIED.

---

## #58/#59 L2+L3 synthetic and deployment acceptance (2026-10-31)

- TC-L2-001 request lifecycle and stage ordering, one X-Request-Id, success vs cache/storage warning; TC-L2-002 maintenance job start/stage/outcome/elapsedMs share one server UUID, sanitized failures; TC-L2-003 verified build SHA only. Existing upload/health/delete/masters E2E remain regression gates.
- TC-L3-001 JSONL valid line, restart persistence and file max size/mode; TC-L3-002 app/maintenance concurrent writer file separation; TC-L3-003 rotation/total budget/file-count pruning; TC-L3-004 private symlink and injected ENOSPC isolation, invalid cursor; TC-L3-005 partial JSONL ignored; TC-L3-006 environment bounds and fixed path.
- PR CI gates: TypeScript, ESLint, Unit+Integration, Production Build, Chromium E2E, G7 test and Docker runtime/migrator smoke. On isolated disposable Compose volume confirm UID10001, /data/logs permissions, log persistence after app recreate, existing /data/db and /data/cad intact; never use a production volume. Manual backup/restore/rollback, ENOSPC/EROFS and cross-process quota under load are NOT VERIFIED until actual evidence is captured.
- Stage/step errors and DB P2022 are documented by code and L1 normalization; full physical fault injection and real field evidence remain separate. [Detailed contract](Issues58-59.md).

---

## #56 E6 Chromium Import 재진입 시 Tree 패널 상태 기준 (2026-10-31)

- 실패 Run [41175039708](https://github.com/planner77/layoutManager/actions/runs/41175039708)의 `TC-E6-E2E-001`에서 Import 성공 메시지 뒤 `outline-tree-item` 0건(기대 1). 원인: `Reload → dispatchApp(reset) → outlineTreeOpen=false`, 닫힌 공통 `MovableViewerPanel`은 자식 노드를 DOM에 마운트하지 않음.
- 강화된 E6-AC1/3/4 회귀: (1) 기존 생성·회전 결과 다운로드, (2) SHA 불일치 Import는 기존 객체/geometry 불변, (3) Reload 이후 트리 패널 닫힘 및 Browser JSON Export 객체 0건, (4) 유효 v2 수동 Import 성공 후 **트리를 열지 않고도 Export UUID/editedGeometry 동일**, (5) `작업 > 외곽선 목록` 그룹 메뉴를 사용자처럼 열고 트리 행·`savedOutlineId` 일치, (6) Renderer 교체 전 unsaved confirm 및 미지원 UI 확인.
- **금지:** 실제 제품의 선택·Drawer 상태를 데이터 검증을 위해 강제 복구, JSON import에 암묵적인 Tree auto-open/Source reload 추가, E2E 실패 Assertion 삭제·시간 증가·CI Skip. 새 정확 HEAD의 모든 CI 검증과 Server/Source 불변 회귀 결과를 확인 전 PASS 기록 금지.

---

## PR #178 두 번째 TypeScript strict 실패 회귀 게이트 (2026-10-31)

- 정확 [실패 Run 41170650410](https://github.com/planner77/layoutManager/actions/runs/41170650410)의 `TS7006`(6개 implicit any) / `TS2347`(`reduce<Affine2D>`)를 `src/domain/generated-document.ts`에서 재검증. 수정은 `Array.isArray`의 `unknown` shape check를 명시 타입 `readonly GeneratedRigidOperation[]`/`Affine2D` 계산과 분리하는 것으로, `noImplicitAny`/ESLint 무력화 또는 GitHub CI 검사 생략 금지.
- 신규 E6 Unit 케이스: 비어 있지 않은 JSON v2 2개 및 Legacy v1 `local-1` 복원, forged operations를 `{broken:true}`로/transform을 문자열 좌표로 위조 시 `replaceFromImport` 전체 거부, 기존 객체·Undo/Redo 완전 불변. 기존 E2 100-step 이력, E4 Drag, E5 numerical/gesture/CCW, Source/Scope/Server gate 동일.
- 최종 HEAD의 Typecheck → Lint → Unit/Integration → OCI/benchmark → Build → Chromium E2E와 Docker baseline/phase1/native/migration/Greenfield 전 게이트가 모두 필요. 아직 실행 전/최종 결과 확인 전 **NOT VERIFIED**.

---

## PR #178 재검증 중점 — v2/v1 local-N ID와 JSX 파서 회귀 (2026-10-31)

- 실패 Run `41170053430`: 먼저 `npm run typecheck`의 `viewer.tsx:2146` 조건부 JSX 문법 복구. Docker baseline Next build 동일 오류이므로 CI·Docker 게이트/Skip 수정 금지.
- Codex P1 `4430584078`: `replaceFromImport`는 `/^local-[1-9]\d{0,12}$/` 단일 digit escape만 허용. `generated-transfer.test.ts`의 `E6-AC1` 생성 3→편집·삭제→JSON v2의 2건 복원, `E6-AC2` Legacy v1 `local-1` 복원, `E6-AC4` 오류 시 기존 Document·Undo 유지 등에서 실검증. 빈 Import만 통과해도 승인하지 않는다.
- 새 정확 HEAD의 Typecheck, ESLint, Unit+Integration, production Build, Chromium E2E, OCI/Docker/Greenfield/Legacy 필수 게이트를 기존 워크플로대로 확인하며, 실행 완료 전 PASS 표기 금지.

---

## Issue #55/#56 E5/E6 통합 테스트 계획 (2026-10-31, v0.48.0 후보)

| Case | 단계 | AC |
|---|---|---|
| TC-E5-UNIT-001 | +90/-90/180/360 WCS CCW 회전, 정확한 기준점·원본 불변 | E5-AC1 |
| TC-E5-UNIT-002 | 두 Generated Polygon+Hole/MultiPolygon 그룹 bbox Pivot, stage/commit 단일 Undo/Redo | E5-AC2 |
| TC-E5-UNIT-003 | NaN/Infinity/±한도/중복/혼합 SOURCE·stale 범위는 통째 거절, History 불변 | E5-AC3 |
| TC-E5-UNIT-004 | Pointer start/end 상대 WCS atan2 각도와 center exception, 양/음 방향 | E5-AC4 |
| TC-E5-E2E-001 | Tree 다중 선택→수치 Pivot/Angle→JSON geometry/Undo/Redo/기존 데이터 ID 동일 | E5-AC1/2/5 |
| TC-E5-E2E-002 | ↻ 핸들 Ghost/ESC 취소→다시 Drag PointerUp 확정, 기존 Move와 분리 | E5-AC3/4 |
| TC-E6-UNIT-001 | 생성3→이동/회전/삭제1/숨김→v2 저장/복원 동일 geometry·메타·가시성, Undo 초기화 | E6-AC1 |
| TC-E6-UNIT-002 | #31 Source-only v1 strict parser→미분류 Legacy UUID Browser Import | E6-AC2 |
| TC-E6-UNIT-003 | Version/SHA/INSUNITS/Origin/중복 UUID/변조 Affine·Geometry/닫힘/사이즈 거절 | E6-AC3 |
| TC-E6-UNIT-004 | 잘못된 일부 행도 전체 교체 취소, 기존 객체·Undo/Redo 보존, 빈 Document 허용 | E6-AC4 |
| TC-E6-E2E-001 | 메뉴 v2 다운로드, 잘못된 SHA 파일 실패→기존 유지, Reload 후 동일 파일 복원, 타 Renderer 미지원 | E6-AC1/3/4 |

추가 회귀: `generated-document.test.ts`, `generated-translate.test.ts`, `issue54-generated-translate.spec.ts`, `issue52-generated-history.spec.ts`, `issue53-generated-delete.spec.ts`; Overlay/Outline Tree, #127/#138 Viewer 접근성, #160/#166 SceneWork, Server Auth/Source/Current API 변경 감시. 실행: `cd src && npm run typecheck && npm run lint && npm test -- --run && npx playwright test tests/e2e/issues55-56-generated-rotate-json.spec.ts`. 로컬 실행 가능 환경/실도면·GPU 검증은 별도. PR CI 요청은 PASS 근거가 아니다.

---

## PR #177 E2E TC-127-DRAWER 회귀 재검증 (2026-10-31)

- 최초 Lint 실패와 구별: 두 번째 Run 41163195588의 Chromium 113 PASS/1 FAIL. 실패는 src/tests/e2e/issues124-126-127.spec.ts:381, mobile Tools drawer가 Delete alertdialog 아래에서 inert=true인데 aria-modal=true로 남음.
- 신규 계약: modalOverlay가 없으면 active mobile drawer/dialog는 aria-modal=true. Delete confirmation / 상위 alertdialog가 나타나면 background drawer(레이어/외곽선/메모/도구/텍스트 검색 공통 패널)는 inert=true이며 aria-modal 존재하지 않아야 함. Escape 혹은 삭제 취소 후 inert=false, aria-modal=true 복원. 실제 Confirm focus/Tab loop 우선순위, 단일 ESC 단계, Canvas DOM/생성 선택/Undo 유지. Desktop drawer aria-modal 미지정.
- E2E 기존 TC-127-DRAWER에서 두 경로의 복원 assertion 추가. TC-138-02 모바일 검색 단독 dialog, #85 Memo Tree, #39/43 레이어·트리 등 기존 공통 래퍼 테스트와 함께 전체 Chromium 실행. 최초 113 PASS가 최신 HEAD의 PASS를 의미하지 않음. G7/Greenfield/Legacy migration은 이전 Run에서 미실행; 새로운 정확 HEAD CI 결과 필요.

---

## PR #177 첫 실패 및 P1 보완 재검증 계획 (2026-10-31)

- 최초 Run 41162108326 Typecheck PASS, ESLint 2 ERROR + 10 WARNING, Verify 후속 SKIPPED, Docker PASS. 재실행 HEAD에서 React react-hooks/refs (render callback 대신 JSX)와 Next.js internal Link Lint를 실제 확인한다. Lint 비활성화/Skip 없음.
- TC-138-02 추가: 모바일 검색 모달에서 Tab, Shift+Tab은 내부 경계로 순환하고 모바일 Escape는 검색창만 닫음. 데스크톱 검색 입력 focus Escape도 검색창만 닫고 fullscreen 보존; 열린 모바일 검색 트리거는 숨김.
- TC-138-P1-TOOLS 추가: 375×580 화면에서 Tools viewport overflow-y:auto / 내부 스크롤/닫기/Canvas identity. 기존 Memo #85, Layer #39, Outline #40, Drawer #127 등과 함께 검증.
- 정확 HEAD Typecheck·ESLint·Unit/Integration·Build·E2E·G7/Greenfield/Migration 및 Docker CI는 실제 새 실행 결과가 나올 때까지 NOT VERIFIED. 실 DXF/GPU 수용은 별도.

---

## #139 → #138 → #137 단일 PR 후보 회귀 계획 (2026-10-31)

- TC-139-01~04 Unit: AC1032 ANSI_949+UTF8 한글/정확한 삽입점 중심, AC1018 실제 CP949 byte 가나, AC1021 932/936/950/949 stale header, BOM/missing HEADER, unsupported label·invalid byte·Binary DXF. 기존 TC-TEXT-001~011과 두 렌더러 검색·카메라 E2E.
- TC-138-01/02 E2E: Layer/Outline/Tools/Text 공용 핸들 드래그/reset/close/reopen, search query 유지, CSS/fullscreen/Canvas DOM identity/GET 횟수, 모바일 dialog/ESC/inert. 기존 #85 Memo Tree P1, #39 Layer, #40 Tool 및 320px/native fullscreen 회귀 포함.
- TC-137-01/02 E2E: 첫 그룹 메뉴 앞 href=/ 도면 목록 링크/키보드, 별도 version list, 현장/직접 URL, 선택 임시 객체 이탈 confirm 취소·수락. 실제 사용자 DXF/DRM/200% 확대 현장 검증 별도.
- 정확 PR HEAD Verify(Typecheck, ESLint, Vitest/Integration, Build, Playwright) 및 Docker pair CI 결론, Codex 미해결 스레드 0, Main 충돌 0. 테스트가 실행되기 전 PASS를 표시하지 않음. 관련 [Issues137-139](Issues137-139.md).

---

## PR #176 Run #345 — M7 signed-auth import isolation regression (2026-10-31)

- The G7 Site-scope integration suite must import the real `requireMemoSearchSites` through `scene-context.ts` while a **test-scoped**, fail-on-use mock only replaces `@/server/context` (its indirect Next `server-only` sentinel). This mirrors existing G7 runtime isolation tests.
- Run all three actual authorization cases: Reader with signed Site A and Admin without grant, Admin with only unsigned Site B, and missing/revoked/disabled sessions. Do not replace the subject under test with a stub and do not allow anonymous fallback.
- PR CI requires Typecheck, ESLint, all Unit/Integration, Next Production Build, browser/signed Greenfield E2E and Docker. Failed Run #345 stopped after one import suite; skipped downstream steps remain NOT RUN.

---

## #88/#90 PR #176 ESLint + P2 회귀 테스트 확장 (2026-10-31)

- `react-hooks/preserve-manual-memoization`: openDelete/resetOutline의 수동 deps에 실제 setDeleteRequest를 포함해 React Compiler mismatch 0; `react-hooks/set-state-in-effect`: deep-link invalid/renderer/unavailable 상태에서 effect 내 동기 setState 없이 메시지 파생, 복구 가능한 HTTP error는 async callback에서만 갱신한다.
- M6-P2-E2E: 새 브라우저 OFF/임시 메모 상태에서 M6 직접 링크 오류 → `메모만 다시 조회`; 동일 WebGL Canvas 노드, 임시 메모 핀·최근 목록 유지. 새 Memo fetch 이외 source load epoch/GeneratedDocument/Undo/Redo 재설정 금지. 저장 상태가 없는 복사 성공/clipboard fallback에는 retry 버튼 없음. `src/tests/e2e/issues88-90-memo-search.spec.ts`에서 첫 절반 자동, 통합 G7 signed 추가 검증으로 후반 커버.
- PR #176 최초 [CI #343](https://github.com/planner77/layoutManager/actions/runs/41148144608)는 Typecheck 성공, Lint 실패로 Unit/Integration/E2E/Build skipped. 다음 실행의 실제 결과 없이 전체 회귀 PASS 선언 금지.

---

## #88/#90 M6/M7 test plan — 2026-10-31 (NOT RUN)

- M6-U1 `src/tests/unit/viewer-link.test.ts`: strict UUIDv4, canonical three-dxf-viewer, secret-free URL, invalid memo IDs.
- M6-E1 `src/tests/e2e/issues88-90-memo-search.spec.ts`: invalid memo URL and unsupported renderer must not focus. M6-E2 **still requires signed G7 browser evidence**: persisted memo focus after DXF/GET race, hidden temporary pin, expired session/403, removed/version mismatch, 320px/immersive, clipboard denial. Existing #85 Tree camera focus test is a precursor, not proof of cross-session M6.
- M7-U1 `src/tests/unit/cad-memo-search.test.ts`: NFC, bounded query/duplicates/unknown keys, invalid dates, page size, plain snippets; M7-I1 `src/tests/integration/memo-search-sql.test.ts`: synthetic Current/old/hidden/deleted/site/filters/injection/SQL parameterization; M7-I2 `src/tests/integration/memo-search-auth.test.ts`: signed Site Reader, Admin without grant, expired/revoked/disabled; M7-E1 `src/tests/e2e/issues88-90-memo-search.spec.ts`: separate home search, empty keyword/no dump, drawing list unchanged.
- Gate: typecheck, ESLint, Vitest, Playwright Chromium, build and Docker checks in PR CI with exact HEAD. For accepted M7 performance, measure 1k/10k/100k synthetic memos across Site grants and page sizes plus DXF content GET count=0 under search. **No numbers or pass status asserted before execution.** G7 authenticated E2E and real GPU/site load remain separate acceptance gates.

---

## #85/#86 — Issue17 및 LayerDropdown WebGL E2E 복원 검증 회귀 (2026-10-31)

- TC-LAYER001 / TC-ISSUE17-001: 기존 `canvas.screenshot().equals(initial)`은 CSS fullscreen/scrollbar/Canvas resize 2px 편차에서도 반드시 false가 될 수 있으므로 복원 조건으로 사용하지 않는다. 정규화 CAD 획 근접 비교를 사용한다. Canvas 중앙에 복원 선 20px 미만은 0점, 512×256/±2px 근접 선 match 92% 초과, Layer 전체 선택/개별 상태·Canvas DOM 유지·원본 재다운로드 0·Zoom 보존을 동시에 검증한다.
- 실제 Layer OFF/전체 해제 시 Canvas의 선이 사라지고 복원 ON 시 나타나는지 Trace/스크린샷 포함 검증한다. 단순 체크박스 복원이나 빈 화면은 PASS로 취급하지 않는다. 기존 수행되는 E2E는 101 PASS/2 FAIL이었고 수정 HEAD 재실행은 NOT VERIFIED.
- #85/#86 M4/M5 경로와 다른 DXF Renderer, G7 Greenfield, Unit/Integration, Docker 빌드는 코드 변경 없이 동일 CI에서 다시 회귀 확인한다.

---

## #85/#86 PR #175 failure regression test matrix (2026-10-31)

- TC-M4-P1: desktop Memo Tree dedicated handle drag beyond 5px -> floating, no canvas DOM remount, close/reopen retains position, keyboard Arrow/Shift placement, ResizeObserver viewport clamp, reset to original right edge. Desktop ESC cancel, drag/tree/canvas gesture isolation; 390px compact modal remains single.
- TC-M4-P2: on OFF, local group assign -> saved M5 completion or date retains group; local group delete -> unclassified without erasing unrelated schedule settings.
- TC-M4-M5-FILTER: group-name search combined with completed/in-progress/unmanaged filter is evaluated with independent status predicate, including memos whose own text does not match group name.
- TC-G7-COMPAT-ANCHOR: v0.47.2 single-row Anchor baseline recognized through runtime-db without silent modification. Inserting only one new feature table with old marker must be rejected as drift.
- TC-TS18047: strict TypeScript compile of memo-groups nullable Version/group branches; source-mode Docker Next baseline must not repeat same diagnostic.
- First PR CI #41137913177 FAILED before tests; new HEAD Typecheck/Lint/Unit/E2E/Docker evidence remains **NOT VERIFIED** until distinct run. Owner requested no monitoring.

---

## #85/#86 Memo M4/M5 PR CI plan (2026-10-31)

M4: CRUD, owner/Version/SHA and stale CAS, atomically reassign deleted-group members, local vs saved visibility, hidden confirmation/WCS, ARIA keyboard/mobile, original Outline/Layer unaffected. M5: nullable Gregorian YYYY-MM-DD/leap/range, enable/disable confirmation, server UTC timestamp first-save/preserve/clear, client completedAt forgery rejected, Tree status filter. DB: new empty baseline exact DDL/FK/trigger/CHECK, historical signatures, G7 audit and denied writers. Regression: existing M1/M2/M3 and S6. PR CI Typecheck/Lint/Tests/Build/Docker NOT VERIFIED yet. [Spec](Issues85-86.md).

---

## #84 PR #173 추가 M3 세션 Snap 및 Codex P1 회귀 (2026-10-31)

- TC-M3-SESSION-01: 정확 Version/SHA 및 visible WCS 2D Polygon/Line의 Endpoint/Vertex/Center만 포함. 12px 이내 최근접, 동일 지점 ENDPOINT 우선, 20k 후보 제한, 다른 Version/SHA·숨김·비가역/NaN 변환 거절. DXF Source Handle claim 없이 일반 Render Scene에서 스냅 가능해야 한다.
- TC-M3-SESSION-02: GeneratedDocument 기반 메모 local=WCS(2,1)에서 Translate(+3,-5), Rotate(90°,origin), Undo/Redo, Delete→BROKEN(last WCS), 동일 ID Undo→ATTACHED; 임의 새 ID로 재연결 금지. MemoSession의 canonically saved WCS/Server DTO에 session target ID가 나타나지 않아야 한다.
- TC-M3-SESSION-03: SceneWorkDocument DXF_IMPORTED 이동/회전·Undo/Redo에 동일 local anchor 적용; SOURCE_ONLY 이후 LAST-WCS 유지 + RENDER 바인딩 강제 BROKEN. Reload/Renderer/Version의 Session Store 삭제. 세션 현재 WCS 명시 해제는 성공한 server PATCH 이후 관계 정리; PATCH 실패 시 유지.
- TC-M3-E2E-01: 합성 DXF Viewer에서 WCS(0,0) 메모 배치→ENDPOINT/Vertex 스냅 후보 확인→세션 전용 앵커 상태 표시→세션 연결 해제 후 WCS 보존. 기존 issue82 M1 Zoom/Drag/CSS fullscreen/UI 수용 회귀.
- TC-M3-P1-01: Memo soft DELETE와 S6 ALL reset에서 종속 CadMemoAnchor를 같은 transaction에 제거, 삭제된 Memo의 dangling ATTACHED 관계 때문에 이후 Outline Move/Delete 또는 SOURCE_ONLY Reset이 실패하지 않음. Audited soft-delete와 원자성 위반 시 전체 rollback.
- 최신 PR HEAD Typecheck/Lint/Unit/Integration/Next Build/Playwright/Docker Smoke 실행 필요. 이전 Run #318 성공과 중간 취소된 신규 runs는 이 후속 구현의 PASS 증거가 아니다.

---

## #84 M3 + #167 S6 합성 회귀 계획 (2026-10-31)

- M3-U1: WCS local (2,1), world(12,21)→Translate(3,-5)→(15,16), Rotate 90°, inverse/round-trip, 범위 초과/특이 행렬 거부.
- M3-I1: 신규 Greenfield CadMemoAnchor FK·불변 Version/SHA/PK·NULL origin 차단/BROKEN one-way trigger. 구 business baseline hash 유지, 이전 설치 자동 Migration 차단.
- M3-I2: Owner/Site/Version/SHA/SceneRevision CAS, 유효 server UUID/CANONICAL refs만 attach; 다른 작성자/Reader/위조 target/다른 Version/CSRF 차단. Outline Move/Rotate/Delete→종속 Memo WCS/revision/BROKEN/append-only Audit 한 transaction, 감사 실패 rollback.
- S6-U1: SceneWork.reset 시 immutable imported ref, 변경된 transform/visibility/Undo/Redo 복원, APP_CREATED Document/Memo 보존.
- S6-I1: SOURCE_ONLY vs ALL 구분, 정확 Live IDs+revision snapshot, 100개 상한/중복/누락/stale/다른 Version에 400/409; 전체 Owner 검증 실패 시 **0행 변경**, 모든 행 soft delete+Audit 원자 거래. Source-only SOURCE Memo만 BROKEN/last WCS 유지.
- S6-E2E: 작업 메뉴 두 실제 명령/Version·수량 확인/취소/Enter/Esc, 기존 Render/Generated selection 및 Scene load 회귀. 신규 테스트 `tests/unit/memo-anchor-origin-reset.test.ts`, `tests/integration/g7-greenfield.test.ts`.
- 실제 실행 전 PASS 주장 금지; PR CI는 Typecheck/Lint/Unit/Integration/Production Build/Chromium/Docker Compose Smoke. 실 CAD·2PC·Owner Field Acceptance #113/#96 별도.

---

## #98/#83 CI #314 server-only 단위 테스트 import 재발 방지 (2026-10-30)

- **TC-PR171-R314-001:** `tests/unit/cad-business-contract.test.ts`는 `BusinessRepository` 및 `server-only` 직접/전이 value import 하지 않고 Vitest 수집/실행 가능. `memoEditOperation`은 PATCH `text|move` 수용, `delete/DELETE/rename/undefined/null` 400 거부; DELETE route-only `remove=true`는 delete 반환; 서비스 호출/감사 응답 결속 검사.
- **TC-PR171-R314-002:** 업무 Schema DDL 불변/감사 append-only, Memo WCS/Session hydration, #97 source rigid-transform attestation, Docker Migrator schema-DDL closure 모든 기존 회귀 유지.
- **TC-PR171-R314-003:** 최신 HEAD의 `npm run db:generate`, `npm run typecheck`, `npm run lint`, Unit/Integration, Next Production Build, Docker smoke, Playwright 자동 CI 실행. 이전 #314 Docker SUCCESS/Typecheck PASS를 최신 HEAD의 PASS로 소급하지 않는다.
- **TC-PR171-R314-004:** 미해결 review threads 0, main behind=0 및 mergeable=true 확인 뒤 push-triggered PR CI 시작만 확인. 요청상 CI 결과 모니터링은 생략.

---

## #98/#83 PR #171 CI #311 실패 재발 방지 회귀 (2026-10-30)

- **RE-CI-01:** `npm run db:generate && npm run typecheck && npm run lint`; 신규 `businessSchema/validation` strict unknown narrowing, `BusinessRepository.list('memo'|'outline')` 호출 타입, `null` Version/actor에 모두 타입 오류 0.
- **RE-CI-02:** `npm run build` + Docker pre-change baseline/new migrator target. `src/Dockerfile`에서 새 business DDL 모듈 COPY, image 내부 `node --import tsx` 로딩 및 최초 Greenfield Compose 통과.
- **RE-CI-03:** 메모 PATCH `operation:'delete'`→400 + 저장/DELETE Audit 미변경; DELETE만 soft delete/DELETE Audit/삭제 응답.
- **RE-CI-04:** 원본 정확 외곽선 임시 Translate+Rotate→`buildServerSourceOutlineExport` immutable base + exact command ops→#97 server attestation 합성 정상, 편집 이력 누락/위조 거부, Undo/Redo 이력 정확 복원. Source SHA/Handle 미검증 우회 금지.
- **RE-CI-05:** Latest HEAD 리뷰 스레드 0·Main conflict 0·fresh PR CI 시작을 관측하고, CI 결과는 사용자 요청대로 모니터링 생략. 실패였던 Run #41056355838은 역사 보존.

---

## #98/#83 — Business CRUD/CAS/Origin 합성 수용 계획 (2026-10-30)

| TC | 검증 내용 | 기대 결과 |
| --- | --- | --- |
| P98-01 | APP_CREATED 순수 WCS 렌더 기하, Source mapping 0, 변조된 polygon/hole/finite/좌표·정점 제한 | 정상 저장, 위조·한도 초과 거절 |
| P98-02 | SOURCE_CANONICAL immutable DXF SHA·Handle·attestation, forged source claim·raw affine | 동일 원본만 허용, 위조 409/422 |
| P98-03 | SceneRevision 변경 뒤 외곽선 이동/삭제, object revision 동시 PATCH | 409, 기존 객체·Audit 불변 |
| P98-04 | Reader/Site Editor/타 Site/CSRF/세션 만료/권한 회수/익명 GET·write | 실제 허용 권한만 통과 |
| P83-01 | Memo POST→reload GET, Version/SHA 분리, author/createdAt/offset 보존 | 동일 ID·WCS로 재접속 복원 |
| P83-02 | Memo text patch와 move patch를 구분, stale CAS·타 작성자 수정·삭제 | Text WCS 불변, 409/403, Audit 원자성 |
| P83-03 | Soft DELETE 뒤 목록 제외, append-only Audit, ACTIVE/OFF/서버 장애 | 삭제 이력 보존, OFF 임시/ACTIVE 차단 |
| PDB-01 | 새 Greenfield exact schema/fingerprint, 이전 baseline 호환, 임의 객체·트리거 변조 | 새 스키마 검증, 역사적 DB 무변경/변조 차단 |
| PDB-02 | Version hard delete와 업무 row 보존, 중도 트랜잭션/Audit 실패 | 전체 rollback, 물리 데이터 보존 |
| PPR-01 | Prisma generate, typecheck, lint, Vitest, Next production build, G7/Scene Browser E2E | 실제 CI 기록으로만 판정 |

`src/tests/unit/cad-business-contract.test.ts`를 추가했으나 작성 시점 로컬 명령 및 E2E는 **NOT RUN**, PR CI는 **NOT VERIFIED**입니다. 기존 #166 합성 CI 통과와 별도입니다.

---

## #166 Scene S5 — 구현 전 AC/TC (2026-10-30)

Manager 설계 선행 → Developer 구현 보고 → Manager 검토 → 동결한 구현의 독립 QA → 수용/재작업 → root PR/CI 시작 순서. 합성 fixture만 사용하며 표는 실행 계획이다.

| TC | 검증·실패 기준 | AC |
| --- | --- | --- |
| S5-01 | Render stable ref/Origin, restored UUID 변경, Click/Ctrl/Meta/Box 및 Mesh 내부 hit, merged geometry 전체 단위; wrong Version/Scene/ref 거절 | 01,02 |
| S5-02 | Handle 없는 Scene/mappedSource=0 및 source Worker 오류 주입에서 render 선택·outline·목록·memo 유지; exact source는 disabled 사유, mappedSource 허위 증가 금지 | 02,05 |
| S5-03 | Indexed/drawRange/world transform/Layer 투영; finite WCS 평면 정상, 비평면·Points·불량 index/degenerate 한도 거절. CONVEX·PRECISE 닫힘/0.02 tolerance/holes/self-intersection 회귀 | 03 |
| S5-04 | Render 결과 optional sourceEntityIds·APP_CREATED/derivedFrom/Version 일치, 생성→이동/삭제→Undo/Redo→Tree/JSON 투영. render JSON은 source attestation 거절, 출처 없는 APP_CREATED 허용·있을 때 Scope 검사, envelope unitCode와 모든 Scene ref 단위 일치, 기존 source JSON 정상·위조 거절 유지 | 03,05 |
| S5-05 | Imported Translate/Rotate/Visibility/Undo/Redo 후 baseline matrix/geometry/asset bytes/source bytes 불변. Layer AND work visibility, hidden 복원, mixed mutation 전체 거절, invalid scope/nonfinite 거절; 변환/작업 숨김 중 exact source 차단 및 Undo baseline 복귀 | 01,04 |
| S5-06 | exact mode의 SHA/Handle/canonical negative·서버 source attestation 전체 회귀. 메모 FREE WCS와 Scene/APP scope, target anchor 미구현은 NOT IMPLEMENTED, 서버 저장/감사 수용으로 오인 금지 | 05,06 |
| S5-07 | #40/#43/#51~54/#82/#126/#127/#138 UI 회귀; Tool OFF=Pan, 선택 모드 Ctrl/Meta 박스와 OrbitControls Pan의 독점·Space 탐색 복원, raw converter entity.layer/READY cadLayer 일치·초기 선택기 visible set, Layer hide 선택 제거, ESC/cancel/resize/reload/renderer·Version 전환/late Worker cleanup, 1 Canvas | 01,06 |
| S5-08 | 전체 Typecheck/Lint/Unit·Integration/Next Production Build, 관련 Chromium E2E·Greenfield Scene 및 실행 가능한 기존 suite. 합성 결과/CI 미관측/실자료 미실행을 분리 기록 | 06 |

실 CAD/DRM/실 GPU 성능·PR CI 완료·병합/배포는 이 로컬 시험의 PASS로 대체하지 않는다. 로컬 실패와 수정·재시험은 FailureLedger에 보존하며 #55/#56/#65/#71/#73/#83/#84 후행 범위를 완료했다고 기록하지 않는다.

---

## PR #169 Codex P2 회귀 추가 계획 (2026-10-30)

- `SC-12-SESSION-READ`: 승인된 Scene status GET 및 blob GET 각각 직전 유효 Session `lastSeenAt`를 갱신하되 Site grant 미존재(403), idle-expired/revoked(401)에서는 변경하지 않는다. 테스트 파일 `src/tests/integration/scene-persistence.test.ts`.
- `SC-17-RENDERER-URL`: `?renderer=dxf-viewer` 경로에서 명시 Scene 생성 후 URL과 mounted renderer가 Three로 함께 전환되고, 재접속 시 이미 게시된 Scene을 사용하므로 원본 DXF GET가 증가하지 않는다. 테스트 `src/tests/greenfield-e2e/first-install.spec.ts`.
- 기존 PR CI 성공(구 HEAD)과 새 HEAD CI 성공을 구분한다. CI 미실행/실패를 PASS로 기재하지 않는다.

---

## #164/#165 Scene S3/S4 통합 Test Case (2026-10-30, 실행 전)

모든 시험은 합성 DXF/임시 DB/임시 Local 또는 Mock S3만 사용한다. 병렬 브라우저 실행은 고유 port/output/DB 경로를 사용한다. 아래 계획은 PASS 기록이 아니며 최종 CI 성공 전 Issue AC를 완료로 체크하지 않는다.

| TC | 검증과 실패 판정 | 연결 |
| --- | --- | --- |
| SC-09 | 기존 SC-01~08 custom DTO/typed array/Origin/ID 회귀; 서버 미신뢰 bytes shape/size/depth/외부 URL/finite geometry/duplicate/ref/Scope 및 sidecar 위조 거부 | AC-S3-01,03,05 |
| SC-10 | Local 실제 immutable write/readback와 SQLite CAS; 신규 READY/reopen/동일 retry/stale revision/병렬 게시 한 승자; source SHA/Version mismatch 거부 | AC-S3-01,02 |
| SC-11 | Mock S3 conditional PUT/readback; partial/timeout/hash mismatch/DB commit/Audit failure 주입; 이전 pointer·원본·업무 sentinel 보존, 불확실 후보 추적 및 재시도 계약 | AC-S3-02,06 |
| SC-12 | Gate OFF/세션 없음/Viewer write/타 Site/타 Version/CSRF·Origin/비활성 actor 거부; 정상 Editor+Site publish; transaction audit와 revision 검사; AUTH active Site read, inactive legacy public read | AC-S3-04 |
| SC-13 | 합성 기존 exact baseline·신규 Greenfield final baseline·격리 migration 적용/재시작·drift 거부; 실제 runtime DB 미사용; 원본 Current/삭제·audit invariants 회귀 | AC-S3-06 |
| SC-14 | 실제 합성 DXF를 명시 생성·게시→독립 새 browser context/reload READY 복원; route 관측 content GET=0와 converter/outline parser 호출=0 각각 assertion; cache 우연한 hit 금지 | AC-S4-01 |
| SC-15 | ID/Origin/WCS/layer/visible/text search/Fit/Zoom·기존 Generated/Memo overlay 계약; renderer UUID 교체 후 stable refs; 2 context 및 Version/renderer 전환, cancellation late result 차단 | AC-S4-02,04 |
| SC-16 | missing/corrupt/schema/builder mismatch/network unavailable의 명시 안내 및 자동 content GET/parse=0, 명시 dxf-viewer fallback만 원본 허용; failed restore의 GPU/listener/Worker cleanup | AC-S4-03,04 |
| SC-17 | #126 fallback/#127 메뉴/#138 panel·resize/fullscreen/accessibility 회귀; source 정밀 기능·독립 업무 영속 미지원 사유를 UI/문서와 일치 | AC-S4-05 |
| SC-18 | 전체 Typecheck/Lint/Unit/Integration/Production Build/일반 E2E 및 관련 Runtime/Greenfield 회귀; 실제 실행 수·실패·생략·환경 한계 기록, PR CI 시작 후 미관측은 NOT VERIFIED | AC-S4-06 |

APP_CREATED 서버 복원·독립 Memo 저장/복원·실 현장 2PC/실 DXF·GPU 픽셀 동등성은 후속 #98/#83/#113이며 합성 2 BrowserContext 성공으로 대체하지 않는다. Scene 상태가 실패해도 기존 업무 데이터를 삭제하지 않았다는 시험과, 아직 구현하지 않은 영속 업무 복원 성공은 구분한다.

---

## PR #168 P2 — SC-08 Custom DTO BufferAttribute 정규화 회귀 (2026-10-30)

- **정상:** `Uint16Array` + normalized=true의 raw 65535 → `BufferAttribute.getY(0)=1`; `Uint8Array` 정규화 색(128/255), `Int16Array` signed 최소값(-1), `Float64Array` 정밀도를 JSON 직렬화→DTO 복원 후 원시 typed array / normalized flag / 실효 accessor 값까지 일치시킨다.
- **음성:** `arrayType` 누락(legacy PoC), 위조/미지원 타입, normalized 문자열, 정수 타입의 소수/범위 초과, Float32 cast overflow, 특수 Float16BufferAttribute를 거부한다. 원래 검증된 digest만으로 의미적 무결성을 주장하지 않는다.
- **회귀:** SC-01~07 및 기존 default Vitest/브라우저 Scene PoC, 전체 Typecheck/Lint/Next Production Build, 기존 Viewer/메모/권한 회귀와 신규 코드의 fail-closed를 최신 HEAD에서 확인한다. 현재 **실행 결과 미확인**이며 CI 실행 전 PASS로 표시하지 않는다.

---

## #161–#163 Scene S0/S1/S2 시험 계획 (2026-10-30, 구현 전)

Manager 요구·설계/AC 기록 → gpt-6-sol Developer 구현 → gpt-6-luna 독립 QA → Manager 수용 → root commit/push/단일 PR/CI 시작 순서. CI는 시작까지만 확인하며 결과 모니터링하지 않는다.

| TC | 기대 결과 |
| --- | --- |
| SC-01 | 유효 SceneAsset/Object/AppObject 및 invalid ID/Origin/scope/SHA/schema/state/revision/NaN/중복/derived reference 거부; origin mutation 거부 |
| SC-02 | lifetimes/reset A·B/CAS·Undo/권한/API 소유권 문서 및 도메인 계약 일치, 신규 DB/API 없음 |
| SC-03 | 실제 adapter render tree tagging, no handle/merged block/repeated INSERT 별개 ID, fresh renderer UUID에서도 stable ID 대응 및 optional sourceRef |
| SC-04 | GeneratedDocument 생성/편집/Undo/Redo/visibility의 APP_CREATED/ID 불변; SOURCE/GENERATED 선택·JSON·메모 회귀 |
| SC-05 | 실제 getFromPath 합성 DXF→asset bytes→생성 context 종료→새 Browser context에서 loader 재구축/렌더·bbox/geometry/layer/text/ID 비교 |
| SC-06 | digest/길이/format/schema/builder/renderer/source/Version 위변조·중복 IDs/Origin·외부 자원·overlay 혼입 fail closed; 이전 데이터 불변 |
| SC-07 | LINE/CIRCLE/ARC/LWPOLYLINE/nested repeated mixed BLOCK/TEXT/MTEXT/large WCS + Three JSON/GLB/custom 각 size/gzip/parse/serialize/restore·fidelity·unsupported 경고 기록 |

새 unit은 기본 Vitest에, Browser PoC는 기본 Playwright 회귀에 포함한다. 전체 Typecheck/Lint/Unit/Next production build 및 관련 E2E를 실행한다. 환경 준비 오류·실패·수정·재시험은 FailureLedger에 누적하고 SKIPPED/NOT RUN을 PASS로 바꾸지 않는다. 실제 DXF·GPU/2PC·운영 CPU 서비스·DB/S3 영속·GHCR·배포 수용은 별도이다.

---

## #109 PR #159 — 2차 CI 계약 정합성 보완 AC (2026-10-30)

- 근거: Run `40946304142`, HEAD `b5883922`, Unit 596 PASS / 1 FAIL (`TC-IMG67-001`); Docker Greenfield 설치/CAD/restart smoke SUCCESS. `npx vitest run tests/unit/standalone.test.ts --reporter=dot` 로컬 RED: 7 PASS / 1 FAIL, 591ms.
- GF-109-CI-CONTRACT: 기존 native SQLite 단일 COPY/레이어 감사 검증을 보존하고, 현재 인증 Greenfield smoke의 create → App 중지 → migrator 재실행 → App 재기동 → verify 순서 및 최초 호스트 코드 전달을 검사한다. 폐기된 익명 CRUD 명령을 복원하거나 테스트 skip으로 우회하지 않는다.
- AC: focused RED→GREEN, Typecheck/Lint/전체 Unit·Integration/Build 및 신규 Greenfield UI 검증. 실패 원장에 Run·Job·FAIL/SKIPPED와 실제 로컬 결과를 구분해 기록. main behind/충돌·미해결 스레드를 재확인한 뒤 PR 브랜치 non-force 갱신으로 새 CI 시작, 결과 모니터링 생략.
- GF-109-SETUP-ALERT: 최초 웹 Setup의 잘못된 코드 제출은 `g7-first-setup` 내부 `role=alert`에서 `SETUP_DENIED`를 검증한다. Next 경로 announcer와 혼동하지 않고 올바른 코드·비밀번호 변경·로그인·Setup 영구 폐쇄 검증을 계속 수행한다. 전역 alert의 로컬 strict-mode 실패를 RED 근거로 보존한다.
- 범위: 테스트 계약·검증 문서 보완. Runtime/Schema/보안 정책 변경 없음, 미릴리스 0.44.2 후보 유지. 현장 AC8은 별도 미검증.

---

## #109 PR #159 CI 실패 재발 검증 보강 (2026-10-30)

- GF-109-TSC: `greenfield-auto.ts`의 FD `closeSync`가 import되어 strict TypeScript 및 finally cleanup 수행, 보안 검사 우회 금지.
- GF-109-WEBPACK: CLI의 `greenfield-install.ts`를 Web Runtime Route import graph에 포함한 상태에서 Next Production webpack/기준·신규 Docker 이미지 Build 성공; `new URL('../../',import.meta.url)`의 모듈/자산 해석 실패 재발 금지.
- GF-109-GRANT: 최초 Admin Site0→BU/Product/Site 생성→**해당 새 Site 본인 명시 Grant**→Building/Floor, Grant 전에 site-scoped 작성 거부, 이후 CAD upload/Current/DELETE와 Audit·restart 검증.
- GF-109-E2E-ROOT: Playwright CLI Runner와 Worker는 `G7_GREENFIELD_E2E_ROOT`를 동일하게 사용; 초기설정 code를 다른 DB/디렉터리에서 읽지 않도록 첫 Admin 웹 설정과 User1 이후 재진입 차단까지 실제 브라우저에서 확인.
- 직전 Run의 선행 실패로 SKIPPED된 Lint·Unit·통합·브라우저·Docker는 새 PR CI의 실제 결과를 확인 전까지 PASS로 인정하지 않는다.

---

## #109 최신 합성·컨테이너 검증 계획 (2026-10-30)

1. **Final Schema:** 완전 빈 named volume에서 단일 baseline/FK/checksum, CAD 암호 트리거 2개, User/Site/CAD/Audit 0건. 동일 Compose `migrate` 재실행 및 App 재시작에서 byte-preserving 유지.
2. **Fail-closed:** 기존 SQLite 파일, CAD 파일, 이전 서명 mode DB, 중간 실패로 marker 누락, 0600/UID 위반, schema fingerprint·트리거 손상, 소스/이미지 태그 불일치, Recovery HOLD 시 시작/쓰기 차단. 오류 시 삭제/수정 0건.
3. **First Admin:** GET 웹 CSRF+HttpOnly, 원본 코드 미노출, 잘못된 Origin/Host/CSRF/code/만료/5회 초과 거부, 최초 User+Admin Role+Audit atomic, 강제 초기 PW 변경 및 duplicate bootstrap/복구 코드 재사용 차단.
4. **Site0→관리:** Admin with no Site grants creates BU→Product→Site→명시 Site Grant→Building→Floor, Grant 전 Site 범위 기준정보/CAD 쓰기 403, After Grant Editor/Admin only; 다른 Site·Reader 차단. 브라우저 Playwright 화면과 REST 양쪽에서 확인.
5. **CAD/Session/Audit:** 합성 DXF 등록/Current/실물 content hash, deletePassword 요구 및 DELETE, DB Audit commit/rollback, 8h/30m/3 session, invalidate, CSRF, 사용자/Grant 회수.
6. **CI/Docker:** Typecheck, ESLint, Vitest, 기존 E2E+분리 신규 Greenfield E2E, Build, 신규 0.44.2 App/Migrator Docker Smoke, 컨테이너 강제 재생성 후 로그인/도면 유지, 구 익명 CI Smoke를 대체한 엄격 G7 경로. 실제 LAN PC 2대/실 DXF/OCI registry provenance는 Owner 완료 전 **NOT VERIFIED**.

---

## #153 Greenfield 회귀 테스트 계획 (2026-10-29)

1. 빈 DB에서 단일 최종 Schema, 삭제비밀번호 두 트리거·FK/Schema fingerprint·설치 baseline 1건 검증.
2. 비어 있지 않은 DB, 경로·권한·UID 문제, 재실행·구 migrator CMD, 명시 ACK 누락 거부.
3. 새 Site만 단발 seed, 새로운 UUID 및 중복 시드 거부.
4. Owner 서명/Scope/Origin/만료/Current App+Migrator Digest 변조 차단, 서명 갱신 확인.
5. Admin 일회성/초기 변경, 사용자·Site 권한, CSRF/Origin, 세션·Audit·CAD 작업 및 신규 DXF 수동 업로드.
6. Typecheck/Lint/Unit/Integration/Docker/E2E; 실사용 DXF/PC2대 수용. 구 DB Migration/복구/Snapshot/기존 데이터 비교는 테스트 대상 아님.

# 구현 Unit·Acceptance Criteria·테스트 계획

## TC-G7-153 — 운영 통합 회귀 계획 (2026-10-29)

- TC-153-P2-SITE: 실제 Admin 기준정보 비활성화→새 로그인/기존 세션·관리 API 정상→다른 승인 활성 Site CAD 쓰기 성공·비활성 Site 쓰기 거부→같은 UI/API 경로 재활성화·쓰기 복구. 미승인/누락 Site 거부 보존.
- TC-153-P2-LOCK: 자식 프로세스가 실제 Migration/Restore lock을 보유하는 동안 동시 실행 거부→SIGKILL/exit 확인→새 프로세스의 명시 RESUME 및 동일 Snapshot Restore 성공, DB/CAD/S3 export/Audit 불변 확인. 예외 finally만으로 중단을 모사하지 않는다. 잘못된 lock 경로·권한·symlink/hardlink는 fail-closed.

1. AUTH: 실제 Runtime Route 로그인/초기 변경/로그아웃/Session 조회, 만료·회수·비활성화·실패 제한, Cookie·Origin/CSRF·위조 사용자/역할 Header, 공개 Host/내부 bind 주소 분리.
2. RBAC: Reader/Editor/Admin, 명시 Site·교차 Version, Grant/회수 즉시 반영, 기준정보/재분류를 통한 권한 우회 차단, 관리자 초기/복구 CLI.
3. CAD/Audit: 익명 GET 및 기존 Multipart 등록/Current/DELETE 암호·원본 SHA 보존, Session을 거래 시각에 검사, 변경+Audit 실패 원자 rollback와 안전한 거부 감사.
4. GATE: 기본 OFF/정상 Auth-only/Write Scope, 단순 true 거부, 서명·독립 Trust·릴리스/Schema·4 digest·Site·만료·복구 HOLD·Preview 충돌 및 손상 Schema 거부.
5. MIGRATION: 임시 0700/0600 Clone의 실제 6→7 적용·재실행·실패/부분 적용 HOLD, Local CAD/versioned S3-export 동일 Snapshot 전체 복원, FK/Version/Current/SHA/Audit 및 구 6-Migration 호환성.
6. REGRESSION: Typecheck/Lint/전체 Unit·Integration/Production Build, 주요 Viewer·업무 E2E·Legacy Migration, Docker 빌드/native SQLite/DB·CAD persistence 검증. 실제 OCI 이전 이미지와 실제 Site S3·LAN 수용은 별도 NOT TESTED.

기존 핵심 Assertion/실패 기록을 보존한다. 최신 HEAD PR CI는 시작 사실만 기록하며 결과를 관측하지 않았으면 SUCCESS로 표시하지 않는다.

## TC-S35-R0 — #154 Owner 릴리스별 GO/NO_GO 오프라인 사전검증 (2026-10-28)

- TC-R0-01: 합성 17개 C0 Receipt+SHA·Owner/QA Ed25519 서명, 올바른 Site Trusted Release/Scope, 릴리스별 Owner 서명·Source/Schema/4 Digest/SNAP/Epoch/CR/Version, Owner ID·Operator ≠ Rollback Operator 및 승인시간/24h 이내 유효기간 일치 시 `LOCAL_RELEASE_DECISION_CONSISTENT_NOT_ACTIVATED`; 실제 실 운영 모든 불변 플래그 false.
- TC-R0-02: Owner `NO_GO`, 무서명/잘못된 키/동일 키·C0 변조, Source/Schema/OCI 역할/Scope/SNAP·Epoch/CR/Version mismatch, 현장 별도 Trusted Release 제공 누락/위조 필드, 만료/미래/24h 초과/잘못된 UTC/작업자 동일/미승인 window -> `BLOCKED`. C0 미실시 `PENDING`은 GO가 아니다.
- TC-R0-03: 결과에 실 Site 원본/권한·서명/Hash/Key·EV/QA/SNAP/CR/내부 Registry/Path 등 Echo 0; 임의 Secret 포함 Unknown Fields 거부. 합성 only, 실제 현장 원본/OCI/Writer/Snapshot/Restore·Rollback 테스트 GitHub CI 금지.
- TC-R0-04: GHCR 정확 제목 `#154 | S3-5-R0 Offline release decision preflight [G7-S3-5R0-NO-GHCR]` + 정확 15-path만 publish=false, production Prisma/preflight/runtime/API/other Workflow/Compose/Dockerfile/private 증거 추가 시 fail-closed, 제목 근접/일반 Tag 정책 유지.
- TC-R0-05: 최신 Main 기반 PR CI Typecheck/Lint/Vitest/Build/E2E/Docker/Migrator/Smoke 및 리뷰 스레드 확인; CI 실행 전 통과 주장 불가. B2/C 실 Owner 보고와 R0 합성 결과는 #153 운영 GO와 무관.

## TC-126-RECOVERY / #151 PR #152 — 한 번의 성공 GET과 허용 가능한 Abort 분리 (2026-10-28)

- 선행 Run `40638297319` HEAD `c31036cd94b81118f8064591c9b8b74c7cd5e246` Chromium E2E 91/92 PASS, TC-126 `expect(gets).toBe(1)`이 2회 개시 GET으로 실패. 실제 두 GET이 완료됐는지는 로그로 확정되지 않음. Docker, Typecheck/Lint/Unit/Build 성공과 별개로 E2E FAIL, Legacy Migration SKIPPED를 유지.
- TC-126-ABORT-01: Three font stalled → 수동 dxf 전환 성공, 초기 in-flight GET abort 발생 가능. **성공한 원본 완료 GET 반드시 1개**, 초기 취소 최대 1개, Network failed reason은 `ERR_ABORTED/cancelled/canceled`만. 시작된 모든 요청은 settled, `gets<=2`; 두 개 완료/실패 원인 미분류/재시도 미종결이면 FAIL. renderer `dxf-viewer`, 완료 상태, Overlay·Notice·Canvas 1개/Blob 오류 0 불변. 단순 count/Assertion 제거 금지.
- TC-126-ABORT-02: 기존 source-failure 404는 fallback 성공 간주 금지; 기존 자동 fallback·수동 Three/dxf 및 완료 GET 계측 회귀 유지. 실제 소스 다운로드 캐시 버그를 테스트에서 은폐하지 않는다.
- TC-C0-SCOPE-16: Owner Managed 조건의 정확 Squash `#151 | S3-4-C0 Owner Managed offline trust binding [G7-S3-4C0-NO-GHCR]` + **기존 15개 + E2E Test path 하나**만 GHCR SKIP. 그 외 runtime/Prisma/other workflow/Docker/Compose/원본 사내 evidence 경로는 차단. 근접 제목/태그 조건 기존 유지.
- TC-C0-GATE: 새 HEAD Typecheck/Lint/Unit·Integration/Build/E2E/Legacy/Docker/Smoke/Guard를 실 CI에서 재검증, 이전 Run 실패·skip 보존. 새 Run 시작은 결과 성공 아님. 실제 현장 Owner Managed evidence/OCI/Restore/Rollback/S3-5는 별도 NOT VERIFIED/BLOCKED.

## TC-C0 — #151 Owner Managed 비반출 S3-4-C0 신뢰 영수증·서명 검증 (2026-10-28)

- TC-C0-01: 기존 S3-4-A + B2-5 합성 Packet의 17 체크 PASS/EV·QA·SNAP/Epoch·CR/Source·Schema/OCI 역할 4 Digest가 정상이고 17개 별도 작은 Receipt Bytes/SHA가 일치한 경우 현장 별도 Owner/QA 2개 Ed25519 서명과 유효한 시간 Window이면 `LOCAL_SIGNED_RECEIPTS_CONSISTENT_NOT_SITE_GO`. 어떤 경우에도 `operationalGo=false`, `runtimeActivated=false`, 실제 Source/Registry/Writer/Restore·Rollback/독립 QA 검증 Flag false.
- TC-C0-02: Raw Receipt Bytes 변조/해시 변조, 누락·중복·가짜 체크/EV ID·Size 한도, Packet Snapshot/Source/4 OCI Digest/Schema/Epoch/CR 변조·서명 재사용은 모두 `BLOCKED`; 단독 입력 키·틀린 공개키·동일 Key/개인키·잘못된 서명과 악의적 공개키 대체도 차단.
- TC-C0-03: 서명시간/미래/만료(24h 초과)/Invalid UTC/Owner/QA 불일치, `NOT_RUN`은 `PENDING`, `FAIL/CANCELLED`·변조된 Packet은 `BLOCKED`; 반환된 결과 JSON에 실제 증거 Bytes/Key/Path/ID/Hash·Secret을 절대 반사하지 않는다.
- TC-C0-04: GHCR 정확 `#151 | S3-4-C0 Owner Managed offline trust binding [G7-S3-4C0-NO-GHCR]` Squash+15개 명시 파일만 skip. 유사 제목·유사 파일, 운영 Prisma/서비스/기존 CAD API/Dockerfile/Compose/Nginx/타 Workflow·Secret/실 증거 경로는 fail-closed, 정식 Tag 정책 유지. 이전 #142 B2-5, #67 및 기타 GHCR 예외 회귀 무변경.
- TC-C0-05: Main CI 40636610114 SUCCESS/release-scope SUCCESS/GHCR SKIPPED는 B2-5 선행 완료만. 신규 HEAD PR CI Typecheck/Lint/Unit·Integration/Build/E2E/Docker/Smoke 및 최신 리뷰/스레드 결과는 실제 관측 전 `NOT VERIFIED`. 이 시험은 합성 코드 검증이므로 **실 현장 OCI 출처/Writer Zero·Backup/Restore/Rollback/사내 Owner Managed 수용은 별도 실제 실행 확인 전 NOT RUN**.

## #142 B2-5 — 최신 Main(#150) 정렬 및 Owner Managed QA 경로 검증 (2026-10-28)

- TC-B2-5-CI-01: PR #150 Main `dec723ca6512488d7d45148762fbe1e6395790a6`, Main CI [40631046297](https://github.com/planner77/layoutManager/actions/runs/40631046297)의 release-scope SUCCESS/GHCR Job SKIPPED를 선행 증거로 확인. #67 압축 TAR 패치와 B2-5 신규 검증기를 함께 보존하되 어느 한쪽의 CI 성공을 신규 HEAD 성공으로 전가하지 않음.
- TC-B2-5-CI-02: GHCR exact title `#142 | S3-4-B2-5 Disposable private evidence reconciliation [G7-S3-4B2-5-NO-GHCR]`/15-file allowlist 및 별도 #67 CI exact title/8-file allowlist를 모두 통과, 제목 근접·운영 Prisma/Dockerfile/타 workflow/런타임 파일 변경은 fail-closed 거부. 기존 B2-4 미게시 테스트도 유지.
- TC-B2-5-CI-03: Owner Managed QA 경로 승인(자동 Codex quota 실패=승인 아님), 불변식 17 check/EV·QA·SNAP/OCI 4 digest의 합성 양성·오류·결함 주입, Typecheck/Lint/Unit/Integration/Build/E2E/Docker/Migration/Smoke 및 최신 HEAD 변경 파일/충돌/Review thread 검증. 새 PR CI 성공은 실제 결과 확인 전 NOT VERIFIED.
- TC-B2-5-CI-04: 사내 실 Writer/SQLite/CAD/S3/OCI 원본·7 Migration/실 복구·Rollback·RTO/RPO/독립 QA·Owner GO·Auth/CAD Write는 별도 운영 승인 전 NOT RUN. #142/#109/#96 OPEN/BLOCKED.

## #142 TC-B2-5 — 합성 EV/QA/SNAP 교차대조 및 GHCR fail-closed (2026-10-28)

- 양성 Fixture: 17 S3-4-A 체크 PASS+EV/QA/SNAP, 네 OCI immutable digest/Source/Schema, UTC 순서가 모두 일치해도 실제 증명·GO 플래그는 false. Check 배열의 순서만 바꾼 경우 정확 name 기반 통과.
- 음성 Fixture: 검증 항목 누락/중복/미승인 Key, EV 재사용/교환, QA/SNAP/Source/Schema/OCI digest 불일치, ISO 날짜 무효·역행, readiness PASS 위조, FAIL/CANCELLED, NOT_RUN, 비밀·원본 CAD/S3 경로 포함. Result reasons는 상수 코드만 출력.
- GHCR Guard: 정확 B2-5 Squash Title+15-file allowlist만 Main publish=false, 운영 SQL/App/Deploy/Compose/Nginx/다른 workflow 및 유사 Title은 fail-closed, version tag는 정상 정책. Typecheck/Lint/Unit/Build/E2E/Docker/Smoke 최신 PR HEAD 검증 필요; 결과 관측 전 NOT VERIFIED.
- 운영 현장 검증은 이 테스트가 대신할 수 없으며 Owner 별도 승인 전 NOT RUN.

## TC-CI67-D29 — Docker 29 image-layer TAR 자동압축 지원과 fail-closed 회귀 (2026-10-28)

- 배경: Issue #142 PR #149 Run #40613450861 attempts 1/2/3 Docker layer audit는 Python `r|`(비압축 전용)의 `tarfile.ReadError: invalid header`에서 중단. 실제 압축 포맷은 현장 레이어 Header 미확보로 미확정; Python 3.14 `r|*`의 지원 압축 자동 검출을 적용.
- TC-CI67-D29-01: 기존 RAW Nested TAR baseline 중복 2회/Optimized 1회에서 동일 Node.js native `.node` 및 JS Package SHA/중복 byte/레이어 수를 정상 집계; 기존 시험 그대로 유지.
- TC-CI67-D29-02: gzip·bz2·xz Nested TAR를 `layer.tar`라는 이름으로 docker-save outer TAR에 구성; 중복/최종 SHA가 불변이고 optimized 중복 0을 입증. Python 3.14 `compression.zstd` 가용 Runner에서는 zstd도 동일 Member 인벤토리 검사.
- TC-CI67-D29-03: 손상된 비압축 TAR와 gzip에 담긴 무효 TAR를 각각 ReadError/TarError로 거부, 빈/누락 Native·원본/최적화 SHA 불일치·중복 재도입·transition size 미절감은 기존대로 실패 처리. 절대 Skip/Audit Success 강제/Assertion 약화 금지.
- TC-CI67-D29-04: 별도 `#142 | #67 Docker layer archive compatibility [CI-142-LAYER-NO-GHCR]` 정확 Squash와 지정 8 파일만 GHCR Skip. 운영 SQL/API/Dockerfile/Compose/타 Workflow/타 Script/유사 제목 차단, tag 발행은 일반 정책 유지.
- TC-CI67-D29-05: 새 CI에 `python3 -m py_compile`, Python 단위, PR Typecheck/Lint/Unit/E2E, Docker build/Layer audit/Migrator/Smoke 및 GHCR Guard unit 모두 요구. 최초 Run 시작과 SUCCESS를 구분; Code/Runner 환경 오류 원인 분리, 실 Registry/현장 Writer/DB/CAD/S3/Restore/GO 금지. 지원 PR 병합 전 기존 B2-5 PR #149는 계속 미검증.

## #142 B2-4 — 동일 SNAP 합성 Restore/Rollback Replay 및 Failure Injection (2026-10-28)

- TC-B2-4-01: 격리 in-memory SQLite CAD 6 baseline에 Local DXF/S3 DWG 두 Version과 Current/nextVersion/SHA를 합성 등록, 격리 G7 Auth 7th 후보 SQL을 별도 Candidate Buffer로 적용 후 baseline 복사본을 Rollback Buffer로 사용. Source→Candidate→Rollback 전 단계 `SNAP-*`/`E-*` 및 Marker bytes·S3 Marker VersionId, Local/S3 모든 오브젝트 ID/Locator/VersionId/Bytes 일치, B2-3 CAD/QuickCheck/FK/Audit 8 Tables 검사. 기대 `DISPOSABLE_REPLAY_MATCH_NOT_SITE_PROOF`, registry/site/restore/rollbackExecuted/GO false.
- TC-B2-4-02: B2-1 합성 4 OCI manifest/config Role(app,migrator,rollbackApp,rollbackMigrator) Digest, Source Revision/SemVer, Schema/Capability 및 distinct rollback pair 로컬 유효 계약; mutable tag/Role 누락/rollback source mismatch/label wrong -> `OFFLINE_OCI_PAIR_BLOCKED`. 양성도 `rollbackCompatible=false`이며 실제 OCI 실행/Registry 인증 아님.
- TC-B2-4-03: 원본/Candidate/Rollback 다른 SNAP/Epoch/S3 Marker bytes/version claim, Local/S3 Export 버퍼 손상·누락·중복 Version mapping, S3 Version claim swap, Rollback SQLite 바이트 변조 또는 G7 Candidate를 Rollback으로 잘못 사용 → 각각 `SNAPSHOT_EPOCH_MISMATCH`/`S3_MARKER_MISMATCH`/`CANDIDATE_OBJECT_MISMATCH`/`ROLLBACK_OBJECT_MISMATCH`/`ROLLBACK_SQLITE_BYTES_MISMATCH` / BLOCKED.
- TC-B2-4-04: 후보 7th 적용 중단·기존 CAD Version SHA/Current/FK 또는 8 Auth Schema 손상 시 B2-3 검사 실패 인계 `CANDIDATE_INVARIANTS_BLOCKED`; 임의 운영 Path 주입/invalid Bytes 거부. Restore/rollback RTO/RPO·실 Side Effect/Owner signature 가짜 생성 금지.
- TC-B2-4-05: 정확 `#142 | S3-4-B2-4 Disposable rollback replay [G7-S3-4B2-4-NO-GHCR]` Main Squash Subject 및 15-file allowlist만 GHCR skip, 활성 Prisma/후보 SQL·Dockerfile/Compose/Nginx/서비스 API·다른 workflow Path/제목 근접값 fail-closed; 일반 release tag 정책 그대로.
- TC-B2-4-06: 최신 HEAD Typecheck/Vitest/OCI/Docker/Build/E2E/PR CI·Codex 재리뷰/스레드·Main 정렬 확인 전 `NOT VERIFIED`. 실 Site Source/Writer/Restore/Rollback 및 RTO/RPO **NOT RUN**.

## TC-M1-E2E-001 — Desktop→390px Mobile Modal/메뉴 경계 (2026-10-28)

- WCS(10,20) 임시 Memo와 텍스트만 변경/Zoom·Pan 후 CSS fullscreen에서 Viewport 390×844 적용. 모바일 `viewer-tools-dock[role=dialog]`가 열린 것을 대기하고 `header.inert===true` 확인; 이 상태에서 상단 메뉴 클릭을 강제하지 않는다.
- 모바일 `도구 닫기`로 실제 Drawer 닫기, dialog unmount 및 `header.inert===false` 확인 후 `보기 > 화면 맞춤`을 정상 클릭한다. Desktop 1280×820 복귀, PIN 재선택, 좌표 (13,15) 명시 이동/텍스트 수정 이후 불변 확인. #127 Drawer 접근성, #138 향후 movable 정책과 기능 경계 분리.
- 실패 증거 [Run 40583276569](https://github.com/planner77/layoutManager/actions/runs/40583276569) E2E 91/92·Timeout. 본 E2E 보완 및 전체 재검증 결과는 새 HEAD PR CI 완료 전 NOT VERIFIED. 타 Renderer/기존 CAD/영속 DB/G7 운영 변경 없음.


## TC-M1-REL-001~005 — Issue #82 v0.43.0 정식 이미지 Pair (2026-10-28)

- TC-M1-REL-001: `src/package.json` 버전과 `src/package-lock.json` root+packages[""].version = **0.43.0**; 기존 dependencies/실 Prisma schema/운영 설정 불변. 기존 `v0.42.1`은 수정/태그 이동 금지.
- TC-M1-REL-002: 최신 버전 정렬 HEAD의 PR CI(Verify Typecheck/Lint/Unit/Chromium E2E/Legacy Migration E2E, Docker size/migration/runtime smoke) 성공 및 미해결 Review 0, Main 충돌 0. 기존 [40580691233](https://github.com/planner77/layoutManager/actions/runs/40580691233)은 정렬 전 HEAD 성공.
- TC-M1-REL-003: Main Squash push의 release-scope `publish=true`, Main CI run 정합성, GHCR candidate App/Migrator 두 digest 독립 Registry inspect, 정확 `:0.43.0` / `:0.43.0-migrate` pair 및 `:latest` alias 승격 확인. 단순 Main CI 시작 또는 v0.43.0 Tag 존재만으로 게시 완료 아님.
- TC-M1-REL-004: 합성 WCS 메모 TC-M1-UNIT-001~006, E2E-001~006, 기존 Viewer/Source/Outline/Generated/Fullscreen/Drawer/Escape 회귀 유지. 실 CAD/GPU/native 현장 시험은 #113·Owner 별도 증거.
- TC-M1-REL-005: `#83` Memo server CRUD/Auth, `#109/#96` G7 Writer/Prisma/운영 DB·CAD·S3 활성화 0; 버전 릴리스가 운영 Go/No-Go를 뜻하지 않음.

## #142 B2-3 — SQLite AFTER Trigger RAISE(FAIL) Audit 원본 행 보존 P2 회귀 (2026-10-28)

- TC-B2-3-08: 정상 `g1_audit_no_update`·`g1_audit_no_delete` BEFORE/ABORT Trigger의 명령 거부와 변경 전후 전체 AuditEvent 레코드 동등성을 메모리 복제본에서 확인 → 합성 일관성 상태 및 `auditAppendOnlyChecked=true`, site/GO=false.
- TC-B2-3-09: 합성 후보 SQL에서 기존 UPDATE Trigger를 같은 이름의 `AFTER UPDATE ... RAISE(FAIL)`로 바꾸어 예외를 던지면서도 UPDATE가 반영되는 악성 상황 → 전체 행 변경 검출, `AUDIT_NOT_APPEND_ONLY/BLOCKED`, auditAppendOnlyChecked=false. 삭제 검사는 첫 불변 위반 뒤 추가로 진행하지 않아도 됨.
- TC-B2-3-10: 기존 DELETE Trigger를 같은 이름의 `AFTER DELETE ... RAISE(FAIL)`로 바꾸어 UPDATE는 정상 BEFORE/ABORT로 거절되지만 DELETE 예외 후 행이 실제 없어지는 상황 → 전체 행 변경 검출, `AUDIT_NOT_APPEND_ONLY/BLOCKED`.
- TC-B2-3-11: before/after 전체 행 비교는 다른 AuditEvent row에 대한 부수 변경도 검출하며 안전 Reason만 출력. 최신 HEAD PR CI/리뷰 0건 확인 전 PASS 미선언, 실제 Site Audit 증거·원본 DB/S3 검사 아님.

## Issue #142 B2-3 CI 복구 + Local Locator Owner 회귀 (2026-10-27)

- TC-B2-3-05: `exact(unknown)`의 `null` 명시 제외 및 Record 타입 좁힘; 신규 HEAD `npm run typecheck`, Next.js Docker baseline Build 재수행으로 TS2769/TS2345 회귀 없음 확인. 최초 Run #40511480917 두 Job 실패는 같은 TS 원인임을 구분; 이후 스킵된 ESLint/Unit/Integration/Build/E2E/Smoke를 신규 CI에서 실제 실행해야 한다.
- TC-B2-3-06: 동일 Local CAD `storage_path` 문자열을 가진 합성 **before/after SQLite**에서 첫 Segment가 다른 Location UUID이거나 두 번째가 다른 DB Version UUID인데 Asset Bytes·SHA·Claim locator는 동일하고 DB FK·Current/nextVersion 정상이어도 `LOCAL_LOCATOR_OWNER_INVALID/BLOCKED`. 정상 `<actualLocationId>/<actualVersionId>/original.ext` 허용, S3 객체 UUID↔DB Version UUID 독립성 유지.
- TC-B2-3-07: 정확 no-GHCR 제목/15-file allowlist·실 운영 접근 금지 회귀, Main 정렬·Codex P2 스레드 처리와 최신 HEAD 재리뷰. 테스트 새 HEAD 결과는 관측 전 NOT VERIFIED.

## #142 B2-3 — 7 Migration·CAD 무결성·Fault Injection TC (2026-10-27)

- TC-B2-3-01: 기존 활성 CAD 6 Migration SQL과 G7 quarantined 6 SQL byte 동등·후보 Auth 7번째가 활성 경로 밖임을 확인; UID/0700·0600 Guarded `prisma migrate deploy`가 별도 합성 DB에 Migration History 정확 7건 및 8 Auth Tables, SQLite Quick Check/FK=0. 이 CLI 시험과 seeded 데이터 시험은 분리.
- TC-B2-3-02: 동일 6 CAD SQL 후 Local DXF/S3-export DWG 2개 CAD Version(Current/nextVersion/SHA/Storage Path)을 합성 SQLite에 삽입하고 후보 7번째 SQL 전후 모든 CAD 7 Tables Row/Byte Hash 비교, Auth 8 Table와 Audit append-only UPDATE/DELETE 실 차단. 양성 `DISPOSABLE_SEVEN_SCHEMA_INVARIANTS_ONLY`, 실제 Site/GO false.
- TC-B2-3-03: CAD Version SHA·Current·nextVersion 수정, Local/S3 export Byte tamper, FK 위반, 누락 Auth Table/Trigger, Audit 이름만 같은 가짜 Trigger와 중간 Transaction throw·ROLLBACK → BLOCKED/ABORT. 입력에 운영 DB 경로 등 임의 필드 포함·Bytes 누락도 거부.
- TC-B2-3-04: exact G7-B2-3 no-GHCR squash 제목+15개 파일만 `publish=false`; wrong title/active Prisma·Dockerfile/Compose/Nginx·runtime API·기타 workflow 차단, 태그 정상 게시 정책 유지. 새 HEAD PR CI·Codex 결과는 실관측 전 `NOT VERIFIED`. 현장 Snapshot/OCI/Restore/Owner 수용 `NOT RUN`.

## Issue #82 — TC-U1-E2E-001 / Viewer 그룹 메뉴 지원 상태 회귀 (2026-10-28)

- **지원 렌더러:** three-dxf-viewer + DXF + valid Version/SHA + ready에서 `작업 > 메모 추가/편집`은 `toBeEnabled()`; `aria-disabled="false"`의 **속성 존재를 단정하지 않는다** (`ViewerCommandMenus`는 disabled=false 시 해당 속성 미렌더).
- **미지원 렌더러:** dxf-viewer는 `toBeDisabled()`와 `aria-disabled="true"`, DWG도 disabled. Native HTML disabled 대신 ARIA disabled인 현재 그룹 메뉴의 실제 접근성 상태를 Playwright로 확인한다. 기존 U1 fullscreen/layers/Canvas DOM/GET 1회 및 M1 WCS 불변·Source fail-closed 검증은 계속 유지.
- **재발 방지:** UI 속성 문자열 표현 방식이 아닌 ARIA/button 의미에 근거한 E2E assertion 선택. [Run #40512645193](https://github.com/planner77/layoutManager/actions/runs/40512645193) 91/92(FAIL)를 성공으로 재분류하지 않으며, 수정 HEAD CI는 **NOT VERIFIED**.

## #142 B2-2B — CadFileVersion.storagePath Unique P2 회귀 (2026-10-27)

- TC-B2-2B-07: 합성 SQLite의 `UNIQUE(storage_path)`를 유지한 상태에서 Local 1개·S3 2개 Version(각 DB Version ID/S3 Object UUID 독립, S3 locator 2개 서로 다름)과 일치하는 B2-2A Packet·S3 export Buffers → `DISPOSABLE_BYTES_CONSISTENT_NOT_SITE_PROOF`, s3BytesCompared=2, DB Version 3, 모든 출처/GO false.
- TC-B2-2B-08: 고의로 `UNIQUE(storage_path)`만 빠진 합성 SQLite의 DB Version 3개 중 S3 Version 2개가 동일 S3 locator/동일 Bytes/Hash/VersionId 사용. B2-2A Packet은 중복되지 않는 V key·Version number·객체 Claim으로 통과하지만 B2-2B는 `DUPLICATE_S3_LOCATOR/BLOCKED`, GO=false. 오류가 아닌 정상 Locator UUID 독립성은 계속 수용.
- TC-B2-2B-09: 중복 Locator를 서술할 때 Bucket/실 도면 Key/원본 VersionId를 GitHub 로그/결과에 출력 금지. 새 HEAD Typecheck/Unit/E2E/PR CI 확인 전 `NOT VERIFIED`, 실제 Source/Site 시험 `NOT RUN`.

## #142 B2-2B P2 보완 — S3 Locator 독립 매핑 회귀 (2026-10-27)

- TC-B2-2B-05: S3ObjectStorage가 사용한 `S3 object UUID`와 CadRepository가 등록한 `DB Version UUID`가 **서로 다르면서** 정규화 `s3:bucket:cad/<object-uuid>/original.dwg` Locator, DB `storage_path` 및 합성 Bytes/Hash가 일치하면 `DISPOSABLE_BYTES_CONSISTENT_NOT_SITE_PROOF` (운영 GO=false). Local은 DB Location/Version UUID 구조를 그대로 유지.
- TC-B2-2B-06: 올바른 형식이나 다른 S3 Object UUID/다른 Bucket로 잘못 매핑하면 `SQLITE_VERSION_OR_LOCATOR_MISMATCH`/BLOCKED; S3 locator 누락·미승인 URL/Local에 불필요한 S3 locator 삽입은 `INVALID_DISPOSABLE_BUNDLE`/BLOCKED. 실제 S3 GET/VersionId·Writer 정지는 시험에서 호출하지 않음.
- 적용 후 최신 HEAD Typecheck/Lint/Vitest/PR CI와 Codex P2 Resolution 별도 확인 필수. 이전 성공 Run은 새 HEAD 합격 근거가 아님.

## #142 B2-2B — Buffer-only SQLite/CAD/S3 검증 Test Cases (2026-10-27)

- TC-B2-2B-01: 정상 B2-2A 주장 Packet와 합성 실제 SQLite·Local CAD/S3 export·Marker bytes, 전체 Version/Location Current/FK/NextVersion·Hash·Size/VersionId Claim 교차대조 → `DISPOSABLE_BYTES_CONSISTENT_NOT_SITE_PROOF`. Source/site/writer/GO 검증 flags는 false.
- TC-B2-2B-02: Writer Count≠0, Epoch·Marker SNAP/VersionId 불일치, SQLite byte 변조/Hash 조작/비SQLite, Local/S3 Buffer 변조, DB current/next_version/File Size 불일치 → reason code+BLOCKED.
- TC-B2-2B-03: Version/Location private mapping 누락/중복·DB Ghost Row, FK 위반, Auth 후보 schema 혼입, 예상 밖 Secret/Path 필드 → BLOCKED. 응답에는 DB/Site ID·Byte/Path 누출 없음.
- TC-B2-2B-04: 정확 B2-2B future Squash 제목+15개 허용 파일만 GHCR publish=false. 변형 제목/비허용 active Prisma·Route·Dockerfile·Compose·workflow는 차단하며 tag는 기존 릴리스 정책 유지. 신규 CI 전 Typecheck/Lint/Unit/Build/E2E PASS는 **NOT VERIFIED**; 실 Site writer freeze 및 동일 SNAP 원본 수용은 NOT RUN.

## #142 S3-4-B2-2A — Snapshot Barrier assertion TC (2026-10-27)

- TC-B2-2A-01: 두 합성 CAD Version(Local/S3), 한 위치 Current/nextVersion, S3 versioned marker 및 하나의 `SNAP-*`/Epoch·시간 내 capture → `CAPTURE_CLAIMS_CONSISTENT_NOT_SOURCE_PROOF`, 실제 Writer/Snapshot/Bytes Verified 및 GO 0.
- TC-B2-2A-02: writerCount>0, writesDuringCapture>0, lease 미표시, Source Epoch 변경, 캡처시간 범위 밖, Snapshot ID 불일치/빈 S3 marker Version → BLOCKED.
- TC-B2-2A-03: Local/S3 SHA/size/S3 VersionId 불일치, 중복 또는 orphan object, FK/Audit claim 오류, Current Owner/nextVersion 비정상, 추가 미승인 필드 → BLOCKED.
- TC-B2-2A-04: 정확 B2-2A Squash 제목+15 paths `publish=false`, 활성이관·App Route·Dockerfile/Compose/Nginx·타 Workflow 경로/제목은 차단, 릴리스 Tag는 정식 정책 유지. 새 PR CI 완료 전 PASS 미확인. 실 capture/restore E2E NOT RUN.

## #142 S3-4-B2-1 — OCI content-addressed 검사 TC (2026-10-27)

- G7-B2-1-001: 4개 합성 OCI single-platform Linux/amd64 manifest/config 원본 SHA-256 및 label/source/version/schema/role 일치 → `LOCAL_DIGESTS_MATCH_NOT_REGISTRY_PROOF`, 모든 GO/Registry/rollback 증명 필드 false.
- G7-B2-1-002: mutable :latest/tag-only, 타 Registry, 64hex digest 불일치, OCI index/다중 플랫폼 해석 전, Raw bytes 손상·Schema/Role/아키텍처 label 변경·부분 Role 누락 → BLOCKED.
- G7-B2-1-003: B2-1 정확 squash 제목+15 allowlist만 `publish=false`, 운영 Migration/Route/Compose/Dockerfile 등 경로 혼입, 유사 제목은 GHCR release scope `exit 1`, 버전 Tag는 일반 게시 정책 유지.
- G7-B2-2~B2-5: 실제 Registry 인증/서명·동일 Snapshot writer freeze·7 Migration/restore/rollback 실증 사내 전용, **NOT RUN**. 신규 B2-1 테스트도 PR CI 전 PASS 주장 금지.

## TC-VIEWER-138 — 조회/작업 창 이동과 CAD 입력 격리 (계획, 2026-10-27)

- **UNIT-138-001:** Panel registry/edge→floating, 개별 위치/Top z-order, viewport clamp/reset/resize·ESC Cancel, 새 Version 기본 위치, drag handle 이외 이벤트 무시. 시작/끝 pointer capture 및 cleanup.
- **E2E-138-001:** #26 TEXT Search 입력/결과 선택→focus/zoom을 유지한 채 검색 panel 이동; #43 Outline Tree 선택/show-hide, #40/#49 생성/편집 도구 패널 동시 열림+이동. 다른 창과 Canvas Pan/BoxSelect/Generated Translate/Undo/Layer visibility가 비의도적으로 바뀌는 경우 0.
- **E2E-138-002:** 1440×900/1366×768 데스크톱 2~3개 panel move/overlap/close/reopen/reset, 375×812/320px 단일 Drawer·touch, keyboard-only/Shift+Arrow(지원 시), Esc 단일 단계, focus, 200% zoom/resize/CSS immersive/native fullscreen. Window clamp 및 Recovery.
- **E2E-138-003:** panel 반복 이동·열림/닫힘 20회 후 `cad-canvas` DOM 및 ViewerManager identity 동일, CAD GET·parse·Worker·GPU 재생성 0, 검색 query/result/Outline Overlay/Generated history·selection/Zoom 유지. dxf-viewer/DWG capability gate 회귀.
- **정책 시험:** 향후 Viewer 독립 보조 패널 등록 시 [ViewerPanelPolicy](ViewerPanelPolicy.md)의 적용/비적용 사유 및 메뉴·Drawer 연결·AC 증거가 포함되는지 문서 리뷰 확인. 관련 #26/#40/#43/#49/#73/#82/#85/#90 회귀.
- **실행 상태:** NOT RUN — 이 계획/지침 자체가 구현·PR CI·현장 검증의 합격을 증명하지 않는다. [Issue #138](https://github.com/planner77/layoutManager/issues/138) 참조.


## #109 PR #141 — Unit 실패 및 P1/P2 보완 (2026-10-27)

- [PR CI #40444154044](https://github.com/planner77/layoutManager/actions/runs/40444154044), HEAD `b5f340e69bd28aed939bb1c443df355c1652f5bf`: Unit/Integration 404 중 5 실패, Typecheck/ESLint·Docker PASS, Build/E2E SKIPPED. 5개 공통 직접 원인: 정상 Manifest Sorted Key 기대 순서 오타→`SNAPSHOT_MANIFEST_MISMATCH`.
- [Codex P1 #4384813274](https://github.com/planner77/layoutManager/pull/141#discussion_r4384813274) key order 수정. [P2 #4384813277](https://github.com/planner77/layoutManager/pull/141#discussion_r4384813277) SQLite source path 재오픈 TOCTOU를 검증 Buffer→메모리 DB로 교정, [P2 #4384813278](https://github.com/planner77/layoutManager/pull/141#discussion_r4384813278) 8개 Auth table 완전/완전부재 검사로 수정. 관련 회귀 테스트·B1 Runbook 추가. **신규 HEAD CI 전 PASS 미확인**.
- S3-4-B1은 격리 readonly/합성 clone 무결성 검사 준비이며 실제 운영 Snapshot 동시성·실 Registry OCI·실 Migration/Restore/rollback은 NOT RUN. Auth/Write/운영 SQL·Compose/Nginx·GHCR·실 DB/CAD/S3·Issue 종료 금지.


## #109 S3-4-B1 격리 복원 무결성 회귀 (2026-10-27)

- TC-S3-4B1-001: 합성 6개 CAD Migration SQLite와 실제 local DXF+S3-export DWG 바이트 SHA/길이·Version/Current FK를 readonly 검증해 ISOLATED_INTEGRITY_ONLY, 운영 GO=false.
- TC-S3-4B1-002: CAD/S3-export 파일 손상·누락·0644·symlink 등은 BLOCKED, 민감 경로/bytes 출력 금지.
- TC-S3-4B1-003: SNAP marker ID/Schema 불일치, CAD 6개↔후보 Auth 7번째 테이블 상태 불일치 및 운영 /var/lib 경로 접근은 거부.
- TC-S3-4B1-004: 정확 `G7-S3-4B1-NO-GHCR` squash subject와 15개 허용 경로만 GHCR SKIP. 운영 migration/route/Compose 및 유사 제목은 거부.
- 실제 B2 OCI Registry, 원본 동일 Snapshot writer freeze/실 Restore·Rollback 및 후보 CLI migration은 **NOT RUN**, B1 신규 PR CI 결과 전 **PASS 미확인**.


## #109 S3-4-A Codex P2 회귀 시험 (2026-10-27 KST)

- **TC-S3-4A-P2-01:** lstat/realpath 이후 0600→0644 symlink 또는 inode 변경은 같은 fd의 `fstat`·사전 `dev/ino` 체크로 거부하고, `O_NOFOLLOW`를 사용한다.
- **TC-S3-4A-P2-02:** 검사 후 pathname을 FIFO로 바꾸어도 `O_NONBLOCK`+nonregular 검증으로 CLI를 멈추지 않는다. 파싱 예외에도 descriptor를 닫는다.
- **TC-S3-4A-P2-03:** `status=['NOT_RUN']`, `['PASS']`, 객체/숫자/boolean/null은 `INVALID_CHECK`, `BLOCKED`; 정상 문자열 `NOT_RUN`만 `PENDING`.
- 이전 PR CI #40438604869 SUCCESS는 보완 전 SHA만 보증하며 새 HEAD 결과는 PENDING/NOT VERIFIED. 운영 실증 아님.


## #109 S3-4-A — OCI/Backup/Restore 증거 계약 TC (2026-10-27)

- G7-S3-4A-001: 17개 확인 항목 모두 사내 PASS 증빙 형식 완비 → `EVIDENCE_PACKET_COMPLETE_NOT_GO` + operating GO=false; **이는 실제 복구 PASS를 의미하지 않음**.
- G7-S3-4A-002: 체크 누락/NOT_RUN → `PENDING`; FAIL/CANCELLED → `BLOCKED`, completed count 거짓 증가 금지.
- G7-S3-4A-003: App/Migrator source/version/schema/digest 위조·불일치, rollback 쌍 변형·동일 forward 쌍, unknown 필드/GO 스위치 시도 → `BLOCKED`.
- G7-S3-4A-004: Restore 항목 `SNAP` 불일치, PASS에 EV·QA·UTC 누락·부적절한 시간 → `BLOCKED`.
- G7-S3-4A-005: 사내 JSON은 절대경로/UID/0600/비Symlink/저장소 외부 검증, 비공개 원문 출력 금지.
- G7-S3-4A-006: GHCR 정확 제목+한정 allowlist는 publish=false, 활성 Prisma/운영 route/Compose 혼입 및 유사 제목은 fail-closed. Tag/일반 런타임 릴리스 정책 보존.
- G7-S3-4B-001~: 실제 사내 OCI registry 조회, 후보 Migration clone FK/전후 무결성, DB/CAD/S3 같은 Snapshot 실 Restore 및 rollback App/Migrator 실증 **NOT RUN / 후속**. Unit 코드 작성 시점 CI 결과 `NOT VERIFIED`.


## Issue #109 S3-3 P2/재정렬 검증 (2026-10-27 KST)

- **G7-S3-3-STORAGE-001:** `CAD_STORAGE_PATH`가 격리 `/tmp/cad-g7-s3-*/cad`와 다르거나 S3 backend/credential이 있으면 CAD Preview 쓰기 거부; 운영 GET/Viewer는 기존 Context에서 유지. 순수 helper 검증.
- **G7-S3-3-STORAGE-002:** 테스트 로컬 `CadStorage.publish`한 CAD 바이트가 동일 root의 기존 `ConfiguredCadStorage.content`에서 정확히 반환되는지 검증.
- **G7-S3-3-SCOPE-003:** S3-3 정확 squash+허가된 `cad-preview-storage.ts` 포함 시만 GHCR SKIP, 활성 Prisma Migration·미승인 경로 및 제목 변형은 거부.
- Main 정렬 `ebc294fff35b005737cf89ebacb78420b209bd59`, 리뷰 미해결 0/behind=0. 이 목록의 새로운 HEAD Typecheck·Unit·Integration·Playwright·Docker PR CI 결과는 **NOT VERIFIED**. CI 성공 전 PASS 주장 금지.


## Issue #109 S3-3 — CAD API 권한·Audit 원자성 준비, 운영 OFF (2026-10-27)

- **기능:** 기존 CAD Multipart POST·Current PUT·Version DELETE에서 서버 DB의 최신 Session/Role/Site를 같은 Prisma Transaction 안에 재조회하고 승인된 Editor/Admin+Site만 쓰기 허용한다. DELETE는 기존 삭제 비밀번호도 요구하며, CAD DB 변경과 CAD_UPLOADED/CAD_CURRENT_CHANGED/CAD_VERSION_DELETED Audit INSERT 중 하나라도 실패하면 DB를 롤백한다. 기존 업로드 보상·삭제 Job, 익명 GET/Viewer·CAD 데이터 규약은 유지한다.
- **운영 차단:** `NODE_ENV=production`에서는 S3-3 프리뷰 활성화 불가. 정확한 S3-2 disposable DB/marker/7 migration, loopback origin, `G7_S3_AUTH_API_PREVIEW_ONLY=true`, `G7_S3_CAD_PREVIEW_ONLY=true`, `G7_AUTH_ENABLED=false`, `G7_CAD_WRITE_CUTOVER_ENABLED=false` 조건만 격리 시험 허용. 별도 Prisma Client와 0700 root 하위 로컬 CAD 저장소 이용. 운영 Migration·실 DB/CAD/S3·Compose/Nginx/.env·GHCR 게시·인증/쓰기 활성화 없음.
- **시험·잔여:** synthetic integration(Unit) 검증 코드 추가; 실제 PR CI는 시작 전이므로 결과 `NOT RUN`. 일회용 Preview Cookie의 Path는 `/api/g7-operational`이므로 다른 CAD 경로의 프로그램 시험에서는 테스트용 Cookie를 명시적으로 넘기며 운영 브라우저 인증이 활성된 상태는 아님. S3-4는 OCI/운영 Migration/실복구·신뢰 release binding, S3-5는 릴리스별 Owner GO 및 현장 수용. 기존 유사범위 PR #128은 미병합·충돌 상태이며 자동 병합하지 않는다. #109/#96 OPEN/BLOCKED.
- **후속 정확 Squash:** `#109 | S3-3 Isolated CAD write and Audit [G7-S3-3-NO-GHCR]` 및 개별 파일 allowlist만 GHCR 미게시. 내부 로그/비밀번호/IP/실 도면 반출 금지. [S3-3 Runbook](../src/deploy/g7-s3/S3-3.md).


## Issue #109 S3-2 — HTTP Response Body 중복 소비 재발방지 TC (2026-10-27 KST)

- **G7-S3-2-HTTP-010:** 인증 HTTP Fixture의 `login()`이 상태 코드·CSRF 파싱을 수행하더라도 반환되는 **원본 Response는 `bodyUsed=false`로 보존**되어야 하며 `response.clone().text()` 상태진단을 부작용 없이 수행할 수 있어야 한다. `r.clone().json()` 방식과 실제 Admin 로그인 E2E의 회귀 Assertion으로 검증한다.
- **원장 연계:** [PR CI 40394690714](https://github.com/planner77/layoutManager/actions/runs/40394690714) 실패 재현은 `tests/integration/g7-s3-operational-auth.test.ts:127:57`의 `Response.clone` TypeError이며, Typecheck/Lint PASS·Docker PASS·Unit 359/360 PASS(나머지 1건 실패)와 E2E SKIPPED를 구별한다. 수정한 HEAD의 실제 PR CI 성공을 이전 Run 성공으로 소급하지 않는다.


## #109 S3-2 — 운영 Auth/Admin 예약 API 통합·프로덕션 OFF 검증 계획 (2026-10-26)

| TC | 실제 실행 의도 | 합격 기준 |
| --- | --- | --- |
| G7-S3-2-001 | 격리 S3 후보 Prisma 7개 + 명시 Admin 최초 생성·password mustChange | 초기 암호 로그인 거부→initial-change/login 정상 |
| G7-S3-2-002 | Preview Cookie + 기존 `cad_session` 섞임·Session GET·CSRF | S3 Cookie 전용 Path, 기존 Cookie만으론 401, 정상 actor+CSRF 제공 |
| G7-S3-2-003 | Admin Role/Site grants와 Editor 자신의 Site 권한 | Editor 담당 Site 허용, 타 Site/그랜트 없는 Admin 거부 |
| G7-S3-2-004 | Admin Audit 조회와 `audit:read` 특별 Grant | 미부여 403, Grant 후 200·안전 필드/누락 Secret 확인 |
| G7-S3-2-005 | Admin 계정 disable 및 Session revoke | Disabled User의 기존 세션 401, Audit/FK 무결 |
| G7-S3-2-006 | Admin 복구 nonce 1회 재사용 차단, 이전 Session 폐기 | 복구 1회 성공/재사용 실패·Audit/G1 Session revoke |
| G7-S3-2-007 | Admin users:manage/CSRF 후 Account Create | 201, MustChange=1·Role 미부여·User+Audit 원자, CSRF 미제출 403 |
| G7-S3-2-008 | 실제 S3 Prisma candidate /tmp UID·marker/Schema·FK가 없는 경우 | 잘못된 DB·미마이그레이션/운영 경로 404 또는 503, SQL 실행 금지 |
| G7-S3-2-009 | NODE_ENV=production, G7 flag true, 타 Origin/기존 CAD route | 임의 flag에도 새 모든 API 404, 타 Origin 거부; 기존 CAD 코드 diff 0 |
| G7-S3-2-CI-001 | 정확 `#109 | S3-2 Operational Auth/Admin API [G7-S3-2-NO-GHCR]` 및 PR 변경 파일 | Main release-scope `publish=false` |
| G7-S3-2-CI-002 | 같은 제목 + 활성 Migration/기존 CAD/Compose/Deploy 혼입 | stderr 비허용 경로 에러·exit nonzero |
| G7-S3-2-CI-003 | S3-2 제목 변형 및 S1/S2/S3-1 제목 위장 | fail closed, 다른 GHCR 제외 우회 거부 |
| G7-S3-2-CI-004 | 정상 runtime/title 및 tag push | 기존 `publish=true` 동작 보존 |

- 시험 소스: `src/tests/integration/g7-s3-operational-auth.test.ts` 및 `src/tests/unit/g7-staging-ghcr-guard.test.ts`. 전부 **합성 일회용 SQLite와 Loopback API**. 실제 사내 PC·실 운영 Auth/DB/CAD/S3·OCI registry/복구 증거는 NOT RUN/미열람 상태를 유지하고 User의 비반출 지침을 준수한다. 신규 PR CI 실행/합격을 별도 HEAD/Run/Job 단위로 기록한다.


## Issue #57 L1 — Logger 단일화 및 무회귀 검증 계획 (2026-10-27)

| TC | 기대 | AC |
| --- | --- | --- |
| TC-L1-001 | UploadDiagnostics 동일 emitter, `LOG_LEVEL=warn` info 생략·warn/error 라우팅·requestId/schema v1/카테고리 | AC2/3 |
| TC-L1-002 | 발신자가 만든 metadata override·무허가 필드·원본 Error/stack/bytes/Locator·URL 차단, route 템플릿 | AC3/4 |
| TC-L1-003 | debug/info/pretty 한 줄·URL query 차단·복합 문자열 제한 | AC1/2/4 |
| TC-L1-004 | Health 200 debug-only, 오류 503과 동일 요청 ID | AC2/5 |
| TC-LOG-001~005, TC-OBS-001~007, TC-UP, DELETE/HEALTH | 기존 공개 DTO·X-Request-Id·업로드 first failure·compensation/cleanup·DB 기능 회귀 | AC1/4/5 |
| TC-LOG-MIG-001 | Logger의 상대 import 목록과 축소 Migrator Docker COPY closure 일치, build·CI의 read-only Node+tsx 모듈 import 검사 | AC2/5 |
| PR CI Verify/Docker | node/npm ci/db:generate→Typecheck/ESLint/Unit+Integration/Build/E2E/legacy; Migrator 파일·logger import 사전검증과 Compose 신규 설치/멱등 migration | AC5 |

실행/증거가 없는 테스트는 `NOT RUN`으로 기록. 운영 DB/CAD/Secret/원격 S3/실 LAN 검증을 이 PR로 대체하거나 추정 PASS 처리하지 않는다. [Issue57](Issue57.md), [TestReport](TestReport.md).


## Issues #124/#126/#127 검증 계획 (2026-10-26)

[Issues124-126-127](Issues124-126-127.md)의 AC→TC 표가 신규 검증 기준. 구현 전 동일 synthetic fixture의 baseline screenshot/1440×900 높이·Canvas 면적 확보, 이후 responsive·keyboard·sticky/Drawers·failure injection 및 기존 Current/list/Viewer/selection/JSON/Fullscreen 회귀. typecheck/lint/unit+integration/build/E2E/legacy·최신 PR CI와 실제 Main GHCR Pair는 각각 증거를 기록. 미실행은 NOT RUN, #113 실 CAD/GPU와 G7 운영 수용은 별도.


## Issue #109 S3-1 — Prisma Schema/격리 후보 Migration·Release/Operation 검증 계획 (2026-10-26)

| TC | 실행 범위 및 입력 | 합격 기준 |
| --- | --- | --- |
| G7-S3-001 | 현재 활성 CAD 6개 SQL과 S3 후보 6개 SQL byte equality·운영 schema Prisma models | CAD 동일, 인증 8개 모델 존재, 신규 SQL은 활성 history에 없음 |
| G7-S3-002 | Test-only Prisma CLI config로 `/tmp/cad-g7-s3-*/fixture.sqlite`에 공식 7개 migration | 성공·`_prisma_migrations` 7행, FK 0, User/Audit 표 생성 |
| G7-S3-003 | 기존 6 CAD SQL→synthetic BU/Site/Floor/Version/Current/원본 SHA/삭제 hash→신규 DDL | CAD 행/Current/Source 필드 불변, FK/타 Site FK 거부, Audit append-only trigger |
| G7-S3-004 | 신규 DDL 트랜잭션 중 오류 주입 및 잘못된 DATABASE_URL/Test flag/Auth ON 지정 | DDL Rollback과 CAD 스냅샷 복원, 잘못된 URL/설정은 Prisma SQL 사전 거부 |
| G7-S3-005 | Release capability/source/version/App+Migrator digest/Schema mismatch | RELEASE_IDENTITY_MISMATCH·인증/쓰기 eligible false |
| G7-S3-006 | Registry 검증/정식 Schema/FK 0/rollback pair/snapshot 실증 일부 미달 | RELEASE_EVIDENCE_MISSING·인증/쓰기 eligible false |
| G7-S3-007 | Owner 미서명/다른 릴리스·scope/승인 ID, 시각 만료, snapshot 불일치 | OWNER_RELEASE_SPECIFIC_GO_REQUIRED, authEligible=false |
| G7-S3-008 | flag unset/오타, Auth OFF+Write ON, 유효 가상 증거 입력 | 기본 OFF·별도 Write OFF, synthetic pass도 runtimeActivated=false |
| G7-S3-CI-001 | S3-1 정확 Squash 제목 + 코드/테스트/문서/Workflow 파일 전체 목록 | 실제 Main release-scope Bash `publish=false` |
| G7-S3-CI-002 | 활성 운영 migration/CAD Runtime/Compose/일반 Workflow 혼입, S3-1 제목 오타 | Main scope stderr 오류+nonzero, GHCR 미게시 정책 |
| G7-S3-CI-003 | S1/S2 제목으로 S3 Schema 경로, 일반 runtime/tag release | S1/S2 거부, 일반 runtime/tag 기존 publish 정책 유지 |

- **실행 범위:** CI의 Linux 일회용 DB만. 실제 운영 Schema 적용/DB/CAD/S3·서명된 OCI Registry/현장 PC·Nginx·Compose·운영 Auth 라우트 E2E는 NOT RUN, 다른 G6/S1 수용을 이번 증거로 소급 적용 불가. CI 시작=PASS 아님. 새 실패 시 실제 Run/Job/Step·HEAD/원인·조치를 [FailureLedger](FailureLedger.md)에 추가한다.



## Issue #109 / PR #129 — S2 GHCR 비게시 P1 회귀 검증 계획 (2026-10-26)

| TC | 테스트 입력 | 합격 기준 |
| --- | --- | --- |
| G7-S2-CI-001 | `#109 | S2 private-evidence readiness [G7-S2-NO-GHCR]` 정확 제목+멀티라인 본문 및 S2 전체 변경 파일(문서/스크립트/서버/Unit/Workflow) | 실제 Main release-scope Bash `publish=false`, 종료 0 |
| G7-S2-CI-002 | 정확 제목이더라도 기존 `src/app/api/cad-files/**`, `src/prisma/schema.prisma`, `src/docker-compose.yml`, S1 전용 `g7-staging-admin.ts`/CAD service, 임의 Unit/다른 workflow 혼입 | `stderr`에 `G7-S2 GHCR exclusion disallowed path`, nonzero/결과 파일 없음 |
| G7-S2-CI-003 | 정확 제목에 접미·후행 공백·일부 글자만 허용되는 경우 | `G7-S2 exact squash subject required`, nonzero |
| G7-S2-CI-004 | 기존 S1 정확 제목+S1 테스트 파일 및 S1 제목으로 S2 파일 혼입 | 전자는 기존 `publish=false`, 후자는 S1 allowlist 거부 |
| G7-S2-CI-005 | 일반 runtime PR 제목, tag push | 기존 `publish=true` 유지; S2 no-GHCR 예외 확장 금지 |

`src/tests/unit/g7-staging-ghcr-guard.test.ts`에서 실제 workflow 스크립트를 synthetic Git diff와 실행해 검증한다. 기존 [Run 40313233131](https://github.com/planner77/layoutManager/actions/runs/40313233131) 성공은 지적 전 HEAD이며, **새 보완 HEAD의 Typecheck/Vitest/Build/E2E/Docker는 새 CI 성공 전 PENDING**. 실 사내 승인·보안 증거 원본을 공개 CI에 포함하지 않는다.


## #109 S2 비반출 증거 계약 자동검증 (2026-10-26)

- `src/tests/unit/g7-s2-readiness.test.ts`: 모든 필수 22개 증거 상태 및 참조 ID/시간 확인, 누락 시 PENDING/BLOCKED, NO_GO, Snapshot 불일치 차단, 임의 민감 필드 거부·출력 비노출, 모든 형식이 맞더라도 `operationalGo:false`를 검증.
- 별도 사내 테스트 결과·실 S3 복구·운영/기존 Multipart CAD API 인가·Audit는 아직 자동 PASS 근거가 아니며, GitHub에는 실제 원본 증거를 제출하지 않아도 된다. 상태 전용 Owner 보고로 기록하되 S3 배포 전 Gate는 별도.


## Issue #109 / PR #125 — P1 실패 재발 방지 및 Staging Prisma CLI 보호 TC (2026-10-26)

- **TC-P4-G7-CI-001:** [실패 Run 40275956996](https://github.com/planner77/layoutManager/actions/runs/40275956996) Verify의 `tests/unit/g7-staging-ghcr-guard.test.ts` Assertion은 거부 진단 메시지를 stderr로 잘못 예상한 **단일 Test 실패**. GitHub Actions stdout/stderr 구분과 Bash exit 1을 일치시키고 재검증한다. Docker Job 성공, Verify 이후 E2E skipped는 독립 상태로 유지한다.
- **TC-P4-G7-CI-002:** 승인된 squash 제목 `#109 | S1 Staging-only integration [G7-S1-NO-GHCR]`의 **첫 줄 정확 일치** + multiline body는 skip, `... NOT-APPROVED`/`-extra`/끝 공백은 fail-closed. 다른 일반 Runtime 변경/Tag 릴리스는 현행 게시 정책 유지. 변경된 Main release-scope Bash 추출·실행 기반 Unit으로 검증.
- **TC-P4-G7-DB-001:** `npx prisma migrate deploy --config deploy/g7-staging/prisma.config.ts`는 Stage UID 임시 루트, 실제 `fixture.sqlite`, 전용 CAD Path, `DATABASE_URL=G7_STAGING_DATABASE_URL`, release manifest/schema, `G7_STAGING_ONLY`/`G7_AUTH_ENABLED`/Staging 승인 값 **전부 유효**해야 실행. 불일치/운영 DB·symlink 지정/기본값 누락시 `G7_STAGING_PRISMA_TARGET_DENIED`와 nonzero 종료, **SQL 사전 미실행/대상 파일 센티널 불변**. 정상 Stage 진입은 기존 Integration Prisma 7개 Migration 회귀.
- **TC-P4-G7-REV-001:** P1 #125 [r4374313158](https://github.com/planner77/layoutManager/pull/125#discussion_r4374313158)/[r4374313165](https://github.com/planner77/layoutManager/pull/125#discussion_r4374313165)/[r4374313173](https://github.com/planner77/layoutManager/pull/125#discussion_r4374313173) 각각 코드·단위 시험·문서/원장 보완→댓글 답변·Resolved, Main behind 0/충돌 0, 수정 HEAD CI **시작**까지만 작업. 최신 CI 결과를 관측하지 않으면 PASS 주장 금지.
- **기존 운영 구분:** 신규 Stage 전용 설정/테스트와 GitHub Workflow scope만 변경, `src/prisma/**`·운영 기존 CAD API/Compose/Nginx/.env/실 DB/CAD/S3·GHCR 게시·Account/Auth 활성화 변경 0. Staging synthetic DXF/SQLite 실증은 Owner S2 Go/No-Go 대체 불가.


## Issue #109 S1 / PR #125 — 실제 CI와 잔여 TC 분리 (2026-10-26)

**근거:** 최초 HEAD `a82a04bb` [PR CI 40270394055](https://github.com/planner77/layoutManager/actions/runs/40270394055) Verify+Docker 성공. 이후 쿠키·Main release-scope guard 보완은 **수정 HEAD 재검증 PENDING**. S0의 TC-P4-G7-015 `문서-only` 조건은 실제 Stage 소스가 있는 S1에 그대로 적용 불가; **운영 Prisma/CAD API/Nginx/Compose 불변 + GHCR 제한 차단**으로 평가한다.

| TC | 기존 자동 실행에서 확인 가능한 범위 | S1 운영 수용 미검증 |
| --- | --- | --- |
| G7-001~003 | Stage flag 기본 OFF·경로/manifest 분리·잘못된 구성 거부 | 실제 OCI digest 서명·Owner GO |
| G7-004 | 합성 Stage CAD GET/원본 SHA 및 기존 전체 E2E 성공 | 실 현장 Viewer/DWG/전 버전 |
| G7-005~006 | Stage Editor+Site 등록·Current, 삭제 비밀번호 거부/허용·Audit | 기존 Multipart/Current/Delete Route 변경+실 파일 큐/보상 |
| G7-007~008 | Stage Admin 초기 변경/login/Grant와 기존 G2~G4 격리 TC | Stage 실제 Browser 8h/30m/3개/회수·Site 교차/비공개 감사 UI |
| G7-009~011 | Staging 정식 Prisma 7개 migration/SQLite snapshot Restore·FK·SHA | 실 DB+CAD+S3 일관 복원·App/Migrator 호환 rollback |
| G7-012 | #108 Owner 사내 수용 보고(원본 EV ID 미열람) | S1 Stage 신규 PC/Nginx/DEV 직접 E2E |
| G7-013~014 | Stage-only Gate·금지된 API/Audit purge 미도입 | 운영 승인/SOP |
| G7-015(S1) | 기존 운영 Source·Prisma·Compose·Nginx 불변 Git diff | Main CI GHCR Job SKIPPED 확인 전 미완 |

신규 회귀: `g7-staging.test.ts`에 Stage 전용 쿠키 이름/Path·운영 쿠키 공존·Logout을 추가. `g7-staging-ghcr-guard.test.ts`는 Git 합성 diff로 Main release-scope Bash 구문·S1 only no-GHCR·예상외 경로 거부·정상 runtime publish·docs-only skip을 시험하도록 작성. 모든 결과는 해당 HEAD CI 성공 후 판정한다.



## Issue #109 G7 S1 — Staging 구현/자동시험 추적 (2026-10-26)

- **TC-P4-G7-001~003/013~015:** `g7-staging-gate.test.ts`로 기본 OFF/오타 flag·staging-only release manifest·실 DB/Storage 경로·symlink 거부, 별도 CAD write gate를 검사. PR diff는 운영 `src/prisma/**`/기존 CAD API/Compose/Nginx/.env 변경 **0**을 확인해야 PASS.
- **TC-P4-G7-004~011:** `g7-staging.test.ts`가 정식 Staging Prisma migrate deploy, 최초 Admin·비밀번호 변경/로그인 세션/Grant, Editor+Site DXF 업로드·익명 GET·Current·삭제 암호 AND, DB Audit 원자성/SQLite FK, backup/restore 후 bytes·SHA 동등성을 시험하도록 설계. Staging JSON/base64 DXF 미러 API는 기존 Multipart Upload와 다른 진입점이므로 실 업무/API cutover 동등성을 선언하지 않는다.
- **TC-P4-G7-012:** 사내 PC 2대·PROD Nginx/DEV direct·실 S3/DB·CAD 및 원시 Restore 로그는 #108 Owner 보고 수용(세부 비공개 증거 ID 독립 미열람); 본 S1 CI의 synthetic staging 시험과 별개.
- `src/deploy/g7-staging/prisma/schema.prisma`/7 migration을 현재 운영 DB에 적용하는 명령은 테스트에 포함시키지 않는다. Secret 파일, 실제 CAD/S3 URL·내용은 Git/CI 저장 금지. 실패는 Run/Job/HEAD/원인/조치로 [FailureLedger](FailureLedger.md)에 누적. 테스트 코드 작성만으로 PASS 불가.


## Issue #109 G7 — 기본 OFF·Owner GO·실복구 운영 검증 계획 (2026-10-26)

**현재 TC-P4-G7-001~015 전부 G7 범위에서는 NOT RUN / #109 OPEN-BLOCKED.** #108 G6은 Owner 현장 시험 정상 보고로 CLOSED/COMPLETED이나 비공개 개별 시험 로그·증거 ID는 여기서 독립 확인되지 않았다. 본 G7 TC 목록의 별도 통합/운영 수용을 자동 PASS로 처리하지 않는다. 시험 작성과 실행은 구별한다. #108 G6 현장 evidence와 Owner 별도 승인 없이 운영 기능 활성화 테스트를 실 DB에서 수행하지 않는다.

| TC | 합격 기준 | 책임 |
| --- | --- | --- |
| TC-P4-G7-001 | G7 미탑재/flag 미설정/false/오타: 보호 API와 write cutover OFF·익명 CAD GET 유지 | G7 구현 CI |
| TC-P4-G7-002 | Owner 승인/고정 App+Migrator digest/Schema 불일치라도 true flag는 fail-closed | G7 구현 CI |
| TC-P4-G7-003 | 유효한 이중 게이트+`G7_AUTH_ENABLED`·별도 `G7_CAD_WRITE_CUTOVER_ENABLED` 모두 true에서만 각 단계 ON | G7 구현 CI |
| TC-P4-G7-004 | 기존 사내 익명 목록·위치·Version·Current·Viewer·원본 GET/download 회귀 0 | G6/G7 E2E |
| TC-P4-G7-005 | POST/Current 인증 Editor+Site 성공, 익명/Reader/타 Site/무Grant Admin 거부 | G6/G7 E2E |
| TC-P4-G7-006 | Version DELETE Editor+Site AND 기존 비밀번호, 원본/Current·Audit 원자성 | G6/G7 E2E |
| TC-P4-G7-007 | Admin 단발/복구, 8h 절대·30m idle·최대 3개 세션·disable/revoke·Cookie | G6/G7 E2E |
| TC-P4-G7-008 | Role/Site/Version Grant 회수, Audit append-only/365일·`audit:read`/`logs:read` 분리·Secret 비로그 | G6/G7 DB |
| TC-P4-G7-009 | 같은 snapshot ID SQLite 안전 backup+CAD local+S3 manifest, 정식 migration 격리 dry-run | G6 실복구 |
| TC-P4-G7-010 | FK/Unique·원본 bytes/SHA/Version/Current/delete hash 불변, 장애 시 실행 중단 | G6/G7 DB |
| TC-P4-G7-011 | 구 App·신 Schema 혼용 금지, 구 호환 pair+동일 DB/CAD/S3 실 Restore·쓰기 유실 처리 | G6/G7 rollback |
| TC-P4-G7-012 | 사내 PC 2대 Windows/WSL2 Nginx PROD + DEV direct 업무 Viewer/업로드/세션 정상 | G6 현장 |
| TC-P4-G7-013 | G0~G6 HEAD/Run/Job·사내 증거 ID+Owner GO/NO-GO·release digest/담당·범위 정합 | G7 운영 |
| TC-P4-G7-014 | #98/#83/#65/#60 신규 영속 API 익명/자동 공개 0, Audit purge 미승인시 0 | G7 회귀 |
| TC-P4-G7-015 | 현재 문서 PR 변경 파일 Markdown 한정, `src/**`/Prisma/Nginx/Compose/.env/GHCR·실 데이터 변경 0 | PR diff |

Owner R1에서 제외한 침투·적대적 공격/탈취 실증은 새 필수 게이트로 요구하지 않는다. 정상 로그인·권한/감사/업무 무결성·실복구는 필수. 모든 실제 시험은 HEAD/Run/Job/비공개 증거 ID와 [TestReport](TestReport.md)에서만 PASS 판정. [Issue109](Issue109.md).


## Issue #108 / G6 — 자동 증거 점검과 현장 수용의 독립 TC (2026-10-26)

| ID | 시험 및 합격 기준 | 검증 범위 |
| --- | --- | --- |
| TC-P4-G6-001 | G6 필수 19종 중 하나라도 NOT_RUN이면 PENDING, 허위 PASS 불허 | g6-evidence Unit |
| TC-P4-G6-002 | G7 운영 기능 OFF 필수. READY_FOR_OWNER_REVIEW는 PASS/Owner 서명 아님 | g6-evidence Unit |
| TC-P4-G6-003 | DB/local CAD/S3/dry-run/restore 동일 snapshotId, 각 PASS의 사내 EV ID 및 FK/Version/Current/SHA 불변 | g6-evidence Unit |
| TC-P4-G6-004 | 실제 PROD PC 2대 상이한 clientId, DEV 분리 및 동일 App/Migrator SemVer. 현장 Viewer/Upload/Cookie/인가 시험은 별도 | g6-evidence Unit + 사내 NOT RUN |
| TC-P4-G6-005 | FAIL/CANCELLED/임의 필드/비밀값이 PASS가 되지 않고 정해진 사유 코드만 출력 | g6-evidence Unit |
| TC-P4-G6-006 | 사내 manifest는 저장소 밖 절대경로·정상 파일만 허용, symlink/checkout 경로 거부 | g6-evidence Unit |
| TC-P4-G6-007 | CAD 여섯 기존 Migration→두 합성 Version/Current+local CAD/mock-S3 SHA→SQLite online backup/파일 복사→별도 G1 fixture migration·FK/CAD row 불변→손상 주입/실 복원·bytes 동일 | disposable Integration, 실제 S3/DB NOT RUN |
| TC-P4-G6-LAN-001 | 사내 PC 2대 Nginx→App 실 Viewer/기존 익명 CAD GET·등록/Current/다운로드, DEV 직접/데이터 분리, 승인된 격리 Auth/Cookie/업무 Role/Scope와 호환 | 실 현장 NOT RUN |
| TC-P4-G6-REC-001 | **실제** DB/CAD/S3 동일시점 snapshot·실 S3 bytes, 격리 Prisma dry-run/FK/Unique/Current, 실제 restore 및 이미지/DB rollback | 사내 별도 승인, NOT RUN |

[TestReport](TestReport.md)는 코드 작성과 실제 Typecheck/Lint/Unit/E2E/Docker/현장 실행을 구분한다. 미관측 결과를 PASS로 표시하지 않고, #109 별도 Owner Go/No-Go 및 운영 OFF 유지. [Issue108](Issue108.md).


## Issue #106 / PR #120 — CI 최초 실패 및 Site Audit P1 회귀 확대 (2026-10-26)

- **TC-P4-G4-SETUP-001:** 기존 실제 CAD Migration `uq_site_parent_name(product_id,name)`과 합성 Site `Site-a`/`Site-b`의 동일 Product 독립 명칭이 충돌하지 않고 G4 `beforeEach`가 끝까지 실행되는지 확인. 성공은 CI에서 실제 재실행해야 판단.
- **TC-P4-G4-001 보강:** 인증된 Reader의 Version-a 허용 성공 Audit `site_id=site-a,target_kind=VERSION,target_id=version-a`, Editor의 Version-b 권한 거부 Audit `site_id=site-b`, 익명은 Actor를 생성하지 않는 401. Site가 Admin에게 자동 허용되지 않는지 유지.
- **TC-P4-G4-005 보강:** Outline Create/Edit/Delete 안전 Audit는 각각 원천 Version→DB Site `site-a`, Revision `NULL→1→2→3`, immutable CreatedBy, 성공/거부/충돌의 원자성을 검증한다.
- **TC-P4-G4-009 보강:** G1 AuditEvent SQL CHECK는 LOGIN_DENIED 같은 비-Scope action에 Site 강제 금지, Outline 사건 Site 누락 거부, DB에 없는 Site FK 거부; Site Grant affected_user_id 필수 및 append-only, UTC/365일 cutoff 유지.
- **추적:** 최초 Run `40252656906` Verify 9개 실패/288개 PASS는 [FailureLedger](FailureLedger.md), 실제 결과는 [TestReport](TestReport.md). 수정 뒤 Typecheck/Vitest/Docker/E2E는 새로운 HEAD로 확인하기 전 PENDING. 실 LAN/G7 API 연결은 NOT RUN. 신규 운영 Prisma/DDL/Compose 활성화 금지.


## Issue #106 G4 — 인가·Grant·Audit 격리 시험 (2026-10-26)

TC-P4-G4-001: Reader/Editor/Admin Site/Version Matrix·없는 Version·익명 401/403. 002: Admin만 Grant 부여/회수, 동시 Role/Site·즉시 재검증. 003: Admin+audit:read 및 Admin+logs:read 분리. 004: 실제 SQLite 두 연결 BEGIN IMMEDIATE/BUSY/Unique. 005: 가상 ShadowOutline Create/Edit/Delete, Generated ID/Revision CAS/CreatedBy 불변·CAD snapshot. 006: 주입 Audit 장애 시 Grant/계정/Outline 원자 Rollback. 007: Account disable과 Session 전량 revoke·마지막 Admin 차단. 008: 정상 Origin/Session CSRF·Client Header/Actor claim 불신·민감정보 비로그. 009: Audit FK/append-only/UTC/365일 cutoff·운영 Prisma OFF.
환경: 기존 CAD Migration을 재현한 G1 guarded disposable SQLite와 G4 Store. Typecheck/Lint/Vitest/Build 및 기존 CAD E2E/CI Docker는 실제 실행 증거가 있을 때만 PASS. 실제 업무 CAD POST/Current/Delete API 통합·삭제 암호 AND, #98 Outline CRUD, 실 LAN Nginx/PC·운영 DB/S3 복구는 G6/G7에서 별도 검증. [Issue106](Issue106.md).


## Issue #105 G3 — 로그인·만료·회수·Actor 검증 (2026-10-26)

[Test Case/AC 단일 목록](Issue105.md)의 **TC-P4-G3-001~012**를 사용한다. AC1=로그인/초기 변경·401/403(001~003), AC2=hash·8h/30m·원자 3개(004~006), AC3=logout/password/disable/recovery(003,007~008), AC4=현재 DB Actor(009), AC5=정상 cookie/proxy/DEV/guard(010~011), AC6=격리·기존 CAD/API 회귀(012)다. 실제 두 SQLite 연결 경쟁·credential 검증 후 계정 변경·Audit 실패 rollback을 포함하며 단순 count 모의로 대체하지 않는다.

환경은 기존 CAD migrations+G1 일회용 SQLite와 실제 G2 서비스, 합성 계정/도면이며 운영 데이터/Secret을 쓰지 않는다. 최신 Typecheck/Lint/Unit·Integration/Build/관련 E2E와 CI Docker/Migration을 확인한다. 로컬 실행·CI 시작·CI 성공·실 LAN/복구 증거를 구분하고 미실행은 NOT RUN으로 남긴다. 기존 CAD 익명 조회 및 Current/Version/SHA·삭제 비밀번호 회귀를 유지한다. 상세 실제 결과는 TestReport, 관측 CI 실패는 FailureLedger에 기록한다.

## Issue #104 G2 — Admin·Secret·Nonce 검증 계획 (2026-10-26)

**테스트 환경:** 기존 CAD 6개 migration → disposable G1 `cad-auth-g1-*/fixture.sqlite` → #103 G1 SQL → #104 명시 서비스. 운영 Prisma/Runtime 연결 없음. 작성 시점 Typecheck/Vitest/Docker NOT RUN.

| TC | AC | 검증 범위 |
| --- | --- | --- |
| TC-P4-G2-001 | AC1/4 | OFF 상태 implicit 생성/Secret 접근/Audit 없음 |
| TC-P4-G2-002 | AC1 | 두 flag 동시 ON, 잘못된 username/경로/requestId 거부 |
| TC-P4-G2-003 | AC1 | missing·0644·symlink·CRLF·짧은 Secret 실패/원문 로그 0 |
| TC-P4-G2-004 | AC1/2 | User/Admin Role/Audit, scrypt/must-change·재기동 ID/Hash/Role 불변 |
| TC-P4-G2-005 | AC2 | 동시 최초 생성 2건 중 단 1회만 commit |
| TC-P4-G2-006 | AC2/4 | 첫 생성 중 장애 롤백 후 재시도 정상 |
| TC-P4-G2-007 | AC3 | ACTIVE Admin 단발 nonce·세션 revoke·Audit, replay 거부 |
| TC-P4-G2-008 | AC3/4 | 복구 중 장애 nonce/hash/session/audit rollback |
| TC-P4-G2-009 | AC2/4 | 기존 일반 User 승격 금지, CAD baseline FK/운영 Prisma 불변 |

PR 검증: 최신 HEAD typecheck/lint/unit/integration/build/E2E/Docker; 운영 `src/app/api/**`/`src/prisma/**`/`src/server/db.ts`, Compose/Nginx/.env/CAD/Viewer/GHCR diff 0. 미실행은 PASS 금지; 현장 Backup/Restore는 #108, Owner 운영 승인은 #109. [Issue104](Issue104.md).

**TC-P4-G2-SYNTAX-001 (CI 실패 재발 방지):** G2 recovery/replay 테스트의 `.get(adminId)?.password_hash` 및 `.get(adminId)?.revoked_at` optional chaining 표현식은 올바른 구문이어야 하며 PR CI `npm run typecheck`를 첫 게이트로 확인한다. Typecheck 실패 시 하위 Lint/Unit/Integration/E2E를 `SKIPPED`로 기록한다. 최초 CI 실패 및 후속 HEAD 재검증은 [FailureLedger](FailureLedger.md) 참조.

## Issue #102 G0 — Owner 6개 업무 정책/후속 게이트 검증 (2026-10-25)

[Issue102](Issue102.md)/ADR-051-R1은 사내망 **기존 공개 CAD 익명 GET 허용**, `Current PUT=Editor 이상+담당 Site`, `Version DELETE=Editor 이상+담당 Site+기존 비밀번호`를 승인했다. 관리자 담당자/Owner 역할 분리, Audit 만료 후 정리 원칙은 승인하되 백업/물리 정리 SOP는 후속 확정, 등록 POST 권한은 Editor 이상+담당 Site Owner 승인. **현재 배포에서 로그인/권한 기능이 활성화되었다는 뜻이 아니다.**

| TC ID | 확인 내용 | 실행 단계/현재 상태 |
| --- | --- | --- |
| TC-P4-G0-BIZ-001 | 승인 정책 표·AGENTS·ADR-051-R1·Issue102·#96~#109 정합성. 공개 CAD GET만 익명, 신규 영속/로그/감사 API 익명 확장 0 | G0 문서 정적 검토 / NOT RUN |
| TC-P4-G0-BIZ-002 | 기존 목록·위치·Current/Version·Viewer·원본 GET/다운로드를 **익명으로** 정상 조회, Reader/SiteGrant가 불필요하며 익명 Actor 위조/신규 영속 익명 조회 없음 | G5/G6 / NOT RUN |
| TC-P4-G0-BIZ-003 | **G7 이후 목표:** Current 변경은 Editor/Admin+담당 Site 허용, 익명·Reader·타 Site/권한 없는 Admin 거부, Current 0~1개 유지 | G4/G6 / NOT RUN |
| TC-P4-G0-BIZ-004 | **G7 이후 목표:** 삭제는 Editor/Admin+담당 Site+기존 삭제 비밀번호 AND. 암호만/범위만/인증만/타 Site 각각 실패, 승인된 삭제 성공 및 Actor/Audit·Current·SHA 회귀 | G4/G6 / NOT RUN |
| TC-P4-G0-BIZ-005 | 지정 운영 담당자의 Admin 단발 초기화/복구·재기동 불변, Owner 책임/SOP 기록, Secret 미출력 | G2/G6 / NOT RUN |
| TC-P4-G0-BIZ-006 | Audit 365일 경계, 미만 보존·이후 정리 대상 분류. Backup/Restore 후 만료 기록·예외 처리 정책 승인 전 **purge 미실행** | G4/G6/G7 / NOT RUN |
| TC-P4-G0-BIZ-007 | **G7 목표:** `POST /api/cad-files`는 인증 Editor/Admin+담당 Site 성공, 익명·Reader·타 Site 거부, Actor/Audit·원본/Current·기존 API 동작 보존 | #106/#108 / NOT RUN |
| TC-P4-G0-BIZ-008 | **문서 전용 변경**(AGENTS/ADR/Issue102 등), Source/API/Prisma/Compose/Nginx/.env/운영 볼륨 변경 0, 동일 HEAD CI·미해결 리뷰·충돌 확인 | PR diff/CI / NOT RUN |

**수용 구분:** G0 AC1은 5개 Owner 정책 명세와 후속 위임이 문서화됐는지 평가, AC2는 앞서 승인된 HTTP 위험 범위 결정(보안 시험 PASS 아님), AC3은 docs-only/OFF, AC4는 최신 HEAD PR CI·리뷰·병합 근거 필요. G0 문서 승인 자체는 G2~G7 실제 업무 E2E/배포 PASS를 의미하지 않는다.


## Issue #107 G5 — 최종 자동 테스트 수용·현장 인계 (2026-10-26)

| 시험 | 최종 실행 판정 |
| --- | --- |
| TC-P4-G5-001/002 | PROD Nginx/DEV direct 정적 설정·볼륨 분리, PR #115 HEAD `44132fcaa31a` [CI #40224438075](https://github.com/planner77/layoutManager/actions/runs/40224438075) SUCCESS |
| TC-P4-G5-003/004/007 | Health·목록·실제 Version Viewer URL 정규 요청/거부 경계 Unit, 동일 CI SUCCESS |
| TC-P4-G5-005/006 | PR diff 및 Owner R1 문서·운영 OFF 검증 완료; GHCR `v0.40.4` App/Migrator [Main CI #40225537167](https://github.com/planner77/layoutManager/actions/runs/40225537167) 게시 Step SUCCESS |
| TC-P4-G5-LAN-001 | **NOT RUN**. Windows Nginx/WSL2, 사내 PC 2대, 실 업무 Viewer·Upload·Download·Cookie는 G6 #108 현장 검증으로 인계 |

- 이전에 작성된 원 계획표의 `NOT RUN/CI 대기`는 해당 작성 시점의 역사적 기록이며 위 최종 실행 결과로 판정한다. Main CI/GHCR 성공이 실제 운영 인증 활성화 또는 Backup/Restore 수용은 아니다.


## Issue #103 — 최초 실패 재발 방지와 P1 추적 (2026-10-26)

- `TC-P4-G1-SYNTAX-001`: PR Verify `npm run typecheck` 및 Docker baseline Next build의 **동일 HEAD** 성공 필요. 최초 실패 `store.ts:134 TS1002` 후속 TS1005/TS1128 재발 없어야 함. 수정 후 아직 **NOT RUN**.
- `TC-P4-G1-005` 강화: Site grant/revoke Audit에 `actor_user_id`(관리자), `affected_user_id`(대상 사용자), `site_id`(업무 Site), action/requestId가 보존돼야 한다. **서로 다른 사용자에게 동일 Site를 부여·철회한 후 grant 행이 없어져도** 누가 영향받았는지 추적 가능해야 하며 `affected_user_id/site_id` 누락 SQL INSERT는 실패해야 함. FK·append-only 원자성 보존.
- 미실행 단계(Unit·Integration·Build/E2E/Docker smoke)는 첫 CI 실패의 `SKIPPED`를 그대로 기록하며 수정 HEAD의 실행 확인 이후에만 PASS 가능. 운영 `src/prisma/schema.prisma`/migrations·API 변경 0 유지.



## Issue #103 / G1 — 격리 DB·원자성·복구 Test Matrix (2026-10-25)

모든 TC는 기존 6개 CAD Migration의 실 SQL과 합성 Version/Current/SHA를 일회용 SQLite에 적용하고 **운영 연결 0**. 테스트 위치 `src/tests/integration/auth-g1.test.ts`. 미실행은 `NOT RUN`, PR CI 최신 HEAD 결과를 따로 검증하기 전 PASS 기록 금지.

| Test ID | 검증 내용 | 근거 AC | 계획 상태 |
| --- | --- | --- | --- |
| TC-P4-G1-001 | Migration 장애 주입 rollback, 기존 CAD 스냅샷 불변, FK, 중복 DDL 거부·격리 경로 Guard | AC1/3/4 | NOT RUN |
| TC-P4-G1-002 | User ID 불변/login unique(정규화), Role/Site/SpecialGrant FK·Unique·CHECK | AC1/2 | NOT RUN |
| TC-P4-G1-003 | 8h·30m·3 active, 4번째 app/direct SQL 거부, 실패 주입 rollback, 원시 토큰 DB 없음 | AC2 | NOT RUN |
| TC-P4-G1-004 | 두 SQLite writer/BEGIN IMMEDIATE lock 충돌이 fail closed | AC2 | NOT RUN |
| TC-P4-G1-005 | Role/Site/SpecialGrant+Audit atomic commit/rollback, duplicate/권한 거부, Audit UPDATE/DELETE 거부 | AC2 | NOT RUN |
| TC-P4-G1-006 | 실제 DB Version→Floor→Building→CadSite+Reader Site grant, Admin 무범위 거부 | AC1/2 | NOT RUN |
| TC-P4-G1-007 | 비활성 계정+세션 회수+Audit 원자 처리, 실패 복원/재로그인 거부 | AC2 | NOT RUN |
| TC-P4-G1-008 | nonce hash unique 1회, 암호 변경·세션 폐기·Audit rollback, 원문 미저장 | AC2 | NOT RUN |
| TC-P4-G1-009 | 중단(quiesced)된 합성 DB/local/S3-mirror 일관 백업→격리 G1 dry-run→손상 주입→복원, 기존 Current/SHA/delete hash 불변 | AC3 | NOT RUN |

추가 PR 정적 Diff 확인: `src/prisma/schema.prisma`, `src/prisma/migrations/**`, `src/app/api/**`, `src/server/db.ts`, Runtime/Compose/Nginx/실 CAD/S3 변경 0; 새 G1 파일은 tests/fixtures·tests/integration·docs에 한정. 실 운영 DB/CAD/원격 S3 복구·실 LAN E2E 및 Owner 운영 승인은 **#108/#109 NOT RUN**. 관련 [Issue103](Issue103.md), [TestReport](TestReport.md).


## Issue #107 / G5 — 비운영 PROD Nginx·DEV Direct 시험 계획 (2026-10-25)

**Owner R1 우선:** 정상 연결·업무 기능 검증만 G5 필수; TLS/WAF/CIDR·CSRF/Host/Forwarded 공격 우회·탈취/침투 실증은 비범위. 보안 기능 PASS 주장 없음. [Issue107](Issue107.md).

| TC | 점검 내용 | 방법/상태 |
| --- | --- | --- |
| TC-P4-G5-001 | PROD Nginx만 host publish, Proxy Upstream/Host·body limit 전달 | Vitest 정적 계약 + CI Docker Compose config; 새 HEAD 결과 전 NOT RUN |
| TC-P4-G5-002 | DEV 직접 host port와 PROD/DEV 데이터 볼륨·net 독립, 운영 volume 재사용 0 | Vitest 정적 계약 + CI Compose config; 결과 전 NOT RUN |
| TC-P4-G5-003 | Health 200/status ok, Home HTML, CAD list JSON, font 200, 선택적 Viewer/content 경로 | Mock Vitest + 실제 Preview CLI; 원 HEAD CI SUCCESS, 리뷰 보완 HEAD 결과 대기 |
| TC-P4-G5-004 | Health 503·비정상 응답을 성공으로 보지 않음 | Mock Vitest; 결과 전 NOT RUN |
| TC-P4-G5-007 | --version-id에서 실제 /cad/versions/:versionId/viewer 검증, 관리 화면 false PASS 방지, 명시 ID 불일치 시 네트워크 전 거부 | Unit 보강 / 수정 HEAD CI 미확인 |
| TC-P4-G5-005 | src/docker-compose.yml/.env·Prisma·API·운영 Nginx·원본 데이터 변경 0 | GitHub PR changed-file diff 검사 예정 |
| TC-P4-G5-006 | Owner R1/익명 CAD GET 최신 업무 정책, 미실행 현장·Cookie·업로드 E2E 기록 | docs+Issue cross-check; G3/G6 실증 NOT RUN |
| TC-P4-G5-LAN-001 | 조직 내 PC 2대 PROD Nginx→App, Viewer·등록/다운로드/Current·Cookie(후속 G3), DEV 분리 확인 | **G6 사내 현장/일회용 데이터에서만** 수동 시험, NOT RUN |

- CI 검증은 Docker Compose **config-only**(profiles g5-prod/g5-dev)와 Vitest Mock이다. Docker Preview 실제 실행/Upload/Windows Nginx·WSL2/실 PC 연결·DB/CAD/S3 복구 수용을 자동으로 PASS 표시하지 않는다.
- G5 결과는 #108 G6에 인계. #109 G7 Owner 별도 승인 전 운영 Auth/관리/영속 API/Prisma·Nginx·Compose 활성화 금지.


### Issue #82 / #99 — 최신 Main 연계 추가 재검증 (2026-10-25)

- #82 M1 E2E `TC-U1-E2E-001/002`, `TC-M1-E2E-001~006`와 #99 신규 `outline-acceptance-gate`·`private-acceptance-paths` Unit을 모두 새로운 통합 HEAD CI에서 검증한다. 공개 Synthetic DXF는 #99 실 CAD/GPU/Owner 현장 판정을 대체할 수 없으며 private DXF 업로드를 공개 CI artifact에 포함하지 않는다.
- #99 ADR-052와 #82 Memo ADR-053 및 신규 npm `verify:outline-acceptance` script/0.41.0 package+lock 정합성 추가 점검. 최신 CI 시작과 전체 SUCCESS/현장 수용은 엄격히 구분.


## Issue #82 / PR #111 — 2차 CI U1 Dock 공존 회귀 정렬 (2026-10-25)

| TC | 원인·확장된 수용 기준 | 상태 |
| --- | --- | --- |
| TC-U1-E2E-001 (개정) | 무Handle three DXF에서 U3 Outline 버튼 disabled, Source/Generated selection 도구 및 Outline 실행 도크 미표시. 공통 `viewer-tools-dock`은 M1 Memo status 0/100을 표시할 수 있고 Memo 추가 버튼 enabled. dxf-viewer에서는 Memo disabled/status·dock 미표시. 기존 CSS fullscreen·Layer·DPR·ESC·reload·원본 GET 1회 회귀 유지 | 수정 코드 작성; 새 CI NOT VERIFIED |
| TC-M1-E2E-006 | 안정 Source Handle이 없는 DXF LINE 2개 → Outline disabled/Source selection 도구 0 → Memo 직접 WCS(10,20) 생성→핀 WCS 불변·Zoom/Fit→Source 선택 도구 계속 0 | 신규 코드 작성; 새 CI NOT VERIFIED |
| TC-U1-E2E-002 (확장) | 손상 DWG에서도 DXF·Outline·Memo 버튼 disabled, Memo status 0; 기존 오류 안내·링크·재로드 동작 불변 | 수정 코드 작성; 새 CI NOT VERIFIED |

- [Run 40198344153](https://github.com/planner77/layoutManager/actions/runs/40198344153) 이전 HEAD ac9226ff: Typecheck/Lint/Unit/OCI/DXF source benchmark/Build/Docker PASS, Chromium **77 PASS/1 FAIL** (`TC-U1-E2E-001`, 58행 도크 기대 0 vs 실제 1), Legacy SKIPPED. 제품 버그와 이전 U1 test fixture의 범위 오류를 분리한다. 신규 수정 HEAD의 실행 결과가 나오기 전 PASS 금지.
- Benchmark `TC-M1-BENCH-1000/10000`는 별도 opt-in이며 이 Run에서 자동으로 실행된 DXF **Source** 1k/10k/100k Benchmark와 구별한다. 실 DXF/GPU/native·100 memo FPS는 미검증.


## Issue #102 / ADR-051-R1 — 보안 강화 비범위와 기능/운영 수용 시험 (2026-10-25)

**정책:** HTTP와 계정/세션 탈취·공격 방어 관련 위험은 Owner가 `OWNER_ACCEPTED_SCOPE`로 결정했다. 이는 시험 성공이 아니라 해당 *공격 전용 대응/침투 실증을 완료 게이트에서 제외*한 기록이다. 기존 비활성 Auth helper 및 기존 작성된 단위테스트를 제거하는 지시가 아님. [Issue102](Issue102.md).

| 시험/검토 ID | 검증 대상·수용 기준 | 최초 상태 |
| --- | --- | --- |
| TC-P4-G0-R1-001 | G0 정책/위험 수용 범위, PROD Nginx/DEV direct, 업무 미확정, ADR·이슈 일치 | 문서 작성 / NOT RUN |
| TC-P4-G0-R1-002 | Markdown-only diff, 기존 API/SQLite/CAD/Prisma/Proxy/Docker/GHCR 변경 0 | PR diff 검토 / NOT RUN |
| TC-P4-G5-R1-001 | PROD Nginx 정상 진입·Upstream/Health/Viewer/업로드, 개발 App 직접 접속·데이터 분리 | G5 현장·격리 / NOT RUN |
| TC-P4-G3-R1-001 | 정상 login/logout/세션 8h·30m·3개·회수·계정 상태 기능 | G3/G6 / NOT RUN |
| TC-P4-G4-R1-001 | Reader/Editor/Admin·Site/Version 업무 권한 허용/거부, Audit 원자성·365일 | G4/G6 / NOT RUN |
| TC-P4-G6-R1-001 | 실제 내부 PC 업무 E2E·기존 API 호환, DB/CAD/S3 동일시점 backup→격리 migration→실 Restore | G6 / NOT RUN |
| TC-P4-G7-R1-001 | G1~G6 기능·운영 증거, 별도 Owner 활성화 Go/No-Go, 런타임 기능 기본 OFF | G7 / BLOCKED |

**필수 게이트에서 제외:** TLS/MFA/SSO, 공격자 기반 Host/Origin/Forwarded 위조·브루트포스·CSRF 공격 모의, 패킷 도청/세션 탈취 시험, 취약점/침투 테스트, 별도 보안 위험 실증. 과거 `TC-P4-D1-014` 등의 목록에 포함된 공격 실증은 R1에서 요구하지 않으며 DB 원자성·업무 허용/거부·백업/복구 부분은 유지. 정상 Proxy/Origin/Cookie 호환과 기존 API 회귀는 필수.
**상태 규칙:** 실행되지 않은 테스트를 PASS로 기록하지 않는다. 본 PR은 문서 전용이며 운영 서비스/Schema/로그인·관리 API는 OFF다.


### Issue #82 / PR #111 — CI 실패/리뷰 회귀 추가 (2026-10-25)

| TC | 조건 / 기대 | 상태 |
| --- | --- | --- |
| TC-M1-LINT-001 | `cad-memo-overlay.tsx` 렌더 중 ref read 없음/unused eslint-disable 없음, `issue82-cad-memo.spec.ts` let→const. 기존 Outline Tree ARIA warning과 ESLint errors 구분 | 정적 코드 수정, 수정 HEAD CI NOT RUN |
| TC-M1-E2E-004 | 메모 생성 후 Outline ON→기존 최근 메모 선택 → Outline OFF/Pan·편집기 표시; 원본/생성 선택 모드→기존 PIN 클릭→Pan; Outline ON 상태 PIN **pointerdown**에서 즉시 OFF 후 Ghost Drag | CODED / NOT RUN |
| TC-M1-E2E-005 | 같은 메모 제목·내용의 미저장 폼 변경 → PIN drag(5px+) pointerup·synthetic click → 초안 값 그대로, WCS만 갱신, 명시 텍스트 저장 때 label 변경 | CODED / NOT RUN |

- 최초 `1515eca` [Run 40196496297](https://github.com/planner77/layoutManager/actions/runs/40196496297): Typecheck/Docker 성공, ESLint error 2(React ref/render, prefer-const)/warning 2, Unit/Build/E2E SKIPPED. 이 성공/실패는 해당 HEAD만의 결과. 수정 HEAD CI 미실행 시 NOT RUN, PR 열림 자체를 PASS로 오인 금지.


## Issue #82 / M1 — Browser Memo WCS Session 테스트 계획 (2026-10-25)

| TC | 절차/기대 | 현재 상태 |
| --- | --- | --- |
| TC-M1-UNIT-001 | 정확한 Version v4/SHA-256, UUIDv4 로컬 key·labelOffset/default, 인증된 creator 없음 | CODED / NOT RUN |
| TC-M1-UNIT-002 | (10,20) create→HTML literal/멀티라인 text edit 좌표 (10,20)→명시 move (+3,-5)→(13,15)와 text 재수정 좌표 고정 | CODED / NOT RUN |
| TC-M1-UNIT-003 | 숫자 finite/bounds/Infinity/NaN/빈 값/단위 포함/좌표 초과 거절; 부분 mutation 없음 | CODED / NOT RUN |
| TC-M1-UNIT-004 | 다른 Version·원본 SHA의 read/write/patch/delete 거부, session.clear/reload 후 없음 | CODED / NOT RUN |
| TC-M1-UNIT-005 | 제목/본문 빈 값(제목 필수), NFC, 길이, C0/C1, Markdown/HTML literal 출력 | CODED / NOT RUN |
| TC-M1-UNIT-006 | 100 memo 허용, 101번째 거부, 삭제 후 추가, 다른 scope 격리 | CODED / NOT RUN |
| TC-M1-E2E-001 | Synthetic DXF, (10,20) PIN과 text only→Zoom/fit/CSS fullscreen→WCS (13,15), XSS 무실행 | CODED / NOT RUN |
| TC-M1-E2E-002 | PIN drag preview/Escape rollback, nonfinite 좌표/휠 중 drag 취소, 명시적 pointerup commit, reload clear/미지원 renderer disabled | CODED / NOT RUN |
| TC-M1-E2E-003 | 외곽선 ON→메모 ON 시 독점, Escape placement cancel/Mode 전환, Version 바꿨다 돌아와도 없음 | CODED / NOT RUN |
| TC-M1-BENCH-1000/10000 | **Opt-in** Playwright `test:benchmark`에서 합성 DXF LINE 1k/10k 로드·5 pin/zoom/fit/resize/reload·경과 ms 수집, 임계/SLA 단정 금지 | CODED / NOT RUN |
| TC-M1-AC-NATIVE | 실제 Chrome native fullscreen+DPR/devicePixelRatio/Resize/Touch/ESC/blur/scroll + 100 memo frame budget 실측 | 현장 확인 / NOT RUN |
| TC-M1-AC-REG | 전체 Typecheck/ESLint/Vitest/Build/Playwright DXF Viewer/Generated E1~E4/Search/Outlines/Layer/Upload/Legacy/Docker, 대형 DXF fixture·real CAD GPU | PR CI + 현장 / NOT RUN |

- 기존 E2E fixtures는 ASCII DXF `LWPOLYLINE` group 90=4를 사용. 도면 업로드·등록·이미지·실측 데이터는 영속 메모 성능 기준이 아니다.
- 원격 GitHub 수정 컨텍스트에서 로컬 Node/Browser/Prod build는 실제 실행하지 않음. PR CI **시작은 성공과 다름**, CI 모니터링은 사용자 범위 밖. 실제 실패 발생 시 FailureLedger에 Run ID/Job/HEAD·원인·조치 기록.


## Issue #99 / PR #110 — P1 Symlink 경로 회귀 및 GHCR 0.40.3 게이트 (2026-10-25)

| TC | 검증 목적 | 상태 |
| --- | --- | --- |
| TC-P0P5-PATH-001 | 승인된 repo 외부 실제 파일+기존 사내 출력 폴더에서 1회 `wx` 쓰기·재쓰기 거부 | Unit 작성 / 수정 HEAD CI 필요 |
| TC-P0P5-PATH-002 | 외부 입력 파일 symlink가 repo 내부 DXF를 가리키면 realpath 차단 | Unit 작성 / 수정 HEAD CI 필요 |
| TC-P0P5-PATH-003 | 외부 출력 디렉터리 symlink/junction이 repo 내부를 가리키면 차단 | Unit 작성 / 수정 HEAD CI 필요 |
| TC-P0P5-PATH-004 | 기존 결과 파일·dangling symlink 파일 덮어쓰기 금지 | Unit 작성 / 수정 HEAD CI 필요 |
| TC-P0P5-PATH-005 | 프리플라이트 이후 parent symlink 교체는 저장 직전 차단 | Unit 작성 / 수정 HEAD CI 필요 |
| TC-P0P5-PATH-006 | 상대 경로·미생성 출력 부모 폴더 거부 | Unit 작성 / 수정 HEAD CI 필요 |
| TC-P0P5-REL-001 | package/lock root `0.40.3` 일치, 기존 `v0.40.2` 이동/덮어쓰기 없음 | 정적 확인 / 실제 GHCR 게시 대기 |

- 사전 PR CI HEAD `6377426`: [40195335561](https://github.com/planner77/layoutManager/actions/runs/40195335561) Verify/Docker 2 Job 성공. P1 리뷰 발견 이후 변경된 HEAD의 성공으로 간주하지 않는다. 실 설비 DXF 사내 검증/실 GPU 수용은 여전히 NOT RUN.
- 경로 관련 E2E 테스트를 실행할 때는 부모 폴더가 **사전에 존재**하고 전용 ACL로 보호되어야 한다. 보고서는 자동 폴더 생성/기존 JSON 덮어쓰기 없이 사내에 신규 생성. 애플리케이션 정상 배포 시 GHCR App+Migrator immutable 버전 쌍은 Main push에서만 검증.


## Issue #99 — 현장 실 DXF 매핑·GPU 성능 수용 시험 계획 (2026-10-25)

**증거 구분:** Unit/PR CI는 합성 검증 전용. 사내 승인된 원본 DXF·CAD 정답값·외부 장비 계측·Owner SLA는 미입력. 현장 AC 4개는 전부 **BLOCKED / NOT RUN**.

| TC | 입력/검사 | 코드/사내 시험 상태 |
| --- | --- | --- |
| TC-P0P5-001 | 최소 3개 다른 SHA 실제 승인 Source audit/browser report, 1k/10k/100k, Browser 5회; 완전하면 READY_FOR_OWNER_REVIEW (PASS 아님) | Unit 작성 / NOT RUN |
| TC-P0P5-002 | Owner 오차/SLA 누락, 승인 누락, 3종/규모 부족을 BLOCKED | Unit 작성 / NOT RUN |
| TC-P0P5-003 | 승인 SHA, source audit SHA, browser SHA, 파일 크기, 복제 SHA 불일치 차단 | Unit 작성 / NOT RUN |
| TC-P0P5-004 | SOURCE-only schema 아닌 synthetic/범위 외 규모 및 임의 입력 차단 | Unit 작성 / NOT RUN |
| TC-P0P5-005 | Browser 5회 미달·JS console/page 오류·box/load/frame/heap p95 SLA 초과 | Unit 작성 / NOT RUN |
| TC-P0P5-006 | 원본 CAD WCS/면적 오차·SourceRender 매핑·BLOCK/OCS/Handle/곡선/Holes·미검증 Matrix 차단 | Unit 작성 / NOT RUN |
| TC-P0P5-007 | GPU 사용/VRAM 외부 확인 누락, 8개 UI 동작·Worker cancel·CPU budget·Browser heap 초과 차단 | Unit 작성 / NOT RUN |
| TC-P0P5-008 | null/손상 schema는 BLOCKED, PASS 반환 경로 없음 | Unit 작성 / NOT RUN |
| TC-P0P5-REAL-01 | 승인 실 DXF 3종: WCS 좌표·면적·BLOCK/OCS, SHA/unique Handle, 1:N/N:1, 원본 미지원 제외/정합성, 외부 CAD 기준 독립 검증 | **FIELD NOT RUN** |
| TC-P0P5-REAL-02 | 독립 Browser 5회/각 규모: mouse click/box, layer, zoom/pan, ESC/fullscreen, Worker cancellation, render mapping, errors, heap, rAF frame/interaction p50/p95 | **FIELD NOT RUN** |
| TC-P0P5-REAL-03 | 브라우저/드라이버/CPU/GPU/VRAM/OS 환경 기록, 외부 GPU Utilization/VRAM, Owner SLA 사전 확정·초과 판정 | **FIELD NOT RUN** |
| TC-P0P5-REAL-04 | 작업 DB/Storage isolation, 서명·비공개 반출 통제, 5회 이상 반복 결과 보존, Owner Signoff·실 데이터 복구/폐기 | **FIELD NOT RUN** |

- 코드 변경 영향 PR CI: `npm run typecheck && npm run lint && npm test && npm run test:outline-benchmark && npm run build && npm run test:e2e` 및 기존 Legacy/Docker, 가능하면 신규 HEAD만 판정. **비공개 실 DXF 테스트는 GitHub CI에 넣지 않음**. 새로운 `npm run verify:outline-acceptance -- /private/manifest.json`은 승인 자료 보유 PC에서만 실행하며 이유 코드 이외 민감한 원본·SHA를 stdout에 출력하지 않는다.
- 허용 오차(0.02 Drawing Unit)는 기존 서버 Geometry 분해 tolerance일 뿐 **현장 WCS/면적 정확도 Owner SLA로 임의 대체하지 않는다**. rAF WebGL identity도 GPU 이용률 근거로 전용하지 않는다. [Issue99](Issue99.md), [ADR-052](Decisions.md), [Operation](Operation.md).


## Issue #96 D1~D6 — 비활성 인증 모듈 검증 계획 (2026-10-25)

**전제:** Owner 정책 승인, 운영 API/DDL/배포 미승인. 아래 Unit은 src/tests/unit/auth-foundation.test.ts 및 auth-password.test.ts에서 **작성**되었으나 CI 이전 실행 결과는 NOT RUN.

| TC | 목적 | 상태 |
| --- | --- | --- |
| TC-P4-D1-003 | Reader/Editor/Admin, SiteGrant와 DB 신뢰 Version→Site, 타 사이트·없는 Version deny | 코드 작성 / NOT RUN |
| TC-P4-D1-004 | Admin도 Site 자동 접근 금지, audit:read/logs:read 독립, Memo Editor 쓰기 거부, 비활성/암호교체 필요 상태 거부 | 코드 작성 / NOT RUN |
| TC-P4-D1-005~007 | .env 기본 비활성, bootstrap 최초 1회, 기존 Admin 재시작 보호, secret 경로 검증, 복구 nonce 반복 거부 | 코드 작성 / NOT RUN |
| TC-P4-D1-008 | 무작위 세션/digest, 절대 만료 8h·유휴 30m·동시 3개/폐기/HttpOnly/SameSite/HTTP Cookie | 코드 작성 / NOT RUN |
| TC-P4-D1-009~010 | 세션 귀속 CSRF+trusted Origin fail-closed, 같은 계정·peer 5회/60초 로그인 예산 | 코드 작성 / NOT RUN |
| TC-P4-D1-011 | Audit allowlist fields/immutable UTC/revision, Secret 제외·365일 보존 계산, 자동 파기 없음 | 코드 작성 / NOT RUN |
| TC-P4-D1-012 | 비밀번호 최소 8자(Unicode), bounded scrypt salt/검증, 원시 암호 및 손상 hash 거부 | 코드 작성 / NOT RUN |
| TC-P4-D1-013 | diff에 API Routes/Prisma schema+migration/Docker+Compose, CAD Source/SHA/Current/Version 변경 0 확인 | PR 정적 검토 / NOT RUN |
| TC-P4-D1-014 | 실제 DB 원자 세션 발급 3개·회수/복구 nonce, Audit append-only, Proxy/CIDR/Origin/CSRF, 백업→마이그레이션→복구, 실 LAN E2E | 운영 게이트 / BLOCKED |
| TC-P4-D1-015 | Typecheck/Lint/Vitest/Build/Playwright/Legacy/Docker PR CI | 이전 HEAD d85ee35 Run 40190126225 Verify+Docker SUCCESS; #97 main 통합 HEAD 재검증 대기 |

- 로그인 실패 limiter는 단일 프로세스 참조 구현일 뿐 여러 replica/worker 보호 근거가 아님; 실제 DB·네트워크·보안 시험은 별도 운영 활성화 게이트에서 필요하다.
- 미실행을 PASS로 기록하지 않는다. 현재 운영 DXF·Current/Version/Origin·기존 GET/API 권한 동작 보존, 비밀번호·세션/Geometry는 CI Artifact에 기록하지 않는다. [Issue96](Issue96.md), [TestReport](TestReport.md).



## Issue #97 / PR #100 — GHCR 패치 발행 및 HEAD 동일성 게이트 (2026-10-25)

| TC | 기대 | 상태 |
| --- | --- | --- |
| TC-P4-D2-REL-001 | `package.json`과 lock root version 모두 `0.40.2`, 기존 `v0.40.1`을 이동/덮어쓰기 하지 않음 | 정적 변경 / 신규 HEAD CI NOT RUN |
| TC-P4-D2-REL-002 | Version bump HEAD PR CI에서 Typecheck/Lint/Unit/Build/E2E/Legacy/Docker Runtime 성공, review 0/behind 0 | 신규 HEAD CI 대기 |
| TC-P4-D2-REL-003 | Main push에서 `0.40.2` 신규 태그 + app/migrator Pair 후보 digest 검사 후 GHCR 공개 alias 게시, Main CI 실행 기록 | 병합 전 NOT RUN |
| TC-P4-D2-REL-004 | D1/D3 Auth/API/Prisma migration/원본 CAD 변경 없음, 실도면 #99/실 운영 배포 미수용 유지 | PR diff 검토 |

- [과거 `0.40.1` GHCR 정상 게시 Main 40184907533](https://github.com/planner77/layoutManager/actions/runs/40184907533); 해당 릴리스 이미지 존재는 #97 코드가 게시되었다는 의미가 아님. 새 PR CI 및 실제 GHCR 결과를 혼용하지 않는다.

## Issue #97 — P4-D2 Source Canonical/Translate/Rotate 서버 검증 (2026-10-25)

| TC | 검증 내용 | 상태 |
| --- | --- | --- |
| TC-P4-D2-001 | 기존 source canonical JSON v1/v2·type null 호환, 원본 Geometry 보존 | CODED / NOT RUN |
| TC-P4-D2-002 | root INSERT WCS 변환 + unique Stable Handle + explicit empty instancePath. 위조·nonempty child path 거부 | CODED / NOT RUN |
| TC-P4-D2-003 | SHA/Version/INSUNITS/고정 tolerance/중복·없는 Handle 거부 | CODED / NOT RUN |
| TC-P4-D2-004 | unsupported OCS, partial/mixed BLOCK의 stable ref 전체 거부 | CODED / NOT RUN |
| TC-P4-D2-005 | Translate→Rotate pivot 합성; 독립 Browser GeneratedDocument affine/GeoJSON 결과 비교, server-owned base/final | CODED / NOT RUN |
| TC-P4-D2-006 | PRECISE Polygon/MultiPolygon/Hole의 ring/winding/area 유지 | CODED / NOT RUN |
| TC-P4-D2-007 | Raw-only matrix, scale/shear/mirror/Z, 미지원 명령/속성/행렬 불일치 거부 | CODED / NOT RUN |
| TC-P4-D2-008 | 조작 base/final Geometry, NaN/Infinity, >64 연산, WCS overflow, tolerance 위조 거부 | CODED / NOT RUN |
| TC-P4-D2-009 | 원점 1e9 주변 유효 소형 WCS Polygon/CONVEX·CCW 회전 재계산 | CODED / NOT RUN |

- 권장 실제 실행: `cd src && npm ci && npm run db:generate && npm run typecheck && npm run lint && npm test && npm run build && npm run test:e2e && npm run test:master-migration`; 기존 Docker PR Job 및 WCS/source mapping 회귀를 모두 유지한다. 이 원격 connector 작업에서 로컬 test suite는 **NOT RUN**. CI 성공/실DXF 수용/실 GPU는 별도 증거로만 PASS 판단한다.
- D2는 Server Storage accessor/HTTPS/Auth/Prisma/Migration/HTTP API가 없는 순수 함수이므로 실제 불변 Storage 조회·권한/RBAC·CAS 동시편집·감사/복구 통합은 #96/#98 이후, 실도면 3종 및 1k/10k/100k GPU/성능은 #99에서 검증한다. [Issue97](Issue97.md), ADR-050/049.

## Issue #31 P4-D0 — Owner 정책/문서 정합성 테스트 계약 (2026-10-25)

**범위:** Markdown-only Owner 설계 확정, 테스트 *계획* 정의. 아래 실제 API·브라우저·DB·HTTP LAN 운영 검사는 D1~D6 구현 전 **NOT RUN / BLOCKED**. D0 PR CI 시작/성공으로 운영 수용 PASS 기록 금지. 근거 [ADR-048/049](Decisions.md), [Issue31](Issue31.md).

| TC | 수용/검증 조건 | 단계/상태 |
| --- | --- | --- |
| TC-P4-D0-001 | Issue31/ADR/DB/Architecture/Requirements/AGENTS/Operation에 앱 로컬 계정·HTTP LAN·HTTPS 미사용·OIDC 미사용 일치, 기존 역사 기록에 우선순위 명시 | D0 문서 리뷰 |
| TC-P4-D0-002 | Global OutlineType 하나만 존재, 사이트 별 타입 테이블/unique scope key 미사용; 권한 없는 타입 관리 403, Site Scope 외 조회 금지 | 설계 리뷰; 서버 시험 BLOCKED |
| TC-P4-D1-001 | 안전한 서버 소유 HttpOnly/SameSite 세션, 암호화되지 않은 HTTP 위험 고지, Token/계정 위조·허용 외 LAN 대역·반복 로그인 방어; CSRF/Origin·서버 로그아웃 | D1 구현 후; NOT RUN |
| TC-P4-D1-002 | Reader/Editor/Admin 및 Site/Version 매핑: 다른 Scope·임의 X-User/Role·삭제 비밀번호는 조회/쓰기 권한이 되지 않음; `logs:read` 별도 | D1/#60 후; NOT RUN |
| TC-P4-D2-001 | 불변 DXF SHA+Stable Handle+BLOCK instancePath 정상/위조·누락·중복·불일치 검증, 기존 server-owned 0.02 WCS tolerance 재계산 | D2 후; NOT RUN |
| TC-P4-D2-002 | baseGeometry + Translate/Rotate 강체 Transform만 서버 계산. client result 조작·scale/shear/reflection/Z/nonfinite 값 거부, Polygon/MultiPolygon/Hole 불변 | D2 후; NOT RUN |
| TC-P4-D3-001 | 같은 Scope 내 다른 Editor가 외곽선 수정 가능·createdBy 유지·updatedBy 변경, 다른 Site 거부; revision 경쟁 1 성공/1 409, 부분 쓰기 없음 | D3 후; NOT RUN |
| TC-P4-D3-002 | 외곽선 논리 삭제 후 일반 목록/선택/Export 제외, Audit/UUID/Revision 유지. 물리 삭제 및 복구 API는 정책 미정 상태에서 차단 | D3 후; NOT RUN |
| TC-P4-D3-003 | 독립 사용자 세션 A 숨김·B 표시: 공유 CadOutline/Revision/타 사용자 화면 변경 없음. Renderer/Layer/Tree 복원 회귀 | D3/#73 후; NOT RUN |
| TC-P4-D4-001 | 전역 타입 2종 + 같은 Kind 별도 typeId, active 비활성 참조 보존, 타입 이름·정규화 unique 글로벌 검증 | #65/#71/#73 후; NOT RUN |
| TC-P4-D5-001 | Generated soft-delete와 연결 CadMemo BROKEN_ANCHOR/마지막 WCS/참조 해제가 단일 DB transaction, 메모 유실/자동 재바인딩 0 | #83/#84 후; NOT RUN |
| TC-P4-D5-002 | 삭제 메모의 최초 작성자·본문 유지, 메모 공동 편집은 별도 미승인으로 구현되지 않음 | #83/#84 후; NOT RUN |
| TC-P4-D6-001 | SQLite migration/backup/foreign_key_check/restore, 신구 앱 pair 복구 및 무권한 direct URL 거부 | P4 운영 전; NOT RUN |
| TC-P4-D6-002 | 승인된 실DXF 3종, OCS/BLOCK 및 1k/10k/100k Browser/GPU/Worker·입력 지연 기록; synthetic과 운영 실측 구분 | P0/P5 현장; NOT RUN |

**D0 정적 검사:** 변경 파일이 `.md`로 한정되는지, 신규 API/Prisma/Migration/Workflow·GHCR 설정이 없는지, Issue #31이 OPEN/Closes 문구 없음인지, ADR 번호·선행 참조와 docs-only CI scope가 맞는지 확인한다. 문서 PR은 PASS 증거가 확인되기 전까지 미검증으로 기록한다.


## Issue #93 / v0.40.1 — Current 기본·전체 버전 검색 토글 회귀 (2026-10-25)

| TC | 연계 AC | 시나리오 / 기대 결과 | 상태 |
| --- | --- | --- | --- |
| TC-LIST-093-001 | 1,2,5,6 | 모드 미지정/current=true → Current-only, versions=all 및 레거시 홈 current=false → 전체 조회. 공용 listQuery(current=false)는 non-Current 유지. 검색·pageSize/2페이지 링크 보존 | 작성 / **NOT RUN** |
| TC-LIST-093-002 | 6 | versions 중복/미지원/빈값, versions=all+current=true, current 중복/잘못된 값은 Invalid Query | 작성 / **NOT RUN** |
| TC-LIST-093-003 | 1~4,8 | 서로 다른 층의 Current 미지정 Version 및 최신 비Current 포함 전체 수·Current count 비교. Current 재지정 뒤 홈 결과 전환·과거 이력 보존·이전 파일명 검색 | 작성 / **NOT RUN** |
| TC-LIST-093-E2E-001 | 1~4,6~8 | 기본 ON, OFF로 V1/V2/V3·미지정 층 4건 노출, 이전 버전 filename 검색, 레거시 URL/외부 API 의미 분리, Current 지정·삭제 뒤 반영 | 작성 / **NOT RUN** |
| TC-LIST-093-E2E-002 | 4~6 | versions=all+위치/형식/pageSize=1 → 페이지 1/2와 이전/다음 URL, 브라우저 Back/Reload, 이전 버전 description-only 검색·ON 빈 결과·초기화 Current | 작성 / **NOT RUN** |
| TC-E2E-001 / Upload | 2,7~9 | 기존 전체 등록→Current 교체→홈에서는 기본 현재만, 홈 OFF에서는 과거 행 + 링크/Current 지정 경로 노출. 기존 두 DXF Viewer 및 업로드 계약 회귀 | 기대 변경 작성 / **NOT RUN** |
| 기존 TC-LIST-003/004/009, API/Link/Master/삭제/Version | 6~9 | 공용 current=false 의미, Current 최대1개/수동 승격, 번호/원본 조회/상세/다운로드 및 UI 필터 상호 운용 | 회귀 재실행 예정 / **NOT RUN** |
| Typecheck / Lint / Vitest / Build / Chromium E2E / Legacy migration / Docker | 9 | Node 22.14/Prisma locked deps 및 기본 CI 전 단계 검증. 실패 Run/HEAD·조치/검증을 원장과 함께 기록 | **NOT RUN** |

- `DESIGN.md` 부재: 설계 기준은 `out/Architecture.md`, `out/Decisions.md`의 ADR-034-R1.
- 실제 실행: `cd src && npm ci && npm run db:generate && npm run typecheck && npm run lint && npm test && npm run build && npm run test:e2e && npm run test:master-migration`. 독립 PR Docker/CI도 저장소 정책대로 확인하되 사용자는 이번 요청에서 **PR CI 시작까지만**, 모니터링 불필요로 지정.
- 코드/테스트 작성은 수용 검증 성공으로 표시하지 않는다. [Issue93](Issue93.md), [TestReport](TestReport.md).


## Issue #76 — GitHub Squash 기본 메시지 관리자 정책 및 진단 (2026-10-25)

| TC | 조건 | 기대 / 실패 분류 | 실행 현황 |
| --- | --- | --- | --- |
| TC-CI-76-001 | API `true / PR_TITLE / BLANK` fixture | `PASS`, Summary PASS, CI 정상 진행 | 로컬 Bash fixture PASS |
| TC-CI-76-002 | API `true / COMMIT_OR_PR_TITLE / COMMIT_MESSAGES` fixture | warning + `NOT APPLIED`, CI 진단은 non-blocking; 관리자 승인 **미완료** | 로컬 Bash fixture PASS, 실제 REST 불일치 확인 |
| TC-CI-76-003 | 잘못된 JSON/배열 fixture | warning + `NOT VERIFIED`, 잘못된 응답을 PASS로 처리 금지 | 로컬 Bash fixture PASS |
| TC-CI-76-004 | REST GET 실패 | warning + `NOT VERIFIED`, 다른 앱 CI 방해 금지 | 셸 분기 검사; 네트워크 오류 fixture 미실행 (#89 CI success와 구별) |
| TC-CI-76-005 | 관리자 설정 변경 + 새로운 PR squash | GET 3항목 PASS, main commit subject 단일행/body 빈 문자열, `MAIN CI | #N | 설명` | **BLOCKED: 관리자 설정 미적용** |
| TC-CI-76-006 | PR CI YAML diff 및 GHCR scope | 기존 trigger/permissions/concurrency/Typecheck·Docker·GHCR 의사결정 불변, docs/workflow-only Main은 GHCR SKIP | #89 최종 PR CI success/Main success/GHCR skipped 확인 |

- Bash `set -euo pipefail` 구문 점검과 REST 응답 mock 분기는 별도로 확인한다. GitHub Actions Runner의 실제 output 및 적용 후 Main title은 원격 workflow/run 증거가 있어야 PASS이다. 설정 불일치는 CI 자체 실패가 아니므로 FailedLedger에 가짜 Failure로 기록하지 않는다. [Issue76](Issue76.md).

**2026-11-01 정합화:** #89의 read-only audit는 병합 및 PR CI success. TC-CI-76-005는 저장소 기본값을 바꾼 **이후의 정상 Squash**가 필요해 BLOCKED. REST `true/COMMIT_OR_PR_TITLE/COMMIT_MESSAGES`는 여전히 불일치. 이전 중복 #76 TC 표를 단일 정본으로 합쳤다.

### Issue #54/#76 최신 main 통합 검증 (2026-10-25)

- 원본 수정 HEAD `6845c4b4`의 PR CI #40181171710 성공은 확인했다. #76 비차단 읽기 전용 CI 진단 추가 및 문서 병합 결과의 새 HEAD CI는 별도 검증 대상. TC-E4-E2E-001~004/#31·#51·#52·#53/Docker/Legacy를 유지하며 #76의 관리자 설정 미적용은 앱 CI 실패로 오인하지 않는다.

### Issue #54 P1 리뷰 대응 — 임계값 이전 Wheel/Resize Cancellation

| TC | 기대 결과 | 검증 상태 |
| --- | --- | --- |
| TC-E4-E2E-004 | 선택된 GENERATED 경계 pointerdown 5px 미만 → wheel zoom → 25px move/up에서 Ghost 및 Document 변경 없음, Undo0, JSON 불변, 기존 선택 유지 | 코드 추가 / 수정 HEAD CI NOT RUN |
| TC-E4-E2E-004 | 선택된 GENERATED 경계 pointerdown 5px 미만 → native viewport Resize → move/up에서도 위 결과 동일 | 코드 추가 / 수정 HEAD CI NOT RUN |
| 기존 E4-E2E-003 및 #31/#51/#52/#53 | 정상 Ghost→단일 Commit, ESC 취소, 원본/영역 선택/Undo 회귀 | 최초 HEAD CI SUCCESS; 수정 HEAD 재검증 필요 |

[기존 성공 CI #40177837419](https://github.com/planner77/layoutManager/actions/runs/40177837419)는 `2f57a642`에서 Verify·Docker 성공이며 새 코드까지 검증한 것은 아니다.


## Issue #54 / E4 v0.40.0 — WCS 이동·그룹 드래그 수용 검사 (2026-10-25)

| Test Case | AC | 검증 내용 | 현재 |
| --- | --- | --- | --- |
| TC-E4-UNIT-001 | AC1/4 | strict ΔX/ΔY 수치(+3,-5/.5/지수), empty/NaN/Infinity/0/1e12 상한, Preview bbox overflow | 코드 작성 / NOT RUN |
| TC-E4-UNIT-002 | AC1/2 | (10,20)→(13,15), 다중 같은 delta, Polygon/MultiPolygon/Hole, bounds·stroke hit·metadata/UUID·UndoRedo 1단계 | 코드 작성 / NOT RUN |
| TC-E4-UNIT-003 | AC1/3 | SOURCE/혼합/중복/다른 SHA/없음/hidden/invalid 전부 거부, Document·History 무변경 | 코드 작성 / NOT RUN |
| TC-E4-UNIT-004 | AC2/3 | staged preview 0 history, ESC/cancel 0 history, pointerup 1단계, 중간 선택 변경 atomic fail | 코드 작성 / NOT RUN |
| TC-E4-E2E-001 | AC1/2/4 | 합성 DXF에서 다중 수치 +3/-5, Tree/JSON geometry, Undo/Redo 동일 복구, mm 단위 표시 | 코드 작성 / NOT RUN |
| TC-E4-E2E-002 | AC3/4 | invalid numeric/mixed SOURCE/Pan 거부, Reload/미지원 Renderer 제한 | 코드 작성 / NOT RUN |
| TC-E4-E2E-003 | AC2/3 | 이미 선택한 외곽 경계 5px Ghost, ESC 취소→History0, pointerup→History1, Canvas↔WCS displacement | 코드 작성 / NOT RUN |
| Regression | AC3/4 | 기존 #17/#25/#26/#31/#38/#39/#40/#42/#43/#51/#52/#53 및 Worker/Legacy, WCS/Zoom/Layer/Source 안전성 | NOT RUN |
| 현장 | AC2/3/4 | Native Fullscreen·Touch/pointercancel 브라우저별 실기기, GPU 회수·고 DPI·대형/실 DXF, DWG 비지원 | NOT RUN |

- 실행 게이트: `cd src && npm ci && npm run db:generate && npm run typecheck && npm run lint && npm test && npm run build && npm run test:e2e && npm run test:master-migration`. 사용 가능한 원격 GitHub connector는 코드 변경/PR CI 트리거만 지원하며 본 세션 container checkout은 DNS 문제로 불가. 수행하지 않은 검증은 PASS 아님.
- 관련 근거: [Issue54](Issue54.md), [TestReport](TestReport.md), [ADR-047](Decisions.md).

## Issue #53 / E3 v0.39.0 — 삭제 편집 AC 검증 (2026-10-25)

| Test Case | AC | 검증 목표 | 현재 |
| --- | --- | --- | --- |
| TC-E3-UNIT-001 | E3-AC1/2 | 생성 3개 중 1개 Delete, 잔여 순서/UUID/기하 불변, Undo/Redo 원래 metadata·transform 복구 | 코드 작성 / NOT RUN |
| TC-E3-UNIT-002 | E3-AC2 | 선택 2개 다중 Delete 1회 이력, Confirm 취소 무변경, Undo/Redo, 삭제 ID 재사용·새 객체 중복 거부 | 코드 작성 / NOT RUN |
| TC-E3-UNIT-003 | E3-AC3 | SOURCE/혼합/중복/없는 UUID/다른 Version/SHA/숨김 대상 차단, Document/History 무오염 | 코드 작성 / NOT RUN |
| TC-E3-UNIT-004 | E3-AC2/3 | 확인창 열림 중 대상 selection·legacy local ID·명칭·visible 변경 시 stale commit 거부 | 코드 작성 / NOT RUN |
| TC-E3-UNIT-005 | E3-AC4 | Canvas focus, plain Delete/Backspace, input/search/contenteditable·modifier/repeat/defaultPrevented 격리 | 코드 작성 / NOT RUN |
| TC-E3-E2E-001 | E3-AC1/2 | 합성 DXF 외곽선 3개, Tree 단일 삭제/취소/Undo/Redo, JSON/Canvas count 정합, 재생성 unique local ID | 코드 작성 / NOT RUN |
| TC-E3-E2E-002 | E3-AC2/4 | Tree 다중 선택 2개 삭제 취소/Confirm, Esc dialog 시 선택 2개 보존, Backspace Canvas focus, input native key, 마지막 빈 Tree | 코드 작성 / NOT RUN |
| TC-E3-E2E-003 | E3-AC3/4 | SOURCE+GENERATED 혼합·Pan 삭제 차단, 선택된 Generated hit context menu, reload/Renderer 전환에서 임시 개체 해제 | 코드 작성 / NOT RUN |
| 회귀 | E3-AC3~5 | #17/#25/#26/#31/#38/#39/#40/#42/#43/#51/#52 Unit/E2E/Legacy, #31 원본 SHA·Current 불변, 세션 재로드 | NOT RUN |
| 현장 | E3-AC4 | Native Fullscreen OS/browser 조합, GPU 메모리 장기 사용·실 DXF·DWG 비지원, JSON canonical/P4 보안 | NOT RUN |

실행 도구 기준: `cd src && npm ci && npm run typecheck && npm run lint && npm test && npm run build && npm run test:e2e && npm run test:master-migration`. 현재 연결 환경에 실행 가능한 repository checkout이 없어 **이 테스트들을 아직 실행하지 않았다**. CI는 PR 생성으로 시작만 하고 결과 모니터링하지 않는다. 상세 [Issue53](Issue53.md)/[TestReport](TestReport.md).


### Issue #67 / PR #80 — Python audit 조기 구문 검사 및 크기 분기 테스트 (2차 CI 실패)

- [Run 40171968883](https://github.com/planner77/layoutManager/actions/runs/40171968883) Docker [121104610668](https://github.com/planner77/layoutManager/actions/runs/40171968883/job/121104610668): `TC-IMG67-002/003` 앞 Python import SyntaxError 1건; 실제 layer hash/새 Compose **SKIPPED**. Python `py_compile`을 baseline Docker 빌드 **전에** 추가.
- `TC-IMG67-003B`: 실제 duplication transition + 동일 비압축 size → FAIL; baseline/new 이미 deduplicated + equal size → PASS, 단 native SHA/optimized no-dup 검사는 반드시 PASS. 새 Synthetic Unit 작성 / 수정 HEAD CI 미확인.


## Issue #67 — PR #80 P1 리뷰: 이미 deduplicated 기준선의 후속 CI 안전성

| TC | 기대 | 검증 단계 |
| --- | --- | --- |
| TC-IMG67-002A | 이전/새 package SHA/native 동일, **둘 다 baseline duplicate 0개**면 정상 PASS | Python 합성 fixture; 새 HEAD CI 대기 |
| TC-IMG67-002B | baseline duplicate 0개여도 optimized에 같은 package가 두 번 쓰이면 FAIL | Python 합성 fixture; 새 HEAD CI 대기 |
| TC-IMG67-003A | 실제 duplicate가 **있던** 전환에서는 positive saving 의무. 이전부터 duplicate가 없었다면 baseline/new size 동일도 허용, delta 정보 표시 | Python+Docker CI; 새 HEAD 대기 |
| TC-IMG67-006A | 두 경우 모두 native .node, 전체 SHA256/UID/SQLite·Docker Compose/API·Browser/Legacy 성공 강제 | 전체 Verify/Docker CI; 새 HEAD 대기 |

- 최초 [Run 40170910369](https://github.com/planner77/layoutManager/actions/runs/40170910369), `6a35660`은 Verify/Docker SUCCESS이며 새 P1 수정 HEAD PASS를 대신하지 않는다. 원인 [리뷰 4369963432](https://github.com/planner77/layoutManager/pull/80#discussion_r4369963432). [FailureLedger](FailureLedger.md).


## Issue #67 — 웹 Standalone 중복 copy layer 정밀 검증 (2026-10-25 / v0.38.1)

| TC | Acceptance | 자동 검증 기준 / 증거 | 상태 |
| --- | --- | --- | --- |
| TC-IMG67-001 | Web native 단일 전달/기존 계약 | Vitest가 Standalone COPY+extra SQLite COPY 제거, native `.node` 검사 및 `require` 메모리 DB smoke, Next externalPackages/trace glob, `node server.js`, USER cad를 확인 | 코드 작성 / **NOT RUN** |
| TC-IMG67-002 | 거짓 중복/손상 안전 차단 | Python synthetic Docker TAR fixture: 두 개의 동일 native/JS package layer→하나의 package layer; SHA 불일치, 잘못된 누락/비중복 주장, optimized 중복 잔존을 reject | 코드 작성 / **NOT RUN** |
| TC-IMG67-003 | 실제 중복 SHA/bytes·history | PR base와 current Dockerfile의 동일 소스, Node22.14, linux/amd64 runtime 빌드. Docker TAR layer-by-layer package 경로/sha256/diffID, final package identity, before/after `docker inspect .Size` bytes/MiB/% 및 `docker history --no-trunc` | PR Docker Job 추가 / **NOT RUN** |
| TC-IMG67-004 | 정적/대형 traced 파일 | Nanum TTF, CadKorean typeface, LibreDWG dist/wasm JS/WASM 파일 raw/gzip proxy 크기 및 runtime `node_modules` + `.next/server` traced 큰 파일 top20; 정적 HTTP 200; 삭제/Unicode subset 금지 | PR Docker Job 추가 / **NOT RUN** |
| TC-IMG67-005 | nonroot SQLite/기존 볼륨 보존 | Docker build native/Prisma ABI, Compose disposable `/data` fresh migrate→health200/Master/DXF 등록→app restart+idempotent migrate→Current/content read→삭제 후 404 | PR Docker Job 추가 / **NOT RUN** |
| TC-IMG67-006 | Viewer/Storage/Security 회귀 | 기존 TS/Lint/Unit, Next production build, Chromium E2E (2 DXF/Layer/Text/Outline/WASM/font/local)/Legacy E2E/Compose/health; S3/실 CAD 현장 수용 별도 | 기존 CI 실행 전 **NOT VERIFIED** |
| TC-IMG67-007 | 실제 GHCR OCI compressed bytes/paired digest | PR에는 GHCR 공개 태그 게시 금지. 정식 게시 후 version+immutable digest app+migrate에 대한 linux/amd64 OCI manifest compressed `layers[].size`, shared layer digest, attestation/index/config 배제 | **정식 릴리스 이후 NOT RUN** |

- 이전 [CI 40154979531](https://github.com/planner77/layoutManager/actions/runs/40154979531)의 별도 `better-sqlite3` COPY `12.5 MB는 과거 local 비압축 후보이며 #67 HEAD 절감 실측치로 단정하지 않는다. #28 pre-standalone 2.05 GB와 #66 migrator 1.34 GB를 baseline으로 재사용 금지. 기존 schema/API/Prisma CLI/tsx/migrator/Compose pair는 그대로.
- 단일 native 경로의 **실제 빌드 통과**와 TAR 최종 동일성/크기 계측, Docker/Browser/Legacy CI 성공을 모두 확인해야 PR 후속 병합 검토 가능. `CI 시작`과 `PASS`는 별도 기록. 파일별 gzip/이미지 gzip TAR 크기를 OCI compressed layer라고 표기 금지. [Issue67](Issue67.md), [ADR-045](Decisions.md), [TestReport](TestReport.md).


## PR #79 실패 및 P2 재발 방지 계획 (2026-10-25)

아래 E2 표의 CODED / NOT RUN 및 작성 / NOT RUN은 최초 작성 시점 상태를 보존한 기록이다. 현재 실행 결과는 [수정 HEAD 로컬 QA](#issue-52-재검증-결과--수정-head-로컬-qa-2026-10-25)와 [TestReport](TestReport.md)를 따른다.

| TC | 범위 | 검증 내용 | 상태 |
| --- | --- | --- | --- |
| TC-E2-UNIT-006 | E2-AC1 | WCS (1e9,1e9) 원점에서 먼 1×1 Polygon이 false degenerate로 거부되지 않음 | CODED / NOT RUN |
| TC-E2-UNIT-007 | E2-AC1/3 | Delete 후 60k+60k 정점·100개 경계 새 append 시 복구 Undo 한도 초과 방지, 중복 ID 거부 | CODED / NOT RUN |
| TC-E2-UNIT-008 | E2-AC2/3 | stage A 후 현재 B 또는 혼합 SOURCE 선택은 전체 commit 거부, 동일 선택만 1회 확정 | CODED / NOT RUN |
| TC-E2-E2E-001 | CI TS2339 | `HTMLInputElement` 키보드 이벤트 타입 고정 및 기존 native Ctrl+Z 검증 | CODE FIX / NOT RUN |

첫 Run `40168296155`: Typecheck 실패, 뒤 단계 SKIPPED, 독립 Docker SUCCESS; 최신 HEAD에서 전체 PR CI 필요.

## Issue #52 재검증 결과 — 수정 HEAD 로컬 QA (2026-10-25)

- 실제 원인은 `generated-document.test.ts`의 `result()` helper가 geometry 참조를 공유하여 deep-copy mutation이 후속 fixture를 오염시킨 것이었다. 호출별 `structuredClone`과 fresh fixture `[0,0]` assertion으로 수정; 닫힘 검사/제품 validator는 그대로 유지. 사전 계획의 fixture closure 가설은 가설로 보존한다.
- `TC-E2-UNIT-001~008` 포함 전체 Vitest **202/202 PASS**; Typecheck PASS; Lint PASS(오류 0, 기존 ARIA warning 1); GHCR pair parser 3/3 PASS; outline benchmark PASS; production build PASS; Chromium E2E **65/65 PASS**; Legacy migration **1/1 PASS**. [TestReport](TestReport.md)에서 환경/실행 역할과 한계를 확인한다.
- Docker 로컬 **NOT RUN**(test-only 수정); 기존 다른 실행 HEAD의 Docker 성공은 최신 HEAD 실증으로 계산하지 않는다. 실 CAD/GPU/운영 수용도 NOT RUN. PR CI 성공 전에는 이 로컬 결과만으로 CI/게시/병합 완료를 주장하지 않는다.


## Issue #52 / E2 v0.38.0 — Command·History·Keyboard·Scene 수용 계획 (2026-10-25)

| Test Case | AC | 검증 내용 | 현재 |
| --- | --- | --- | --- |
| TC-E2-UNIT-001 | E2-AC1/5 | 생성 2개 Polygon+MultiPolygon/Hole, Translate/Rotate 2회→Undo2→Redo2: UUID·순서·기준 Geometry·변환·provenance 왕복; input Geometry deep-copy/freeze | 작성 / NOT RUN |
| TC-E2-UNIT-002 | E2-AC2 | SOURCE/혼합, 다른 Version, duplicate/ref spoof, missing/hidden ID, NaN/Infinity·과도 좌표·잘못된 Pivot·중복 Delete에서 전체 무변경/History 0; 다중 Delete 순서 복원 | 작성 / NOT RUN |
| TC-E2-UNIT-003 | E2-AC3/4 | stage/ESC·cancel은 0 history, 1 commit=1 history, visibility는 history 제외, redo 무효화, 100 entry trim, dispose/clear 리소스 정리 | 작성 / NOT RUN |
| TC-E2-UNIT-004 | E2-AC3 | Ctrl/⌘+Z, Shift+Z, Ctrl+Y 및 input/textarea/select/contenteditable/alt/defaultPrevented native 이벤트 비침범 | 작성 / NOT RUN |
| TC-E2-UNIT-005 | E2-AC4/5 | ViewerManager 명령·History·취소/Dispose 위임, 미지원 Viewer는 fail-closed | 작성 / NOT RUN |
| TC-E2-E2E-001 | E2-AC3/4 | 유효 group90 합성 DXF 생성 외곽선과 tree, 버튼 disabled/no edit history, 원본 input Ctrl+Z native 유지, renderer reload/History 폐기 | 작성 / NOT RUN |
| TC-E2-E2E-002 | E2-AC4/5 | dxf-viewer 비지원 상태에서 생성 history UI 없음 | 작성 / NOT RUN |

**회귀 게이트:** TC-E1-UNIT-001~004/E2E-001~003, TC-U6/#43 Tree, #31 Precise Worker+v1 JSON, #40 OFF/ON, #42 typed v2, #17/#25/#26/#38/#39, TypeScript/ESLint/Vitest/Build/Playwright/Docker/Legacy migration. Scene/Worker/GPU 반복 실측 및 실 DXF 데이터는 PR CI 합성 시험과 분리. 현 세션 로컬 실행은 NOT RUN, PR CI 실행 결과 확인 전 PASS 금지. `#31 P4` 서버 인증 정책 Gate 불변. [Issue52](Issue52.md).


## Issue #66 / PR #78 — 첫 PR CI 차단 원인 및 수정 TC (2026-10-25)

| TC | 최초 Run 40167191799 | 교정 및 재검증 기대 |
| --- | --- | --- |
| TC-IMAGE-003 | 기존 `node scripts/run.mjs deploy` 명령 문자열 기대 때문에 **FAIL** | Dockerfile을 migrator/웹 별도 stage로 범위 구분; migrator-dependencies offline prune, 최소 node_modules copy, UID 10001/tsx deploy command, 웹 server.js, Compose service completed 의존 모두 확인. 고정 예전 CMD 기대 제거하고 실제 entrypoint contract 검증 |
| TC-IMG66-010 (신규) | 없음 / **NOT RUN** | `deploy.ts` Prisma `migrate deploy` spawn → 종료 대기 후 `tsx backfill-delete-passwords.ts` 실행, 서버 기동 불포함. Unit 추가 |
| TC-IMG66-001,003,004,006,007,008 | Docker Job 121090554257 **SUCCESS** | 해당 HEAD의 이미지 baseline **1,336,572,597→578,862,325 bytes(56.69%)**, gzip proxy **462,720,650→212,574,989 bytes**, native/UID, 신규·멱등 migrate, 오류 fail-closed 검증. 신규 HEAD에서 재실행 필요 |
| TC-IMG66-002,005,009 | 실제 OCI manifest / Legacy E2E / GHCR release 미완 | 다음 PR CI Node parser·Legacy/E2E 검증; 실제 GHCR OCI 사이즈는 Main publish 이후. 운영 DB/CAD 백업복원 별도 |

- 테스트 기대값 변경은 **작동하는 migrator의 진입점 전환을 반영**하는 것이며 assertion 약화/skip이 아니다. 1차 CI에서 TypeScript·Lint PASS, Docker PASS, Unit 187 PASS/1 FAIL, OCI parser·DXF Benchmark·Production Build·E2E·Legacy SKIPPED를 정확히 구분. [FailureLedger](FailureLedger.md).

## Issue #66 — Migrator 독립 최소 런타임 및 OCI 계측 (v0.37.1)

| TC | Acceptance | 자동 검증 기준 | 상태 |
| --- | --- | --- | --- |
| TC-IMG66-001 | 동시 baseline/후속 측정 | PR base Dockerfile과 새 migrator를 같은 소스·Node 22.14.0·linux/amd64로 빌드. inspect Size, history, du, top modules, gzip proxy 및 절감률(30% soft)을 Docker Job Summary에 기록 | Code / NOT RUN |
| TC-IMG66-002 | GHCR OCI 전송량 | Node parser: amd64 descriptor 1개, attestation 제외, 계층 크기·두 이미지 shared digest dedup; 릴리스의 실제 `:<version>`/`:<version>-migrate` manifest 계측 | Unit 코드 / NOT RUN; 실제 publish 미실행 |
| TC-IMG66-003 | 파일/패키지 봉인 | Prisma CLI+tsx+generated/Prisma config, better-sqlite3 native load, React/Next/Playwright/Vitest/ESLint/CAD 관련 모듈·tests/public 제외; npm stage 검증 및 컨테이너 확인 | Code / NOT RUN |
| TC-IMG66-004 | 최초 설치/멱등 | Compose 신규 DB migration + 백필 exit0 → 앱 health 200/정적 WASM·font, 재시작 migration 재실행 성공 | 기존 PR Docker smoke 확장 / NOT RUN |
| TC-IMG66-005 | 구 스키마 이행·보존 | 기존 Legacy migration E2E(보호 데이터/Current/hash/Version 비교), QA backup/restore 실증은 별도 운영 절차 | CI/E2E NOT RUN, 현장 NOT RUN |
| TC-IMG66-006 | read-only DB | `DATABASE_URL=file:/proc/cad.sqlite`로 migrator nonzero 확인, 앱 의존 완료 조건 유지 | 기존 Docker step / NOT RUN |
| TC-IMG66-007 | invalid SQL | 일회성 CI bind mount에 불량 migration 추가, nonroot migrator 실패; 운영 volume 사용 없음 | 신규 Docker step / NOT RUN |
| TC-IMG66-008 | UID/CA/S3 Secret | runtime Debian glibc/OpenSSL/CA, UID 10001, /data 권한, migrate env에 S3 Secret 부재; SQLite native load | 정적+Docker / NOT RUN |
| TC-IMG66-009 | release pair | Tagless/digest Compose resolution, build app+migrate candidate → digest 검증 → version/latest paired 승격, 게시 후 OCI 측정; 임의 개별 태그 이동 금지 | PR 정적 검증/릴리스 NOT RUN |

- PR CI 흐름에서 `verify`는 Typecheck/Lint/Vitest/Build/E2E/Legacy를, 독립 `docker-runtime`은 실제 migrator/native/Compose/실패/측정 경로를 수행한다. 로컬 Docker/소스 설치 시험은 현재 환경에서 미실행. **PR CI 시작과 성공을 구분**하며 Main/GHCR의 공개 version OCI 크기는 PR CI로 대체할 수 없다.
- 노드만 사용하는 OCI 파서 회귀는 `node --test src/scripts/measure-ghcr-pair.check.mjs`로 검증(실제 registry 연결은 Main publish). [Issue66](Issue66.md), [TestReport](TestReport.md), [Operation](Operation.md).
## Issue #51 / PR #77 — 최초 Unit 차단 및 작은 좌표 교차 회귀 계획 (2026-10-25)

- **TC-U6-UNIT-003 (기존):** 단일 `focusSavedOutline('local-1')` 호출은 Adapter의 `selectSavedOutline('local-1')` **인수 1개** 계약 유지. 최초 Run 40164835838에서 인수 false 추가로 FAIL; 수정 HEAD 재실행 후 판정.
- **TC-E1-UNIT-003 (추가):** Ctrl/⌘ `focusSavedOutline('local-1',true)`일 때만 Adapter `('local-1',true)` 및 WCS focus를 유지. 첫 Run에서 실행되지 않은 추가 assertion, 새 CI 전 NOT VERIFIED.
- **TC-E1-UNIT-004 (추가):** 0.001 WCS 정사각형에 `[-0.001,0.0004,0.002,0.0006]` 가로창이 교차=true, 내부창 true, 떨어진 근접 평행·인접 창=false, 점 히트 근접성 기준. 고정 determinant product 임계값 재발 방지. [P2 Review 4369760096](https://github.com/planner77/layoutManager/pull/77#discussion_r4369760096). 새 CI 전 NOT VERIFIED.
- 첫 Run에서 Unit 실패 후 Benchmark/Build/E2E/Legacy 전부 SKIPPED. 해당 단계가 실패했다고 표시하지 않으며 최신 HEAD PR CI에서 검증해야 한다.


## Issue #51 / E1 v0.37.0 — 통합 객체 선택 시험 계획 (2026-10-25)

| TC | AC | 검증 목적 | 작성/실행 상태 |
| --- | --- | --- | --- |
| TC-E1-UNIT-001 | AC1/2/4/5 | SOURCE/GENERATED 동일 Scope의 Ref·UUIDv4(getRandomValues HTTP fallback)·혼합/원본/중복/버전 위조 edit gate | 테스트 작성 / **NOT RUN** |
| TC-E1-UNIT-002 | AC3 | Polygon/Hole/Stroke/MultiPolygon·퇴화/NaN·Window 완전 포함/교차 정합성 | 테스트 작성 / **NOT RUN** |
| TC-E1-E2E-001 | AC1/2/3 | 유효 90=4 합성 DXF, SOURCE 1+GENERATED 2 영역 선택, readonly gate, Tree Ctrl/⌘ 다중 선택·highlight·v1 JSON 로컬 ID/원본 재요청 없음 | 테스트 작성 / **NOT RUN** |
| TC-E1-E2E-002 | AC3/4 | Source Layer/Generated hide 개별 선택 해제, 우→좌 영역, ESC, Reload 폐기 | 테스트 작성 / **NOT RUN** |
| TC-E1-E2E-003 | AC3/4 | 미지원 DXF Renderer 비활성 및 원본 작업 격리 | 테스트 작성 / **NOT RUN** |
| #31/#40/#42/#43 + Build/Docker | 회귀 | #31 Source selection/Worker, #40 생성 ON/OFF, JSON v1/2, Tree, UI, Legacy migration 등 PR CI gate | **NOT RUN** |

실제 다중 CAD/성능/GPU/OS·브라우저 수용은 현장 실증 별도. 로컬 실행 불가 시 PASS로 기록하지 않으며 Actions run 성공 전 수용 승인 금지. 상세 [Issue51](Issue51.md).


## Issue #74 — GHCR v0.36.1 패치 게시 검증 (2026-10-25)

| ID | 조건 | 기대 | 현재 |
| --- | --- | --- | --- |
| TC-CI-74-RELEASE-001 | package 및 lockfile 루트 버전 | 0.36.1 동기, dependencies 동일 | 정적 검증 |
| TC-CI-74-RELEASE-002 | Main `before..sha`에 `src/package.json` 변경 포함 | release-scope `publish=true` 후 GHCR Job 진입 | Main 미실행 |
| TC-CI-74-RELEASE-003 | `v0.36.1` 태그 및 GHCR app+migrate digest | 신규 태그와 이미지 쌍 검증·게시, 기존 `v0.36.0` 변경 없음 | 실제 게시 미확인 |
| TC-CI-74-RELEASE-004 | 새 PR HEAD | Verify+Docker CI SUCCESS 후 Squash merge, review 0, conflict 0 | 신규 CI 필요 |
| TC-CI-74-RELEASE-005 | Main push commit 단일행 | `MAIN CI | #74 | 짧은 설명` 표시 | Main 미실행 |

- 기존 [PR CI 40163919324](https://github.com/planner77/layoutManager/actions/runs/40163919324) 성공은 **버전 변경 이전 HEAD**에만 적용. Repo admin Squash 기본값은 #76에서 추적. GHCR 게시 경로는 기존 release-scope를 우회하지 않고 version bump로 정식 유도.

## Issue #74 — Main CI 실행명 multiline squash 회귀 방지 (2026-10-25)

| Test ID | 입력 | 기대 실행명 | 검증 상태 |
| --- | --- | --- | --- |
| TC-CI-NAME-007 | main 단일행 `#74 \| 실행명 회귀 방지` | `MAIN CI \| #74 \| 실행명 회귀 방지` | 정적 규칙 확인, 실제 Main 미실행 |
| TC-CI-NAME-008 | main 단일행 `NO-ISSUE \| 정리` | `MAIN CI \| NO-ISSUE \| 정리` | 정적 규칙 확인, 실제 Main 미실행 |
| TC-CI-NAME-009 | main `#42 \| 요약\\n\\nRefs #42 ...` (squash body 존재) | `MAIN CI \| SUBJECT-ONLY-REQUIRED \| run N` (긴 본문 미노출, Issue 미추정) | 정적 규칙 확인, 실제 Main 미실행 |
| TC-CI-NAME-010 | tag `v0.37.0` | `RELEASE \| NO-ISSUE \| v0.37.0 GHCR 이미지 게시` | 기존 식 유지, 실제 Tag 미실행 |
| TC-CI-NAME-011 | Repository squash 기본값 점검, API squash 병합 | `PR_TITLE / BLANK`(관리자 조치), `commit_title` 지정+`commit_message=""` | **Admin 설정 미적용**, 실제 merge 미실행 |

- Workflow `on:` 이하 본문은 바꾸지 않고 `run-name`과 설명 주석만 변경한다. #68 GHCR 게시 제외(Job scope), concurrency/permissions, PR CI workflow는 불변이다.
- 본 변경 PR CI 성공이 Main run-name의 실제 event 평가를 검증하지 않는다. 정상/폴백 main push와 tag는 실제 해당 이벤트의 Run 제목을 관찰해야 완료 판정한다. [Issue74](Issue74.md).

## Issue #43 / PR #72 P2 키보드 가시성 회귀 (2026-10-25)

- **TC-U6-E2E-001 확장:** 폭 320px·높이 700px(도크 최대 20dvh)에서 트리 첫 그룹에 focus → `End` 이동 후 마지막 항목이 `role=tree` 스크롤 영역의 사각형에 완전히 들어오는지 확인한다. `Home`은 첫 그룹에 되돌아오고 `window.scrollY`는 불변. Canvas DOM 유지·Scroll 허용 범위를 tree 내부로만 제한.
- P2 리뷰 [4369618943](https://github.com/planner77/layoutManager/pull/72#discussion_r4369618943)의 지적은 최초 CI `40161078593` 성공 HEAD `5cd223cc2837fc5772154fd67138680263f159e4`의 미검출 사용성 결함이다. 후속 수정 HEAD 결과는 CI success 확인 전 NOT VERIFIED.


## Issue #43 / U6 v0.36.0 — 트리/Overlay 시험 계획 (2026-10-25)

| TC | 수용 | 시나리오 및 기준 | 상태 |
| --- | --- | --- | --- |
| TC-U6-UNIT-001 | U6-01 | 타입 2개(합성 catalogue) + 여러 instance + legacy, ID 기준 그룹/리네임/빈 노드·비활성 snapshot, Group 수량·Visibility | 코드 작성 / NOT RUN |
| TC-U6-UNIT-002 | U6-02 | Polygon/MultiPolygon/hole·분리 섬 전체 WCS envelope, 퇴화/비유한/한도 초과 거부 | 코드 작성 / NOT RUN |
| TC-U6-UNIT-003 | U6-02/03 | Manager focus/visibility/delete delegation, CAD Layer 미호출, dispose 이후 fail-closed | 코드 작성 / NOT RUN |
| TC-U6-E2E-001 | U6-01~05 | 90=4 유효한 합성 DXF, 실제 CONVEX/PRECISE worker, legacy tree 즉시 갱신, 개별·그룹 숨김, 레이어 독립, 선택·ARIA keyboard, OFF+v1 JSON, 320px 및 메뉴 포커스, content 단일 요청 | 코드 작성 / NOT RUN |
| TC-U6-E2E-002 | U6-04/05 | dxf-viewer 비활성, three 전환, Reload로 임시 폐기, 다른 Version 데이터 누수 없음 | 코드 작성 / NOT RUN |
| 실제 관리자 타입/영속 재접속 | U6-01/06 | Verified server catalogue 2개·scope/401/403/DB CAS·audit·server owned Source SHA/Version | BLOCKED #65/#31 P4 |

기존 #17/#25/#31/#38/#39/#40/#41/#42/Legacy migration, ESLint/Typecheck/Build, Docker runtime 회귀를 PR CI에서 수행. 로컬 시험 NOT RUN, PR CI 결과 전 PASS 기재 금지.


## Issue #68 — GitHub Actions Run 이름 정적/실행 검증 계획 (2026-10-25)

- `TC-CI-NAME-001`: 표준 PR 제목 `#68 | Actions 실행명 정리` → `PR CI | #68 | Actions 실행명 정리`, PR 번호를 Issue로 사용하지 않음.
- `TC-CI-NAME-002`: `NO-ISSUE | 문서 정리` / 비표준 `docs: update` 입력은 각각 `NO-ISSUE` / `ISSUE-UNKNOWN`으로 명시. 제목 수정을 위해 `pull_request.edited` 이벤트를 새로 추가하지 않음.
- `TC-CI-NAME-003`: 수동 실행에서 Issue 참조·간략 설명 폼 입력/기본값 확인(기본 브랜치 반영 이후 가능).
- `TC-CI-NAME-004`: main squash `#68 | ...` / `NO-ISSUE | ...` / legacy 비정형은 `MAIN CI | ...`, tag `vX.Y.Z`는 `RELEASE | ...`로 구분. 버전/이미지 게시 성공과 실행명 구별.
- `TC-CI-NAME-005`: 기존 트리거·permissions/concurrency/기존 빌드/배포 step의 코드 diff 비교. 신규 `release-scope`/게시 `if`는 메타데이터 변경으로 GHCR가 실행되지 않는지 별도 시험.
- `TC-CI-SCOPE-001`: PR #69 파일 전부 `.md` 또는 `.github/workflows/*.yml|yaml` → main `release-scope` PASS, `build-and-push` SKIPPED, GHCR 신규 태그/푸시 없음.
- `TC-CI-SCOPE-002`: `src/`/Dockerfile/Compose 기타 실행 코드 1개라도 변경 → 원래 GHCR 게시 여부 판정 Job 진입(버전 이미지 중복 확인 등은 유지).
- `TC-CI-SCOPE-003`: `v*.*.*` Tag push → scope `publish=true`, 기존 GHCR 게시 단계 실행. baseline missing 또는 비교 실패한 main push는 오류 차단(임의 게시 금지).
- **상태:** 변경 작성; 실제 Actions run에 표시되는 값은 PR 생성 뒤 확인. Main/tag/manual 검증은 실행 전이며 PASS로 기록하지 않는다. 세부 입력/기대/제약 [Issue68](Issue68.md).


## PR #70 E2E 회귀 — Canvas 스크롤 후 2회 영역 선택 (2026-10-25)

- **TC-OUT-E2E-001 보강:** 비전체화면 일반 레이아웃의 `ViewerAppShell`/U5 확장 도크 상태에서 첫 CONVEX 선택·다운로드, PRECISE preview·`선택 해제`, **두 번째 실제 영역 드래그**가 계속 정상이어야 한다. 마우스 동작 전 Canvas 전체가 Viewport 안에 있도록 Playwright `scrollIntoViewIfNeeded` + `toBeInViewport({ratio:1})`를 검사한다. 선택된 Entity 1개를 실제로 검증하고, 곧바로 PRECISE Worker·기하·JSON 출력까지 검증한다.
- 최초 실패 [Run 40157734271](https://github.com/planner77/layoutManager/actions/runs/40157734271) / Artifact 12585362916: Canvas 화면 밖 `y=-63`, 두 번째 `mouseDown y=-58`, `선택 0개` 경과. Source/Renderer/Worker 수정이 아니라 **E2E 제어 좌표/스크롤 준비 문제**. 재CI 성공 전 regression PASS 표기 금지.
- 같은 `TC-OUT-E2E-001`을 유지하며 시험을 skip/삭제하거나 timeout만 늘리지 않는다. 세부 원장 [FailureLedger](FailureLedger.md).


## Issue #42 / U5 v0.35.0 — 타입 지정 외곽선 로컬 계약·게이트 (2026-10-25)

| AC / TC | 검증 항목 | 코드 / 상태 |
| --- | --- | --- |
| U5-01/03; TC-U5-UNIT-001 | 같은 CONVEX에 서로 다른 업무 타입, 같은 타입의 CONVEX/PRECISE, 기본 이름, type 변경 후 kind/geometry/Handle 불변 | `outline-assignment.test.ts`; TEST NOT RUN |
| U5-02; TC-U5-UNIT-002 | 미지정/미존재/비활성/다른 Scope·Version·SHA/null-lab 타입 차단, name NFC/기본값/제어 문자/길이/중복 정책 | 동일 Unit; TEST NOT RUN |
| U5-04; TC-U5-UNIT-003 | v1 JSON 파싱·출력 그대로, v2 typed/mixed 메타데이터, null legacy, 유효하지 않은 UUID/필드/Version 거부 | 동일 Unit 및 기존 `outline-draft.test.ts`; TEST NOT RUN |
| U5-02/05; TC-U5-E2E-GATE-001 | 실제 type server API 없음 404, 사용자 Viewer U5 selector/confirm disabled·안내, U4 Admin 메뉴 disabled | `issue42-outline-assignment-gate.spec.ts`; TEST NOT RUN |
| U5-01~05 운영 수용 | verified session/Scope catalogue, 401/403·type active 변경 경쟁, 원본 DXF 재파싱·Geometry tamper·409·Audit | BLOCKED #65/#31 P4; 서버 인증/DB 미구현 |

기존 #31/#40/#41/Renderer/Version/Layer/Worker/기존 v1 JSON E2E 및 legacy DB migration, TypeScript/ESLint/Vitest/production Build, DXF synthetic benchmark/Docker runtime은 PR CI 필수 회귀. 타입 데이터 공급 후 typed end-to-end는 별도 추가 필요. [Issue42](Issue42.md). **코드 작성 ≠ 실행 성공.**


## Issue #41 / PR #64 E2E 및 HTTP 비보안 컨텍스트 회귀 보완 (2026-10-25)

| TC | 검증 의도 | 관측/계획 | 
| --- | --- | --- |
| `TC-U4-E2E-PREVIEW-001` | 중복 타입 경고는 Next.js `__next-route-announcer__` 외 **prototype 내부** `role=alert` 만 검사하며 이후 수정/비활성/복구/refresh까지 검증 | [Run 40153913566](https://github.com/planner77/layoutManager/actions/runs/40153913566) 기존 Locator **FAIL**, 수정 HEAD 재CI 결과 미검증 |
| `TC-U4-UNIT-005` | secure context의 native `randomUUID` 우선, getRandomValues 중복 호출 방지 | 신규 작성/재CI NOT VERIFIED |
| `TC-U4-UNIT-006` | `randomUUID` 없음→CSPRNG `getRandomValues`로 RFC UUIDv4 format·version/variant, 암호학적 난수 API 전체 부재 시 fail-closed | 신규 작성/재CI NOT VERIFIED |
| `TC-U4-E2E-HTTP-003` | `page.addInitScript`로 `crypto.randomUUID` 제거(기존 TC-ISSUE14-001과 동일) 후 메모리 시안 생성 정상·API 저장 없음·reload 삭제 | 신규 작성/재CI NOT VERIFIED |
| 기존 회귀 | U4 API GET/POST/PATCH 404, #38 disabled 관리자 메뉴, #40 outline worker·#39 layer·#25 immersive, Legacy migration, Docker | 최초 Run에서 E2E 총 55 PASS/1 FAIL 및 Legacy SKIPPED, 수정 HEAD는 재검증 필요 |

- 일반 `http://<server IP>:3000`에서 `randomUUID`는 없을 수 있으나 `getRandomValues`는 사용할 수 있다. 테스트의 method 제거는 **비보안 컨텍스트의 API 가용성을 모의**하며 실제 외부 HTTP 접속/현장 네트워크·권한 테스트 통과를 주장하지 않는다. 실서버 타입 저장/인증/RBAC/DB scope는 차단 유지. [FailureLedger](FailureLedger.md)·[Issue41](Issue41.md).


## Issue #41 / U4 v0.34.0 — 비영속 타입 시안과 Fail-Closed 테스트 (2026-10-25)

| TC | 범위 | AC/상태 |
| --- | --- | --- |
| TC-U4-UNIT-001 | NFC/trim, 대소문자 무시 중복, 비활성명 예약, scopeKey 미결정 | AC-U4-03 **부분** |
| TC-U4-UNIT-002 | 공백·제어/방향 문자·길이·정수·UUID 검증 | AC-U4-03 **부분** |
| TC-U4-UNIT-003 | 이름변경/불변 ID·createdAt/비활성·복구/Revision stale 충돌 | AC-U4-03/04 **부분** |
| TC-U4-UNIT-004 | 이름변경 중복 거부, 불변 명령, 안정적 정렬 | AC-U4-03 **부분** |
| TC-U4-E2E-PREVIEW-001 | `/lab/outline-types` 추가·중복·수정·비활성·복구, no API requests, reload 후 0건 | 비영속 UX만 검증 |
| TC-U4-E2E-GATE-002 | 실제 GET/POST/PATCH `/api/outline-types` = 404, spoofed headers/deletePassword 우회 불가(미구현 API) | AC-U4-05 **코드 경계** |
| 기존 회귀 | #38 관리 메뉴 disabled, #40 외곽선 선택/Worker, #39 레이어, #31 P4 전용 validator, #25 immersive | Viewer 호환 |
| **승인 후 신규 필요** | 인증된 Admin 세션 영속 CRUD, non-Admin 401/403, scope 분리/복구, DB Unique/FK CAS 동시 업데이트 409, 감사 기록, Migration/Restore E2E | AC-U4-01~04 **BLOCKED** |

- 로컬 npm ci/typecheck/lint/unit/build/Playwright 결과: **NOT RUN**. PR CI도 시작 즉시 성공 처리하지 않으며, 실 CAD·GPU·RBAC·DB 영속 수용은 별개.
- E2E의 API 404는 **인가 401/403를 검증한 것이 아님**. 인증/Scope 결정 전 실제 Route를 실험용으로 만들지 않는다. [Issue41](Issue41.md).


## Issue #40 / U3 v0.33.0 — 외곽선 도구 ON/OFF (2026-10-25)

| TC | 자동/수동 범위 | AC |
| --- | --- | --- |
| `TC-U3-UNIT-001` | reducer 기본 OFF, 10회 ON/OFF 반복 시 독립 레이어/트리 상태 및 reset | AC-U3-01/02/04 |
| `TC-U3-UNIT-002` | 정책 함수: DXF+three+ready+SHA 64hex+mapped >0만 허용, DWG/다른 Viewer/loading/error/0 index/invalid SHA 비활성·사유 | AC-U3-05 |
| `TC-U3-UNIT-003` | 계산 revision·enabled·AbortError에서 이전 Worker 오류 무효화, 현재 세션 오류만 표시 | AC-U3-02 |
| `TC-U3-E2E-001` | 합성 DXF/Polygon: 메뉴 Enter ON→영역선택→PRECISE Worker→임시 확정→새 CONVEX Preview→OFF(비확정 취소·Pan)→확정 Overlay/JSON Export 보존→ON 전환 후 선택 0/Preview 없음/동일 Canvas·단일 원본 GET | AC-U3-01/02/03 |
| `TC-U3-E2E-002` | 3회 ON/OFF, Layer hidden 선택 차단·기존 선택 제거, 재표시, 선택/검색/native·CSS 중 ESC 1회 한 계층 | AC-U3-01/02/04 |
| `TC-U3-E2E-003` | dxf-viewer disabled/사유, three-dxf-viewer ON 후 reload/Renderer 강제 OFF, 빈 도면 메뉴 disabled | AC-U3-04/05 |
| **기존 회귀** | `TC-OUT-E2E-001` #31 활성 메뉴 추가, private `TC-OUT-REAL-BROWSER` 메뉴 재사용, `TC-U1-E2E-001`의 미안정 Handle fixture disabled 정책, #25/#17/#26/#39 + build/test/legacy migration/Docker | 전체 |

- 합성 테스트는 **선택/Worker UI 동작** 검증이며 실 DXF Source↔Renderer 정확도·GPU/메모리/실 native Fullscreen 실증이 아니다. 사내 승인 DXF는 별도 opt-in 절차로 확인한다.
- **실행 상태:** 구현 시 작성된 TC는 PASS가 아니다. PR CI 완료 결과 및 실험 로그 확인 전 **NOT RUN / NOT VERIFIED**. 실패·취소는 실제 Run ID·Job·로그와 함께 `out/FailureLedger.md`에 보존.


## PR #48 CI #40149077671 후속 예방 회귀 (2026-10-25)

- TC-U3-E2E-001: 상단 버튼에 포커스하고 **Enter ON → Space OFF → Space ON**을 반복하여 `aria-pressed`와 실제 도구 도크가 동기화됨을 검증. 이벤트는 `SelectionController`의 capture를 통과하더라도 버튼의 native Space click을 허용해야 한다.
- TC-U3-E2E-002: 메뉴 포커스를 해제한 캔버스에서는 **Space+drag**가 선택 객체를 만들지 않으며 Pan 모드로 임시 전환/복귀. `fitToView` 이후 정상 영역 선택·레이어 hide·ESC 선택/검색/전체 화면 회귀를 계속 검증.
- CI 차단 방지: `npm run lint`의 `react-hooks/refs` 및 `react-hooks/exhaustive-deps` 검증을 Unit/Build/E2E 선행 게이트로 유지. [Run 40149077671](https://github.com/planner77/layoutManager/actions/runs/40149077671)에서 후속 시험은 실행되지 않았으므로 **SKIPPED**, 수정 HEAD 테스트는 **NOT VERIFIED**.

## Issue #40 / PR #48 — CI Run #40150085136 E2E 교정 항목 (2026-10-25)

- **`TC-OUT-E2E-001` / AC-U3-01/04:** 기존 #31 실 Polygon Union/JSON Export/ESC 경로 유지. 명시적 Reload 직후 도면 표시 완료와 `viewer-menu-outline-tool[aria-pressed=false]`, `cad-outline-tools` 미존재(기본 OFF) → ON 클릭 후 `outline-selection-count`의 `선택 0개`를 확인한다. 테스트가 OFF 화면에서 존재하지 않는 선택 패널을 찾지 않도록 한다.
- **`TC-U3-E2E-003` / AC-U3-04/05:** 두 Renderer 전환·리로드 강제 OFF 테스트의 DXF `LWPOLYLINE`에는 group `90=4`와 `10/20` 좌표 4쌍을 포함한다. `dxf-viewer` 실제 처리 완료와 `three-dxf-viewer`의 매핑/선택 가능 상태를 모두 검증하며, 오류가 나면 건너뛰거나 Renderer별 다른 시험 문서로 대체하지 않는다.
- 실제 실패의 trace에서 `n must be greater than 0 vertices`를 확인했고, [Autodesk LWPOLYLINE DXF Reference](https://help.autodesk.com/cloudhelp/2020/ENU/AutoCAD-DXF/files/GUID-748FC305-F3F2-4F74-825A-61F04D757A50.htm)의 `90: Number of vertices`에 맞춘다. [FailureLedger](FailureLedger.md), [Issue40](Issue40.md).
- **첫 Run 40150085136**의 E2E는 52 PASS/2 FAIL. Fixture 교정 HEAD의 새 CI에서 위 TC 및 전체 54+ E2E/Legacy migration 등을 재검증하기 전 성공 판정 금지. 실도면·GPU P0/P5는 별개.

## Issue #39 / U2 v0.32.0 — 레이어 메뉴·도크 독립 상태 (2026-10-25)

| TC | 자동/수동 시험 내용 | AC |
| --- | --- | --- |
| `TC-U2-UNIT-001` | 기존 `viewer-app-state.test.ts` 강화: close idempotent, compact panel 트리 fallback·reopen/default, layer visibility는 reducer 독립 | AC-U2-01/02 |
| `TC-U2-E2E-001` | two-layer DXF의 메뉴 aria 상태·controls host, 실제 캔버스에 반영된 checkbox 효과, 메뉴 반복 토글/패널 접기 Enter→메뉴 focus→Space 재개, Canvas ref/단일 Source GET, 확대, 모바일 320px, 일반 드롭다운 선택 유지·전체 화면 복귀 | AC-U2-01/02/03/04 |
| `TC-U2-E2E-002` | native `fullscreenchange` **모의 이벤트**에서 패널 상태 보존, reload/Renderer 변경시 초기 layer reset·지원 여부 반영 | AC-U2-01/03/04 (실제 native 수용은 별도) |
| `TC-U2-E2E-003` | drawable 0개 DXF의 UI disabled/도크 미노출, aria-controls 부재 | AC-U2-04 |
| `TC-U1-E2E-001/002`, `TC-ISSUE17-001`, `TC-LAYER001~003`, `TC-ISSUE25-001/002`, `TC-TEXT-E2E-001`, `TC-OUT-E2E-001` | #38 도킹, #17 선택/전체 선택·해제/일반 드롭다운, DXF/DWG 오류, CSS/native, 검색/선택·ESC 회귀 | AC-U2-02/04 |

- CI: `npm ci`, Prisma generate, typecheck/lint, Vitest, outline benchmark, build, Chromium E2E, legacy migration E2E, Docker-runtime. 작업 브랜치의 PR `pull_request.opened` 트리거로 시작. 실행 전 **NOT RUN**, CI 시작 이후 모니터링 없으면 **결과 미확인**으로 남긴다.
- 실제 native fullscreen 허가/거절·browser top-layer·screen-reader 포커스/Tab·실 CAD GPU/장시간·좁은 화면 터치 조작은 수동 추가 수용이며 모의 테스트로 대체하지 않는다. [Issue39](Issue39.md).

## Issue #45 / v0.31.0 — Current-only 목록 및 이력 관리 시험 계획 (2026-10-25)

| TC | 검증 방법 | AC |
| --- | --- | --- |
| TC-LIST-045-001 (Vitest) | Current 파라미터 누락/true/false에서 홈 전용 쿼리 정규화, 기존 검색/페이지·pageSize 유지, API `listQuery(current=false)` 호환/오류 검증 | AC1/AC3/AC5/AC8 |
| TC-LIST-045-002 (Vitest+DB) | Current 지정 없는 층과 신/구 비Current 제외, 재지정 시 서버 결과 즉시 변경 및 API history 유지 | AC4/AC6/AC8 |
| TC-LIST-045-003 (Playwright) | 홈 초기 0건·토글 부재, Current 최신 불일치, 레거시 URL, 필터·API 이력, 기준정보 5단계→Current 없는 층 상세, Current 지정·교체·삭제 후 홈 반영 | AC1~AC8 |
| TC-E2E-001, TC-LINK-001~003, TC-NAME-002/003, TC-ISSUE-001/LIST | 기존 업로드→Current 교체/Location의 이전 Version 직접 링크·Viewer·다운로드·이름/표시 | AC6/AC7/AC8 |
| TC-LIST-003/004/005/009, TC-DELETE-002/004, TC-MASTER-003/005/007 | 기존 API Current/non-Current 계약, 페이징, Current 교체·삭제, 마스터·기록 회귀 | AC5~AC8 |

- 검증 단계: `npm ci`, `db:generate`, `typecheck`, `lint`, `npm test`, `npm run build`, `npm run test:e2e`, `npm run test:master-migration`, 기존 Docker-runtime smoke. 사용자 요청에 따라 PR CI 트리거 후 모니터링 생략.
- 실행 결과는 이 계획의 통과 요건과 구분한다. 로컬/CI의 실행 근거가 확인되지 않은 동안 **NOT RUN / NOT VERIFIED**이며, 이력·데이터/API 손상 없음은 CI/실증으로 최종 확인한다.
- 상세 매핑: [Issue45](Issue45.md).


## Issue #38 / U1 v0.30.0 — 앱형 Viewer 회귀 시험 계획

| TC | 검증 대상 | 기대 결과 / 연계 AC |
| --- | --- | --- |
| `TC-U1-UNIT-001` | 순수 ViewerAppState reducer 기본값·레이어 열기/닫기·트리/도구 독립 전환·reset | AC-U1-03 / U2·U3·U6 상태 호스트 독립 |
| `TC-U1-E2E-001` | DXF `dxf-viewer`/`three-dxf-viewer` 직링크, 메뉴/기존 버튼, layer checkbox+panel toggle, 단일 GET·Canvas DOM, 모바일 320px backing, 검색/ESC, reload | AC-U1-01~05 |
| `TC-U1-E2E-002` | 손상된 DWG의 공통 메뉴·로딩/에러/재시도·원본/뒤로, DXF 전용 메뉴 disable | AC-U1-02/05; 정상 DWG 렌더링은 기존 `dwg-viewer.probe.ts` 별도 |
| `TC-ISSUE25-001/002` | CSS immersive/native 거절 및 in-shell loading, 링크/ESC/포커스/resize 회귀 | AC-U1-01/04 |
| `TC-ISSUE17-001`, `TC-OUT-E2E-001`, `TC-TEXT-E2E-001` | 레이어/외곽선/검색 및 한 계층 ESC·원본 요청/카메라 유지 | AC-U1-02/03/04 |

- PR CI 기준: `npm ci → db:generate → typecheck → lint → npm test → outline-benchmark → production build → chromium E2E → migration E2E`, 별도 docker-runtime job. 실제로 실행하지 않은 각 단계는 **NOT RUN**, CI 시작만으로 통과 아님.
- 수동/현장: 실제 DWG LINE, native browser top-layer, Chrome/Edge/GPU, 물류 CAD 큰 도면 성능, viewport 320px & 360px 키보드/포커스/Tab·resize·좌우 dock 동시 표시(#43 연결 후) 별도 검증. 증거 없는 항목 PASS 금지.
- `out/Issue38.md`에서 AC→코드→TC를 추적. 실패 발견 시 `out/FailureLedger.md`에 Run/Step/원인/보완/재실행을 축적.


## Issue #25 — v0.29.0 자동 CSS immersive 진입 (PR CI 전)

### PR #36 E2E 연계 변경 (Run 38974687861 기준)
- `TC-NAME-002/003`: toolbar 원본명 중복 없이 정확 표시, `viewer-toolbar` 안의 고유 원본명 locator.
- `TC-DESC-005`: `aria-label="도면 설명"` + literal multiline description을 Viewer가 처음 열릴 때 및 reload 후에 노출.
- `TC-FONT-002` (2 renderers): 기본 immersive 진입 확인, 명시적으로 normal 모드 전환한 다음 확대/Fit·한글 TEXT Canvas 검증.
- 구 Run에서는 40 PASS / 4 FAIL이며 새 HEAD는 검증 전이다.

| TC | 절차 및 완료 기준 | 실행 상태 |
| --- | --- | --- |
| TC-ISSUE25-001 DXF 2종 | 목록 → 공통 Version Viewer 자동 immersive, URL Renderer 선택, 원본·링크·재시도·툴바, Desktop/mobile 360×700/Canvas backing buffer, 신규 Browser Context/직접 URL/새로고침, native API reject/CSS 유지, ESC 일반 모드 복귀/재진입, 목록 복귀/뒤로 가기, 헤더 inert·스크롤 복구 | E2E 작성, NOT RUN |
| TC-ISSUE25-002 | Native fullscreen top-layer 상태에서 reload 원본 GET을 지연·Provider global overlay와 shell 자손 overlay를 함께 확인, 완료 시 제거·조작 비활성화/복구. `fullscreenchange` mock과 실제 native 브라우저 정책 분리 | E2E 작성, NOT RUN |
| TC-LINK-001..003 | 기존 URL/UUID/renderer/복사 및 fallback. 신규 direct context에서 자동 immersive/native=false | E2E 수정, NOT RUN |
| TC-ISSUE17-001, TC-LAYER001..003 | 전용 전체 화면 레이어 패널, 일반 LayerDropdown, 선택/비선택, Switch·Reload·모바일, view state/Canvas reuse | 기존 E2E 기본 진입 대응 수정, NOT RUN |
| TC-DXF/THREE-001, TC-SWITCH-001/002 | 확대/축소/맞춤/Pan, ESC/전체 화면 전환, Back·재진입, 전역 Loading/중복, WebGL cleanup | 기존 E2E 기본 진입 대응 수정, NOT RUN |
| TC-TEXT-E2E-001, TC-OUT-E2E-001 | DXF 검색·선택/외곽선 overlay, fullscreen CSS 및 일반 전환 | 기존 E2E 기본 진입 대응 수정, NOT RUN |
| TC-MET-001, TC-E2E-001 | 기존 일반 Viewer에서 측정 JSON·등록·전환 검증, default immersive에서 명시적 일반 모드 복귀 | 기존 E2E 수정, NOT RUN |
| TC-E2E-002/DWG-001/003 | DWG 기본 CSS immersive·libredwg-web 강제·성능/도면 재진입·오류/재시도/cleanup | 별도 DWG probe 회귀 수정, NOT RUN |
| TC-FOCUS-001 | 실제 데스크톱 Chrome/Edge, 모바일 크기에서 tab/ESC/native 거절·화면 낭독기 상태·주소창 동작 수동 점검 | 실기기 NOT RUN |

검증 명령(승인된 환경): `cd src && npm ci && npm run db:generate && npm run typecheck && npm run lint && npm test && npm run build && npm run test:e2e`. DWG는 `npm run prepare:dwg-samples && npm run test:dwg`의 전용 config 사용. PR CI가 동작하기 전까지 PASS 표시 금지. [Issue25](Issue25.md).



## Issue #31 v0.28.3 추가 시험 설계 — CI 대기

| ID | 확인 내용 | 증거 |
| --- | --- | --- |
| TC-OUT-ID-BLOCK-PARTIAL | BLOCK 미지원 child가 있으면 INSERT geometry 부분 계산이 있더라도 stable=false, 안전한 선택·영속 참조 제외 | Unit 신규 |
| TC-OUT-GEO-CURVE-CAP | 실제 반경에 필요한 샘플 수가 512 초과하면 0.02 WCS sagitta 정확도를 주장하지 않고 거부 | Unit 신규 |
| TC-OUT-CANON-001..004 | Source SHA/Version/Units/Handle/GeoJSON에 의한 canonical recompute; 변조·존재하지 않는 Entity 거부 | Unit 신규 |
| TC-OUT-PERF-100K | CI synthetic 1k/10k/100k Parse/SpatialIndex/Query/Convex CPU/heap 출력, 요청 수·파싱 수 동일 | `npm run test:outline-benchmark` PR CI |
| TC-OUT-REAL-001 | 폐쇄망 승인된 DXF 3종: Source↔Renderer, Insert/BLOCK/OCS/거리·Polygon 면적을 CAD 기준 값과 대조 | 실제 파일/수치 기준 미확보 |
| TC-OUT-REAL-002 | `npm run test:outline-acceptance` 5회 Browser Load, 화면 mapping/선택, p50/p95, JS heap, CPU/GPU 기록 | private env input 미확보 |
| TC-OUT-P4-001 | IdP/RBAC/Scope/세션/감사 정책 확정 후 Write API/CRUD/CAS/Version 삭제 및 인증 오류 | **Owner 승인 전 보류** |

**신규 PR CI 통과와 현장 실DXF 수용은 별개**. 미실행 항목을 PASS로 표기하지 않는다. [Issue31](Issue31.md).


## Issue #31 v0.28.2 — Production Worker / 실도면 후속 계획 (PR CI 전)

| TC | 시험 계약 | 신규 실행 결과 |
| --- | --- | --- |
| TC-OUT-EXPORT-001 | `polygon-clipping` default 객체의 실제 `union` 함수 호출, ESM 진입점 호환 | Unit 작성·미확인 |
| TC-OUT-EXPORT-002 | PRECISE 겹친 정사각형 면적 80 WCS² | Unit 작성·미확인 |
| TC-OUT-EXPORT-003 | ANSI 포함 Webpack import/export 오류가 빌드 exit 0이어도 fatal 판정 | Unit/Build 게이트 작성·미확인 |
| TC-OUT-E2E-001 확장 | Production Worker PRECISE 확정→JSON 파일의 SHA/Version/Handle/Polygon Ring/10,000 WCS² 실제 확인 | E2E 작성·미확인 |
| TC-OUT-PERF-002 | CI `npm run test:outline-benchmark -- --quick`에서 synthetic 1k 파서·인덱스·계산 | CI Step 작성·미확인 |
| TC-OUT-REAL-003 | 내부 승인된 실DXF 3종 Source-only `npm run audit:outline -- --file ...`: SHA/Entity 안정성/OCS·단위/CPU·메모리; 원본 불변 | 현장 원본 미제공·미실행 |
| TC-OUT-REAL-004 | 실제 1k/10k/100k 도면의 화면 1:N Renderer/Worker/GPU·클릭 p50/p95와 CAD 수치 기준값 교차 확인 | 미실행 |
| TC-OUT-P4-002 | Owner 권한 정책 승인 후 OIDC 또는 로컬 인증/RBAC/Version scope/서버 재계산/CRUD/revision 409/감사 | 정책 미승인, 구현 보류 |

미실행 TC를 PASS로 기록하지 않는다. 신규 PR CI가 성공하더라도 실설비 도면 수용·P4 완료와 구분한다.


## Issue #31 잔여 검증 — 0.28.1 (PR CI 전)

| TC | 방법/Acceptance | 상태 |
| --- | --- | --- |
| TC-OUT-MAP-001..003 | unique Handle/1:N Renderer World bounds 합산, 타입·레이어·좌표 mismatch 차단 | Unit 작성·미실행 |
| TC-OUT-SPATIAL-001..002 | 1,000개 selection bbox ↔ brute-force 동일, giant Entity Overflow 상한 | Unit 작성·미실행 |
| TC-OUT-DRAFT-001..004 | Version/SHA/불안정 ID/중복 참조/비유한 좌표/열린 ring/Algorithm 거부 | Unit 작성·미실행 |
| TC-OUT-E2E-001 확장 | 실제 브라우저에서 source-render mapping exclude=0, 기존 Selection/Preview/Fullscreen/JSON | E2E 작성·미실행 |
| TC-OUT-BENCH-001 | `npm run test:outline-benchmark`로 synthetic LINE 1k/10k/100k index/query/convex/heap delta JSON | 실행 수치 미확인 |
| TC-OUT-REAL-001 | 실제 DXF 소·중·대형 3종: WCS·BLOCK/INSERT·Layer/OCS·Hash·외곽선 면적 및 좌표 대조 | 현장 샘플 미제공/미실행 |
| TC-OUT-REAL-002 | 실도면 1k/10k/100k Pan/Zoom/FullScreen·Worker·GPU·browser heap/input p50/p95 반복 | 현장 샘플/측정 미실행 |
| TC-OUT-P4-001 | 정책 결정 시 401/403/CSRF/Version FK/SHA canonical reparse/CAS revision409·삭제 정합성 | Owner Auth Policy 결정 대기 |

측정한 조건·설비·Node/브라우저·CPU/RAM·도면 Entity 구성·Unit/Scale 및 실제 실행값 없이는 PASS 판정하지 않는다. synthetic benchmark는 기본 PR CI에 자동 추가하지 않는다. [Issue31](Issue31.md).



### Issue #26 / CI #55 — 기존 Workflow E2E 페이지네이션 비의존성

- TC-E2E-001: V1과 V2를 2026-09-08 business registeredAt으로 등록하더라도 목록에는 다른 E2E에서 생성한 최신 2026-10-16 항목이 25개 이상 있을 수 있다. 최초 '/ ' 목록의 page 1에 새로 등록된 과거 일자 Version이 있다는 전제를 제거한다.
- 등록 성공(HTTP 201 및 Vn 등록 완료) → 목록 이동 → 원본 파일명 release-vN.dxf로 UI 검색 → 현재 업로드 response.id 기반 version 행의 파일명과 ● Current 상태 확인. 전체 목록 페이지 분할 및 기존 Current 교체·검색·Viewer 검증은 유지한다.
- CI #55 (38878433970)는 browser E2E 40/41 PASS. TC-TEXT-E2E-001 양 renderer PASS, TC-E2E-001만 FAIL, Legacy migration skipped. 새 PR CI로 전체 E2E 및 legacy migration을 확인한다.


### Issue #26 — main(#31) 통합과 캐시 인덱스 로딩 종료 회귀

- TC-TEXT-E2E-001: dxf-viewer→three-dxf-viewer 및 역방향 전환 시 동일 메모리 CAD 원본/인덱스 재사용, "검색용 텍스트를 분석 중" 상태가 종료되고 "검색 결과 3개"가 표시되며 World focus가 가능해야 한다. 기존 #54의 두 렌더러 공통 실패를 재검증한다.
- TC-OUT/Issue31 기존 객체 선택·외곽선 E2E는 merge 이후에도 유지하며, SelectionController와 CadTextSearch가 공통 Viewer shell에서 서로 간섭하지 않아야 한다.
- 기존 main version 0.27.0에 DXF 검색 기능을 추가하므로 병합 후보 version 0.28.0. 전체 lint, unit, build, E2E, legacy migration과 Docker PR CI 결과는 새 run 이후 판정한다.



### Issue #26 / CI #52 — Fixture source and presence regression gate

- TC-TEXT-FIXTURE-001 (Unit): actual DXF fixture shared by Browser E2E must contain exactly 3 parsed TEXT hits and 1 parsed MTEXT hit. Its MTEXT has 41=240, 71=1, 72=1 and rendered/searchable string "검사 구역 45"; verify three copies of "abc 123" separately.
- The Browser TC-TEXT-E2E-001 must import the SAME fixture generator, not maintain a duplicate DXF literal or entity creation hidden after a single-line comment. Build each DXF group-code/value as array members and join with real newline characters.
- CI #52 demonstrated 125 successful Unit/Integration tests but no fixture coverage, causing Browser E2E to fail at the MTEXT search after three TEXT navigation assertions. Corrected scope requires Unit fixture gate first, then complete Browser E2E and Legacy migration E2E.
- CI #52 run: https://github.com/planner77/layoutManager/actions/runs/38872015982



### Issue #26 / CI #49 Browser E2E MTEXT renderer interoperability

- TC-TEXT-E2E-001의 합성 DXF MTEXT 필수 명시값: group 41=240(reference width), group 71=1(top-left attachment), group 72=1(left-to-right); TEXT group 5는 16진 handle을 사용한다.
- 수용: dxf-viewer와 three-dxf-viewer 각각 최초 표시 성공, 3개의 분리된 TEXT 결과에서 위치 이동·줌, MTEXT 검색·이동, 전체 화면과 renderer 전환 뒤 재검색, 원본 다운로드 단 1회 유지.
- CI #49에서 38개 Browser E2E 성공, 새 두 케이스는 MTEXT 71 누락으로 RenderMText "Unhandled alignment". 수정 후 신규 CI에서 두 케이스, 기존 38개, Legacy migration 검증 확인 필수.
- 근거: https://github.com/planner77/layoutManager/actions/runs/38868174246



### CI #46 대응 — TC-TEXT-001과 011

- TC-TEXT-001: 실제 MTEXT 그룹 코드 fixture에 fraction 앞 명시적인 ASCII 공백이 있으며 표시 문자열 "생산 ABC 동 12 1/2가"와 정확히 일치하는지 확인한다.
- TC-TEXT-011: group 3 + 1 연속 텍스트 "AB"+"CD"는 "ABCD", "AB "+"CD"는 "AB CD"가 되어야 한다. 데이터에 없는 공백을 검색 문자열에 조작해 넣지 않는다.
- 신규 PR CI에서 Unit/Integration을 통과하고 나서 Build/Browser E2E를 확인한다. 이전 CI #46의 Build/E2E는 미실행으로 기록한다.



### Issue #26 — CI #42 보완 회귀

- TC-TEXT-010: DXF Unicode escape \U+00B0C는 °C, MTEXT/검색 키 동일 처리. Reviewer의 4자리 고정 escape 계약을 unit/dxf-text-index.test.ts에서 검증한다.
- UI 규칙: viewer.tsx 렌더 중 ref.current를 참조하지 않고 getter를 통해 effect/이벤트에서만 사용한다. PR CI ESLint react-hooks/refs와 기존 Viewer E2E를 회귀 기준으로 한다.
- PR CI #42에서 ESLint 실패하여 Unit/Browser는 미실행이었다. 수정 후 새로운 CI 결과를 실제 확인하기 전 수용 PASS 아님.



## Issue #26 — 검색/좌표/생명주기 검증 계획 (0.27.0)

| Test case | 기준 | 증거 위치 | 상태 |
| --- | --- | --- | --- |
| TC-TEXT-001 | TEXT/MTEXT·한글·영문·숫자·NFC/서식/개행 일치 | unit/dxf-text-index.test.ts | CI 전 |
| TC-TEXT-002 | 동일 문자열의 3개 서로 다른 좌표 | unit/dxf-text-index.test.ts | CI 전 |
| TC-TEXT-003 | BLOCK base point와 2D scale/rotation/translate | unit/dxf-text-index.test.ts | CI 전 |
| TC-TEXT-004 | hidden/OCS/ATTRIB/없는 BLOCK 제외 기록 | unit/dxf-text-index.test.ts | CI 전 |
| TC-TEXT-005 | 손상/이진/HTML literal 안전성 | unit/dxf-text-index.test.ts | CI 전 |
| TC-TEXT-006 | 순환 INSERT 조기 종료 | unit/dxf-text-index.test.ts | CI 전 |
| TC-TEXT-E2E-001 | 두 DXF 렌더러, 3위치 Pan/Zoom, 검색, 전체 화면, Renderer 변경 원본 공유 | e2e/text-search.spec.ts | CI 전 |
| TC-TEXT-007 | Manager focus 위임, 이상 bbox 거부, Worker 취소·재시도 | viewer unit + 환경 회귀 | 증거 확대 필요 |
| TC-TEXT-008 | Layer 숨김, 빠른 연속 검색/Version 교체, 2만 건, 모바일 | 확대 E2E/실도면 | 미실행 |
| TC-TEXT-DWG | 실제 DWG TEXT/MTEXT 추출→렌더링→focus 기술 검증 | 독립 DWG 실험 | 미실행/비지원 |

검증 기준: 실제 camera 중심 이동/줌, 다른 Version 유실·worker 누수 없음, 검색 결과가 이전 Version 좌표를 참조하지 않음. 외부 실도면 미제공으로 합성 fixture와 운영 인수 기준을 구분한다. 테스트 실행 전 PASS를 기입하지 않는다.


## Issue #31 — 검증 계획 (0.27.0 PR CI 재검증 전)

| Case | 증거 계획 | 현재 상태 |
| --- | --- | --- |
| TC-OUT-ID | 합성 DXF Unique/Duplicate Handle, Version/SHA, 회전·스케일 INSERT WCS | Unit 코드 작성·미실행 |
| TC-OUT-GEO1 | Monotone Hull 극점/공선/원호·OCS 실패 | Unit 코드 작성·미실행 |
| TC-OUT-GEO2 | 오목 L, 중첩 Union, MultiPolygon, hole, 연결 LINE, 열린/자기교차, 오목 경계와 교차하는 도형 | Unit 확장·미실행 |
| TC-OUT-E2E-001 | DXF Viewer 클릭/영역, 볼록·정밀 Preview/JSON, fullscreen/reload, preview 무효화·CSS fallback Esc | E2E 확장·미실행 |
| AC-SEL-002/REG-001 | 기존 전체 DXF/DWG/레이어/Fullscreen/Version E2E 무회귀 | PR CI 대기 |
| AC-ID-001/AC-PERF-001 | 실제 설비 DXF Object3D↔Entity mapping 및 1k/10k/100k 수행시간·정확도 | P0/P5 BLOCKED(샘플·실측 필요) |
| AC-DATA-002 | 쓰기 정책/무권한/동시 충돌 검증 | P4 BLOCKED(Owner 권한 정책 결정 전) |

실행하지 않은 항목을 PASS로 기록하지 않는다. [Issue31](Issue31.md) 상세 추적표 참고.


## Issue #28 — 이미지 경량화 검증 항목 (0.26.0)

| TC | 검증 내용 | 자동 검증 | 현재 |
| --- | --- | --- | --- |
| TC-IMAGE-001 | standalone PORT/기존 `--port` 계약 | `standalone.test.ts` | CI 전 |
| TC-IMAGE-002 | static/font/license/WASM 복사 및 HTTP 접근 | unit + Docker curl + Viewer E2E | CI 전 |
| TC-IMAGE-003 | migrator/runtime 타깃 구분/완료 의존 | unit + Compose config | CI 전 |
| TC-IMAGE-004 | 3단계 크기/레이어/비압축·gzip 측정 | Docker job `measure-images.sh` | CI 전 |
| TC-IMAGE-005 | 빈 DB migration→backfill→health 200 | Docker compose fresh install | CI 전 |
| TC-IMAGE-006 | migration 실패 시 nonzero/app 기동 차단 | 불가용 DB 경로 + depends_on | CI 전 |
| TC-IMAGE-007 | migration 재실행/legacy 데이터 불변 | Docker rerun + legacy E2E | CI 전 |
| TC-IMAGE-008 | DXF/DWG/삭제·S3 기능 회귀 | 기존 Unit/E2E/S3 | CI 전 |
| TC-IMAGE-009 | UID10001, native, Secret 제외, GHCR 복수 태그 | Docker/CI/Publish 확인 | CI 전 |
| TC-IMAGE-010 | 로컬/tagged/tagless/registry port/digest 이미지 쌍 정규화·검증 | `compose.sh --print-images` + unit (Linux) | 재검증 대기 |
| TC-IMAGE-011 | 두 GHCR candidate 성공 전 공개 태그 게시 금지, release 취소 방지 | workflow 순서/후보 태그 unit + 게시 단계 | CI 검증 전 |
| TC-IMAGE-012 | Compose Node 초기 기동 중 connection reset(56) 회복 | PR Docker smoke: `curl --retry-all-errors` health/restart | 실패 run 38858349603 보완·재검증 대기 |

실제 실행 전 PASS를 기록하지 않는다. 독립 QA/실서비스 DB·S3 검증은 별도이다. `Issue28.md`와 `TestReport.md` 참고.


## GitHub #7 — 목표 0.19.1

- TC-TITLE-001: 목록·등록의 banner 홈 링크 accessible name `Layout Manager`, CAD/P.O.C. 부재, 아이콘 및 홈 이동 보존. 실제 화면 캡처와 기존 관련 Browser 회귀, typecheck/lint/build로 검증한다.
- root 요구/AC → Sol 공통 layout 문구 수정 → root review → Luna 독립 검증 → root commit/push·GHCR 이미지 확인·백업/배포·이슈 종료. DB/API/Viewer 변경 및 신규 중복 테스트는 없다.

## GitHub #6 — 목표 0.19.0

- TC-NAME-001: 이름 생략/공백 기본값, trim/NFC,255/256 경계·제어문자/타입 거부, HTML plain text. 실제 transaction 순번 V1/V2 및 삭제 후 순번 비재사용으로 기본 이름 계산을 검증한다.
- TC-NAME-002: 실제 multipart에서 사용자 이름/설명/기존 필드 모두 등록, 공개 응답·list/Location/Viewer 표시 일치, 원본 파일명 검색/bytes 보존 및 잘못된 입력의 정리 확인.
- TC-NAME-003: Browser에서 기본 이름 안내·선택 입력·사용자 이름 우선·새로고침 유지·기존 파일명 보조 표시/검색·Viewer/삭제 확인 이름, 긴 이름의 목록 레이아웃을 검증한다. 기존 이름 기반 E2E locator는 보조 파일명 또는 의미에 맞게 수정한다.
- TC-NAME-004: 0.18.0 populated DB에 새 migration 적용, 기존 모든 metadata/Current/hash/locator/순번 보존과 기본 이름 조회, FK 및 재실행을 검증한다. typecheck/lint/unit/build/local 전체 E2E·S3 통합·DWG 회귀를 수행한다.
- root Manager 요구/설계 기록 → Sol Developer 구현/집중 시험 → root review → Luna QA 독립 검증/문서 → root commit/push·이미지 검증·백업/배포·GitHub 댓글/종료.

## GitHub #5 — 목표 0.18.0

- TC-LAYER-001: 서로 겹치지 않는 3개 레이어의 합성 DXF를 실제 three-dxf-viewer에서 연다. 초기 전체 선택, 여러 항목 토글 후 메뉴 유지/체크 상태/선택 개수, canvas 이미지의 차이 및 재선택 복원을 확인한다. 전체 해제→빈 canvas, 전체 선택→원래 canvas 복원을 확인한다. 메뉴 overlay를 닫고 canvas 픽셀을 비교한다.
- TC-LAYER-002: 메뉴 닫기/재열기 시 선택 유지, 재로드/Renderer 전환/다른 Version 이동 시 초기화와 이전 항목 미노출. 레이어 조작 동안 원본 GET 및 Viewer canvas 재생성 없음, 기존 20회 Viewer 전환/오류/빈 도면/DWG 회귀에서 메뉴 부재를 확인한다.
- TC-LAYER-003: 키보드 열기/이동/Space 토글/Escape 닫기·포커스 복귀, 긴 이름/많은 항목과 좁은 viewport의 메뉴 경계/내부 스크롤·전체선택 버튼 접근. 실제 합성 fixture와 화면 근거로 확인하며 미실행 범위를 구분한다.
- Manager AC/설계 → Sol Developer 구현/집중 시험 → Manager review → Luna QA typecheck/lint/unit/build/local 전체 Browser·DWG 전용 회귀/시각 확인 → root commit/push/게시/배포/이슈 댓글·종료. S3 저장소는 API/저장소 미변경으로 전체 재실행하지 않는다.

## GitHub #4 — 목표 0.17.2

- TC-DELETE-LAYOUT-001: 현행 빌드에서 긴 파일명/위치/Current 경고가 대화창 경계를 넘는지 재현하고 수정 후 같은 조건으로 비교한다. 목록과 Location 상세, desktop 1280×800 및 좁은 viewport 375×667에서 panel 및 내부 요소의 가로 넘침 0, 텍스트 줄바꿈과 입력/버튼 영역을 확인한다.
- TC-DELETE-LAYOUT-002: 높이가 낮은 viewport에서 dialog 내부 스크롤을 통해 내용/버튼에 접근하며, 포커스 초기화·Tab/Shift+Tab 격리·Escape/취소·호출 버튼 복귀와 비밀번호 초기화를 확인한다. 처리 중 Escape/외부 클릭은 닫지 않는다.
- TC-DELETE-LAYOUT-003: 잘못된 비밀번호, 202 정리대기 및 결과 불확실 UI도 줄바꿈/버튼 접근을 유지한다. 기존 실제 삭제 Browser 2건을 회귀한다.
- Manager가 AC/설계를 기록하고 Sol Developer가 구현/회귀 시험을 보강한 뒤 Luna QA가 typecheck/lint/unit/build/local Browser와 스크린샷을 검증한다. 기존 운영 데이터는 시각 재현·삭제 시험에 사용하지 않는다. 검증 뒤 root가 commit/push·GHCR 배포 및 이슈 결과 댓글/종료를 수행한다.

## GitHub #2 / #3 — 목표 0.17.1

- TC-DESC-005 강화: UI에서 여러 줄 메모 입력→등록→목록/Location/Viewer 표시→새로고침 후 유지. 기존 선택 필드·literal 검색도 회귀한다.
- TC-PREFLIGHT-001: 실제 브라우저 File의 100 MiB - 1 / 정확히 100 MiB / 100 MiB + 1 경계와 설정 변경에 따른 기준 일치. 과대 선택은 즉시 현재 최대 용량 안내·선택 초기화·POST 0회.
- TC-PREFLIGHT-002: 정상 파일 재선택으로 오류 해제·등록 가능; change 이벤트를 우회한 제출도 과대 파일 POST 0회. 기존 업로드 진단 UI 유지.
- TC-PREFLIGHT-003: 클라이언트 검증 우회 API에서 서버 FILE_TOO_LARGE/413 유지, 기존 정확한 서버 크기 경계 회귀.
- Manager(root)가 요구사항/AC를 기록하고 Developer 구현 검토 후 QA가 독립 검증한다. typecheck/lint/unit/build/관련 Browser 결과와 실제 소스 commit/push를 TestReport에 기록하고 통과한 이슈만 요약 댓글 후 닫는다.
- 게시 전 DELETE 회귀: 기존 미게시 변경의 repository 비밀번호 검증 누락을 보완하고 검증한 hash를 transaction에서 재확인한다. KDF 동시 실행/대기열·실패 시도 카운터를 제한하고, 원본 정리 대기202 및 결과 불확실 안내, backfill 검증을 실제 시험한다. 이전 U-DELETE 기록 중 실행 근거 없는 통과 주장은 이번 결과로 정정한다.

## Unit DELETE 실행 계획 — 2026-09-11 사용자 요청 / 목표 0.17.0

Manager 설계→Sol 구현→Manager review→Luna QA 시험/문서→Manager 판정→root release/운영 적용. 승인 범위는 신규 비밀번호·선택 Version 삭제·기존 비밀번호 `1234` 초기화다. 비밀번호/삭제 설정 변경이 있는 기존 데이터는 실제 적용 전 백업하고 검증한다. 이번 설계 기록 시 모든 아래 TC는 NOT RUN이다.

| TC | Acceptance Criteria / 시험 |
| --- | --- |
| TC-DELETE-001 | 신규 password 필수, 길이4/128 경계·누락·초과·제어문자·UTF8한도, 앞뒤공백/Unicode 그대로 검증, 랜덤salt로 같은 비밀번호 hash가 다름, 맞음/틀림·잘못된 hash 형식·KDF 제한. 평문 및 hash가 public DTO·로그·URL·HTML에 없음. |
| TC-DELETE-002 | Browser 등록 비밀번호→목록/Location 삭제 dialog→취소/오입력 시 불변→정답 명시 삭제→목록 제거. 입력 masking/비우기, 오류·429·네트워크 불확실 상태, 사용자 선택 외 자동 삭제 0회. |
| TC-DELETE-003 | DELETE HTTP: 누락/틀린 비밀번호/다른 Version 비밀번호/비UUID/외부 origin/잘못된 content-type·JSON/1KiB초과 거부. 60초 실패 횟수 및 KDF 동시수 제한. 성공200, 원본 정리대기202, 이미 삭제404. |
| TC-DELETE-004 | Current/non-Current/마지막 Version 삭제, 다른 Location 보존, Current=NULL(자동승격 없음), nextVersion 비재사용. 등록·Current 변경·동일 대상 삭제 경쟁/transaction rollback, 직접 SQL Current 소속 FK 유지. 목록/search/상세/metadata/content/Viewer 직접 링크 삭제 접근 차단. |
| TC-DELETE-005 | 실제 local/S3 삭제와 이미 없는 원본, storage 실패/응답 유실/job 삭제 실패/COMMIT 불확실을 주입. DB 승인 전 삭제 0회, DB 삭제 뒤 pending job 영속, 재시작 후 storage:cleanup의 승인 job만 처리·경로 보호·멱등, 사용자 원본 다른 파일 보존. |
| TC-DELETE-006 | 0.16.0 schema+여러 Version+Current+local/S3 locator fixture에서 migration/backfill. 기존 모든 행이1234로검증, salt독립, ID/순번/설명/hash/locator/Current 불변. 재실행/중단 후 재개가 신규 비밀번호를 덮지 않음. foreign_key_check·trigger 및 nextVersion 초기값 확인. |
| TC-DELETE-007 | password/hash/salt canary를 등록·삭제 실패, JSON·Console·서버 로그·진단파일·public DTO/HTML/검색 응답에 검사. 비밀번호 URL/로컬저장소 미사용, 잘못된 입력이 요청 dump로 남지 않음. |
| TC-DELETE-008 | typecheck/lint/unit/build/local E2E/S3 관련 E2E 및 기존 DWG/업로드 진단 회귀. Docker db:deploy/backfill→healthy, 실제 대상 DB 사전 백업·기존1234 확인(삭제 없이 hash검증), 버전/문서·commit/push·배포 결과를 실제 수행 범위로 기록. |

완료 시 `U-DELETE-20260911`에 요구→구현→TC→결과, 실제 역할·명령·counts/재작업·제약·DB 적용 및 배포 여부를 남긴다. 비밀번호 없는 기존 등록 클라이언트의400은 의도된 API 변경이며 release 안내에 명시한다.

## Unit OBS 실행 계획 — 2026-09-09 사용자 요청

- 범위: FR-OBS-001/002, NFR-OBS-001–003. Manager 설계→Sol 구현→Manager review→Luna QA 시험/문서→Manager 판정→root commit/push/배포. 목표 0.16.0, DB migration 없음. 실제 역할 대행은 TestReport에 기록한다.
- AC: 전체 안전 진단 표시·복사·저장과 서버 ID 기반 추적, 통신/프록시/업무 오류 구분, 민감정보 비노출, 기존 원본·Current 보존 및 자동 재등록 방지. 필수 typecheck/lint/unit/build/E2E와 관련 회귀 통과.

| TC | 검증 방법 및 기대 결과 |
| --- | --- |
| TC-OBS-001 | 실제 검증 오류의 화면 요약·상세에서 버전/시각/코드/상태/서버 ID 일치. 텍스트 선택·복사·JSON 다운로드 내용 일치 및 재시도 시 이전 오류 초기화. |
| TC-OBS-002 | Clipboard 없음·거부, 긴 내용: 안전 진단 전체를 스크롤·선택·저장 가능. 복사 실패에 미처리 예외가 없고 Console은 공개 진단만 출력. |
| TC-OBS-003 | Browser 주입: HTML 413/502/504, 빈 응답, malformed JSON, 임의 JSON 오류, 잘못된 2xx 성공 구조, 연결 중단. HTTP 상태 보존, 없는 서버 ID 표시, raw body/예외 비노출, 불확실 결과에 목록 확인 및 자동 재업로드 0회. |
| TC-OBS-004 | origin/context 초기화 실패에도 ID 확보. 실제 성공/실패 응답 header/body/log ID 일치, 동시 요청 격리, 실제 단계·경과 시간·최종 결과·backend 확인. |
| TC-OBS-005 | 격리 장애 주입: 용량 한도, 디스크 EACCES/ENOSPC, DB 실패, S3 연결/권한/timeout. 원인·실패 단계 보존, S3 공개 문구와 cause 분리, 이전 Current/원본 및 불확실 PUT 보존. 실장비 장애와 주입 시험을 구분. |
| TC-OBS-006 | 수신/DB 오류와 cleanup 오류 동시 발생 시 최초 원인 유지·별도 정리 경고. 확정 등록 후 임시 정리 실패는 성공 유지. COMMIT/DB 확인 불확실 시 기존 보상 원칙 유지. |
| TC-OBS-007 | 화면/Console/JSON 및 서버 로그에 canary credential, Authorization, credential URL, endpoint·경로, SQL+사용자 설명, 파일명/bytes, SDK 객체·순환 cause·개행·장문을 주입하여 허용 필드/마스킹/제한 확인. 안전한 운영 code/cause 식별은 유지. |
| TC-OBS-008 | Compose 격리 컨테이너의 logging driver/options, 요청 ID 로그 수집·검색, healthy/업로드/원본 보존·재생성 확인. 지정 GHCR 0.16.0 push/pull digest와 실제 배포 상태 기록. 로그 한도 도달 시험 미실행은 별도 명시. |

- TestReport `U-OBS-20260909`에 실제 명령/총수/결과, 재작업·미검증, 요구→구현→TC 근거 및 배포 결과를 기록한다. 실제 폐쇄망 장애 재현과 합성 장애 시험을 구분한다.

## Unit DESC 실행 계획 — 2026-09-09 사용자 요청

- 도면 설명은 CadFileVersion별 선택 입력으로 저장한다. 최대2000 UTF-16 code units, trim+NFC 및 CRLF/CR→LF 정규화, LF/TAB허용·기타제어문자거부, HTML은 plain text로 렌더링한다. 생략은 빈 문자열이며 등록 후 편집은 이번 범위에 없다.
- DB는 description TEXT NOT NULL DEFAULT '' additive migration, 기존 version/current/storage/원본 보존. 원본무결성 및 Location current 규칙을 바꾸지 않는다.
- 등록 textarea, 목록/Location 미리보기, Viewer 전체 설명을 표시한다. 별도 description 검색은 앞뒤공백제거/NFC 후 대소문자 구분 literal substring이며 filename/위치/형식/current와AND 조합한다. SQL instr parameter 사용, wildcard와query확장금지. 기존 paginationURL 보존.
- TC-DESC-001: 선택/생략/정규화/2000경계/2001초과/비문자/control/개행/HTML plain text 검증.
- TC-DESC-002: 기존schema+rows에서migration 적용 후 description빈값, Version/Current/원본locator보존, 신규등록설명영속.
- TC-DESC-003: 설명 단독/filename독립/기존filterAND/pagination/한글NFC/%/_/따옴표 literal/중복query거부.
- TC-DESC-004: API 설명등록·구버전설명생략·validationfail, 목록/상세/ViewerDTO의내용일치 및현재버전정합성.
- TC-DESC-005: UI에서 filename에없는설명단어 등록→설명검색만으로찾기→목록/Location/Viewer본문확인, HTML실행안됨/개행보존. typecheck/lint/build/unit/E2E 및문서schema검토.
- TC-LIST-004: 홈 목록에서 `Current 지정`을 눌러 선택한 Version을 Current로 변경하고 기존 Current 해제·새로고침 후 목록/필터 일치를 확인한다.
- Manager 설계→Sol 구현→Manager review→Luna QA검증/문서→Manager승인/재작업. 모델제한은사실대로기록하고root가release/실제DB백업·migration/게시를담당한다.

## Unit 8B 실행 계획 — 2026-09-09

- DWG Viewer가 Worker에서 측정한 WASM 초기화·DWG 파싱 시간을 공통 Metrics JSON에 전달한다.
- `parseMs`와 `initializeMs`가 실제 DWG 성공·partial 결과에서 null이 아니어야 하며, DXF와 실패·취소 결과의 미계측 사유는 유지한다.
- TC-MET-003: adapter stage metric 전달 단위 검증 및 등록 DWG Browser metric의 초기화·파싱 값/Entity 수/partial coverage 확인.
- Manager/Developer 사용량 제한으로 root가 구현·검증을 대행하고, 미실행된 실도면·장기 메모리·GPU/WASM 메모리 시험은 NOT RUN으로 기록한다.

## Unit DEPLOY 실행 계획 — 2026-09-08 사용자 요청

- Manager 설계→Sol Developer 구현/재작업 완료→Manager 리뷰. Luna QA 사용량 제한으로 root가 실제 시험을 실행하고 Manager가 결과·문서로 수용 여부를 판단한다. 패키지 버전 0.13.0, LINK 0.12.0과 commit 분리.
- TC-DEPLOY-001: `/api/health`가 migration 완료 DB에서 HTTP200 `{status:ok}`와 no-store, 조회 실패 시503의 안전한 상태만 반환. 기존 앱/API/CAD 회귀 및 type/lint/unit/build 통과.
- TC-DEPLOY-002: root context에서 Docker build 성공. named project/container/volume/network/port 및 한국어 주석, nonroot UID, Prisma native SQLite/WASM/한글 자산 확인. image에 실제 `.env`, Git 인증, 호스트 DB/원본이 없는지 검사.
- TC-DEPLOY-003: 별도 test volume/container에서 DXF 등록→원본 byte/hash/목록 확인→container 재생성→DB/원본 유지. 기존 서비스와 사용자 data/volume은 변경하지 않는다. 컨테이너가 healthy 상태가 되는지 확인.
- TC-DEPLOY-004: published port에 localhost 및 실제 host IP로 HTTP200/목록·등록/health 접속. 다른 물리 장치가 없으면 host 자신의 host IP 시험과 구분해 기록한다. private origin 링크는 네트워크 접근 조건을 명시한다.
- TC-DEPLOY-005: 지정 GitHub 소유자 GHCR에 검증한0.13.0 image push, digest 확인 및 pull 검증. credential은 password-stdin/임시 credential store 등 안전한 경로로 전달하고 image/buildarg/git에 넣지 않는다. 접근 실패는 권한·연결 범주만 기록.
- 완료 조건: 각 실제 결과/제약·README pull 및 setup 방법·Architecture/Operation/Decisions/ChangeLog 갱신, root audit/commit/push. 기능이 실행 가능해도 image push/pull 근거가 없으면 게시 완료라 하지 않는다.

## Unit LINK 실행 계획 — 2026-09-08 사용자 요청

- 특정 Version을 바로 여는 절대 URL을 목록·Location 버전 목록·Viewer에서 복사한다. Viewer에서는 현재 허용된 renderer를 유지하고 목록에서는 형식별 기본값을 사용한다. Current 교체 후에도 원래 Version을 연다.
- URL은 현재 origin과 Version viewer 경로 및 허용 renderer만으로 생성한다. 임의 query/hash, storage locator, 원본 다운로드 경로, credential을 포함하지 않는다. DB 변경 및 공개 접근권한 부여는 없다.
- TC-LINK-001: URL 생성 단위 검증 — Version 경로, DXF 선택, DWG 강제 선택, 부적합 renderer fallback, 불필요 query/hash 제외.
- TC-LINK-002: 목록·Location·Viewer에서 링크 복사 성공과 상태 안내; Clipboard 미지원/거부 시 읽기 전용 선택 가능 URL 및 클릭 가능한 링크 제공.
- TC-LINK-003: 새로운 Browser context에서 복사한 URL로 DXF 두 renderer 및 DWG를 직접 열어 Version/format/실제 표시 확인. Current 교체 이후에도 링크 대상 유지.
- TC-REL-001: typecheck/lint/build/자동 테스트/관련 E2E, 문서·버전·Secret 검사. Manager 설계→Sol Developer 구현 보고→Luna QA 시험·문서 보고→Manager 승인/재작업 순서. 커밋·Push 완료는 별도 최종 확인한다.

## Unit S3 실행 계획 — 2026-09-08 사용자 요청

- Local 기본값과 기존 원본을 보존하고 S3 호환 backend를 선택할 수 있게 한다. DB storage_path에 기존 상대 키 또는 s3:bucket:cad/object-id/original.ext locator를 기록해 혼합 조회한다. endpoint/credentials는 서버 env만 사용한다.
- TC-S3-001: 실제 격리 SeaweedFS에서 DXF/DWG byte/hash·Current·중복 등록·mixed local/S3 조회.
- TC-S3-002: PUT 실패, DB 실패 후 새 object 보상 삭제, 기존 원본/Current 보존, 404·잘못된 locator·credential 오류. PUT/COMMIT 결과 불확실 시 무조건 삭제하지 않는다.
- TC-S3-003: remote PUT이 DB transaction 전에 끝남을 확인하고 env 검증·원본 API streaming·Secret 비노출 확인. 기존 DXF/DWG 회귀.
- 실제 기존 SeaweedFS 서비스나 사용자 데이터는 변경하지 않는다. 자동 migration/파일 이동/버킷 생성은 앱에 추가하지 않고 테스트용 버킷만 별도 생성한다.

## Unit 7B 실행 계획 — 2026-09-08

- 등록 DWG Version 원본 API→LibreDwgWebAdapter/Manager→공통 Viewer UI 통합. DWG에서는 libredwg-web만 사용하며 query 조작도 DXF를 선택하지 않는다.
- 최소 기하 지원은 7A의 평면 LINE을 유지한다. 미지원/표시 제외 Entity는 건수를 보이고 result partial로 기록한다. 20 MiB 한도·원본 보존·DB 불변.
- TC-DWG-001–005/TC-E2E-002: 실제 샘플 UI 등록→검색→선택→표시, Zoom/Pan/Fit/Resize, reload/재진입/취소/Worker 및 canvas 해제. CIRCLE partial, 손상/미지원 헤더/WASM 404/content 404 및 재시도.
- TC-VIEW-001/003: 형식 매칭과 지연 Worker 결과 취소를 자동화. 기존 DXF 전체 회귀. 상세 DWG 계측/비교는 8B이다.

## Unit 7A 실행 계획 — 2026-09-08

- 독립 `/lab/dwg`에서 공식 고정 DWG 샘플을 Worker/WASM으로 파싱하고 model-space planar LINE을 직접 Three.js로 표시한다. 서버 등록/Viewer 선택 연결은 Unit 7B이다.
- TC-DWG-001/003/005: 정상 LINE, 반복 3회 load/free/임시 FS unlink/Worker 종료, 표시 확대 픽셀 변화, 해제 후 canvas 0; DXF 변환/Viewer 호출 없음.
- TC-DWG-002/004 최소 실험: 손상 파일과 WASM 404 실패를 거짓 성공 없이 안내. CIRCLE 샘플은 미지원 Entity 내역과 빈 LINE 결과를 확인한다.
- 일반 DXF E2E/자동 테스트 회귀, typecheck/lint/build. 실제 업무 DWG/전체 Entity/장기 메모리 평가를 이번 최소 실험과 구분한다.

## Unit 9A 실행 계획 — 2026-09-08

- TC-E2E-001: UI에서 동일 Location DXF 두 버전 등록 → 목록/검색 → Current V2 확인 → V1로 교체 → 새로고침/API 일치 → 선택한 V1을 두 Viewer에서 표시 → 원본 bytes와 측정 Version 확인. 임시 DB/Storage만 사용한다.
- TC-SWITCH-002: 기존 지연 응답/경쟁/원본 공유 시험을 20회 전환으로 확대하고 잔여 canvas/Worker/Blob/WebGL context를 확인한다.
- TC-REL-001: 전체 typecheck/lint/unit·integration/E2E/build, 문서·Schema·버전·Secret/산출물 제외 및 원격 일치 확인. 기능 변경이 없는 테스트/문서 릴리스 검증이므로 앱 버전 0.8.0을 유지한다.
- U8A의 동일 코드 성능 측정은 재실행하지 않는다. 실도면 fidelity·복잡한 Entity·업무 SLA는 미검증으로 유지하고 DXF P.O.C. 자동화 검증 결과와 분리한다.
- 원격 이슈 #2(등록 메모)는 확인했으며 신규 기능 후속 항목이다. 이번 Unit에서 DB/API 기능을 변경하지 않는다.

## Unit 8A 실행 계획 — 2026-09-08

- source 대기, Adapter 초기화, 통합 load/parse/prepare/render, 첫 animation frame 관찰, 파일 bytes·가능한 Entity 수·Browser·JS heap·결과를 기록하고 JSON으로 내려받는다. 분리 불가능한 parse와 GPU memory는 null+사유.
- TC-MET-001: 성공/빈 도면/실패/취소와 원본 memory/pending/miss 구분, 현재 선택과 기록 일치, export 형식.
- TC-MET-002: 생성 LINE fixture 100/10,000/100,000개(실제 byte 크기 기록)로 두 Viewer 각 cold/warm 5회. cold는 새 Browser context, warm은 같은 Version의 메모리 원본 재사용. 개별/median/min/max, console/pageerror, 확대 입력→frame 관찰을 기록한다. 실제 업무 도면 SLA/충실도는 미검증.

## Unit 6 실행 계획 — 2026-09-08

- 하나의 Version 화면에서 버튼으로 양방향 전환, 문서 navigation 없음. 원본 다운로드는 화면 수명 동안 한 번 공유하고 Adapter별 독립 bytes 복사 제공.
- TC-SWITCH-001: 실제 두 Viewer 양방향 전환, Version/metadata 유지, HTTP content 1회, URL renderer 반영, canvas 한 개 및 정상 표시.
- TC-SWITCH-002: 빠른 전환/지연 fetch/이전 load 무시, 재시도, 10회 전환의 context/canvas/Worker/Blob URL 정리. 메모리 정량 검증과 실제 resource 정리 검증을 구분한다.

## Unit 5 실행 계획 — 2026-09-08

- three-dxf-viewer 1.0.44의 getFromPath 결과를 별도 Three 0.171 Scene/Camera/OrbitControls로 표시. 기존 dxf Adapter와 자원 공유 없음.
- 한글 TTF 원본/라이선스를 포함하고 Three typeface JSON은 build/dev 때 재생성한다. dxf는 TTF, three는 JSON으로 동일 font를 사용한다.
- TC-THREE-001: 같은 LINE/CIRCLE/TEXT 한글 fixture 표시, 확대/축소/Pan/Fit/Resize/재진입/오류/빈 도면. TC-CAP-001: Layer 실제 표시/숨김, Hover/Select/Snap의 API 및 cleanup 가능성 평가, 미실행은 미검증.
- Unit 5는 renderer URL로 각각 선택하고 Unit 6의 페이지 reload 없는 전환·byte 재사용·stress 검증과 구분한다.

## Unit 4 실행 계획 — 2026-09-08

- 등록 DXF의 원본 ID 경로에서 Browser 전용 Adapter/Manager를 통해 실제 WebGL 표시. DWG는 후속 구현 안내만 표시한다.
- dxf-viewer 1.0.48 실제 API 기준으로 Worker, Zoom/Pan/Fit, Resize, 재시도/재진입, 취소 및 Dispose를 검증한다. 기본 font 미제공과 실도면 fidelity 미검증을 명시한다.
- TC-DXF-001: 생성 LINE/CIRCLE fixture 등록→목록→Viewer→canvas의 실제 픽셀 확인, 확대/축소/Fit/Pan/Resize 및 재진입.
- TC-DXF-002: 손상 DXF 오류와 재시도, 빈 도면 안내. TC-VIEW-001/003: 허용 형식, 늦게 끝난 이전 load 무시, cleanup 자동화.

상태: Unit 9A DXF 회귀 결과는 U9A-20260908을 참조한다. Unit 0–3 검증 완료, Unit 4/5/6/8A 결과는 U4/U5/U6/U8A-20260908을 참조한다. GitHub #1 회귀 결과는 U3-20260908에 기록했다. 요구 ID는 [Requirements](Requirements.md), 실행 결과의 기준은 [TestReport](TestReport.md)이다. 여기의 기대 결과는 PASS 기록이 아니다.

## Unit 구성과 순서

2026-09-07 사용자 지시에 따라 DXF를 먼저 출시하고 DWG는 다음 MINOR 버전으로 분리한다. 실행 순서: **0A(완료) → 0B → 1 → 2 → 3 → 4 → 5 → 6 → 8A → 9A → DXF 릴리스 → 7A → 7B → 8B → 9B → DWG 릴리스**. 8A/9A는 DXF 계측/통합, 8B/9B는 DWG 확장/회귀이다. DWG 실험 실패나 sample 부재로 DXF 구현을 막지 않는다. 근거: ADR-011.

| Unit | 범위 / 선행 조건 | Acceptance Criteria | 테스트 / 예상 산출물 |
| --- | --- | --- | --- |
| 0A 문서 Bootstrap | Workspace·Git 조사, 요구/설계/계획 | 진입/필수 문서·추적·중요 확인사항 작성, secret 없이 remote 비교, ignore 검증, src 기능 코드 없음 | TC-BOOT-001/002, TC-DOC-001, TC-GIT-001; 문서 변경·검사 결과 |
| 0B 실행 기반 | 0A 계획 확인 | src 내 Next.js/TS/shadcn/Tailwind, 테스트 도구, SQLite/Prisma, 앱 전용 env 로딩, exact package/lock; 기본 page·DB 연결·build/type/lint 성공 | TC-BOOT-003/004, TC-SEC-002; 재현 가능한 scripts, 환경 version 기록 |
| 7A DWG 기술 실험 | DXF 릴리스 이후 | 실제 배포본 API 확인, WASM 초기화→정상 DWG parse→최소 기하 표시→free/dispose, DXF 우회 없음; parser와 자체 renderer 경계·제약 기록 | TC-DWG-001/003 최소 subset, TC-DWG-005; 독립 harness·재현 근거. mock만으로 통과 불가 |
| 1 Location/DB | 0B 완료 | Migration, 위치 Unique, 여러 Version, 소속 검증, Current 0/1·교체·rollback·경쟁 정합성 | TC-DB-001–007; Repository/Service, schema 대조 |
| 2 Upload | 1 | 두 형식·metadata·hash·파일 저장·DB 등록, 모든 invalid/실패 상황에서 정합성 유지 | TC-UP-001–005, TC-API-001/002/003/004, TC-SEC-001; Upload와 content/current API |
| 3 목록/검색 | 2 | 필수 columns, 7조건 단독/조합·페이지·빈 결과, 위치별 버전/Current 변경 UI | TC-LIST-001–003, TC-API-005, TC-UI-001; 관리 화면 |
| 4 dxf-viewer | 3 | 공통 Manager/Adapter 기반, 정상 DXF 실제 표시, 기본 controls, 손상/재진입/resize/dispose 처리 | TC-VIEW-001–003, TC-DXF-001/002; 첫 DXF Adapter |
| 5 three-dxf-viewer | 4 | 같은 DXF 표시·기본 controls, Layer/Hover/Select/정보/Snap의 지원 수준을 실측 평가 | TC-THREE-001, TC-CAP-001 해당 Viewer; 두 번째 Adapter |
| 6 DXF 전환 | 5 | 두 방향 전환에서 Version bytes 동일·reload 없음·이전 dispose·경쟁 load 결과 무시·자원 누적 검사 | TC-SWITCH-001/002; 전환 통합 |
| 7B DWG 통합 | 6·7A | 원본 API 기반 DWG만 표시, WASM/손상/미지원 format 오류, 반복 load/재진입/dispose, UI DXF 선택 차단 | TC-DWG-001–005 전체, TC-VIEW-001–003 DWG; 실제 등록→Viewer |
| 8 Metrics/평가 | 8A: 6 / 8B: 7B | 정의된 load/parse/first display/size/entity/error/browser, 미계측 사유, 반복 비교·대형 파일·기능/Entity 표 | TC-MET-001/002, TC-CAD-001, TC-CAP-001 전체, TC-EVAL-001; TestReport 근거 |
| 9 통합/회귀 | 9A: 8A / 9B: 8B | DXF E2E 자동화, DWG 흐름 가능한 자동화+실제 표시 수동 확인, Current 모든 계층 일치, 최종 DoD | TC-E2E-001/002, TC-ERR-001, TC-ARCH-001, TC-REL-001 및 전체 관련 회귀 |

0A는 문서 검사만 수행한다. 코드가 있는 각 Unit은 Build·Type Check·Lint·관련 자동 테스트·필요한 E2E/수동 테스트와 문서/README/diff 검토/Commit/필요 시 Push가 모두 충족되어야 완료이다. Sample 미제공이나 환경 실패는 BLOCKED/NOT RUN이지 PASS가 아니다.

## 테스트 도구·격리

- Unit/Integration: Vitest 후보, 실제 SQLite 임시 DB+실제 migrations, filesystem 임시 디렉터리. Business Rule 검증은 mock DB로 대체하지 않는다.
- Component: React Testing Library 후보. Manager의 선택·취소·dispose는 fake Adapter를 쓰되 실제 렌더링 시험과 구분한다.
- E2E: Playwright 후보. 테스트 서버와 임시 Storage 사용. API는 실제 HTTP multipart/content까지 확인한다.
- Rendering: 실제 WebGL/WASM Browser smoke + 동일 Sample 수동 비교. headless software GPU는 시험 환경에 명시하고 실제 데스크톱 성능으로 일반화하지 않는다.
- 최초 자동화 기준 Browser는 Chromium, 수동 기준은 데스크톱 Chrome/Edge; 다른 Browser는 조사 대상으로 표기한다. 정확한 버전·OS·CPU/GPU/RAM/화면/DPR은 실행 시 기록한다.
- 테스트 프로그램·생성기는 src/tests에 두며 사용자 CAD와 Runtime DB는 Git에 넣지 않는다. 최소 DXF는 테스트 코드로 임시 생성, DWG는 이용 허가된 외부 fixture를 로컬에서 제공하고 출처·hash·format을 기록한다. 공개 CAD라도 무단으로 다른 저장소에 업로드하지 않는다.
- 장애 주입: ENOSPC/EACCES, DB insert/commit 오류, body 중단, WASM 404, Parser throw, 느린 완료 순서. 현재 사용자의 파일/DB에 장애를 주입하지 않는다.

## Test Case 카탈로그

각 ID는 여러 assertion/parameter case를 가진 시험 시나리오이다. 실제 framework test 수는 실행 시 별도 기록한다.

| TC ID | 종류 | 방법·입력 | 기대 결과 |
| --- | --- | --- | --- |
| TC-BOOT-001 | 문서/구조 | 필수 문서·src placeholder·package 존재 여부 확인 | 필수 산출물 존재, 0A에서 기능 코드/설치 없음 |
| TC-BOOT-002 | 보안/설정 | git check-ignore 대표 env/DB/CAD/cache, 후보 파일 secret scan | 민감 파일 제외, .env.example·out 문서 추적 허용, 실제 env 값 미포함 |
| TC-BOOT-003 | Build/smoke | install lock→typecheck→lint→test→build→start→GET / | 각각 exit 0, 200 page, SSR DOM 오류 없음 |
| TC-BOOT-004 | 설정/DB | 루트와 src cwd에서 설정 로딩, DB read/write, 잘못된 설정, child env 검사 | 동일 absolute 경로, 검증 오류 명확, Git 인증 미전달 |
| TC-DOC-001 | 문서 review | 내부 링크, 요구 ID↔TC, 각 Unit AC, 사실/실행 구분 | 참조 유효, 누락/중복 ID 없음, 미실행 PASS 없음 |
| TC-GIT-001 | Git read/review | 비밀값 비출력 remote 비교/ls-remote, branch/status/log, precommit review | 지정 remote 일치, 연결 결과·미검증 권한 구분, 기존 변경 보존 |
| TC-DB-001 | DB integration | 동일 4값/다른 floor/trim/NFC/동시 생성 | 중복 Location 거부/재사용, 다른 위치 독립 |
| TC-DB-002 | DB integration | V1/V2, invalid location, 순번 중복·경쟁 insert | 여러 Version 허용, FK/Unique 유지, 충돌 결과 결정적 |
| TC-DB-003 | DB integration | 0개 Current, V1 지정, 여러 Location 비교 | 각 Location에서 pointer 기반 Current 수 ≤1 |
| TC-DB-004 | DB integration | V2→V3 Current, 동일 요청 재실행 | V2 해제/V3 지정, 다른 Location 불변, 멱등 |
| TC-DB-005 | DB integration | pointer 변경 중 fault, 두 연결 경쟁 | rollback 이전 Current 보존, 유효한 한 pointer 또는 명시적 충돌 오류 |
| TC-DB-006 | DB direct SQL/API | 타 Location·존재 안 하는 Version 지정, Current 대상 삭제 | DB FK에서 차단, API에서도 거부, pointer 유지 |
| TC-DB-007 | migration/review | 새/기존 임시 DB migration, pragma FK/index/table 검증 | foreign_keys 켜짐, foreign_key_check 위반 0, Database.md와 일치 |
| TC-UP-001 | API integration | 정상 DXF/DWG multipart+metadata | 201, bytes hash 일치, 같은 Location version 증가 |
| TC-UP-002 | API integration | 파일 누락/0 bytes/.pdf/대소문자 확장자/한도 경계±1/중단 | 정상 확장자만 허용, 한도 이하 수락, 초과/invalid 거부, 잔여 DB 행 없음 |
| TC-UP-003 | API integration | 4값 공백/초과길이, invalid 날짜·boolean·누락 | 서버 400, UI field 안내, 유효 날짜와 false 값 정확 보존 |
| TC-UP-004 | integration | 같은 bytes 2회, 다른 bytes | hash 정확, 중복 식별, 정책대로 새 Version 허용, overwrite 없음 |
| TC-UP-005 | integration/fault | Storage 실패, DB rollback/commit 불확실, 프로세스 중단 orphan | 거짓 성공 없음, 기존 Current/원본 보존, 정리/복구 경로 식별 |
| TC-API-001 | HTTP | Upload DTO와 상태·multipart boundary/한도 | 문서 contract 준수, JSON에 storage path 없음 |
| TC-API-002 | HTTP | metadata query/body invalid 값 | validation error envelope, stack/SQL/env 비노출 |
| TC-API-003 | HTTP | 등록 ID/unknown ID/파일 유실 content 요청 | 원본 bytes 200, 없음 404, 안전한 headers |
| TC-API-004 | HTTP/UI | Current 교체·동시 요청·타 Location ID | pointer 한 개, 올바른 오류, UI 변경 후 일치 |
| TC-API-005 | HTTP | 목록·검색·pagination request | items/total/page 정확, 최대 pageSize 제한 |
| TC-LIST-001 | integration/component | 다양한 등록일/Current/format, 0개 결과 | 필수 columns, 결정적 정렬, empty state |
| TC-LIST-002 | integration | 7조건 단독+AND, 한글/공백/%/_/따옴표 검색 | 정의된 exact/substring, SQL injection 없음, 페이지 결과 일관 |
| TC-LIST-003 | E2E/component | Location 선택→과거 Version 선택→Current 교체 | 선택 ID 유지, 상세/목록 재조회 결과 일치 |
| TC-SEC-001 | integration | ../, encoded traversal, absolute path ID, 조작 저장 키, 외부 symlink | 저장 루트 밖 읽기/쓰기 불가, 민감 경로 미노출 |
| TC-SEC-002 | build/log review | client bundle/server log/child process env/staged files 검사 | Secret/Authorization/CAD bytes/런타임 DB 포함 없음 |
| TC-VIEW-001 | component | DXF/DWG mount, invalid adapter 요청 | 형식별 허용 Adapter만 생성, DWG DXF 선택 없음 |
| TC-VIEW-002 | real browser | 각 Viewer Zoom ±/Pan/Fit/resize | 기하 위치/화면 변화 확인 또는 미지원 근거 기록 |
| TC-VIEW-003 | component/browser | 재진입, Strict Mode, unmount 중 load, 반복 dispose | orphan canvas/RAF/listener·늦은 렌더링 없음 |
| TC-DXF-001 | real browser | 정상 생성 DXF 및 sample | 화면 기하 존재 확인, load 성공, metadata ID 일치 |
| TC-DXF-002 | real browser | malformed/truncated DXF | Parse 오류/부분 경고, 빈 canvas 거짓 성공 없음 |
| TC-THREE-001 | real browser | TC-DXF-001와 같은 bytes + malformed | 실제 표시·기본 controls·오류 상태·해제 확인 |
| TC-SWITCH-001 | component/E2E | Dxf→Three→Dxf, 빠른 전환·느린 이전 load | page reload 없음, 동일 ID/hash, 이전 dispose, 최신 결과만 표시 |
| TC-SWITCH-002 | real browser/manual | 20회 전환/재진입, cache 조건 고정 | 남은 canvas/worker/listener 증가 없음, 메모리 추세/관찰 한계 기록 |
| TC-DWG-001 | real browser | 이용 가능한 정상 DWG bytes | WASM parse→직접 렌더링, 객체/화면 증거; 7A는 최소 기하 |
| TC-DWG-002 | real browser | 손상/잘린/지원 안 되는 DWG revision | 처리 실패·지원 범위 표시, DXF fallback 없음 |
| TC-DWG-003 | real browser | 초기화→반복 load→재진입→dispose | allocation/free 대상 확인, Worker/임시 FS/geometry 자원 해제 |
| TC-DWG-004 | real browser | WASM asset 404/MIME 오류/초기화 reject | WASM Load와 Parse 오류 구분, retry 가능 |
| TC-DWG-005 | source/runtime review | 의존성/실제 parse→render 경로 관찰 | DXF 변환/두 DXF Viewer 호출 없음, parser/자체 render 범위 기록 |
| TC-CAP-001 | real browser/manual | 각 Viewer Layer 조회/On-Off, Hover, Select, 정보, Snap | 지원/부분/미지원/미검증 + 근거·제약, 불가 기능 UI에서 사용 가능처럼 표시 안 함 |
| TC-CAD-001 | manual fidelity | 아래 Entity corpus를 기준 CAD 화면과 비교 | Entity별 결과·차이·캡처/참조 근거 및 sample 부재 명시 |
| TC-MET-001 | unit/browser | timing event, failure/cancel/cache, 미지원 memory API | ms 기준 정확, 불가 지표 null+사유, 실패 기록, 단계 중복 합산 없음 |
| TC-MET-002 | real browser/manual | 크기/복잡도별 cold/warm 5회, zoom/pan, console/memory | 개별 값·median/range·환경·제약, 주관 사용성과 정량 수치 분리 |
| TC-EVAL-001 | evidence review | Viewer 3종 결과/지원표 검토 | 동일 DXF sample 비교, DWG는 별도 평가, unsupported를 성공으로 숨기지 않음 |
| TC-UI-001 | component/E2E/manual | 4화면·keyboard·빈/로딩/실패 상태·desktop resize | 업무 흐름 가능, Current 색상 외 라벨, Toolbar/Metadata/metrics 읽기 가능 |
| TC-ERR-001 | integration/E2E | 정의된 모든 사용자 오류와 raw library console 확인 | 안전한 오류 문구/로그, 원본 bytes·stack UI 비노출 |
| TC-ARCH-001 | build/review | dependency graph/import/runtime/API 경계 | 승인 구조 준수, 불필요한 서비스/외부 Viewer 없음 |
| TC-E2E-001 | automated E2E | DXF Upload→metadata/current→list→search→select→Dxf→Three | 전체 성공, 실제 canvas 비어 있지 않음, 정확한 Version 유지 |
| TC-E2E-002 | E2E/manual 보완 | DWG Upload→list/search→select→LibreDWG | 실제 DWG 표시와 Current 확인; 미자동화 부분은 수동 근거 명시 |
| TC-REL-001 | release audit | 전체 필수 결과/README/Schema/ChangeLog/version/diff/secret/commit | DoD 충족, known issue 명시, release/tag 전 version 일치 |

## CAD Entity 및 지원 평가

대상: LINE, POLYLINE, LWPOLYLINE, CIRCLE, ARC, BLOCK, INSERT, TEXT, MTEXT, 한글 TEXT, DIMENSION, HATCH, SPLINE, Layer, Linetype. 각 Sample의 실제 Entity 포함 여부를 먼저 확인한다. 없는 Entity는 시험 불가로 기록한다.

외부/사용자 파일의 source, hash, format revision, 파일 크기, entity 종류/수, 기준 화면 및 사용 허용 범위를 로컬 기록한다. 실제 업무 도면 제공 시 대조한다. 생성 DXF의 성공만으로 업무용 DWG나 한글/복잡한 block의 충실도를 보증하지 않는다.

## Metrics 정의와 측정 조건

| 지표 | 정의 / 제한 |
| --- | --- |
| Load result | ready/partial/error/cancelled. 일부 기하 누락은 partial |
| Load time | Manager load 요청부터 첫 유효 frame까지 wall time; download 포함 여부/캐시 명시 |
| Fetch time | content API 요청부터 ArrayBuffer 확보 |
| Parse time | 파서 진입→완료 hook이 실제 존재할 때만 측정; render preparation과 분리 불가면 combined로 이름 명시 |
| First display | load 요청→첫 geometry draw 후 animation frame 관찰 시점; 실제 GPU present와 완전히 같다고 주장하지 않음 |
| WASM init | 초기 create/load 단계 별도; cold/warm 구분 |
| Entity count | 파서 기준 원본 개수, block 확장 draw primitive 수와 구분; unavailable=null |
| Memory | 지원 Browser API의 JS heap 또는 수동 도구 snapshot과 방법 표시; GPU/WASM 전체를 포괄한다고 가정하지 않음 |
| Errors | Viewer/parse/console 단계·안전한 메시지, raw bytes 미기록 |
| Responsiveness | zoom/pan 입력 반응·freeze·long task 가능한 계측 + 사용자 관찰; 서로 구분 |

동일 장비·Browser·viewport·DPR·font·sample hash·library version에서 cold/warm 조건별 가능한 5회 수행하고 개별 값과 median/min/max를 기록한다. 작은 도면(예: ≤1 MiB), 중간(1–10 MiB), 대형(>10 MiB, 설정 한도까지) 및 Entity 복잡도를 별도 축으로 구분한다. 이 구간은 시험 분류이며 업무 SLA가 아니다.

업무용 최대 크기·목표 응답시간·대표 sample은 아직 미제공이다. 수치 목표를 임의의 합격 기준으로 만들지 않는다. 기능 완료와 업무 성능 적합성 판정을 분리한다. 테스트 실패는 수정/재시험하고, 미지원 기능은 재현 근거가 있는 평가 결과로 기록한다.

## 결과 기록 및 추적

실행마다 Run ID, 날짜, Unit, 앱/라이브러리 버전, Commit 또는 uncommitted snapshot, 환경, 명령·exit code, total/pass/fail/skip, TC별 결과, 실패 원인/재시험, manual 근거, Known Issue를 TestReport에 기록한다. Requirements의 구현 상태는 실제 근거로만 올린다.

## GitHub #1 — 등록 후 목록 미표시 회귀

확인된 원인: `/`가 DB 조회 없이 정적 안내만 렌더링했다. 승인된 Unit 3 범위에서 실제 목록으로 교체한다.

- TC-ISSUE-001: 목록을 먼저 방문→등록 화면→새 파일 등록→목록으로 복귀→동일 파일/Metadata/Current 표시→새로고침 후 유지. 등록 전 prefetch된 목록도 새 데이터를 표시해야 한다.
- TC-LIST-001/002 및 TC-API-005: DB에 기존 행이 있으면 GET 목록에 포함, 필수 columns·결정적 정렬·페이지·7조건 단독/AND·문자 그대로 filename 검색·빈 결과·잘못된 query 검증.
- TC-LIST-003: Location 상세에서 과거 버전 확인 및 Current 변경 후 목록과 상세의 표시 일치. Viewer 화면은 다음 Unit이므로 사용할 수 있는 것처럼 노출하지 않는다.
- 실제 사용자 DB/파일은 변경하지 않고 회귀 데이터는 독립 임시 DB/Storage에 생성한다. 수정 전 실패와 수정 후 성공을 TestReport에 구분한다.

추가 자동화: TC-LIST-004 Current 교체/null 필터, TC-LIST-005 안정적 페이지 분할과 범위 초과 빈 결과, TC-LIST-006 잘못된/중복 query 거부, TC-LIST-007 한글 NFC·와일드카드/인용부호 문자 그대로 검색. `tests/integration/list.test.ts`와 `tests/e2e/upload.spec.ts`에서 실행한다.

### Unit S3 완료 확인 기준

실제 SeaweedFS 4.45에서 TC-S3-001–003을 실행하고, S3 backend의 웹 E2E 및 local/DWG 회귀를 분리 기록한다. PUT/DB/DELETE 실패·불확실 COMMIT의 처리 결과와 임시 컨테이너/credential cleanup을 확인한다. 실제 .env 활성화와 기존 사용자 storage 데이터 이동은 자동으로 수행하지 않는다. 결과 기준은 TestReport U-S3-20260908이다.


## GitHub #24 — 0.25.0

[Issue24](Issue24.md)의 TC-MASTER-001~007을 구현 전 수용 기준으로 확정한다. legacy populated DB 보존과 재분류, Current 경쟁/rollback, 변조/비활성 chain, 관리·등록 Browser 흐름 및 기존 전체 회귀를 독립 QA가 검증한다.

- TC-MASTER-008 (PR #27 P2 리뷰): 미분류 층 상세에서 `/api/masters?active=true`의 HTTP 503 + JSON 오류를 Browser route로 주입하고 재분류 `form` 내부 `role=alert`로 오류 안내가 나타나는지 검증한다. Next.js `#__next-route-announcer__`도 `role=alert`이므로 전역 `getByRole("alert")` 선택을 금지한다. 버전 목록·재분류 폼이 유지되는지 확인하고 실패 주입을 제거해 새로고침하면 form 오류가 사라지며 정상 선택·재분류 흐름이 복원되어야 한다. 기존 TC-MASTER-003/005/007 E2E에 추가하고 PR CI에서 재검증한다.

## AC282-COMPAT-0620 — 다중 COMPATIBLE clone 경로 (2026-11-12)

[Issue282](Issue282.md)의 Manager 보완 설계에 따라 `release_local_compat.prove` 경계만 검증한다. `TC-282-COMPAT-1`: 1-step 및 실제 0.61.0→0.61.1→0.62.0의 2-step `COMPATIBLE` plan을 허용한다. `TC-282-COMPAT-2`: missing/empty/non-list/non-string/unknown/`MIGRATION`/mixed/>32 steps, wrong state/from/to, approval true/truthy, same from/to를 apply 전에 `CLONE_REGISTRY_EDGE`로 거부한다. `TC-282-COMPAT-3`: 2-step `prove` mock가 restore→verify→baseline scan→plan→apply→post logical/CAD/source/image check→app/worker→owned cleanup까지 도달한다. `TC-282-COMPAT-4`: Root가 새 source commit 뒤 실제 sealed baseline clone에서 전체 compatibility를 재실행한다. RED/수정 후 GREEN 및 미실행/실패는 TestReport·IssueEvidence에 구분해 기록한다.

## TC-MASTER-005-SSR — 숨긴 streaming 복제의 strict locator (2026-11-12)

[Issue282](Issue282.md)의 Manager 보완 설계에 따라 실제 pre-0.25 legacy DB browser 시험을 유지한다. AC1: 실제 위치 identity는 2개 매치(숨긴 `DIV#S:0` outside Main, 보이는 문단 inside Main)이며 전역 locator는 다중 strict 오류를 내야 한다(이번 RED는 3개, 실제 SSR subtree가 정리된 실행은 2개일 수 있다). AC2: Main 범위 exact locator 수정 후 실제 3개 버전, Current v2, v1–v3 CAD/Viewer GET, 전체 이력 재분류와 후속 identity/count 모두 PASS. AC3: Main 안에 두 번째 보이는 동일 문단을 주입하면 범위 locator도 strict 오류로 거부하며 owned 노드 제거 후 정상 assertion이 다시 PASS. AC4: 정확 Chromium executable을 지정한 표적 browser 재시험, typecheck·lint·build를 통과하고 원래 full release 실패는 보존한다.

## TP-282-OWNER-KO — actual Korean imperative release authorization (2026-11-15)

See [Issue282](Issue282.md) AC-OWNER-KO-1–4. Test the real approval function with a private synthetic Owner record and exact plan: actual “정식 버전 GHCR 게시와 도커로 운영 배포 하세요.” positive plus supported whitespace normalization, stored verbatim unchanged, prior affirmative GO/approve/승인/진행 positives; negative/no-go/question/unrelated/keyword-substring/incomplete directives rejected; actual valid phrase does not bypass wrong plan/source/version/digest/ref or missing authority-trace fields. First reproduce current rejection, then run focused RED/GREEN and complete release-local contracts. Independent QA repeats required focused contracts and meaningful typecheck/lint/build checks; preserve actual failures. After Root source commit/push, fresh full23 release/current3role build/actual recovery compatibility/preflight replace the previous-source preparation evidence. Local keyword recognition does not provide cryptographic approval or registry/deployment success.


### #201 TC-T201-13 — 비활성 참조 타입 표식

ADR-T201-16 및 기존 #71/#73: 참조 OutlineType rename/deactivate 후 Tree DTO active=false, 객체 행의 새 타입 이름+`(비활성)` 표식, 기존 신규 생성 비활성 gate를 보존한다. 그룹 구조는 단일 Version 분류에 맞춰 객체 행 assertion으로 대체하며 원래 의미 검증을 삭제하지 않는다.


### #201 TC-T201-14 — 구역 진입 Drawer ESC

ADR-T201-17:320px 구역/외곽선/통합 메뉴에서 열린 단일 Drawer의 ESC 닫기와 trigger focus 복귀, 구역 drawing 취소→Drawer닫기의 두 단계 계약을 검증한다. zonePanelOpen 진입에서 toggle-outline-tree로 다른 상태를 켜는 회귀를 금지한다.


### #201 TC-T201-15 — 임시 외곽선 identity와 타입

ADR-T201-18: 빈 이름에 local ID fallback이 있는지, 임시 업무 타입 badge·검색이 기존값/현재 rename·inactive 상태를 보존하는지, 무타입 미분류와 임시 선택·숨김·삭제·내보내기가 그대로 동작하는지 pure 및 기존 Browser 회귀로 검증한다.


### #201 TC-T201-16 — 외곽선 Ctrl/Meta 추가 선택

ADR-T201-19: 임시·서버 Outline의 Ctrl/Meta click/Space 추가 선택과 toggle, 기본 클릭 교체, 실제 선택 수와 aria-selected 일치, batch delete/undo 및 clickcamera불변/Enterfocus를 기존 #53/#37-49 회귀와 함께 검증한다.


### #201 TC-T201-17 — Zone 상세 readiness 경합

ADR-T201-20: Zone GET hold 중 metadata row는 탐색 가능하되 선택/focus와 해당 subtree visibility는 aria-disabled·loading으로 안내하고 변경0. 현재 actor/Version/SHA의 GET 완료 후 enabled 상태에서1회 클릭으로 상세를 열며 unsupported renderer focus/edit 금지를 유지한다. 고정 delay 없이 readiness를 검증한다.


### #201 TC-T201-22 — 늦은 footer와 실제 키보드 focus 가시성

[Issue201 ADR-T201-25](Issue201.md)의 실제 signed200행 held Outline 응답으로 End 이후 authorized workspace/footer commit을 재현한다. 기존 build RED 후 최소 Tree 자체 scroll 보완 GREEN을 확인한다. 동일 focus key/완전한 header 가시성, Tree clientHeight 감소·scrollTop 보정, 외부 scroll/window·Canvas identity 불변, Tree 밖 focus의 resize no-steal/no-reveal 대조, Home/End·320px 회귀를 유지한다. 새 typecheck/lint/build·집중 시험 뒤 독립 default19/signed17과 화면 검증이 필수이며 과거 full1151을 새 source에서 실행했다고 기록하지 않는다.


### #201 TC-T201-23 — 정확한 로그인 textbox와 seed 의존 회귀

[Issue201 Manager 로그인 fixture 보완](Issue201.md)에 따라 account header link와 같은 부분 문자열을 가진 login textbox를 exact role/name으로 선택한다. 원 strict2 오류와 선행 R2 seed 누락에 따른 후행 r2reader 실패를 보존하고, test-only 한 줄 보완 뒤 같은 production bytes에서 독립 signed17 전체 및 ADR25 마지막행 회귀를 완료한다. 제품/build 불변을 확인하며 default19/full1151의 원 실행 범위를 유지한다.


### #201 TC-T201-24 — mobile End의 실제 clipping/hit와 자체 panel body

[Issue201 ADR-T201-26](Issue201.md)을 따른다. 320px에서 Home 전 End의 행/기존 outline이 fixed-shell-aware clipping 교집합 안에 완전히 보이고 center/near-bottom hit가 같은 행이어야 한다. Tree와 같은 VersionTreePanel body만 최소 scroll 변경, 외부 ancestor/window·Canvas 불변, focus 밖 no-steal을 검증한다. 기존 build의 강화 assertion RED·새 build GREEN10 및 독립 실제 bounded probe/집중 keyboard 검증을 기록한다. 기존17PASS는 이전 좁은 assertion의 성공으로 보존하며 검증하지 않은 전체 가시성을 주장하지 않는다.


### #201 TC-T201-25 — Next/sharp 출고 의존성 보완

[Issue201 ADR-T201-27](Issue201.md)의 정확 Next/eslint-config-next16.4.6 pin과 sharp>=0.35.5 closure, 기존 React/Prisma/CAD/schema 불변, 새 audit의 해당 advisory 제거 및 잔여 경고 분리를 검증한다. Framework 변경에 대한 full unit/static/build/default19/signed17은 새 source·관측 terminal로 실행하고, source/Scene/다운로드·권한/Tree/mobile 및 무해한 image 거절 계약을 확인한다. Root가 새 SHA의 3-role build/release24/transport/Greenfield10/clone 보존을 다시 수행하며 이전 commit 증거는 별도로 유지한다.


TC-T201-25 HTTP framing 보완은 [Issue201 ADR27 보완](Issue201.md)을 따른다. 실제 HTTP1.1 chunked 응답은 허용하며, length/transfer-encoding 충돌과 유효하지 않은 선언 길이는 거부한다. 두 Accept-Encoding 협상에서 최종 원본 byte/SHA 및 다운로드·보안 헤더를 검증하고, 실제 Content-Encoding이 없으면 압축 전송을 검증했다고 주장하지 않는다. 최초 새 fixture 실패와 test-only 재시험을 분리한다.

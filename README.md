# CAD Layout Manager

이 PC의 Windows 브라우저에서 [도면 목록](http://localhost:18300/) 또는 [로그인](http://localhost:18300/g7-runtime)을 여세요. 소스·정식 이미지·GHCR App `latest` 및 마지막 로컬 전환 버전은 0.64.5입니다. [운영 상태 조회와 복구](out/Operation.md), [출고·전환 기록](out/IssueEvidence/287.md)을 확인하세요.

폐쇄망 반입을 준비할 때는 [준비물과 호환성 표](out/Issue288Operator.md)를 확인하세요. 호스트 도구에서 `python3 src/scripts/offline_bundle.py --help`로 개발망 생성, 파일 검사, 대상 점검, 반입 및 재조회를 구분합니다. 이미 운영 중인 0.64.5의 온라인 명령은 [#287 안내](out/Issue287Operator.md)를 사용하세요.

공장·설비 DXF/DWG 도면을 등록하고 Location별로 검색·버전 관리하는 내부 웹 뷰어입니다. DXF는 dxf-viewer와 three-dxf-viewer를 지원합니다. DWG는 libredwg-web으로 지원 범위의 엔티티를 표시합니다. Viewer·지원 형식·권한의 구체 경계는 [요구사항](out/Requirements.md)과 [구조](out/Architecture.md)를 확인하세요.

Three DXF에서 **보기 → 배경색 설정**을 열어 색상 선택기, 팔레트, 6자리 HEX를 사용합니다. 같은 브라우저 프로필의 이 사이트에서 모든 Three DXF 도면과 Version에 적용합니다. **기본 검정 복원**으로 초기화할 수 있습니다. 다른 브라우저나 기기로 설정이 동기화되지 않습니다. [적용 범위와 검증 기록](out/IssueEvidence/206.md)

저장된 Browser READY Scene에서는 **보기 → 원본 DXF 색상 대조**로 과거에 검정에서 흰색으로 바뀐 재질을 확인할 수 있습니다. 형상과 원래 색이 확인된 재질은 밝은 배경에서 검정으로 그립니다. 보정은 현재 Viewer에 적용되며 저장 Scene과 내보내기 색은 유지됩니다. [지원 범위](out/Issues215-206.md#206-저장-scene의-명시-원본-대조)

Scene 저장 후보는 변환 결과의 자원 검사를 통과해야 합니다. `SCENE_ASSET_TOO_LARGE`가 표시되면 해당 Version의 원본은 dxf-viewer에서 볼 수 있으며, 이 생성 시도로는 저장용 Scene이 만들어지지 않습니다. 원본 DXF 용량과 저장용 Scene 용량은 각각 검사합니다. 0.64.1의 저장용 Scene 한도는 52MiB와 변환 값 800만 개입니다. [운영 도면 확인 결과](out/IssueEvidence/206.md#2026-11-28--운영-dxf의-scene-생성-한도-재현)

승인된 DXF를 등록하면 단일 CPU Worker가 지원 범위의 도면을 백그라운드에서 저장합니다. 목록에서 생성 상태를 확인할 수 있습니다. 자동 생성은 UTF-8 2D LINE, 레이어 `0`, mm, XY 평면을 지원합니다. 이 범위 밖의 도면도 원본 등록과 열기를 사용할 수 있습니다. [#218 수용 기준과 지원 범위](out/Issue218.md#issue-218-종료-준비--2026-11-29)

## 개발 시작

Node 22.14 이상 23 미만, Python 3.12, 필요한 경우 격리 Docker와 Playwright Chromium을 사용합니다. 앱은 `src/`에 있습니다. 먼저 [개발 규칙](AGENTS.md)과 [환경 및 실행 안내](out/Operation.md)를 읽으세요. 개발용 DB/CAD 저장 경로는 운영 자원과 분리합니다.

```bash
npm --prefix src ci
npm --prefix src run db:generate
npm --prefix src run dev
```

앱 버전은 [package.json](src/package.json), 버전별 변경은 [ChangeLog](out/ChangeLog.md)에서 확인합니다. 현재 소스의 릴리스 여부와 운영에 설치된 버전은 [실제 출고 증거](out/IssueEvidence/282.md)에서 확인합니다.

## 검증과 운영

- [G7 배포와 Worker 운영 안내](out/Issue287Operator.md)에서 신규 설치, 재시작, 업그레이드와 복원을 확인하세요. [#287](out/Issue287.md)의 호스트 도구 변경은 기존 이미지의 게시·운영 상태를 바꾸지 않습니다.

- [경로별 위험과 로컬 시험 예시](out/Issue286.md)에서 UI 시험 지정, 계획과 실제 파일별 통과 결과 대조, 실패 시 조치 방법을 확인하세요.
- [로컬 검증 안내](out/Issue281.md)에서 필수 프로파일과 이슈별 증거 형식을 확인하세요. 신규 작업은 [#279](https://github.com/planner77/layoutManager/issues/279)의 로컬 검증·PR 0·GitHub Actions 0 정책을 따릅니다.
- [수동 3-role 출고](out/Issue282.md)는 검증된 정확 소스와 세 이미지 digest에 대한 Owner GO를 요구합니다. [복구점·격리 복원](out/Issue283.md)은 출고 준비 및 실제 배포·복구를 판단할 때 확인합니다.
- 0.63.0 통합 트리의 설계와 마이그레이션·출고 진행은 [#201 설계](out/Issue201.md)와 [검증 기록](out/IssueEvidence/201.md)에서 확인합니다.
- 현장 로그인, Windows 포트 18300, 승인된 변경과 실제 운영 증거는 [운영 가이드](out/Operation.md)와 [시험 보고](out/TestReport.md)에 있습니다.
- Codex는 위험 기반 자동 라우팅을 기본으로 적용합니다. R0/R1은 root 통합, R2/R3는 독립 QA가 필수입니다. `--legacy-sequence`로 실행별 이전 역할 순서를 선택할 수 있습니다. [워크플로 가이드](out/CodexWorkflow.md), [ADR-284](out/Issue284.md).
- [변경 영역별 설계·시험 문서](out/WorkflowReferences.md)는 구현 범위에 맞는 AC와 ADR을 찾는 진입점입니다.

## 이전 기록

과거 릴리스·사용법·앱 구성과 기존 링크는 [기준 SHA의 README](https://github.com/planner77/layoutManager/blob/2aed971b696be4cb1aafa00b623399b7bd8817ec/README.md)에 보존합니다. 당시 PR, CI, 게시, 실행 명령은 역사 기록입니다.

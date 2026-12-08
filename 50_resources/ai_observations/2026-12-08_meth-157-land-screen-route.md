---
session_id: 2026-12-08_meth-157-land-screen-route
authored_by:
  agent: "gpt-5"
  tool: "codex-desktop"
  host_os: "darwin-26.4.1-arm64"
domain: meta
task_type: bugfix
stack_used:
  - "python3"
  - "methodology@v4.0"
flow_used: ad-hoc
friction:
  - id: F-001
    where: "한국어 줄표 금지 훅이 테스트 추가 명령을 한 번 막음"
    cost_minutes: 3
    resolution: "줄표를 마침표와 쉼표로 바꿔 재실행"
    repeat_of: null
    phase: fix
  - id: F-002
    where: "미적용 레포 대부분이 다른 작성자 것이라 지난 집계의 비교가 섞여 있었음"
    cost_minutes: 20
    resolution: "작성자로 나눠 같은 사람 기준 1곳만 비교"
    repeat_of: null
    phase: diagnose
prompt_patterns:
  - intent: "캡슐 조회와 반영"
    success: true
    rounds: 3
  - intent: "적용 대 미적용 비교 분석"
    success: true
    rounds: 2
prompting:
  rounds_total: 5
---

다운스트림 캡슐 1건을 수거해 land 의 백그라운드 경로 규칙에서 App Router 화면 폴더 오탐을 걷어내고 12곳에 전파했다. 이어서 적용 레포와 미적용 레포의 커밋, 토큰, 재수정 비율을 비교했고 후속으로 상태 문서 줄이기를 등록했다.

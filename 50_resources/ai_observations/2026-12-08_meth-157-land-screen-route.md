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
prompt_patterns:
  - intent: "캡슐 조회와 반영"
    success: true
    rounds: 2
prompting:
  rounds_total: 2
---

다운스트림 캡슐 1건을 수거해 land 의 백그라운드 경로 규칙에서 App Router 화면 폴더 오탐을 걷어냈다. 다운스트림이 먼저 만든 패치를 그대로 받고 상류에 양쪽 경계 테스트를 더했다.

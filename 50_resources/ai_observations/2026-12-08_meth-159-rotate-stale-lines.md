---
session_id: 2026-12-08_meth-159-rotate-stale-lines
authored_by:
  agent: "gpt-5"
  tool: "codex-desktop"
  host_os: "darwin-26.4.1-arm64"
domain: meta
task_type: feature
stack_used:
  - "python3"
  - "methodology@v4.0"
flow_used: ad-hoc
friction:
  - id: F-001
    where: "한국어 줄표 훅이 기존 코드 줄을 담은 스크립트 Write 를 막음"
    cost_minutes: 8
    resolution: "Edit 도구로 직접 고침"
    repeat_of: null
    phase: fix
prompt_patterns: []
prompting:
  rounds_total: 3
---

상한을 넘긴 HANDOFF 3곳을 재 보니 부푼 곳이 Recent Changes 가 아니라 날짜 붙은 옛 불릿이었다. 기존 rotate 로는 줄지 않아 날짜 지난 줄을 원문 그대로 옮기는 --stale-days 를 넣었다. 사본 미리보기에서 40,000~56,000자가 5,777~13,124자로 줄었다.

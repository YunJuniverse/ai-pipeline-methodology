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
  - id: F-002
    where: "사본 미리보기에서 글자수만 보고 머지해 상태 줄 오이동을 놓침"
    cost_minutes: 15
    resolution: "워크트리 결과를 읽고 보완 PR"
    repeat_of: null
    phase: verify
prompt_patterns: []
prompting:
  rounds_total: 3
---

상한을 넘긴 HANDOFF 3곳을 재 보니 부푼 곳이 Recent Changes 가 아니라 날짜 붙은 옛 불릿이었다. 날짜 지난 줄을 원문 그대로 옮기는 --stale-days 를 넣었다. 머지 뒤 실제 문서에 돌려 보고 상태 줄이 함께 옮겨지는 것을 찾아 보완했다. 40,000~56,000자가 6,633~13,338자로 줄었다.

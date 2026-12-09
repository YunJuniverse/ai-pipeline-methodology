---
session_id: 2026-12-09_meth-160-show-doc-rule
authored_by:
  agent: "gpt-5"
  tool: "codex-desktop"
  host_os: "darwin-26.4.1-arm64"
domain: meta
task_type: docs
stack_used:
  - "python3"
  - "methodology@v4.0"
flow_used: ad-hoc
friction: []
prompt_patterns: []
prompting:
  rounds_total: 2
  exchanges:
    - intent: "문서 띄우기 고정"
      rounds: 2
      vague: "고정하고 싶어"
      correction: "적용 범위(이 기기 전역 지침인지 방법론 전파인지)를 처음에 묻거나 밝힌다"
      terms:
        - "전역 지침"
        - "전파"
      situation: scope
---

운영 규칙에 문서 작업물 띄우기를 넣었다. 문서를 쓰거나 고치면 보고나 승인 요청 전에 그 파일을 사용자 화면에 띄운다. CLAUDE.md 와 AGENTS.md 관리 블록에 같은 문구를 넣어 sync 로 전파한다.

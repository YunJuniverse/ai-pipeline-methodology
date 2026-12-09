---
session_id: 2026-12-09_existing-repo-bootstrap
authored_by:
  agent: "gpt-5"
  tool: "codex-desktop"
  host_os: "darwin-26.4.1-arm64"
domain: meta
task_type: bootstrap
stack_used:
  - "python3"
  - "methodology@v4.0"
flow_used: ad-hoc
friction:
  - id: F-001
    where: "init 이 비어 있지 않은 폴더를 거부"
    cost_minutes: 15
    resolution: "임시 폴더 init 뒤 없는 파일만 복사"
    repeat_of: init-nonempty-refusal
  - id: F-002
    where: "ship 타입 검사가 임시 워크트리의 의존성 부재로 실패"
    cost_minutes: 5
    resolution: "워크트리에 pnpm install 뒤 재시도"
    repeat_of: null
prompt_patterns: []
prompting:
  rounds_total: 2
---

운영 중인 저장소 한 곳에 방법론을 새로 적용했다. init 이 빈 폴더만 받아 임시 폴더 init 뒤 없는 파일만 복사했고, 기존 CLAUDE.md 는 옮겨서 가져오기 줄로 연결했다. 같은 마찰이 재발해 METH-113 을 Ready 로 올렸다.

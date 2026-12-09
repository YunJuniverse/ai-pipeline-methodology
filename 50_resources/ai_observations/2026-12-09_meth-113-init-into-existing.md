---
session_id: 2026-12-09_meth-113-init-into-existing
authored_by:
  agent: "gpt-5"
  tool: "codex-desktop"
  host_os: "darwin-26.4.1-arm64"
domain: meta
task_type: feature
stack_used:
  - "python3"
flow_used: ad-hoc
friction: []
prompt_patterns: []
prompting:
  rounds_total: 1
---

init 에 --into-existing 을 넣었다. 코드가 있는 저장소에 방법론을 얹을 때 있던 파일은 덮어쓰지 않고, 기존 규칙 문서는 참고 폴더로 옮겨 새 파일에서 연결한다. 테스트를 먼저 쓰고, 적용 전 상태의 실제 저장소 복사본에 돌려 손 적용 결과와 파일 집합을 대조했다. 이어서 돌린 sync 는 변경 0건이었다.

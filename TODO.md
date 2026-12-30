# TODO.md

> Active backlog only.
> Use stable IDs.
> Completed detail belongs in git history, PRs, or dated snapshots — not here.
> 칸반보드(대시보드)가 아래 5개 섹션 헤더(`## Backlog`, `## Ready`, `## InProgress`, `## Blocked`, `## Done`)를 그대로 파싱한다. 헤더 이름을 바꾸지 마라.

## Backlog

### METH-130 · UI repo 방어층 설치 — axe·간격 검사·프리미티브 (repo 과제 묶음)
- **mode**: fullstack
- **change-class**: A / **owner**: AI(각 repo 세션) + Human
- **acceptance criteria**:
  - [ ] UI 보유 repo(lifeManager·icons-marketing·gamblescan·icons)에 각각: ① axe-core PR 차단 게이트 설치 ② 인접 요소 간격 검사 스크립트 ③ 절대색 차단을 기존 토큰 가드레일에 추가 ④ Section/Stack 프리미티브 내장 간격 확인(기본 패딩 0 구조면 교정)
  - [ ] 각 repo 완료 시 더미 위반 주입으로 게이트 실효 증명(지침 23 §1-3)
- **notes**: 2026-07-29 사용자 반복 실수 환류(다크 배경+검은 텍스트·패딩 누락 텍스트 붙음) — 지침 20 v3(§4 절대색 차단·§9.5 3층 방어)로 규칙화 완료, 이 항목은 **각 repo 실설치**. 규칙은 sync로 전파되지만 게이트 설치는 repo별 작업이라 분리. 해당 repo 세션 착수 시 이 항목 참조. **규칙 전파(07-29) 완료 11/11** — 잔여는 설치뿐.

## Ready

### METH-158 · 상한 넘긴 상태 문서 줄이기 (다운스트림)
- **mode**: fullstack / **change-class**: A / **owner**: AI(각 repo 세션) + Human
- **acceptance criteria**:
  - [x] HANDOFF.md 가 150줄 상한을 넘는 다운스트림을 `rotate --apply` 로 줄인다. 2026-12-08 실측으로 3곳이 69~92KB 결과: 3곳 완료(아래 notes)
  - [ ] TODO.md 의 Done 누적을 회전한다. 같은 실측으로 2곳이 300KB 이상
  - [ ] 낡은 HANDOFF.md 를 현재 상태로 갱신한다. 1곳은 마지막 수정이 레포 마지막 커밋보다 두 달 넘게 앞선다
  - [ ] 줄인 뒤 각 repo 의 `wrap --strict` 통과, 줄이기 전후 크기를 이 항목 notes 에 기록
  - [x] 재발 방지: 상한 초과를 ship 이 막는지 확인하고, 막지 않으면 원인을 적는다 결과: 막지 않는다. 원인과 대응은 METH-159
- **notes**: 2026-12-08 적용 레포와 미적용 레포 비교에서 나온 후속. 발화 1회당 토큰은 양쪽이 같았고(출력 16k 대 22k, 새 입력 111k 대 114k), 방법론의 실제 비용은 도구 호출의 13~33% 와 방법론 전용 커밋 31% 였다. 환각은 직접 재지 못했다. 위험 신호는 길고 낡은 상태 문서였다. 줄이기는 repo 마다 그 repo 세션에서 한다(다른 세션이 도는 repo 는 격리 워크트리). 함께 볼 후보: 방법론 전용 커밋 비율 낮추기, 미적용 레포용 얇은 판(ADR-007 열린 질문). **2026-12-08 진행**: HANDOFF 3곳을 `rotate --stale-days 60` 으로 줄였다(origin 기준 글자수). 56,008자가 13,338자(148줄이 92줄), 40,028자가 10,453자(148줄이 74줄), 41,071자가 6,633자(154줄이 69줄). 옮긴 줄은 원문 그대로 각 repo 의 live-archive 에 있다. 첫 번째 곳은 아직 상한 12,000자를 조금 넘는다. 남은 것 세 가지. 첫째, TODO 가 큰 2곳은 Done 이 아니라 Ready 와 InProgress 가 쌓인 것이라 회전으로 줄지 않는다. 닫을지 Backlog 로 내릴지는 주인 판단이다. 둘째, 낡은 HANDOFF 의 현재 상태 갱신은 그 repo 세션에서 해야 한다. 셋째, `wrap --strict` 는 각 repo 에서 따로 돌리지 않았고 PR 의 CI 검증 통과로 대신 확인했다.

## InProgress

## Blocked

## Done

### METH-161 · 외부 리서치 환류 2건 (질문은 추측을 붙여서, 기능 지도)
- **mode**: fullstack / **change-class**: A / **owner**: AI
- **acceptance criteria**:
  - [x] 지침 24 §3 에 «질문은 추측을 붙여서 던진다» 추가, §5 표에 1행
  - [x] 지침 19 에 §10b 기능 지도 신설(만드는 때, 자리, 적는 것, 낡지 않게)
  - [x] 둘 다 근거 수준(외부 사례, 내부 실측 없음)과 시범 표기를 본문에 적는다
  - [x] 지침 색인(README)의 버전 표기 갱신
- **notes**: Completed 2026-12-30. 사용자가 AI 활용 리서치에서 방법론에 넣을 지점을 물었고, 대조해 보니 절반은 이미 있었다(AEO 는 지침 13, 캐릭터 시트는 지침 26, 반복 승급은 관찰 로그). 없는 것 중 두 가지를 넣었다. 둘 다 외부 공개 사례가 출처이고 다운스트림에서 잰 적이 없어서 의무가 아니라 권장으로 뒀다. 넣지 않은 후보 두 가지는 «구현 전에 안을 여러 개 받기»와 «영상 본 생성 전 프리비즈»다. 2026-12-30 사용자 지시로 다운스트림 13곳에 전파했고 origin 의 지침 19, 24 문구와 버전 커밋을 대조했다. 이때 METH-113 안내 문서와 도구도 함께 내려갔다.

### METH-113 · 기존 저장소에 얹기 (`init --into-existing`)
- **mode**: fullstack / **change-class**: A / **owner**: AI + Human
- **acceptance criteria**:
  - [x] 비어 있지 않은 폴더를 받는 공식 경로 `init <path> --into-existing`. 계획만 보는 `--dry-run` 포함. 플래그 없는 `init` 은 지금처럼 거부하고 이 플래그를 안내
  - [x] 겹친 파일 보존. 기존 CLAUDE.md, AGENTS.md 는 내용 그대로 `00_briefs/reference/project-rules*.md` 로 옮기고 새 파일 끝 «Project Rules» 절에서 `@경로` 로 연결. `.gitignore` 는 관리 블록만 추가. 그 밖에 자리가 겹친 파일은 덮어쓰지 않고 목록으로 보고
  - [x] 코드 폴더 관례 감지. `app/`, `server/` 같은 폴더가 있으면 빈 `src/` 생략, `e2e/` 같은 폴더가 있으면 `tests/` 생략
- **notes**: Completed 2026-12-09. 두 번 손으로 돌아간 절차를 명령으로 옮겼다. 테스트 15건을 먼저 썼다(`tests/test_init_into_existing.py`). 적용 전 상태의 실제 저장소 복사본에 돌려서 손으로 적용했을 때와 파일 집합이 같은지 대조했고, 이어서 돌린 sync 는 변경 0건이었다. 달라진 점은 규칙 문서 자리 하나다(수용 기준대로 참고 폴더). 이미 적용된 저장소(버전 파일 있음)는 거부하고 sync 를 안내한다. 타입 검사용 의존성 설치는 init 이 대신하지 않고 끝 안내에 적었다. shared 경로와 겹쳐서 그대로 둔 파일은 다음 sync 가 덮어쓰므로 보고에서 경고한다. 안내 문서(HOW_TO_APPLY, USER_GUIDE, commands.json, 어댑터)가 shared 라서 다운스트림에는 다음 sync 때 내려간다.

### METH-160 · 문서 작업물 띄우기 규칙 (CLAUDE.md, AGENTS.md 운영 규칙)
- **mode**: fullstack / **change-class**: A / **owner**: AI
- **acceptance criteria**:
  - [x] 운영 규칙 관리 블록에 «문서를 쓰거나 고치면 승인 요청 전에 화면에 띄운다» 한 줄 추가
  - [x] CLAUDE.md 와 AGENTS.md 에 같은 문구
- **notes**: Completed 2026-12-09. 사용자 지적에서 나왔다. 문서를 만들었다며 승인을 묻는데 파일은 띄우지 않아 사용자가 직접 찾아 열어야 했다. 도구 이름은 적지 않고 기능으로만 적었다. 2026-12-09 다운스트림 13곳에 전파했고 origin 의 CLAUDE.md, AGENTS.md 에 문구가 들어간 것을 대조했다.

### METH-159 · rotate 에 날짜 지난 줄 회전 추가 (`--stale-days`)
- **mode**: fullstack / **change-class**: A / **owner**: AI
- **acceptance criteria**:
  - [x] `rotate --stale-days N` 은 HANDOFF 에서 줄에 적힌 가장 늦은 날짜가 N일보다 오래된 줄만 `live-archive/` 로 옮긴다. 요약하지 않고 원문 그대로 옮긴다. 기본은 꺼짐
  - [x] 제목, 인용, 표, 빈 줄, 날짜 없는 줄, 상태 키 줄, 그리고 Blockers, Open Issues, Open Decisions, Active Links, Recent Changes 절은 남긴다
  - [x] 옮긴 자리에 안내 줄 하나를 남긴다. 두 번 돌려도 더 옮기지 않는다
  - [x] 테스트 3개(옮길 줄 선별, 무손실과 멱등, 연도 없는 날짜 추론), 전체 스위트 통과
- **notes**: METH-158 의 재발 방지 항목에서 나왔다. ship 이 막지 못한 원인은 두 가지다. 줄수 상한은 긴 줄과 한 줄씩 쌓인 «이전 업데이트» 불릿으로 우회되고, 글자수 상한(METH-149)은 경고만 낸다. 기존 rotate 는 Recent Changes 절만 다뤄서 이런 문서에는 옮길 것이 거의 없었다. 사본으로 미리 돌린 결과는 56,008자가 13,124자, 40,028자가 10,336자, 41,071자가 5,777자였다(60일 기준). 실제 문서에 돌려 보고 두 가지를 보완했다. «**이름**: 값» 꼴 상태 줄은 확정 날짜가 오래돼도 남기고, 줄이 빠진 자리에 겹친 빈 줄은 하나로 줄인다(테스트 1개 추가). 보완 뒤 수치는 13,338자, 10,453자, 6,633자다. 글자수 상한을 막는 쪽으로 올리는 것은 이 회전을 다운스트림에 돌린 뒤 따로 판단한다. 2026-12-08 원격 있는 다운스트림 12곳에 전파했다(origin 대조).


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

### METH-113 · 기존 앱 retrofit 지원 (init non-empty 우회 자동화)
- **mode**: fullstack
- **change-class**: A
- **owner**: AI + Human
- **acceptance criteria**:
  - [ ] `init`이 비어있지 않은 디렉터리를 거부하는 현재 동작을, 기존 앱에 방법론을 얹는 공식 경로로 보완 (예: `methodology.py apply-existing <path>` 또는 `init --into-existing`)
  - [ ] 충돌 파일(CLAUDE.md·.gitignore) 자동 보존/병합 — 기존 CLAUDE.md는 `00_briefs/reference/`로 이관, .gitignore는 관리 블록 append
  - [ ] 코드 폴더 관례 감지(예: `app/` 존재 시 빈 `src/` 생성 생략)
- **notes**: grooman(11번째 다운스트림) 적용 시 임시 staging init 후 수동 복사·병합으로 우회한 마찰에서 도출. 관찰로그 `2026-07-21_grooman-methodology-bootstrap.md`(friction: init-nonempty-refusal) 참조. 기존 앱을 방법론으로 편입하는 수요가 재발하면 승급. 2026-12-09 재발: 운영 중인 저장소 한 곳에 같은 우회(임시 폴더 init 뒤 없는 파일만 복사)로 적용했다. 겹친 파일은 CLAUDE.md 와 .gitignore 둘뿐이었고, 기존 CLAUDE.md 는 지우지 않고 문서 폴더로 옮겨 가져오기 줄(@경로)로 연결했다. 타입 검사 때문에 임시 워크트리에 의존성 설치가 필요했다. 승급 조건을 채워 Ready 로 올린다.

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

### METH-159 · rotate 에 날짜 지난 줄 회전 추가 (`--stale-days`)
- **mode**: fullstack / **change-class**: A / **owner**: AI
- **acceptance criteria**:
  - [x] `rotate --stale-days N` 은 HANDOFF 에서 줄에 적힌 가장 늦은 날짜가 N일보다 오래된 줄만 `live-archive/` 로 옮긴다. 요약하지 않고 원문 그대로 옮긴다. 기본은 꺼짐
  - [x] 제목, 인용, 표, 빈 줄, 날짜 없는 줄, 상태 키 줄, 그리고 Blockers, Open Issues, Open Decisions, Active Links, Recent Changes 절은 남긴다
  - [x] 옮긴 자리에 안내 줄 하나를 남긴다. 두 번 돌려도 더 옮기지 않는다
  - [x] 테스트 3개(옮길 줄 선별, 무손실과 멱등, 연도 없는 날짜 추론), 전체 스위트 통과
- **notes**: METH-158 의 재발 방지 항목에서 나왔다. ship 이 막지 못한 원인은 두 가지다. 줄수 상한은 긴 줄과 한 줄씩 쌓인 «이전 업데이트» 불릿으로 우회되고, 글자수 상한(METH-149)은 경고만 낸다. 기존 rotate 는 Recent Changes 절만 다뤄서 이런 문서에는 옮길 것이 거의 없었다. 사본으로 미리 돌린 결과는 56,008자가 13,124자, 40,028자가 10,336자, 41,071자가 5,777자였다(60일 기준). 실제 문서에 돌려 보고 두 가지를 보완했다. «**이름**: 값» 꼴 상태 줄은 확정 날짜가 오래돼도 남기고, 줄이 빠진 자리에 겹친 빈 줄은 하나로 줄인다(테스트 1개 추가). 보완 뒤 수치는 13,338자, 10,453자, 6,633자다. 글자수 상한을 막는 쪽으로 올리는 것은 이 회전을 다운스트림에 돌린 뒤 따로 판단한다. 2026-12-08 원격 있는 다운스트림 12곳에 전파했다(origin 대조).

### METH-157 · land «백그라운드» 규칙의 화면 폴더 오탐 제거
- **mode**: fullstack / **change-class**: A / **owner**: AI
- **acceptance criteria**:
  - [x] App Router 화면 폴더 이름(`app/**/queue/page.tsx` 등)은 «백그라운드 작업, 큐» 규칙에서만 제외. 조건 세 가지가 모두 맞아야 한다: 낱말이 `app/` 아래 폴더 이름에서만 걸림, `app/api/` 밖이고 `route.*` 가 아님, 그 폴더에 `page.*` 가 실제로 있음
  - [x] 하나라도 어긋나면 그대로 건다(삭제된 파일 포함). 양쪽 경계 테스트 2개, 전체 스위트 통과
  - [x] 캡슐 `lifeManager__2026-11-30_land-screen-route-queue` 수거
- **notes**: 다운스트림이 로컬에서 먼저 고치고 캡슐로 올린 패치를 그대로 받았다(코드 동일). 화면 저장 버튼만 바꾼 PR 이 Class B 로 거부된 실측이 근거다. 가드를 좁히는 변경이라 제외 조건을 넓히지 않았다. 다른 프레임워크의 화면 폴더는 여전히 걸린다. 전파는 머지 뒤 별도.

### METH-156 · 퇴역 다운스트림 표시 — 목록에서 제외
- **mode**: fullstack / **change-class**: A / **owner**: AI
- **acceptance criteria**:
  - [x] 버전 파일의 `"retired": true` 를 읽어 `_discover_downstreams` 가 그 폴더를 건너뛴다 — sync-all 표·전파·캡슐 수거 대상에서 모두 빠진다
  - [x] 깨진 버전 파일은 퇴역으로 보지 않는다(목록에 남겨 드러낸다) · 회귀 테스트 1
  - [x] 원격이 사라진 2곳에 표시 적용, METH-130 대상에서 제거
- **notes**: 다운스트림 목록은 파일이 아니라 디스크 스캔이라 «빼는» 수단이 없었다. 표시를 폴더 자신이 갖게 해 상류에는 이름을 적지 않는다. 되돌리려면 그 줄을 지운다. METH-155 를 휴면 repo 까지 전파하다 원격 없는 2곳을 발견(2026-11-26) — 원격 있는 휴면 5곳은 전파 완료, 그중 2곳은 옛 관찰 로그 `repeat_of` 형식 위반 9건을 고쳐 CI 를 살렸다.

### METH-155 · ship `--no-test --no-build` 조합 NameError 수정
- **mode**: fullstack / **change-class**: A / **owner**: AI
- **acceptance criteria**:
  - [x] 패키지 매니저 판정을 `_pkg_manager()` 로 빼 test·build 단계 진입 전에 한 번 정한다 — 두 단계를 모두 건너뛰어도 `tsc --noEmit` 최소 검증이 죽지 않는다
  - [x] npm 은 `npm exec -- tsc --noEmit`(`--` 없으면 `--noEmit` 이 npm 옵션으로 먹힌다)
  - [x] 회귀 테스트 3 — 매니저 판정 · tsc 명령 · `manager` 가 조건 블록 안에서 정해지면 실패. 전체 스위트 통과
- **notes**: 다운스트림 세션이 겪고 «상류에서 고칠 일»로 넘긴 건(2026-11-26). `package.json`·`tsconfig.json` 둘 다 있는 repo 에서만 난다. 실제 Node repo 에서 ship 을 끝까지 돌려 보지는 않았다. 전파는 머지 직후 활동 repo 에 sync — 결과는 각 repo 의 `.methodology-version` 적용 커밋으로 확인한다.


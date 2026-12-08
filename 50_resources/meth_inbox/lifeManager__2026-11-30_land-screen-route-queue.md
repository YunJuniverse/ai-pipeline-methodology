---
id: lifeManager__2026-11-30_land-screen-route-queue
origin_repo: lifeManager
type: tool-change
target: "tool/land"
refs:
  - "https://github.com/YunJuniverse/lifeManager/pull/324"
  - "60_tools/methodology.py"
  - "tests/unit/land-screen-route.test.ts"
friction_ref: null
created: 2026-11-30T06:22:45Z
---

## 제안
land 의 «백그라운드 작업·큐» 경로 트리거가 Next.js App Router 화면 폴더 이름(app/**/queue/page.tsx)을 작업 큐로 오인한다. page.* 가 있는 app/ 화면 폴더(api·route.* 제외)는 이 트리거에서만 빼자 — 다운스트림 로컬 패치·테스트 있음

## 근거
- 화면 저장 버튼만 바꾼 PR 이 queue/actions.ts·queue/page.tsx 2건으로 Class B 거부


# HANDOFF Recent Changes 아카이브 — 2026-12-08 rotate (2건)

- 2026-11-25 — **METH-154 전파 7/7**: 활동 repo 만, 격리 워크트리 → 브랜치 PR → land. 기록 커밋 0건(ADR-007 D1 실증). 휴면 6곳은 boot 알림에 맡김.
- 2026-11-25 — **METH-152(ADR-007)**: land 머지 기록 커밋 폐지(Done 전이는 작업 PR 안에, main 직push 예외 삭제) · sync-all 휴면 repo skip · boot 상류 버전 차이 알림 · 슬림화는 METH-153. 근거: 전 repo 30일 커밋 집계.

---

# HANDOFF Recent Changes 아카이브 — 2026-12-08 rotate (2건)

- 2026-11-25 — **METH-153 전파 7/7**: 활동 repo, 브랜치 PR → land → origin 대조. 한글 경로 quotepath 로 경로 검사 오탐 1회(C-004 재발).
- 2026-11-25 — **METH-153 CLAUDE.md §2 슬림화**: 11.3KB → 3.8KB. 도구가 막는 규칙은 포인터로, 절차 정본은 **지침 31**(신설)·03 §5.3·briefs/outbox README.

---

# HANDOFF Recent Changes 아카이브 — 2026-12-08 rotate (1건)

- 2026-11-26 — **METH-155**: ship `--no-test --no-build` 조합에서 tsc 단계가 `manager` 미정의로 죽던 버그 수정(다운스트림 신고). npm 의 `exec --` 누락도 함께. 머지된 브랜치 108개·워크트리 1개 정리.

---

# HANDOFF Recent Changes 아카이브 — 2026-12-08 rotate (1건)

- 2026-11-26 — **METH-156**: 버전 파일 `"retired": true` 로 다운스트림 목록에서 제외(원격 없는 2곳 적용). METH-155 는 활동 7곳 + 원격 있는 휴면 5곳 전파 완료.

---

# HANDOFF Recent Changes 아카이브 — 2026-12-08 rotate (1건)

- 2026-12-08: **METH-157** land 의 «백그라운드» 규칙이 App Router 화면 폴더 이름(queue, jobs)을 작업 큐로 오인하던 오탐 제거. 다운스트림 캡슐 1건 수거, 패치는 그대로 수용.

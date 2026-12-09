#!/usr/bin/env python3
"""init --into-existing 단위 테스트 (의존성 없음. python3 tests/test_init_into_existing.py).

이미 코드가 있는 폴더에 방법론을 얹을 때 지켜야 하는 것을 검증한다.
기존 파일은 덮어쓰지 않고, 규칙 문서는 옮겨서 연결하고, 코드 폴더 관례를 존중한다.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import sys
import tempfile
from pathlib import Path

import importlib.util

_spec = importlib.util.spec_from_file_location(
    "methodology",
    Path(__file__).resolve().parent.parent / "60_tools" / "methodology.py",
)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

OLD_RULES = "# 우리 팀 규칙\n\n- 커밋 전에 린트를 돌린다\n"
RULES_REL = "00_briefs/reference/project-rules.md"


def _args(path: Path, **over: object) -> argparse.Namespace:
    base = {"path": str(path), "type": "fullstack", "label": "demo",
            "into_existing": True, "dry_run": False}
    base.update(over)
    return argparse.Namespace(**base)


def _run(args: argparse.Namespace) -> tuple[int, str]:
    out, errs = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(errs):
        rc = m.cmd_init(args)
    return rc, out.getvalue() + errs.getvalue()


def _existing_app(root: Path) -> Path:
    d = root / "app-repo"
    (d / "app").mkdir(parents=True)
    (d / "app" / "main.ts").write_text("export const x = 1\n")
    (d / "package.json").write_text("{}\n")
    (d / "CLAUDE.md").write_text(OLD_RULES)
    (d / ".gitignore").write_text("node_modules/\n.env\n")
    return d


def _snapshot(d: Path) -> dict[str, bytes]:
    return {p.relative_to(d).as_posix(): p.read_bytes() for p in d.rglob("*") if p.is_file()}


def test_plain_init_still_refuses_nonempty_and_points_to_flag() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        before = _snapshot(d)
        rc, out = _run(_args(d, into_existing=False))
        assert rc == 1, rc
        assert "--into-existing" in out, out
        assert _snapshot(d) == before


def test_existing_rules_are_moved_and_linked() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        rc, out = _run(_args(d))
        assert rc == 0, out
        assert (d / RULES_REL).read_text() == OLD_RULES
        for name in ("CLAUDE.md", "AGENTS.md"):
            text = (d / name).read_text()
            assert "methodology:managed:start" in text, name
            assert "demo" in text and "[PROJECT_NAME]" not in text, name
            assert f"@{RULES_REL}" in text, name


def test_rules_link_survives_sync_merge() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        _run(_args(d))
        upstream = m.read_text(m.METHODOLOGY_ROOT / "CLAUDE.md")
        merged, _ = m.merge_managed(upstream, m.read_text(d / "CLAUDE.md"))
        assert f"@{RULES_REL}" in merged


def test_both_rule_files_are_kept_apart() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        (d / "AGENTS.md").write_text("# codex 규칙\n")
        rc, out = _run(_args(d))
        assert rc == 0, out
        assert (d / RULES_REL).read_text() == OLD_RULES
        agents_rel = "00_briefs/reference/project-rules-agents.md"
        assert (d / agents_rel).read_text() == "# codex 규칙\n"
        assert f"@{agents_rel}" in (d / "AGENTS.md").read_text()
        assert f"@{agents_rel}" in (d / "CLAUDE.md").read_text()


def test_occupied_rules_destination_is_not_overwritten() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        (d / "00_briefs" / "reference").mkdir(parents=True)
        (d / RULES_REL).write_text("이미 있던 문서\n")
        rc, out = _run(_args(d))
        assert rc == 0, out
        assert (d / RULES_REL).read_text() == "이미 있던 문서\n"
        moved = [p for p in (d / "00_briefs" / "reference").glob("project-rules*.md")
                 if p.read_text() == OLD_RULES]
        assert len(moved) == 1, moved
        assert f"@00_briefs/reference/{moved[0].name}" in (d / "CLAUDE.md").read_text()


def test_gitignore_keeps_own_rules_and_gets_block() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        _run(_args(d))
        text = (d / ".gitignore").read_text()
        assert text.startswith("node_modules/\n.env\n"), text
        assert m.GITIGNORE_BLOCK_START in text and "dashboard.html" in text


def test_existing_files_are_never_overwritten() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        mine = {
            "ONBOARDING.md": "우리 온보딩\n",                       # shared 경로와 겹침
            "HANDOFF.md": "우리 인수인계\n",                        # init_files 와 겹침
            ".github/PULL_REQUEST_TEMPLATE.md": "우리 PR 양식\n",
            "40_dev/README.md": "우리 개발 문서\n",                 # init_paths 와 겹칠 수 있는 자리
        }
        for rel, body in mine.items():
            (d / rel).parent.mkdir(parents=True, exist_ok=True)
            (d / rel).write_text(body)
        rc, out = _run(_args(d))
        assert rc == 0, out
        for rel, body in mine.items():
            assert (d / rel).read_text() == body, rel
        assert "ONBOARDING.md" in out and "HANDOFF.md" in out, out
        assert (d / "app" / "main.ts").read_text() == "export const x = 1\n"


def test_code_dir_convention_skips_empty_src() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        (d / "e2e").mkdir()
        _run(_args(d))
        assert not (d / "src").exists()
        assert not (d / "tests").exists()


def test_src_and_tests_created_when_no_code_dir() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp) / "docs-only"
        d.mkdir()
        (d / "README.md").write_text("# hi\n")
        rc, out = _run(_args(d))
        assert rc == 0, out
        assert (d / "src").is_dir() and (d / "tests" / "unit").is_dir()
        assert (d / "README.md").read_text() == "# hi\n"


def test_planning_only_never_creates_code_dirs() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp) / "docs-only"
        d.mkdir()
        (d / "README.md").write_text("# hi\n")
        _run(_args(d, type="planning-only"))
        assert not (d / "src").exists() and not (d / "tests").exists()


def test_already_applied_repo_is_refused() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        (d / m.VERSION_FILE_NAME).write_text('{"methodology_version": "v4.0"}')
        before = _snapshot(d)
        rc, out = _run(_args(d))
        assert rc == 1 and "sync" in out, out
        assert _snapshot(d) == before


def test_dry_run_writes_nothing_and_reports_plan() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        before = _snapshot(d)
        rc, out = _run(_args(d, dry_run=True))
        assert rc == 0, out
        assert _snapshot(d) == before
        assert RULES_REL in out, out
        assert not (d / "00_briefs").exists()


def test_dry_run_requires_into_existing() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp) / "new"
        rc, out = _run(_args(d, into_existing=False, dry_run=True))
        assert rc == 1 and "--into-existing" in out, out
        assert not d.exists()


def test_result_is_syncable_and_meta_free() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = _existing_app(Path(tmp))
        _run(_args(d))
        assert m.load_version_file(d).get("project_label") == "demo"
        assert not (d / "70_meta").exists()
        assert not list((d / "40_dev" / "adr").glob("ADR-[0-9][0-9][0-9]-*"))
        assert (d / "60_tools" / "methodology.py").is_file()
        assert (d / "TODO.md").is_file() and (d / ".ai" / "checkpoint.md").is_file()


def test_missing_target_is_refused() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp) / "nope"
        rc, out = _run(_args(d))
        assert rc == 1, out
        assert not d.exists()


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"  ok   {t.__name__}")
        except AssertionError as e:
            failed += 1
            print(f"  FAIL {t.__name__}: {e}")
        except Exception as e:  # noqa: BLE001 (테스트 러너 경계)
            failed += 1
            print(f"  ERR  {t.__name__}: {type(e).__name__}: {e}")
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

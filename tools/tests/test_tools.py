import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
ROOT = TOOLS.parent
sys.path[:0] = [str(TOOLS), str(ROOT / "plugins/core/skills/track-work/scripts")]

import install  # noqa: E402
from _common import dump_frontmatter, split_frontmatter  # noqa: E402

import importlib.util  # noqa: E402

spec = importlib.util.spec_from_file_location("task_board", ROOT / "plugins/core/skills/track-work/scripts/board.py")
board = importlib.util.module_from_spec(spec)
spec.loader.exec_module(board)

TASK = """---
id: {id}
title: Something
status: {status}
owner: implementer
reviewer: {reviewer}
depends_on: [{deps}]
paths: [{paths}]
{extra}acceptance:
  - {{id: AC1, check: "x", expect: "y"}}
---
{body}
"""


def quiet(func, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = func(*args)
    return code, out.getvalue()


class FrontmatterTest(unittest.TestCase):
    def test_round_trip_keeps_awkward_values(self):
        front = {"name": "a", "description": 'Covers six: "one" # two', "license": "MIT", "metadata": {"source": "original"}}
        again, body = split_frontmatter(dump_frontmatter(front) + "\nBody\n")
        self.assertEqual(again, front)
        self.assertEqual(body, "\nBody\n")

    def test_missing_block_is_an_error(self):
        with self.assertRaises(ValueError):
            split_frontmatter("# No frontmatter")


class BoardTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "tasks").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def task(self, tid, status="todo", deps="", paths="", reviewer="code-reviewer", body="", extra=""):
        text = TASK.format(id=tid, status=status, deps=deps, paths=paths, reviewer=reviewer, body=body, extra=extra)
        (self.root / "tasks" / f"{tid}-x.md").write_text(text)

    def run_board(self, *args):
        return quiet(board.main, ["--root", str(self.root), *args])

    def test_done_needs_evidence(self):
        self.task("T-0001", "done")
        self.assertIn("done without evidence for AC1", self.run_board()[1])
        self.task("T-0001", "done", body='- {ac: AC1, ran: "x", result: "ok"}')
        self.assertEqual(self.run_board()[0], 0)

    def test_blocked_needs_a_reason(self):
        self.task("T-0001", "blocked")
        self.assertEqual(self.run_board()[0], 1)
        self.task("T-0001", "blocked", extra="blocked_on: access from Dana\n")
        self.assertEqual(self.run_board()[0], 0)
        self.assertIn("access from Dana", (self.root / "BOARD.md").read_text())

    def test_active_tasks_may_not_share_paths(self):
        self.task("T-0001", "in_progress", paths="src/api/**")
        self.task("T-0002", "in_progress", paths="src/api/auth.py")
        self.assertIn("both active", self.run_board()[1])
        self.task("T-0002", "in_progress", paths="src/web/**")
        self.assertEqual(self.run_board()[0], 0)

    def test_cycles_are_reported(self):
        self.task("T-0001", deps="T-0002")
        self.task("T-0002", deps="T-0001")
        self.assertIn("dependency cycle", self.run_board()[1])

    def test_check_notices_a_stale_board_and_writes_nothing(self):
        self.task("T-0001")
        self.assertEqual(self.run_board("--check")[0], 1)
        self.assertFalse((self.root / "BOARD.md").exists())
        self.run_board()
        self.assertEqual(self.run_board("--check")[0], 0)

    def test_new_numbers_from_the_highest_task(self):
        self.task("T-0007")
        code, out = self.run_board("new", "Fix: the thing")
        self.assertEqual(code, 0)
        self.assertIn("T-0008-fix-the-thing.md", out)
        self.assertEqual(self.run_board()[0], 0)


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_install(self, *args):
        return quiet(install.main, [str(self.app), *args])

    def test_copilot_layout_then_remove_leaves_nothing(self):
        self.run_install("--packs", "core")
        self.assertTrue((self.app / ".github/skills/handoff/SKILL.md").exists())
        self.assertTrue((self.app / ".github/agents/orchestrator.agent.md").exists())
        self.run_install("--remove")
        self.assertEqual([p for p in self.app.rglob("*") if p.is_file()], [])

    def test_claude_layout(self):
        self.run_install("--packs", "core", "--tool", "claude")
        self.assertTrue((self.app / ".claude/agents/orchestrator.md").exists())

    def test_adding_a_pack_keeps_the_first(self):
        self.run_install("--packs", "core")
        self.run_install("--packs", "principal")
        self.assertTrue((self.app / ".github/skills/handoff/SKILL.md").exists())
        self.assertTrue((self.app / ".github/skills/rfc/SKILL.md").exists())

    def test_edited_files_are_kept(self):
        self.run_install("--packs", "core")
        mine = self.app / ".github/skills/handoff/SKILL.md"
        mine.write_text("mine")
        self.assertIn("kept 1", self.run_install("--packs", "core")[1])
        self.run_install("--remove")
        self.assertEqual(mine.read_text(), "mine")

    def test_existing_files_are_not_replaced(self):
        mine = self.app / ".github/agents/researcher.agent.md"
        mine.parent.mkdir(parents=True)
        mine.write_text("mine")
        self.run_install("--packs", "core")
        self.assertEqual(mine.read_text(), "mine")
        self.run_install("--packs", "core", "--remove")
        self.assertEqual(mine.read_text(), "mine")

    def test_dry_run_writes_nothing(self):
        self.run_install("--packs", "all", "--dry-run")
        self.assertEqual(list(self.app.iterdir()), [])


class ValidatorTest(unittest.TestCase):
    def test_bad_skill_is_rejected(self):
        import subprocess
        done = subprocess.run([sys.executable, str(TOOLS / "validate.py"), str(ROOT / "evals/fixtures/bad-skill")], capture_output=True, text=True)
        self.assertEqual(done.returncode, 1)
        for problem in ("argument-hint", "Bad_Skill", "no license", "metadata needs source"):
            self.assertIn(problem, done.stdout)


if __name__ == "__main__":
    unittest.main()

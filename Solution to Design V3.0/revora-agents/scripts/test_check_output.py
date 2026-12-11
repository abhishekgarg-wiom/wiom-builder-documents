#!/usr/bin/env python3
"""Tests for check_output.py and sync_copies.py.

Run: python3 -m unittest discover -s "Solution to Design V3.0/revora-agents/scripts" -v
Each test breaks a copy of the synthetic fixture (fixtures/run/) on purpose and
confirms the check fails, so a check that passes everything is caught.
"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECK = HERE / "check_output.py"
FIX = HERE / "fixtures" / "run"
NOTE = "handoff-guide-s2d-prd-trace-20261126-1400.md"


def run(*args):
    p = subprocess.run([sys.executable, str(CHECK), *map(str, args)], capture_output=True, text=True)
    return p.returncode, p.stdout


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.run_dir = self.tmp / "run"
        shutil.copytree(FIX, self.run_dir)
        self.note = self.run_dir / NOTE
        self.state = self.run_dir / "run-state.md"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def edit(self, path, old, new):
        t = path.read_text(encoding="utf-8")
        self.assertIn(old, t, f"fixture lacks {old!r}")
        path.write_text(t.replace(old, new, 1), encoding="utf-8")


class Handoff(Base):
    def test_fixture_passes(self):
        code, out = run("handoff", self.note, "--run-dir", self.run_dir)
        self.assertEqual(code, 0, out)

    def test_wrong_next_for_skill(self):
        self.edit(self.note, "Next: critic:prd", "Next: builder:build")
        code, out = run("handoff", self.note)
        self.assertEqual(code, 1)
        self.assertIn("not a value s2d-prd-trace may write", out)

    def test_storyboard_writes_the_workflow_runs_note(self):
        """Steps 6 and 8 run s2d-solution-workflow then s2d-storyboard; the storyboard's note routes."""
        self.edit(self.note, "skill: s2d-prd-trace", "skill: s2d-storyboard")
        self.edit(self.note, "Next: critic:prd", "Next: critic:workflow")
        code, out = run("handoff", self.note)
        self.assertEqual(code, 0, out)
        self.edit(self.note, "skill: s2d-storyboard", "skill: s2d-solution-workflow")
        code, out = run("handoff", self.note)
        self.assertEqual(code, 1)
        self.assertIn("not a value s2d-solution-workflow may write", out)

    def test_review_canvas_routes(self):
        """v1.5 (RV-25): pass F builds nothing; the Guide's review canvas routes to values or the hand-over."""
        self.edit(self.note, "skill: s2d-prd-trace", "skill: s2d-review-canvas")
        for nxt in ("critic:values", "builder:handoff", "guide:design"):
            t = self.note.read_text(encoding="utf-8").rsplit("Next: ", 1)[0] + f"Next: {nxt}\n"
            self.note.write_text(t, encoding="utf-8")
            code, out = run("handoff", self.note)
            self.assertEqual(code, 0, out)

    def test_builder_prototype_never_routes_to_pass_f_values(self):
        """v1.5 (RV-25): the Builder's prototype is E9 only, so critic:values is refused."""
        self.edit(self.note, "agent: guide", "agent: builder")
        self.edit(self.note, "skill: s2d-prd-trace", "skill: s2d-prototype")
        self.edit(self.note, "Next: critic:prd", "Next: critic:values")
        code, out = run("handoff", self.note)
        self.assertEqual(code, 1)
        self.assertIn("not a value s2d-prototype may write", out)

    def test_blocked_is_always_allowed(self):
        self.edit(self.note, "Next: critic:prd", "Next: blocked: cannot read contracts.md from the repo")
        code, out = run("handoff", self.note)
        self.assertEqual(code, 0, out)

    def test_failed_self_check(self):
        self.edit(self.note, "self-check: passed", "self-check: failed: trace check fails")
        self.assertEqual(run("handoff", self.note)[0], 1)

    def test_blocked_note_may_carry_failed_self_check(self):
        self.edit(self.note, "self-check: passed", "self-check: failed: trace check fails")
        self.edit(self.note, "Next: critic:prd", "Next: blocked: cannot pass s2dcheck trace")
        code, out = run("handoff", self.note)
        self.assertEqual(code, 0, out)

    def test_skill_of_another_agent(self):
        self.edit(self.note, "skill: s2d-prd-trace", "skill: s2d-build")
        code, out = run("handoff", self.note)
        self.assertEqual(code, 1)
        self.assertIn("is not one of the guide's skills", out)

    def test_missing_heading(self):
        self.edit(self.note, "## Checks run\n", "## Checks\n")
        self.assertEqual(run("handoff", self.note)[0], 1)

    def test_wrong_columns(self):
        self.edit(self.note, "| File | What | Version or SHA-256 |", "| File | What |")
        self.assertEqual(run("handoff", self.note)[0], 1)

    def test_dash_row_in_empty_table(self):
        self.edit(self.note, "| ID | Question | For | Recommended |\n| --- | --- | --- | --- |\n",
                  "| ID | Question | For | Recommended |\n| --- | --- | --- | --- |\n| — | — | — | — |\n")
        self.assertEqual(run("handoff", self.note)[0], 1)

    def test_missing_file_with_run_dir(self):
        (self.run_dir / "PRD_TRACE.md").unlink()
        code, out = run("handoff", self.note, "--run-dir", self.run_dir)
        self.assertEqual(code, 1)
        self.assertIn("PRD_TRACE.md", out)

    def test_two_next_lines(self):
        self.edit(self.note, "## Done\n", "## Done\nNext: critic:prd\n")
        self.assertEqual(run("handoff", self.note)[0], 1)

    def test_notebook_block_required(self):
        self.edit(self.note, "```text\n", "```\n")
        self.assertEqual(run("handoff", self.note)[0], 1)

    def test_usage_error(self):
        self.assertEqual(run("handoff")[0], 2)


class RunState(Base):
    def test_fixture_passes(self):
        code, out = run("run-state", self.state)
        self.assertEqual(code, 0, out)

    def test_counter_over_cap(self):
        self.edit(self.state, "trace-loops 0/2", "trace-loops 3/2")
        self.assertEqual(run("run-state", self.state)[0], 1)

    def test_dash_for_none(self):
        self.edit(self.state, "workflow none", "workflow —")
        self.assertEqual(run("run-state", self.state)[0], 1)

    def test_lines_out_of_order(self):
        self.edit(self.state, "Builder: Test Designer\nPRD owner: Example PM\n", "PRD owner: Example PM\nBuilder: Test Designer\n")
        self.assertEqual(run("run-state", self.state)[0], 1)

    def test_bad_status(self):
        self.edit(self.state, "Status: active", "Status: running")
        self.assertEqual(run("run-state", self.state)[0], 1)

    def test_v2_lock_authority_line_fails(self):
        self.edit(self.state, "Owners csp: Vikash Singh, Saad Beg, Saurav Keshari · builder is not an owner",
                  "Lock authority: CSP Test Designer · Customer n/a")
        code, out = run("run-state", self.state)
        self.assertEqual(code, 1)
        self.assertIn("Lock authority", out)

    def test_two_apps_need_two_owners_lines(self):
        self.edit(self.state, "App: csp · now: csp · order: n/a", "App: csp + customer · now: csp · order: csp, customer")
        self.assertEqual(run("run-state", self.state)[0], 1)
        self.edit(self.state, "builder is not an owner\n",
                  "builder is not an owner\nOwners customer: Rukmum Vatsalya, Abhishek Garg · builder is an owner\n")
        code, out = run("run-state", self.state)
        self.assertEqual(code, 0, out)

    def test_owners_line_needs_builder_clause(self):
        self.edit(self.state, " · builder is not an owner", "")
        self.assertEqual(run("run-state", self.state)[0], 1)

    def test_owners_line_for_another_app_fails(self):
        self.edit(self.state, "Owners csp:", "Owners customer:")
        self.assertEqual(run("run-state", self.state)[0], 1)


class Copies(unittest.TestCase):
    def test_every_skill_carries_matching_copies(self):
        p = subprocess.run([sys.executable, str(HERE / "sync_copies.py")], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout)

    def test_skill_frontmatter(self):
        import re
        root = HERE.parent
        skills = sorted(root.glob("*/skills/*/SKILL.md"))
        self.assertEqual(len(skills), 21)
        for f in skills:
            t = f.read_text(encoding="utf-8")
            m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", t)
            self.assertIsNotNone(m, f"{f}: frontmatter")
            name, desc = m.groups()
            self.assertEqual(name, f.parent.name, f"{f}: name must match the folder")
            self.assertNotIn(": ", desc, f"{f}: no ': ' in a description (it breaks the skill in Revora)")
            self.assertIn("Use when", desc, f"{f}: description names its trigger")


if __name__ == "__main__":
    unittest.main()

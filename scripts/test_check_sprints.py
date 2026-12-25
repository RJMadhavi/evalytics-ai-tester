import shutil
import tempfile
import unittest
from pathlib import Path

from check_sprints import ROOT, FIELDS, check


class Records(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.folder = self.root / "sprints/sprint-05"
        for number in range(5):
            name = f"sprint-{number:02}"
            shutil.copytree(ROOT / "sprints" / name, self.root / "sprints" / name)

    def test_absent_sprint(self):
        self.assertTrue(check(self.root, "sprint-05"))

    def test_active_and_close(self):
        self.folder.mkdir()
        plan = self.folder / "plan.md"
        plan.write_text("Lifecycle: active\nGoal")
        (self.folder / "notes.md").write_text("Planning session")
        (self.folder / "burndown.csv").write_text(",".join(FIELDS) + "\n2026-12-25,,,,,,,unknown\n")
        self.assertEqual(check(self.root), [])
        self.assertEqual(len(check(self.root, "claude/sprint-05-close")), 2)
        plan.write_text("Lifecycle: closed")
        self.assertEqual(len(check(self.root)), 2)
        (self.folder / "review.md").write_text("Outcomes")
        (self.folder / "retro.md").write_text("  ")
        self.assertEqual(len(check(self.root)), 1)
        (self.folder / "retro.md").write_text("Action")
        self.assertEqual(check(self.root), [])

    def test_invalid_effort(self):
        path = self.root / "sprints/sprint-02/burndown.csv"
        for hours in ("-1", "NaN", "unknown"):
            path.write_text(f"date,actual_hours,hours_remaining,notes\n2026-12-12,{hours},,partial\n")
            self.assertTrue(check(self.root))

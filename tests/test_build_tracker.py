"""Tests for build_tracker.py. Run: python3 -m unittest discover -s tests"""
import datetime as dt
import io
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "skills", "job-tracker", "scripts"))
import build_tracker as bt  # noqa: E402

TODAY = dt.date(2026, 12, 18)


class TrackerTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        shutil.copytree(os.path.join(HERE, "fixtures", "Jobs"), os.path.join(self.dir, "Jobs"))
        self.jobs = os.path.join(self.dir, "Jobs")
        with redirect_stdout(io.StringIO()) as out:
            self.summary = bt.build(self.jobs, TODAY)
        self.printed = out.getvalue()
        self.md = self.read()

    def read(self):
        with open(os.path.join(self.jobs, "Tracker.md"), encoding="utf-8") as fh:
            return fh.read()

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_skips_non_applications(self):
        self.assertIn("8 applications", self.summary)
        self.assertNotIn("Random note", self.md)

    def test_counts(self):
        # submitted = all except the saved one; live = applied x2 + technical
        self.assertIn("7 submitted", self.summary)
        self.assertIn("3 live", self.summary)
        self.assertIn("1 interviews", self.summary)

    def test_overdue_follow_up(self):
        self.assertIn("1 overdue", self.summary)
        section = self.md.split("## Overdue follow-ups")[1].split("##")[0]
        self.assertIn("Acme", section)
        self.assertIn("| 8 |", section)          # 2026-12-10 → 8 days overdue
        self.assertNotIn("Initech", section)     # follow-up still in the future

    def test_flags(self):
        flags = self.md.split("## Flags")[1].split("##")[0]
        self.assertIn("Referral ratio 14%", flags)                       # 1 of 7
        self.assertIn("Every submitted 'working-student' application was rejected", flags)
        self.assertNotIn("No interviews", flags)                         # there is one

    def test_no_interview_flag(self):
        apps = os.path.join(self.jobs, "Applications")
        os.remove(os.path.join(apps, "Initech - ML Engineer.md"))
        with redirect_stdout(io.StringIO()):
            bt.build(self.jobs, TODAY)
        md = self.read()
        self.assertIn("No interviews after 6 submissions", md)

    def test_match_bands(self):
        section = self.md.split("## Match score vs outcome")[1].split("## By track")[0]
        self.assertIn("| 85–100 | 1 | 0% | 100% |", section)   # Globex 90, rejected pre-human
        self.assertIn("| 70–84 | 2 | 50% | 0% |", section)    # Acme 82, Initech 71 (technical)

    def test_frontmatter_problems_reported(self):
        self.assertIn("match should be a bare number", self.md)
        self.assertIn("frontmatter problems", self.summary)
        # quoted date still parsed
        self.assertIn("| 2026-12-14 |", self.md)

    def test_obsidian_links(self):
        self.assertIn("[[Applications/Acme - Data Analyst\\|Acme]]", self.md)

    def test_one_line_summary(self):
        self.assertEqual(len(self.printed.strip().splitlines()), 1)


if __name__ == "__main__":
    unittest.main()

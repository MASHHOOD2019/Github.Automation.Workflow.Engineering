import sys, unittest
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from setup import build
from daily_plan import tracks_for
from profile_sections import render
class TestTemplate(unittest.TestCase):
    def test_setup_parameterized(self):
        cfg = build("friend123", "Friend", "Builds daily")
        self.assertEqual(cfg["owner"], "friend123")
        self.assertIn("cybersecurity", cfg["tracks_a_day"])
    def test_setup_rejects_placeholder(self):
        with self.assertRaises(ValueError): build("YOUR_GITHUB_USERNAME", "", "")
    def test_ab_days(self):
        cfg = build("friend123", "", "")
        self.assertEqual(len(tracks_for(cfg, date(2026,12,29))), 7)
        self.assertEqual(len(tracks_for(cfg, date(2026,12,30))), 6)
    def test_render_evidence_only(self):
        cfg = build("friend123", "Friend", "Tag")
        out = render(cfg, {"stack":["Python"],"merged_prs":[{"repo":"a/b","url":"https://x"}],"open_prs":[],"projects":[]})
        self.assertIn("Merged contributor", out); self.assertIn("Python", out)
if __name__ == "__main__": unittest.main()

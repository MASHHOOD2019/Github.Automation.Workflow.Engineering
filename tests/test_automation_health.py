import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from automation_health import validate, find_secret_keys

GOOD = {"owner": "someuser", "tracks_a_day": ["python"], "tracks_b_day": ["rust"],
        "loops": {"profile_update": "23:46"}}

class TestHealth(unittest.TestCase):
    def test_good_config(self): self.assertEqual(validate(GOOD), [])
    def test_duplicate_tracks(self):
        bad = dict(GOOD, tracks_a_day=["python", "python"])
        self.assertTrue(any("duplicates" in e for e in validate(bad)))
    def test_bad_time(self):
        bad = dict(GOOD, loops={"x": "25:99"})
        self.assertTrue(any("invalid time" in e for e in validate(bad)))
    def test_secret_rejected(self):
        self.assertEqual(find_secret_keys({"a": {"token": "x"}}), ["a.token"])

if __name__ == "__main__": unittest.main()

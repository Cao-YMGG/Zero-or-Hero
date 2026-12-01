import json
import tempfile
import unittest
from pathlib import Path

from zoh import blind


class Masking(unittest.TestCase):
    def test_dates_and_years_are_masked(self):
        got = blind.mask("Microsoft Confirms USB Issues Following September 2026 Security Updates, due Oct. 14 or 11/20")
        self.assertNotIn("2026", got)
        self.assertNotIn("September", got)
        self.assertNotIn("Oct. 14", got)
        self.assertNotIn("11/20", got)
        self.assertIn("Microsoft Confirms USB Issues", got)

    def test_plain_words_survive(self):
        self.assertEqual(blind.mask("Mayo Clinic Marches On With AI"), "Mayo Clinic Marches On With AI")


class Baseline(unittest.TestCase):
    def test_buckets_follow_the_gap(self):
        self.assertEqual(blind.baseline(-1.5)["p_up"], 0.47)
        self.assertEqual(blind.baseline(0.0)["p_quiet"], 0.66)
        self.assertEqual(blind.baseline(0.5)["p_above_prev"], 0.69)
        self.assertEqual(blind.baseline(1.0)["p_up"], 0.57)          # +1.0 starts the top bucket


class Scoring(unittest.TestCase):
    def test_score_against_the_key(self):
        tmp = Path(tempfile.mkdtemp())
        key = {"a1": {"date": "2026-07-02", "prev_close": 100.0, "open": 100.5, "close": 101.0, "gap_0830": 0.5},
               "b2": {"date": "2026-07-09", "prev_close": 100.0, "open": 99.0, "close": 98.0, "gap_0830": -1.2}}
        (tmp / "key.json").write_text(json.dumps(key))
        answers = [{"id": "a1", "p_up": 0.6, "p_quiet": 0.7, "p_above_prev": 0.8, "why": "x"},
                   {"id": "b2", "p_up": 0.5, "p_quiet": 0.4, "p_above_prev": 0.2, "why": "y"},
                   {"id": "zz", "p_up": 0.9, "p_quiet": 0.9, "p_above_prev": 0.9}]       # not in the key: ignored
        res, lines = blind.score(tmp, answers)
        self.assertAlmostEqual(res["p_up"]["forecaster"], ((0.6 - 1) ** 2 + (0.5 - 0) ** 2) / 2)
        self.assertAlmostEqual(res["p_up"]["baseline"], ((0.53 - 1) ** 2 + (0.47 - 0) ** 2) / 2)
        self.assertEqual(res["p_quiet"]["n"], 2)
        self.assertTrue((tmp / "score.md").exists())


if __name__ == "__main__":
    unittest.main()


class Batches(unittest.TestCase):
    def test_no_two_days_in_a_batch_are_closer_than_the_spacing(self):
        all_days = [f"d{i:03d}" for i in range(64)]
        days = all_days[::2]                                   # 32 days, every other session
        groups = blind.batches(days, all_days, spacing=21, per=3)
        self.assertEqual(sorted(d for g in groups for d in g), sorted(days))
        for g in groups:
            self.assertLessEqual(len(g), 3)
            pos = sorted(all_days.index(d) for d in g)
            self.assertTrue(all(b - a >= 21 for a, b in zip(pos, pos[1:])))

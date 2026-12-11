import unittest
from datetime import date, timedelta

from zoh.research import dayrates


def sessions(n, start=date(2020, 1, 1)):
    out, d = [], start
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += timedelta(days=1)
    return out


class DayRates(unittest.TestCase):
    def setUp(self):
        n = dayrates.RUN_IN + 6
        self.days = sessions(n)
        self.closes = [100.0 + (0.5 if k % 2 else -0.5) for k in range(n)]
        self.opens = list(self.closes)
        # the last full evening: a -3% session, then a +1.5% gap that closes below its open
        i = n - 2
        self.opens[i], self.closes[i] = 100.0, 97.0
        self.opens[i + 1], self.closes[i + 1] = 97.0 * 1.015, 97.0 * 1.012

    def test_an_evening_records_what_the_next_session_did(self):
        r = dayrates.evenings(self.days, self.opens, self.closes)[-1]
        self.assertAlmostEqual(r["oc"], -3.0)
        self.assertAlmostEqual(r["gap"], 1.5)
        self.assertLess(r["next_oc"], 0)
        self.assertTrue(r["above_prev"])
        self.assertEqual(r["weekday"], date.fromisoformat(self.days[-1]).weekday())

    def test_gap_buckets_include_the_lower_bound_only(self):
        recs = [{"gap": g, "next_oc": 0.5, "above_prev": True} for g in (-1.0, -0.3, 0.3, 1.0, 0.99)]
        counts = [(lo, t["n"] if t else 0) for lo, _, t in dayrates.by_gap(recs)]
        self.assertEqual(counts, [(-9.0, 0), (-1.0, 1), (-0.3, 1), (0.3, 2), (1.0, 1)])

    def test_tally_counts_up_quiet_and_above_the_prior_close(self):
        recs = [{"next_oc": 0.4, "above_prev": True}, {"next_oc": -1.6, "above_prev": False},
                {"next_oc": 2.0, "above_prev": True}, {"next_oc": -0.2, "above_prev": False}]
        self.assertEqual(dayrates.tally(recs), {"n": 4, "up": 50, "quiet": 50, "above_prev": 50})
        self.assertIsNone(dayrates.tally([]))

    def test_the_big_down_group_needs_a_falling_month(self):
        recs = dayrates.evenings(self.days, self.opens, self.closes)
        g = dayrates.groups(recs, recs[-1]["weekday"])
        self.assertEqual([r["day"] for r in g["after open-to-close <= -2% in a falling month"]], [self.days[-2]])

    def test_the_next_session_after_a_friday_is_a_monday(self):
        self.assertEqual(dayrates.next_session_weekday("2026-12-11"), 0)
        self.assertEqual(dayrates.next_session_weekday("2026-12-10"), 4)


if __name__ == "__main__":
    unittest.main()

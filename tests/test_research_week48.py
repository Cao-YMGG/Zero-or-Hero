import unittest
from datetime import date

from zoh.research import line3, oversold_options as oo


class OversoldOptions(unittest.TestCase):
    def test_expiry_is_the_first_friday_two_weeks_out(self):
        self.assertEqual(oo.expiry_for(date(2026, 11, 25)), date(2026, 12, 11))   # Wednesday -> Friday 16 days on
        self.assertEqual(oo.expiry_for(date(2026, 11, 27)), date(2026, 12, 11))   # Friday -> exactly two weeks

    def test_signals_hold_one_position_and_exit_by_the_rule(self):
        closes = [100.0 + i * 0.1 for i in range(230)]          # a steady rise: above the 200-day average
        closes += [closes[-1] * f for f in (0.97, 0.95, 0.96, 1.0, 1.02, 1.03)]   # a sharp dip, then a rebound
        dates = [f"d{i:04d}" for i in range(len(closes))]
        got = oo.signals(dates, closes)
        self.assertTrue(got)
        i, j = got[0]
        self.assertGreater(j, i)
        self.assertLessEqual(j - i, oo.MAX_DAYS)


class Line3(unittest.TestCase):
    def row(self, direction, open_, entry, ext):
        return {"direction": direction, "open": str(open_), "entry": str(entry), "from_extreme_pct": ext}

    def test_groups(self):
        self.assertEqual(line3.group(self.row("call", 100, 103.5, "0.1")), "past 3%, at the extreme")
        self.assertEqual(line3.group(self.row("call", 100, 103.5, "0.8")), "past 3%, off the extreme")
        self.assertEqual(line3.group(self.row("put", 100, 96.0, "first")), "past 3%, off the extreme")
        self.assertEqual(line3.group(self.row("put", 100, 99.0, "0.0")), "within 3%, at the extreme")

    def test_nearest_expiry(self):
        self.assertEqual(line3.nearest_expiry("JPM", date(2026, 11, 24)), date(2026, 11, 27))
        self.assertEqual(line3.nearest_expiry("JPM", date(2026, 11, 27)), date(2026, 11, 27))


if __name__ == "__main__":
    unittest.main()

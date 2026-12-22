import unittest

from zoh.daygate import skip_reason


class DayGateTest(unittest.TestCase):
    def test_the_run_that_trades_the_day_is_not_skipped(self):
        self.assertEqual(skip_reason({"date": "2026-12-21", "done": False}, "2026-12-21", True), "")

    def test_first_run_of_a_day_with_yesterdays_state_is_not_skipped(self):
        self.assertEqual(skip_reason({"date": "2026-12-18", "done": True}, "2026-12-21", True), "")
        self.assertEqual(skip_reason({}, "2026-12-21", True), "")

    def test_a_late_run_after_the_day_is_done_is_skipped(self):
        # 2026-12-21: crons delivered at 16:18, 16:49, 16:50 and 16:52 ET each posted the close again.
        self.assertTrue(skip_reason({"date": "2026-12-21", "done": True}, "2026-12-21", True))

    def test_a_closed_market_is_skipped_whatever_the_state(self):
        self.assertTrue(skip_reason({"date": "2026-12-24", "done": True}, "2026-12-25", False))
        self.assertTrue(skip_reason({}, "2026-12-25", False))


if __name__ == "__main__":
    unittest.main()

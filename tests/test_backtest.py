import unittest

from zoh.backtest import regime_verdict


class RegimeVerdictTest(unittest.TestCase):
    def test_no_recent_trades(self):
        self.assertEqual(regime_verdict(0, 0.0, 0.3), "no recent trades")

    def test_under_five_recent_trades_gets_no_verdict(self):
        # 2026-12-20: three recent trades averaging +23% read "broken" on their odds alone.
        self.assertEqual(regime_verdict(3, 0.109, 0.317), "too few to say")
        self.assertEqual(regime_verdict(4, 0.9, 0.3), "too few to say")

    def test_five_or_more_recent_trades_are_judged_on_the_odds(self):
        self.assertEqual(regime_verdict(5, 0.30, 0.317), "holding up")
        self.assertEqual(regime_verdict(8, 0.20, 0.317), "fading")
        self.assertEqual(regime_verdict(8, 0.109, 0.317), "broken")


if __name__ == "__main__":
    unittest.main()

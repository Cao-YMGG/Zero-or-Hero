import unittest

from zoh.research.kelly import account, growth, kelly, without_best


class KellyTest(unittest.TestCase):
    def test_even_money_coin(self):
        # Thorp's example: p = 0.53 at even money gives f* = p - q = 0.06 and zero growth near 0.12
        rets = [1.0] * 53 + [-1.0] * 47
        f, fc = kelly(rets)
        self.assertAlmostEqual(f, 0.06, places=3)
        self.assertAlmostEqual(fc, 0.12, places=2)
        self.assertGreater(growth(rets, f), growth(rets, 0.03))
        self.assertLess(growth(rets, 0.2), 0)

    def test_uneven_payoff(self):
        # wins b = 2 with p = 0.4: f* = (bp - q) / b = 0.1
        f, _ = kelly([2.0] * 40 + [-1.0] * 60)
        self.assertAlmostEqual(f, 0.1, places=3)

    def test_no_edge_is_no_stake(self):
        self.assertEqual(kelly([1.0] * 45 + [-1.0] * 55), (0.0, 0.0))
        self.assertEqual(kelly([]), (0.0, 0.0))

    def test_one_trade_can_carry_the_average(self):
        rets = [9.0] + [-0.5] * 9          # average +0.45, nothing without its best trade
        self.assertGreater(kelly(rets)[0], 0)
        self.assertEqual(kelly(without_best(rets, 1)), (0.0, 0.0))

    def test_account_skips_what_half_the_ledger_cannot_buy(self):
        trades = [{"legs": [(300.0, 1.0)]}, {"legs": [(100.0, -1.0)]}, {"legs": [(100.0, 0.5)]}]
        a = account(trades, 500)
        self.assertEqual((a["taken"], a["skipped"]), (2, 1))       # $300 is more than half of $500
        self.assertEqual(a["end"], 450.0)
        self.assertEqual(a["worst"], -0.2)
        b = account(trades, 1000)
        self.assertEqual((b["taken"], b["skipped"], b["end"]), (3, 0, 1250.0))


if __name__ == "__main__":
    unittest.main()

import unittest

from zoh.research.lasthalf_fade import by_year, fades, passes, splits


def row(day, prev, p1530, p1555, m1=0.01, open_=None, legs=None):
    return {"day": day, "prev": prev, "open": open_ if open_ is not None else prev, "p1530": p1530, "p1555": p1555,
            "close": p1555, "m1": m1, "opt": legs or {}}


def leg(px, out):
    return {"contract": "X", "strike": 1, "px": px, "delta": 0.35, "out": out, "stale": False}


class FadeTest(unittest.TestCase):
    def test_the_leg_is_on_the_side_against_the_move(self):
        up = row("2026-01-05", 100.0, 101.0, 100.8, legs={"put35": leg(0.50, 0.70), "call35": leg(0.40, 0.20)})
        down = row("2026-01-06", 100.0, 99.0, 99.3, legs={"put35": leg(0.50, 0.30), "call35": leg(0.40, 0.60)})
        flat = row("2026-01-07", 100.0, 100.2, 100.5, legs={"put35": leg(0.5, 0.5), "call35": leg(0.4, 0.4)})
        ts = fades([up, down, flat], "prev", 35)
        self.assertEqual(len(ts), 2)                              # under 0.5% from the previous close: no trade
        self.assertEqual(ts[0][1]["px"], 0.50)                    # an up day buys the put
        self.assertEqual(ts[1][1]["px"], 0.40)                    # a down day buys the call
        self.assertGreater(ts[0][2], 0)                           # the fund went back after the up day
        self.assertGreater(ts[1][2], 0)                           # and back up after the down day

    def test_the_open_reference_uses_the_open(self):
        r = row("2026-01-05", 100.0, 100.2, 100.0, open_=99.0, legs={"put35": leg(0.5, 0.6)})
        self.assertEqual(len(fades([r], "prev", 35)), 0)
        self.assertEqual(len(fades([r], "open", 35)), 1)

    def test_the_bar_needs_sixty_trades_and_every_split_above_zero(self):
        few = [row(f"2026-01-{d:02d}", 100.0, 101.0, 100.5, legs={"put35": leg(0.50, 0.80)}) for d in range(1, 29)]
        sp = splits("2026-01-01")
        ok, n, _, _ = passes(few, "prev", 35, sp)
        self.assertFalse(ok)
        self.assertEqual(n, 28)
        many = []
        for i in range(90):
            many.append(row(f"2026-{1 + i // 28:02d}-{1 + i % 28:02d}", 100.0, 101.0, 100.5,
                            m1=0.01 if i % 2 else -0.01, legs={"put35": leg(0.50, 0.80)}))
        ok, n, w2, _ = passes(many, "prev", 35, splits("2026-01-01"))
        self.assertTrue(ok)
        self.assertEqual(n, 90)
        self.assertGreater(w2["rising months"], 0)
        losing_rising = [dict(r, opt={"put35": leg(0.50, 0.30)}) if r["m1"] > 0 else r for r in many]
        self.assertFalse(passes(losing_rising, "prev", 35, splits("2026-01-01"))[0])

    def test_by_year_signs_the_move_the_days_way(self):
        rows = [row("2016-03-01", 100.0, 101.0, 101.2), row("2016-03-02", 100.0, 99.0, 99.2),
                row("2017-03-01", 100.0, 100.1, 100.3)]
        years = by_year(rows)
        self.assertEqual(sorted(years), ["2016"])
        self.assertGreater(years["2016"][0], 0)                   # went on after the up day
        self.assertLess(years["2016"][1], 0)                      # came back after the down day


if __name__ == "__main__":
    unittest.main()

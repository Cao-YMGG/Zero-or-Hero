import unittest

from zoh.research import bandentry, lasthalf


def row(day, prev, open_, p10, p1530, p1555, close=None, opt=None):
    return {"day": day, "prev": prev, "open": open_, "p10": p10, "p1530": p1530, "p1555": p1555,
            "close": close or p1555, "fh": 0.004, "m1": 0.01, "smh": "above", "events": [], "opt": opt or {}}


class LastHalf(unittest.TestCase):
    def test_side_follows_the_reference_and_the_threshold(self):
        m = {"prev": 0.006, "open": -0.002, "gao": 0.001, "avg20": None}
        self.assertEqual(lasthalf.side(m, ("prev", 0.005)), "call")
        self.assertIsNone(lasthalf.side(m, ("prev", 0.008)))
        self.assertIsNone(lasthalf.side(m, ("open", 0.003)))
        self.assertEqual(lasthalf.side(m, ("open", 0.0)), "put")
        self.assertIsNone(lasthalf.side(m, ("prev", "avg20")))          # no 20 days behind it yet
        m["avg20"] = {"prev": 0.004, "open": 0.004, "gao": 0.004}
        self.assertEqual(lasthalf.side(m, ("prev", "avg20")), "call")
        self.assertIsNone(lasthalf.side(m, ("open", "avg20")))

    def test_costs_only_ever_lower_the_result(self):
        leg = {"px": 0.50, "out": 0.60}
        self.assertAlmostEqual(lasthalf.ret(leg, "trade"), 0.20)
        self.assertAlmostEqual(lasthalf.ret(leg, "cent"), 0.59 / 0.51 - 1)
        self.assertAlmostEqual(lasthalf.ret(leg, "5pct"), 0.57 / 0.525 - 1)
        self.assertEqual(lasthalf.ret({"px": 0.05, "out": 0.01}, "cent"), -1.0)   # a one-cent option sells for nothing
        self.assertAlmostEqual(lasthalf.ret({"px": 0.05, "out": 0.10}, "5pct"), 0.09 / 0.06 - 1)  # the cent floor

    def test_trades_sign_the_stock_move_the_signals_way(self):
        rows = [row("2026-01-02", 100, 100, 100, 99.4, 99.2, opt={"put35": {"px": 0.3, "out": 0.4, "stale": False}}),
                row("2026-01-05", 100, 100, 100, 100.1, 100.3)]
        ts = lasthalf.trades(rows, ("prev", 0.005))
        self.assertEqual(len(ts), 1)
        r, kind, leg, to55, _ = ts[0]
        self.assertEqual(kind, "put")
        self.assertGreater(to55, 0)                                       # SPY fell on, which is right for a put
        self.assertEqual(leg["px"], 0.3)

    def test_avg20_needs_twenty_sessions_and_uses_only_the_past(self):
        rows = [row(f"d{i:02d}", 100, 100, 100, 100.2, 100.2) for i in range(21)]
        ms = lasthalf.moves(rows)
        self.assertIsNone(ms[19]["avg20"])
        self.assertAlmostEqual(ms[20]["avg20"]["prev"], 0.002)


    def test_a_half_day_is_not_a_full_session(self):
        full = [[m, 1, 1, 1, 1, 90000 if m < 360 else 200000] for m in range(390)]
        half = [[m, 1, 1, 1, 1, 90000 if m < 210 else 3000] for m in range(390)]
        self.assertTrue(lasthalf.full_session(full))
        self.assertFalse(lasthalf.full_session(half))
        self.assertFalse(lasthalf.full_session(half[:210]))


class BandEntry(unittest.TestCase):
    def day(self, marks, open_=100.0, prev=100.0):
        return {"open": open_, "prev": prev, "marks": {m: (p, v) for m, (p, v) in marks.items()}, "m1": 0.0}

    def test_the_band_sits_outside_both_the_open_and_the_prior_close(self):
        band = {m: 0.003 for m in bandentry.MARKS}
        gap_up = self.day({30: (101.2, 101.0)}, open_=101.0, prev=100.0)
        self.assertEqual(bandentry.entries(gap_up, band), [])            # 0.2% from the open: inside the band
        gap_up["marks"][30] = (101.4, 101.0)
        self.assertEqual(bandentry.entries(gap_up, band), [("band10", 30, "call")])
        gap_up["marks"][30] = (99.6, 101.0)                               # under the prior close by 0.4%
        self.assertEqual(bandentry.entries(gap_up, band), [("ours", 30, "put"), ("band10", 30, "put")])

    def test_a_later_breakout_is_its_own_row_and_only_the_first_counts(self):
        band = {m: 0.004 for m in bandentry.MARKS}
        d = self.day({30: (100.1, 100.0), 60: (100.5, 100.2), 90: (100.9, 100.4)})
        self.assertEqual(bandentry.entries(d, band), [("later", 60, "call")])

    def test_stops_fire_at_the_first_mark_back_through(self):
        band = {m: 0.004 for m in bandentry.MARKS}
        d = self.day({30: (100.6, 100.3), 60: (100.7, 100.5), 90: (100.45, 100.5), 120: (100.2, 100.4)})
        s = bandentry.stops(d, band, 30, "call")
        self.assertEqual(s["vwap"], 90)
        self.assertEqual(s["band"], 90)
        d2 = self.day({30: (100.6, 100.3), 60: (100.35, 100.3)})          # above VWAP but back inside the band
        s2 = bandentry.stops(d2, band, 30, "call")
        self.assertIsNone(s2["vwap"])
        self.assertEqual(s2["band"], 60)

    def test_results_apply_the_live_rules_and_the_stop(self):
        path = [[30, 1.00], [45, 1.50], [60, 3.20], [90, 0.80], [375, 0.10]]
        r = bandentry.results(path, "call", {"vwap": 90, "band": 90})
        self.assertAlmostEqual(r["trade"]["hold"], -0.90)
        self.assertAlmostEqual(r["trade"]["live"], 2.20)                  # all out at 3x
        self.assertAlmostEqual(r["trade"]["vwap"], -0.20)
        self.assertAlmostEqual(r["trade"]["live_vwap"], 2.20)             # 3x came before the stop
        put = bandentry.results(path, "put", {"vwap": None, "band": None})
        self.assertAlmostEqual(put["trade"]["live"], -0.20)               # the trail fires at the next print, 0.80
        self.assertLess(r["5pct"]["hold"], r["cent"]["hold"])


if __name__ == "__main__":
    unittest.main()

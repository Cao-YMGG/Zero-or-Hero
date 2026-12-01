"""Black-box scenarios: the live bot (zoh/bot.py main) runs whole synthetic days against zoh.replay's fake broker.
Only its outputs are checked: broker orders, trades.csv rows, ledgers.json, state.json, the log."""
import hashlib
import json
import unittest
from datetime import date

from zoh import journal, replay

MON = date(2026, 12, 7)   # a Monday: not an expiry week, no macro event, NVDA has a same-day expiry
FRI = date(2026, 12, 11)


def flat(p):
    return [("09:30", p), ("15:59", p)]


def prev(**closes):
    """30 sessions of history ending at the given previous close (SMH sits under its 20-day average)."""
    out = {s: [c] * 31 for s, c in closes.items()}
    out.setdefault("SMH", [460.0] * 30 + [440.0])
    return out


NO_BIAS = {"date": MON.isoformat(), "bias": "none", "p_up": 0.5, "sniper": None}


def run(market, bias=NO_BIAS, **kw):
    return replay.run_day(market, config=journal.load_config(), bias=bias, equity=49000.0, **kw)


def day(spy, nvda=None, extra=None, options=None, session=True):
    paths = {"SPY": spy, "NVDA": nvda or flat(150.0), "TSLA": flat(400.0), "META": flat(630.0), "SMH": flat(440.0)}
    paths.update(extra or {})
    closes = prev(SPY=spy[0][1], NVDA=150.0, TSLA=400.0, META=630.0, **{s: p[0][1] for s, p in (extra or {}).items()})
    opts = {"SPY": (MON, list(range(int(spy[0][1]) - 12, int(spy[0][1]) + 13)))}
    opts.update(options or {})
    return replay.synthetic_day(MON, paths, closes, options=opts, iv=0.18, session=session)


def real_pnl(result, variant):
    return sum(float(r["pnl"]) for r in result["trades"] if r["variant"] == variant and r["mode"] == "real")


def broker_pnl(result):
    return float(result["account"]["cash"]) - 49000.0


class Replay(unittest.TestCase):
    def test_the_real_journal_is_not_touched(self):
        before = hashlib.sha256(journal.TRADES_PATH.read_bytes()).hexdigest() if journal.TRADES_PATH.exists() else ""
        run(day(flat(700.0)))
        after = hashlib.sha256(journal.TRADES_PATH.read_bytes()).hexdigest() if journal.TRADES_PATH.exists() else ""
        self.assertEqual(before, after)

    def test_quiet_day_trades_nothing_and_finishes(self):
        res = run(day([("09:30", 700.0), ("10:00", 700.7), ("15:59", 700.2)]))
        self.assertEqual(res["orders"], [])
        self.assertEqual(res["trades"], [])
        self.assertTrue(res["state"]["done"])

    def test_holiday_writes_nothing(self):
        res = run(day(flat(700.0), session=False))
        self.assertIsNone(res["state"])
        self.assertTrue(any("market closed today" in line for line in res["log"]))

    def test_drive_up_buys_one_call_at_ten_and_books_the_broker_fill(self):
        res = run(day([("09:30", 700.0), ("10:00", 704.5), ("12:00", 708.0), ("15:59", 712.0)]))
        buys = [o for o in res["orders"] if o["side"] == "buy"]
        self.assertEqual(len(buys), 1)
        self.assertIn("C", buys[0]["symbol"][-9:])
        self.assertEqual(buys[0]["submitted_at"][11:16], "15:01")          # 10:01 ET
        self.assertEqual(int(buys[0]["qty"]), 1)                             # one contract (max_contracts)
        modes = sorted(r["mode"] for r in res["trades"] if r["variant"] == "spy_open_drive")
        self.assertEqual(modes, ["real", "shadow"])
        self.assertAlmostEqual(real_pnl(res, "spy_open_drive"), broker_pnl(res), places=2)
        self.assertAlmostEqual(res["ledgers"]["spy_open_drive"]["realized"], broker_pnl(res), places=2)
        self.assertEqual(res["held"], {})                                    # flat at the end of the day

    def test_a_worthless_contract_is_booked_at_zero_when_nothing_bids(self):
        res = run(day([("09:30", 700.0), ("10:00", 704.5), ("11:00", 702.0), ("15:59", 692.0)]))
        real = [r for r in res["trades"] if r["variant"] == "spy_open_drive" and r["mode"] == "real"]
        self.assertEqual(len(real), 1)
        self.assertEqual(float(real[0]["exit_price"]), 0.0)
        self.assertEqual(real[0]["exit_reason"], "expired")
        sells = [o for o in res["orders"] if o["side"] == "sell"]
        self.assertTrue(sells and sells[-1]["limit_price"] == "0.01" and sells[-1]["status"] == "canceled")
        self.assertAlmostEqual(res["ledgers"]["spy_open_drive"]["realized"], real_pnl(res, "spy_open_drive"), places=2)

    def test_nvda_gap_down_buys_a_put_from_its_own_ledger(self):
        nvda = [("09:30", 147.0), ("10:00", 146.4), ("13:00", 144.0), ("15:59", 143.5)]
        res = run(day(flat(700.0), nvda=nvda, options={"NVDA": (MON, [x / 2 for x in range(270, 311)])}))
        buys = [o for o in res["orders"] if o["side"] == "buy" and o["symbol"].startswith("NVDA")]
        self.assertEqual(len(buys), 1)
        self.assertEqual(buys[0]["symbol"][10], "P")
        self.assertEqual(res["ledgers"]["nvda_gapdown_put"]["real_trades"], 1)
        self.assertAlmostEqual(res["ledgers"]["nvda_gapdown_put"]["realized"], broker_pnl(res), places=2)

    def test_the_sniper_stays_in_the_shadow_and_is_carried(self):
        bias = dict(NO_BIAS, sniper={"symbol": "GS", "direction": "call", "class": "upgrade", "confidence": 0.2,
                                     "catalyst": "test", "wrong_if": "test"})
        gs = [("09:30", 830.0), ("10:00", 834.0), ("15:59", 840.0)]
        res = run(day(flat(700.0), extra={"GS": gs}, options={"GS": (FRI, list(range(820, 901, 5)))}), bias=bias)
        self.assertFalse([o for o in res["orders"] if o["symbol"].startswith("GS")])   # S2: no real order
        held = {k: v for k, v in res["state"]["variants"].items() if (v.get("shadow") or {}).get("contract", "").startswith("GS")}
        self.assertTrue(held)
        self.assertTrue(all(v.get("hold") for v in held.values()))          # a Friday contract is carried


if __name__ == "__main__":
    unittest.main()


class RecordedDays(unittest.TestCase):
    """Real days saved in journal/replay/ (SIP minute bars and option prints), replayed from the journal as it stood
    that morning; the bot's choices are compared with what it did live (trades.csv)."""

    def replay(self, day):
        path = replay.REPLAY_DIR / f"{day}.json.gz"
        if not path.exists():
            self.skipTest(f"{path} not recorded")
        d = date.fromisoformat(day)
        cfg = journal.load_config()
        bias = json.loads(journal.bias_path(d).read_text()) if journal.bias_path(d).exists() else None
        return replay.run_day(replay.load(path), config=cfg, bias=bias, seed=journal.JOURNAL_DIR, equity=49345.0)

    def test_2026_11_24_spy_open_drive_buys_near_the_live_strike_at_ten(self):
        res = self.replay("2026-11-24")
        buys = [o for o in res["orders"] if o["side"] == "buy"]
        self.assertEqual(len(buys), 1)                                   # live: one real buy, SPY 724C at 1.73
        self.assertEqual(buys[0]["submitted_at"][11:16], "15:01")
        self.assertLessEqual(abs(float(buys[0]["symbol"][-8:]) / 1000 - 724), 2)
        real = [r for r in res["trades"] if r["mode"] == "real"]
        self.assertTrue(real and float(real[0]["pnl_pct"]) < -0.9)      # live: -99%

    def test_2026_11_30_paused_ledger_trades_only_in_the_shadow(self):
        res = self.replay("2026-11-30")
        self.assertEqual(res["orders"], [])                              # live: no real order (ledger paused)
        rows = [r for r in res["trades"] if r["variant"] == "stock_open_drive"]
        self.assertEqual([r["contract"] for r in rows], ["NVDA261130C00150000"])   # live: the same contract
        self.assertEqual(rows[0]["mode"], "shadow")


class Rewind(unittest.TestCase):
    def test_later_real_trades_come_out_of_the_ledgers(self):
        import tempfile
        from pathlib import Path
        tmp = Path(tempfile.mkdtemp())
        (tmp / "ledgers.json").write_text(json.dumps({"spy_open_drive": {"realized": -262.0, "real_trades": 2}}))
        (tmp / "ledger.json").write_text(json.dumps({"base": 500, "anchor": 49000.0}))
        replay.rewind(tmp, [{"mode": "real", "variant": "spy_open_drive", "pnl": "-172.0"},
                            {"mode": "shadow", "variant": "spy_open_drive", "pnl": "-173.0"}])
        self.assertEqual(json.loads((tmp / "ledgers.json").read_text())["spy_open_drive"],
                         {"realized": -90.0, "real_trades": 1})
        self.assertEqual(json.loads((tmp / "ledger.json").read_text())["anchor"], 49172.0)

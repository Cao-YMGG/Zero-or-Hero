import json
import tempfile
import unittest
from datetime import date, datetime, timedelta
from pathlib import Path

from zoh import bot as botmod
from zoh import journal, ledgers
from zoh.strategy import ET

CFG = {"base": 500, "dead": 50, "risk": 0.2, "one_contract_cap": 0.25, "pause_after": 5,
       "variants": ["meta_follow2", "spy_open_drive"]}


def trade(vid, mode, pnl, n, contract="META261016P00715000"):
    return {"variant": vid, "mode": mode, "contract": contract, "entry_time": f"2026-10-{n:02d}T10:00",
            "exit_time": f"2026-10-{n:02d}T12:00", "pnl": str(pnl)}


class LedgerRollTest(unittest.TestCase):
    def test_new_ledgers_and_generation_restart(self):
        book = ledgers.roll({}, CFG, "2026-10-19")
        self.assertEqual(ledgers.equity(book, "meta_follow2", CFG), 500)
        ledgers.book(book, "meta_follow2", -460.0)
        self.assertEqual(ledgers.equity(book, "meta_follow2", CFG), 40)
        ledgers.roll(book, CFG, "2026-10-20")
        led = book["meta_follow2"]
        self.assertEqual((led["generation"], led["realized"], led["started"]), (2, 0.0, "2026-10-20"))
        self.assertEqual(led["history"][0]["final_equity"], 40.0)
        self.assertEqual(book["spy_open_drive"]["generation"], 1)


class LosingStreakTest(unittest.TestCase):
    def test_streak_counts_trailing_losses_and_resets_on_a_win(self):
        rows = [trade("meta_follow2", "shadow", 50, 1)] + [trade("meta_follow2", "shadow", -10, n) for n in range(2, 7)]
        self.assertEqual(ledgers.losing_streak(rows, "meta_follow2"), 5)
        self.assertTrue(ledgers.paused(rows, "meta_follow2", CFG))
        rows.append(trade("meta_follow2", "shadow", 30, 8))
        self.assertFalse(ledgers.paused(rows, "meta_follow2", CFG))

    def test_real_row_replaces_its_shadow_twin(self):
        rows = [trade("meta_follow2", "shadow", 20, 1), trade("meta_follow2", "real", -5, 1)]
        self.assertEqual(ledgers.losing_streak(rows, "meta_follow2"), 1)
        self.assertEqual(ledgers.losing_streak(rows, "other"), 0)

    def test_real_fill_seconds_after_the_shadow_is_one_entry(self):
        shadow = trade("meta_follow2", "shadow", -20, 1)
        real = dict(trade("meta_follow2", "real", -15, 1), entry_time="2026-10-01T10:00:05")
        self.assertEqual(ledgers.losing_streak([shadow, real], "meta_follow2"), 1)


class LedgerOrderTest(unittest.TestCase):
    """A ledger variant sizes its real order on its own ledger and ignores the main theme rule."""

    def _bot(self, own):
        orders = []

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.api, self.dry_run, self.underlying = None, False, "SPY"
                self.today = date(2026, 10, 19)
                self.config = {"backtest": {"start_equity": 500}, "ledgers": CFG}
                self.state = {"equity_start": 677.0, "risk_per_trade": 0.2, "champion": "rebound_scanner",
                              "real_underlyings": ["SPY"], "ledgers": {"spy_open_drive": own}}

            def _order(self, symbol, qty, side, kind, tag, limit=None):
                orders.append((symbol, qty))
                return qty, limit

        return FakeBot(), orders

    def _enter(self, own):
        b, orders = self._bot(own)
        old = botmod.chain_candidates
        botmod.chain_candidates = lambda *a, **k: [{"symbol": "SPY261019C00770000", "strike": 770, "ask": 0.30,
                                                    "bid": 0.28, "delta": 0.2, "quote_time": None}]
        try:
            b.try_enter({"id": "spy_open_drive", "target_delta": 0.2}, {}, "call", 765.0,
                        datetime(2026, 10, 19, 10, 0, tzinfo=ET))
        finally:
            botmod.chain_candidates = old
        return b, orders

    def test_sized_on_its_ledger_despite_index_theme_taken(self):
        b, orders = self._enter({"equity": 300.0, "paused": False, "generation": 1})
        self.assertEqual(orders, [("SPY261019C00770000", 2)])  # 20% of $300 at $0.30 x 100
        self.assertEqual(b.state["real_underlyings"], ["SPY"])  # main theme list untouched

    def test_paused_ledger_trades_shadow_only(self):
        b, orders = self._enter({"equity": 300.0, "paused": True, "generation": 1})
        self.assertEqual(orders, [])

    def test_gated_ledger_trades_shadow_only(self):
        b, orders = self._enter({"equity": 300.0, "paused": False, "generation": 1, "gated": True})
        self.assertEqual(orders, [])
        b, orders = self._enter({"equity": 300.0, "paused": False, "generation": 1, "gated": False})
        self.assertEqual(orders, [("SPY261019C00770000", 2)])


class RealGateTest(unittest.TestCase):
    """`real_when` on a ledger variant: real orders only when the condition held at the last close."""

    RULE = {"id": "stock_open_drive", "real_when": {"symbol": "SMH", "below_average": 20}}

    class Api:
        def __init__(self, closes, fail=()):
            self.closes, self.fail, self.feeds = closes, fail, []

        def daily_bars_multi(self, symbols, start, end, feed="sip"):
            self.feeds.append(feed)
            if feed in self.fail:
                raise botmod.AlpacaError(403, "no")
            # one bar a day, the newest on 2026-11-23 (today's own bar, which must not count)
            first = date(2026, 11, 23) - timedelta(days=len(self.closes) - 1)
            return {symbols[0]: [{"t": f"{first + timedelta(days=i)}T05:00:00Z", "c": c}
                                 for i, c in enumerate(self.closes)]}

    def test_no_rule_is_always_on(self):
        self.assertEqual(ledgers.real_gate(None, {"id": "spy_open_drive"}, "2026-11-23"), (True, ""))
        self.assertEqual(ledgers.real_gate(None, None, "2026-11-23"), (True, ""))

    def test_below_the_average_is_on_and_above_is_off(self):
        falling = [530 - i for i in range(24)] + [999]          # the last bar is today's and must not count
        ok, note = ledgers.real_gate(self.Api(falling), self.RULE, "2026-11-23")
        self.assertTrue(ok)
        self.assertIn("below its 20-day average", note)
        rising = [500 + i for i in range(24)] + [1]
        ok, note = ledgers.real_gate(self.Api(rising), self.RULE, date(2026, 11, 23))
        self.assertFalse(ok)
        self.assertIn("SMH closed 523.00, above its 20-day average 513.50", note)

    def test_unknown_state_is_shadow_only(self):
        self.assertFalse(ledgers.real_gate(None, self.RULE, "2026-11-23")[0])                       # no api
        self.assertFalse(ledgers.real_gate(self.Api([500.0] * 10), self.RULE, "2026-11-23")[0])     # too few bars
        api = self.Api([530 - i for i in range(25)], fail=("sip", "iex"))
        ok, note = ledgers.real_gate(api, self.RULE, "2026-11-23")
        self.assertFalse(ok)
        self.assertIn("daily bars failed", note)

        class Down:
            def daily_bars_multi(self, *a, **k):
                raise OSError("network unreachable")
        ok, note = ledgers.real_gate(Down(), self.RULE, "2026-11-23")      # never raises into the bot's start
        self.assertFalse(ok)
        self.assertIn("network unreachable", note)

    def test_falls_back_to_iex_when_sip_refuses(self):
        api = self.Api([530 - i for i in range(25)], fail=("sip",))
        self.assertTrue(ledgers.real_gate(api, self.RULE, "2026-11-23")[0])
        self.assertEqual(api.feeds, ["sip", "iex"])

    def test_start_ledgers_marks_the_gated_ledger(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            saved = (journal.JOURNAL_DIR, journal.TRADES_PATH, ledgers.PATH)
            journal.JOURNAL_DIR, journal.TRADES_PATH, ledgers.PATH = tmp, tmp / "t.csv", tmp / "ledgers.json"
            try:
                config = {"ledgers": dict(CFG, variants=["stock_open_drive", "spy_open_drive"]),
                          "variants": [self.RULE, {"id": "spy_open_drive"}]}
                out = botmod.start_ledgers(config, "2026-11-23", self.Api([500 + i for i in range(25)]))
            finally:
                journal.JOURNAL_DIR, journal.TRADES_PATH, ledgers.PATH = saved
        self.assertTrue(out["stock_open_drive"]["gated"])
        self.assertFalse(out["spy_open_drive"]["gated"])
        self.assertEqual(out["stock_open_drive"]["equity"], 500)


class SpreadGateTest(unittest.TestCase):
    """A quote wider than MAX_SPREAD gets no real order; the shadow books the mid (GE 330C 0.09/0.54, 11-06)."""

    def _enter(self, bid, ask, last=None, last_time=None):
        orders = []

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.api, self.dry_run, self.underlying = None, False, "SPY"
                self.today = date(2026, 11, 6)
                self.config = {"backtest": {"start_equity": 500}, "ledgers": CFG}
                self.state = {"equity_start": 457.0, "risk_per_trade": 0.2, "champion": "rebound_scanner",
                              "real_underlyings": [], "ledgers": {"spy_open_drive": {"equity": 500.0, "paused": False, "generation": 1}}}

            def _order(self, symbol, qty, side, kind, tag, limit=None):
                orders.append((symbol, qty, limit))
                return qty, limit

        b = FakeBot()
        vstate = {}
        old = botmod.chain_candidates
        botmod.chain_candidates = lambda *a, **k: [{"symbol": "SPY261106C00740000", "strike": 740, "ask": ask,
                                                    "bid": bid, "delta": 0.13, "quote_time": None,
                                                    "last": last, "last_time": last_time}]
        try:
            b.try_enter({"id": "spy_open_drive", "target_delta": 0.15}, vstate, "call", 736.0,
                        datetime(2026, 11, 6, 10, 21, tzinfo=ET))
        finally:
            botmod.chain_candidates = old
        return orders, vstate

    def test_wide_quote_is_shadow_only_at_the_mid(self):
        orders, vstate = self._enter(bid=0.09, ask=0.54)
        self.assertEqual(orders, [])
        self.assertEqual(vstate["shadow"]["entry_price"], 0.32)  # mid 0.315 rounded up to the tick
        # since 2026-11-09 the shadow of a ledger variant is sized off its ledger: CFG risk 20% of $500 at $0.32
        self.assertEqual(vstate["shadow"]["qty"], 3)

    def test_normal_quote_still_trades_real_at_the_ask(self):
        orders, vstate = self._enter(bid=0.50, ask=0.54)
        self.assertEqual(orders, [("SPY261106C00740000", 1, 0.54)])
        self.assertEqual(vstate["shadow"]["entry_price"], 0.54)

    def test_an_ask_far_above_the_last_print_is_shadow_only(self):
        """2026-10-30 GEV 935C: asked 2.19 two minutes after a print at 0.07; bought at 2.15, expired
        at zero. The spread alone need not show it (a bid just under the ask): the last print does."""
        orders, vstate = self._enter(bid=0.50, ask=0.54, last=0.07, last_time="2026-11-06T15:19:00Z")
        self.assertEqual(orders, [])
        self.assertEqual(vstate["shadow"]["entry_price"], 0.52)   # the mid, as for a wide quote

    def test_an_old_print_or_a_near_one_does_not_stop_the_order(self):
        orders, _ = self._enter(bid=0.50, ask=0.54, last=0.07, last_time="2026-11-06T14:30:00Z")   # 51 minutes old
        self.assertEqual(orders, [("SPY261106C00740000", 1, 0.54)])
        orders, _ = self._enter(bid=0.50, ask=0.54, last=0.40, last_time="2026-11-06T15:20:00Z")   # 35% above
        self.assertEqual(orders, [("SPY261106C00740000", 1, 0.54)])

    def test_over_last_trade(self):
        now = datetime(2026, 11, 6, 10, 21, tzinfo=ET)
        q = {"ask": 2.19, "last": 0.07, "last_time": "2026-11-06T15:19:00Z"}
        self.assertAlmostEqual(botmod.over_last_trade(q, now), 2.19 / 0.07 - 1)
        self.assertEqual(botmod.over_last_trade({**q, "last_time": None}, now), 0.0)
        self.assertEqual(botmod.over_last_trade({**q, "last": 0}, now), 0.0)
        self.assertEqual(botmod.over_last_trade({**q, "last_time": "2026-11-06T15:30:00Z"}, now), 0.0)  # after now
        self.assertEqual(botmod.over_last_trade({**q, "last_time": "not a time"}, now), 0.0)

    def test_spread_of(self):
        self.assertAlmostEqual(botmod.spread_of({"ask": 0.54, "bid": 0.09}), 0.8333, places=3)
        self.assertEqual(botmod.spread_of({"ask": 0.54, "bid": None}), 0.0)
        self.assertEqual(botmod.spread_of({"ask": 0, "bid": 0}), 0.0)


class LedgerBookingTest(unittest.TestCase):
    def test_real_exit_books_ledger_and_shifts_main_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            saved = (journal.JOURNAL_DIR, journal.TRADES_PATH, journal.EXITS_PATH, journal.LEDGER_PATH, ledgers.PATH)
            journal.JOURNAL_DIR, journal.TRADES_PATH, journal.EXITS_PATH = tmp, tmp / "t.csv", tmp / "e.csv"
            journal.LEDGER_PATH, ledgers.PATH = tmp / "ledger.json", tmp / "ledgers.json"
            try:
                journal.save_ledger({"base": 500, "generation": 1, "anchor": 50000.0})

                class FakeBot(botmod.Bot):
                    def __init__(self):
                        self.config = {"ledgers": CFG}
                        self.state = {"date": "2026-10-19", "phase": "zero-or-hero", "equity_start": 677.0}

                pos = {"contract": "SPY261019C00770000", "entry_price": 0.30, "entry_time": "2026-10-19T10:00"}
                FakeBot()._record({"id": "spy_open_drive"}, "real", pos, 0.90, datetime(2026, 10, 19, 12, 0, tzinfo=ET),
                                  "trail", 2, 1.0)
                FakeBot()._record({"id": "catalyst_open"}, "real", pos, 0.10, datetime(2026, 10, 19, 12, 0, tzinfo=ET),
                                  "time", 1, 0.3)
                book, main = ledgers.load(), journal.load_ledger()
            finally:
                (journal.JOURNAL_DIR, journal.TRADES_PATH, journal.EXITS_PATH, journal.LEDGER_PATH,
                 ledgers.PATH) = saved
        self.assertEqual(book["spy_open_drive"]["realized"], 120.0)
        self.assertEqual(book["spy_open_drive"]["real_trades"], 1)
        self.assertNotIn("catalyst_open", book)
        self.assertEqual(main["anchor"], 50120.0)  # main ledger ignores the $120


if __name__ == "__main__":
    unittest.main()


class AlreadySoldTest(unittest.TestCase):
    """2026-10-19: a second run booked positions the first run had sold as expired at 0."""

    def _bot(self, positions, orders):
        class Api:
            def positions(self):
                return positions

            def orders(self, after):
                return orders

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.api, self.today = Api(), date(2026, 10, 19)

        return FakeBot()

    def test_books_the_earlier_fill(self):
        fills = [{"symbol": "TSLA261019C00365000", "side": "sell", "filled_qty": "1", "filled_avg_price": "3.7"},
                 {"symbol": "MSFT261019C00537500", "side": "sell", "filled_qty": "3", "filled_avg_price": "0.01"}]
        b = self._bot([], fills)
        self.assertEqual(b._already_sold({"contract": "TSLA261019C00365000"}), 3.7)
        self.assertIsNone(b._already_sold({"contract": "AMZN261019C00262500"}))

    def test_still_held_is_not_sold(self):
        b = self._bot([{"symbol": "TSLA261019C00365000"}], [])
        self.assertIsNone(b._already_sold({"contract": "TSLA261019C00365000"}))


class ReportedRecentlyTest(unittest.TestCase):
    """leader_follow skips names that just reported (NFLX 2026-10-21/22)."""

    def test_window(self):
        from zoh.strategy import reported_recently
        cal = {"2026-10-20": ["NFLX"], "2026-10-21": ["TSLA", "META"], "2026-10-28": ["MSFT"]}
        self.assertTrue(reported_recently("NFLX", date(2026, 10, 22), cal, 3))
        self.assertTrue(reported_recently("NFLX", date(2026, 10, 23), cal, 3))
        self.assertFalse(reported_recently("NFLX", date(2026, 10, 26), cal, 3))  # 4 weekdays later
        self.assertTrue(reported_recently("META", date(2026, 10, 21), cal, 3))   # report day itself
        self.assertFalse(reported_recently("MSFT", date(2026, 10, 22), cal, 3))  # reports later
        self.assertFalse(reported_recently("AAPL", date(2026, 10, 22), cal, 3))

    def test_holidays_are_not_sessions(self):
        from zoh.strategy import is_session, reported_recently, reports_soon
        self.assertFalse(is_session(date(2026, 11, 26)))                     # Thanksgiving
        self.assertTrue(is_session(date(2026, 11, 27)))                      # the half day is a session
        cal = {"2026-11-27": ["WMT"], "2026-11-25": ["KO"]}
        self.assertTrue(reports_soon("WMT", date(2026, 11, 25), cal))        # the day before, across the holiday
        self.assertFalse(reports_soon("WMT", date(2026, 11, 24), cal))
        self.assertTrue(reported_recently("KO", date(2026, 11, 27), cal, 1))  # one session after, not two
        self.assertFalse(reported_recently("KO", date(2026, 11, 30), cal, 1))


class ReportsSoonTest(unittest.TestCase):
    """Carried news picks are sold before the underlying's report (INTC 2026-10-26)."""

    def test_today_or_next_weekday(self):
        from zoh.strategy import reports_soon
        cal = {"2026-10-29": ["INTC", "AMZN"], "2026-11-02": ["AAPL"]}
        self.assertFalse(reports_soon("INTC", date(2026, 10, 27), cal))
        self.assertTrue(reports_soon("INTC", date(2026, 10, 28), cal))   # day before
        self.assertTrue(reports_soon("INTC", date(2026, 10, 29), cal))   # report day
        self.assertTrue(reports_soon("AAPL", date(2026, 10, 30), cal))   # Friday before a Monday report
        self.assertFalse(reports_soon("AAPL", date(2026, 10, 29), cal))
        self.assertFalse(reports_soon("MSFT", date(2026, 10, 28), cal))


class StockChainWidthTest(unittest.TestCase):
    """Single-stock entries search a strike band wide enough to reach affordable OTM strikes."""

    def test_try_enter_uses_the_wide_band(self):
        seen = []

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.today, self.dry_run, self.underlying = date(2026, 10, 27), True, "SPY"
                self.config = {"backtest": {"start_equity": 500}}
                self.state = {"equity_start": 685.0, "risk_per_trade": 0.2}

            def nearest_chain(self, underlying, direction, spot, now, width):
                seen.append(width)
                return []

        b = FakeBot()
        b.try_enter({"id": "catalyst_intraday", "target_delta": 0.2}, {}, "call", 131.3,
                    datetime(2026, 10, 27, 13, 21, tzinfo=ET), underlying="ORCL")
        self.assertEqual(seen, [botmod.STOCK_WIDTH])
        self.assertGreaterEqual(botmod.STOCK_WIDTH, 0.15)



class EntryRetryTest(unittest.TestCase):
    """An entry unfilled at the ask is retried once at a fresh ask within ENTRY_RETRY_SLACK."""

    def _buy(self, fresh_ask, symbol="AMAT261030C00445000", ask=1.32):
        orders = []

        class Api:
            def option_snapshots(self, symbols):
                return {symbols[0]: {"latestQuote": {"ap": fresh_ask, "bp": 1.0}}}

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.api = Api()

            def _order(self, symbol, qty, side, kind, tag, limit=None):
                orders.append((tag, limit))
                return (0, None) if tag == "in" else (qty, limit)

        return FakeBot()._buy_entry(symbol, 1, ask), orders

    def test_retries_at_the_fresh_ask(self):
        result, orders = self._buy(1.38)
        self.assertEqual(orders, [("in", 1.32), ("in2", 1.38)])
        self.assertEqual(result, (1, 1.38))

    def test_no_retry_when_the_ask_ran_away(self):
        result, orders = self._buy(1.60)
        self.assertEqual(orders, [("in", 1.32)])
        self.assertEqual(result, (0, None))

    def test_index_contract_retries_within_half(self):
        """2026-11-09: SPY 753C 0.37 -> fresh ask 0.51 (+38%) must be retried; a stock stays at 10%."""
        result, orders = self._buy(0.51, "SPY261109C00753000", 0.37)
        self.assertEqual(orders, [("in", 0.37), ("in2", 0.51)])
        self.assertEqual(result, (1, 0.51))
        result, orders = self._buy(0.60, "SPY261109C00753000", 0.37)
        self.assertEqual(orders, [("in", 0.37)])
        result, orders = self._buy(0.51, "TSLA261109C00385000", 0.37)
        self.assertEqual(orders, [("in", 0.37)])
        self.assertEqual(botmod.retry_slack("QQQ261109P00670000"), botmod.INDEX_RETRY_SLACK)
        self.assertEqual(botmod.retry_slack("NVDA261109C00185000"), botmod.ENTRY_RETRY_SLACK)


class ExpiryDeltaTest(unittest.TestCase):
    """Fallback deltas use the time to the contract's expiry, not to today's close."""

    def test_friday_option_on_thursday_has_a_day_and_a_half(self):
        from zoh.strategy import years_to_close, years_to_expiry
        now = datetime(2026, 10, 29, 9, 46, tzinfo=ET)
        today = years_to_close(now)
        self.assertAlmostEqual(years_to_expiry(now, date(2026, 10, 29)), today)
        self.assertAlmostEqual(years_to_expiry(now, date(2026, 10, 30)), today + 390 / (252 * 390))
        self.assertAlmostEqual(years_to_expiry(now, date(2026, 11, 2)), today + 2 * 390 / (252 * 390))

    def test_implied_vol_round_trip(self):
        from zoh.strategy import bs_price, implied_vol
        p = bs_price(161.0, 185.0, 1.5 / 252, 1.2, "call")
        self.assertAlmostEqual(implied_vol(p, 161.0, 185.0, 1.5 / 252, "call"), 1.2, places=3)
        self.assertIsNone(implied_vol(0, 161.0, 185.0, 1.5 / 252, "call"))

    def test_chain_without_greeks_gets_a_real_delta(self):
        class Api:
            def option_chain(self, *a, **k):
                return {"COIN261030C00185000": {"latestQuote": {"ap": 0.70, "bp": 0.60}},
                        "COIN261030C00170000": {"latestQuote": {"ap": 2.10, "bp": 1.95}}}
        c = botmod.chain_candidates(Api(), "COIN", date(2026, 10, 30), "call", 161.23,
                                    datetime(2026, 10, 29, 9, 46, tzinfo=ET), width=0.15)
        deltas = {x["strike"]: x["delta"] for x in c}
        self.assertGreater(deltas[185.0], 0.05)  # was 0.00 with years-to-today's-close and IV 0.16
        self.assertGreater(deltas[170.0], deltas[185.0])


class NoEntryIntoPrintTest(unittest.TestCase):
    """No new position on a name that reports today or the next trading day."""

    def test_try_enter_skips_a_reporting_name(self):
        seen = []

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.today, self.dry_run, self.underlying = date(2026, 10, 29), True, "SPY"
                self.config = {"backtest": {"start_equity": 500}}
                self.state = {"equity_start": 727.0, "risk_per_trade": 0.2}
                self.earnings = {"2026-10-29": ["COIN"], "2026-11-02": ["AAPL"]}

            def nearest_chain(self, underlying, direction, spot, now, width):
                seen.append(underlying)
                return []

        b = FakeBot()
        b.try_enter({"id": "leader_follow", "target_delta": 0.2}, {}, "call", 161.2,
                    datetime(2026, 10, 29, 9, 46, tzinfo=ET), underlying="COIN")
        b.try_enter({"id": "leader_follow", "target_delta": 0.2}, {}, "call", 349.0,
                    datetime(2026, 10, 29, 9, 46, tzinfo=ET), underlying="AAPL")
        b.try_enter({"id": "leader_follow", "target_delta": 0.2}, {}, "call", 630.0,
                    datetime(2026, 10, 29, 9, 46, tzinfo=ET), underlying="META")
        self.assertEqual(seen, ["AAPL", "META"])  # AAPL reports Monday, not the next weekday

    def test_news_picks_skip_the_day_after_a_report(self):
        seen = []

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.today, self.dry_run, self.underlying = date(2026, 10, 30), True, "SPY"
                self.config = {"backtest": {"start_equity": 500}}
                self.state = {"equity_start": 1167.0, "risk_per_trade": 0.2}
                self.earnings = {"2026-10-29": ["AMZN"], "2026-10-27": ["V"]}

            def nearest_chain(self, underlying, direction, spot, now, width):
                seen.append(underlying)
                return []

        b = FakeBot()
        now = datetime(2026, 10, 30, 13, 21, tzinfo=ET)
        news = {"id": "catalyst_intraday", "signal": "catalyst", "target_delta": 0.2}
        b.try_enter(news, {}, "put", 238.5, now, underlying="AMZN")
        b.try_enter(news, {}, "call", 413.0, now, underlying="V")
        b.try_enter({"id": "rebound_scanner", "signal": "gap", "target_delta": 0.08}, {}, "call", 232.5,
                    now, underlying="AMZN")
        self.assertEqual(seen, ["V", "AMZN"])  # the scanner is not a news pick


class OpportunityScoreTest(unittest.TestCase):
    def test_score_signs_by_direction(self):
        from zoh.research.opportunities import score
        bars = [{"t": "2026-10-29T13:30:00Z", "o": 100, "h": 101, "l": 99, "c": 100.5},
                {"t": "2026-10-29T14:00:00Z", "o": 101, "h": 103, "l": 100, "c": 102},
                {"t": "2026-10-29T19:59:00Z", "o": 102, "h": 102, "l": 98, "c": 99}]
        call = score(bars, "10:00", "call")
        self.assertEqual(call["entry"], 101)
        self.assertAlmostEqual(call["entry_close_pct"], -1.98, places=2)
        self.assertAlmostEqual(call["best_after_entry_pct"], 1.98, places=2)
        put = score(bars, "10:00", "put")
        self.assertAlmostEqual(put["entry_close_pct"], 1.98, places=2)
        self.assertAlmostEqual(put["open_close_pct"], 1.0, places=2)

    def test_score_against_spy_and_grades(self):
        from zoh.research.opportunities import grade_of, score, window_pct
        bars = [{"t": "2026-11-13T14:30:00Z", "o": 100, "h": 100, "l": 97, "c": 99},
                {"t": "2026-11-13T15:17:00Z", "o": 98, "h": 98.5, "l": 95, "c": 96},
                {"t": "2026-11-13T20:59:00Z", "o": 96, "h": 96.5, "l": 95.5, "c": 96.04}]
        spy = [{"t": "2026-11-13T14:30:00Z", "o": 760, "h": 760, "l": 750, "c": 752},
               {"t": "2026-11-13T15:17:00Z", "o": 750, "h": 752, "l": 745, "c": 748},
               {"t": "2026-11-13T20:59:00Z", "o": 748, "h": 749, "l": 741, "c": 742.5}]
        self.assertAlmostEqual(window_pct(spy, "10:17"), -1.0)
        put = score(bars, "10:17", "put", spy)                 # the stock fell 2% while SPY fell 1%
        self.assertAlmostEqual(put["entry_close_pct"], 2.0)
        self.assertAlmostEqual(put["spy_pct"], -1.0)
        self.assertAlmostEqual(put["vs_spy_pct"], 1.0)         # only half of it was the stock's own
        self.assertEqual(put["grade"], "paid")
        call = score(bars, "10:17", "call", spy)
        self.assertAlmostEqual(call["vs_spy_pct"], -1.0)
        self.assertEqual(call["grade"], "wrong")
        self.assertNotIn("spy_pct", score(bars, "10:17", "put"))   # no index bars: the old columns only
        self.assertEqual([grade_of(x) for x in (1.0, 0.99, 0.01, 0.0, -2.0)], ["paid", "right", "right", "wrong", "wrong"])

    def test_pick_and_its_hand_listed_twin_are_one_idea(self):
        import json as _json
        from zoh.research.opportunities import collect
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bias" / "intraday").mkdir(parents=True)
            (root / "bias" / "2026-11-13.json").write_text(_json.dumps({
                "sniper": {"symbol": "TSLA", "direction": "call", "catalyst": "merger talks"},
                "opportunities": [{"type": "company_news", "symbol": "TSLA", "direction": "call", "time": "09:31"},
                                  {"type": "gapdown_rebound", "symbol": "AMD", "direction": "call", "time": "10:00"},
                                  {"type": "company_news", "symbol": "TSLA", "direction": "put", "time": "09:31"}]}))
            got = collect("2026-11-13", root, {"variants": []})
        self.assertEqual([(o["symbol"], o["direction"], o["type"], o["source"]) for o in got],
                         [("TSLA", "call", "company_news", "sniper"), ("AMD", "call", "gapdown_rebound", "premarket"),
                          ("TSLA", "put", "company_news", "premarket")])
        self.assertTrue(all("pick" not in o for o in got))

    def test_repeats_ideas_and_the_record_by_type(self):
        from zoh.research import opportunities as opp

        def row(date, t, kind, sym, direction, move, vs=None, action="none", source="intraday"):
            return {"date": date, "time": t, "type": kind, "symbol": sym, "direction": direction, "action": action,
                    "source": source, "entry_close_pct": str(move), "best_after_entry_pct": "0",
                    "vs_spy_pct": "" if vs is None else str(vs)}
        rows = [row("2026-11-12", "09:31", "sniper", "AMD", "call", 3.0, 2.5, "shadow", "sniper"),
                row("2026-11-12", "09:31", "analyst_upgrade", "AMD", "call", 3.0, 2.5, source="premarket"),
                row("2026-11-13", "10:17", "relative_weakness", "AMD", "put", -1.0, -0.5),
                row("2026-11-13", "11:22", "relative_weakness", "AMD", "put", 0.5, 0.2),     # the same idea again
                row("2026-11-13", "10:17", "upgrade", "MSFT", "call", 0.4, 1.0)]
        opp.mark_repeats(rows)
        self.assertEqual([r["repeat"] for r in rows], ["0", "1", "0", "1", "0"])
        one = opp.ideas(rows)
        self.assertEqual([(r["symbol"], r["type"], r["action"], r["source"]) for r in one],
                         [("AMD", "analyst", "shadow", "sniper"), ("AMD", "relative_weakness", "none", "intraday"),
                          ("MSFT", "analyst", "none", "intraday")])
        by = opp.board(rows)
        self.assertEqual(by["analyst"]["n"], 2)
        self.assertAlmostEqual(by["analyst"]["right"], 1.0)
        self.assertAlmostEqual(by["analyst"]["paid"], 0.5)          # +3.0% pays an option, +0.4% does not
        self.assertAlmostEqual(by["analyst"]["vs_spy"], 1.75)
        self.assertAlmostEqual(by["analyst"]["wo_best"], 0.4)
        self.assertAlmostEqual(by["relative_weakness"]["right"], 0.0)   # scored at its first mention only
        text = opp.scoreboard(rows, small=2)
        self.assertIn("5 rows, 3 ideas", text)
        self.assertIn("| analyst | 2 | 100% | 50% | +1.70% | +0.40% | +1.75% | 100% |", text)
        self.assertIn("other types (fewer than 3 ideas each)", opp.scoreboard(rows, small=3))
        zh = opp.summary_zh(rows, min_n=1)
        self.assertIn("累计 3 个想法", zh[0])
        self.assertIn("评级变动", zh[1])
        self.assertEqual(opp.summary_zh([]), [])

    def test_rescore_gives_open_rows_the_real_close(self):
        from zoh.research import opportunities as opp

        class Api:
            asked = []

            def stock_bars(self, symbol, start, end, feed="iex", **k):
                Api.asked.append((symbol, feed))
                last = 707 if symbol == "SPY" else 49.0
                return [{"t": "2026-10-29T13:30:00Z", "o": 700 if symbol == "SPY" else 50, "h": 708, "l": 48, "c": 700},
                        {"t": "2026-10-29T14:00:00Z", "o": 700 if symbol == "SPY" else 50, "h": 708, "l": 48, "c": 700},
                        {"t": "2026-10-29T19:59:00Z", "o": last, "h": last, "l": last, "c": last}]
        rows = [{"date": "2026-10-29", "time": "10:00", "type": "sector_move", "symbol": "XLF", "direction": "put",
                 "entry_close_pct": "0.50", "close": "49.75"},                       # scored at 15:48, not the close
                {"date": "2026-10-29", "time": "10:00", "type": "analyst", "symbol": "V", "direction": "call",
                 "entry_close_pct": "2.00", "spy_pct": "1.0", "vs_spy_pct": "1.0", "grade": "paid", "final": "1",
                 "from_extreme_pct": "0.5"},                                        # final and filled: not read again
                {"date": "2026-10-29", "time": "11:00", "type": "sector_move", "symbol": "XLF", "direction": "put",
                 "entry_close_pct": "0.10"}]
        opp.rescore(Api(), rows, today=date(2026, 11, 13))
        first = rows[0]
        self.assertEqual((first["close"], first["entry_close_pct"], first["grade"], first["final"]), (49.0, 2.0, "paid", "1"))
        self.assertEqual((first["spy_pct"], first["vs_spy_pct"]), (1.0, 3.0))    # a put up 2% while SPY rose 1%
        self.assertEqual(rows[1]["entry_close_pct"], "2.00")                     # final rows are left alone
        self.assertEqual([r["repeat"] for r in rows], ["0", "0", "1"])
        self.assertEqual(sorted(set(Api.asked)), [("SPY", "sip"), ("XLF", "sip")])   # one read per symbol and day

    def test_a_row_scored_before_the_bell_is_not_final(self):
        from zoh.research.opportunities import score
        early = [{"t": "2026-11-13T14:30:00Z", "o": 100, "h": 101, "l": 99, "c": 100},
                 {"t": "2026-11-13T20:47:00Z", "o": 101, "h": 101, "l": 101, "c": 101}]
        self.assertEqual(score(early, "09:31", "call")["final"], "0")
        full = early + [{"t": "2026-11-13T20:59:00Z", "o": 102, "h": 102, "l": 102, "c": 102}]
        self.assertEqual(score(full, "09:31", "call")["final"], "1")
        self.assertEqual(score(full, "09:31", "call", closed=False)["final"], "0")   # a 15:59 run is still early
        from zoh.research.opportunities import session_over
        at = lambda h, m: datetime(2026, 11, 13, h, m, tzinfo=ET)
        self.assertFalse(session_over(date(2026, 11, 13), at(15, 59)))
        self.assertTrue(session_over(date(2026, 11, 13), at(16, 1)))
        self.assertTrue(session_over(date(2026, 11, 12), at(9, 0)))

    def test_post_mortems_are_owed_validated_and_counted(self):
        from zoh import notify
        from zoh.research import opportunities as opp

        def row(t, sym, direction, move, grade, action="none", source="intraday", kind="company_news"):
            return {"date": "2026-11-13", "time": t, "type": kind, "symbol": sym, "direction": direction,
                    "action": action, "source": source, "entry_close_pct": str(move), "vs_spy_pct": "0.1",
                    "best_after_entry_pct": "0", "grade": grade}
        rows = [row("09:31", "TSLA", "call", -3.0, "wrong", "shadow", "sniper"),      # the pick, wrong
                row("10:17", "AMD", "put", 1.5, "paid", kind="relative_weakness"),     # right and not a pick: nothing owed
                row("10:17", "META", "call", -0.4, "wrong", kind="relative_strength"),
                row("11:22", "META", "call", 0.9, "right", kind="relative_strength"),  # a repeat: not a new idea
                {**row("10:00", "XLF", "call", -0.2, "wrong"), "date": "2026-11-12"}]
        owed = opp.to_review("2026-11-13", rows)
        self.assertEqual([(r["symbol"], r["grade"]) for r in owed], [("TSLA", "wrong"), ("META", "wrong")])
        note = {"date": "2026-11-13", "symbol": "TSLA", "direction": "call", "cause": "missed_news",
                "thought": "merger talks", "happened": "sold from the open", "lesson": "read again at 08:30"}
        with self.assertRaises(ValueError):
            opp.add_reviews([dict(note, cause="bad luck")], rows, [])            # not a cause on the list
        with self.assertRaises(ValueError):
            opp.add_reviews([dict(note, lesson=" ")], rows, [])                  # every field must be written
        with self.assertRaises(ValueError):
            opp.add_reviews([dict(note, symbol="NVDA")], rows, [])               # no such idea
        reviews = opp.add_reviews([note, dict(note, symbol="META", cause="no_catalyst")], rows, [])
        self.assertEqual([(r["symbol"], r["type"], r["grade"], r["cause"]) for r in reviews],
                         [("TSLA", "company_news", "wrong", "missed_news"), ("META", "relative_strength", "wrong", "no_catalyst")])
        self.assertEqual(len(opp.add_reviews([note], rows, reviews)), 2)        # written once
        self.assertEqual(opp.to_review("2026-11-13", rows, reviews), [])
        self.assertEqual(opp.cause_counts(reviews + [dict(reviews[0], symbol="X")]), [("missed_news", 2), ("no_catalyst", 1)])
        text = opp.scoreboard(rows, reviews=reviews)
        self.assertIn("## Why the wrong ones were wrong", text)
        self.assertIn("2 of 3 wrong ideas have a post-mortem", text)
        self.assertIn("| missed_news | 漏看消息 | 1 | 50% | -3.00% | company_news 1 |", text)
        self.assertIn("看错的原因（累计）：漏看消息 1 次", opp.summary_zh(rows, min_n=1, reviews=reviews)[-1])
        self.assertEqual(notify.postmortem_message({"date": "2026-11-13", "text": " 错 2 个 "}), "**🪞 机会复盘 2026-11-13**\n错 2 个")
        self.assertEqual(notify.postmortem_message({"date": "2026-11-13", "text": ""}), "")

    def test_conviction_is_kept_and_the_record_splits_by_it(self):
        import json as _json
        from zoh import notify
        from zoh.research import opportunities as opp
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bias" / "intraday").mkdir(parents=True)
            (root / "bias" / "2026-11-16.json").write_text(_json.dumps({
                "sniper": {"symbol": "V", "direction": "call", "catalyst": "upgrade"},
                "opportunities": [{"type": "analyst", "symbol": "AVGO", "direction": "put", "conviction": "no"},
                                  {"type": "sector_move", "symbol": "XLF", "direction": "call", "conviction": "sure"},
                                  {"type": "gapdown_rebound", "symbol": "AMD", "direction": "call", "conviction": "maybe"}]}))
            got = opp.collect("2026-11-16", root, {"variants": []})
        self.assertEqual([(o["symbol"], o["conviction"]) for o in got], [("V", "yes"), ("AVGO", "no"), ("XLF", ""), ("AMD", "maybe")])

        def row(sym, move, vs, conviction, action="none", source="premarket"):
            return {"date": "2026-11-16", "time": "09:31", "type": "analyst", "symbol": sym, "direction": "call",
                    "action": action, "source": source, "entry_close_pct": str(move), "vs_spy_pct": str(vs),
                    "best_after_entry_pct": "0", "conviction": conviction}
        rows = [row("V", -2.0, -1.5, "", "shadow", "sniper"), row("AVGO", 2.9, 2.3, "no"), row("META", 1.7, 1.1, "no"),
                row("XLF", 0.2, 0.3, ""), row("AMD", -1.1, -1.1, "maybe")]
        by = opp.board(rows, "conviction")
        self.assertEqual({k: v["n"] for k, v in by.items()}, {"yes": 1, "no": 2, "": 1, "maybe": 1})   # a pick is yes
        self.assertAlmostEqual(by["no"]["paid"], 1.0)
        text = opp.scoreboard(rows, small=1)
        self.assertIn("## By conviction", text)
        self.assertIn("| not stated | 1 |", text)
        zh = opp.summary_zh(rows, min_n=99, reviews=[])
        self.assertIn("我的判断：看好的 1 个：够赚钱 0%", zh[-1])
        self.assertIn("不看好（当对照）的 2 个：够赚钱 100%", zh[-1])
        self.assertIn("；不看好，当对照）", notify.opportunity_lines([{"symbol": "AVGO", "direction": "put", "type": "analyst",
                                                              "why_zh": "下调评级", "conviction": "no"}])[0])

    def test_from_extreme_says_how_far_the_idea_was_from_the_days_best_price(self):
        from zoh.research import opportunities as opp

        def bar(hhmm, o, h, l, c):
            return {"t": f"2026-11-17T{hhmm}:00-05:00", "o": o, "h": h, "l": l, "c": c}
        bars = [bar("09:30", 100, 101, 99.5, 100.5), bar("09:31", 100.5, 102, 100, 101.8),
                bar("10:17", 101.8, 102, 101.5, 101.9), bar("15:59", 101, 101.2, 100.8, 101)]
        self.assertEqual(opp.from_extreme(bars, "10:17", "call"), 0.2)      # 102 high before, entry 101.8
        self.assertEqual(opp.from_extreme(bars, "10:17", "put"), 2.26)      # 99.5 low before
        self.assertEqual(opp.from_extreme(bars, "09:30", "call"), opp.NO_BARS)
        s = opp.score(bars, "10:17", "call")
        self.assertEqual(s["from_extreme_pct"], 0.2)

        def row(sym, extreme, move):
            return {"date": "2026-11-17", "time": "10:17", "type": "analyst", "symbol": sym, "direction": "call",
                    "action": "none", "source": "intraday", "entry_close_pct": str(move), "vs_spy_pct": "0",
                    "best_after_entry_pct": "0", "conviction": "maybe", "from_extreme_pct": extreme}
        text = opp.scoreboard([row("COST", "0.1", -1.0), row("AVGO", "1.6", 1.2), row("CSCO", "first", -1.3),
                               row("MDT", "", -0.9)], small=1)
        self.assertIn("| at the day's extreme (under 0.25%) | 1 | 0% |", text)
        self.assertIn("| 1% or more from it | 1 | 100% |", text)
        self.assertIn("| listed in the first minute | 1 |", text)

    def test_rescore_fills_the_new_column_on_final_rows_without_rescoring_them(self):
        from zoh.research import opportunities as opp

        class Api:
            def stock_bars(self, symbol, start, end, feed="iex"):
                return [{"t": "2026-11-13T14:30:00Z", "o": 100, "h": 103, "l": 99, "c": 101},
                        {"t": "2026-11-13T15:17:00Z", "o": 102, "h": 102.5, "l": 101, "c": 102},
                        {"t": "2026-11-13T20:59:00Z", "o": 90, "h": 90, "l": 90, "c": 90}]
        rows = [{"date": "2026-11-13", "time": "10:17", "symbol": "AMD", "direction": "call", "final": "1",
                 "entry_close_pct": "2.10", "grade": "paid"}]
        opp.rescore(Api(), rows, today=date(2026, 11, 14))
        self.assertEqual(rows[0]["from_extreme_pct"], 0.98)                # 103 high before 10:17, entry 102
        self.assertEqual((rows[0]["entry_close_pct"], rows[0]["grade"]), ("2.10", "paid"))   # final row kept

    def test_after_the_market_takes_beta_times_spy_out(self):
        from zoh.research import opportunities as opp
        spy = [{"t": f"2026-09-{d:02d}T04:00:00Z", "c": 100 * (1.01 if d % 2 else 0.995) ** d} for d in range(1, 29)]
        spy += [{"t": f"2026-10-{d:02d}T04:00:00Z", "c": spy[-1]["c"] * (1.004 if d % 3 else 0.99) ** d} for d in range(1, 21)]
        stock = [{"t": b["t"], "c": 50.0} for b in spy]
        for i in range(1, len(spy)):                                     # the stock moves twice SPY, every day
            stock[i]["c"] = stock[i - 1]["c"] * (1 + 2 * (spy[i]["c"] / spy[i - 1]["c"] - 1))
        self.assertEqual(opp.beta_of(stock, spy, "2026-10-21"), 2.0)
        self.assertIsNone(opp.beta_of(stock[:10], spy, "2026-10-21"))    # too few days: no beta, no number
        self.assertEqual(opp.after_market(-0.56, -0.59, "call", 2.0), 0.62)    # fell less than twice SPY: tide
        self.assertEqual(opp.after_market(1.20, -0.50, "put", 2.0), 0.2)       # a put on a down tape keeps little

        class Api:
            def daily_bars_multi(self, symbols, start, end, feed="sip"):
                return {"AMAT": stock, "SPY": spy}
        rows = [{"date": "2026-10-21", "symbol": "AMAT", "direction": "call", "entry_close_pct": "-0.56", "spy_pct": "-0.59"},
                {"date": "2026-10-21", "symbol": "NEW", "direction": "call", "entry_close_pct": "1.0", "spy_pct": "0.2"},
                {"date": "2026-10-21", "symbol": "AMAT", "direction": "put", "entry_close_pct": "0.4", "spy_pct": "",
                 "after_mkt_pct": ""}]
        opp.fill_after_market(Api(), rows)
        self.assertEqual((rows[0]["beta"], rows[0]["after_mkt_pct"]), (2.0, 0.62))
        self.assertNotIn("after_mkt_pct", rows[1])                       # no daily bars for it: left empty
        self.assertEqual(rows[2]["after_mkt_pct"], "")                   # no SPY window on the row: left empty

    def test_the_opening_gap_is_signed_the_ideas_way(self):
        from zoh.research import opportunities as opp
        days = [{"t": "2026-12-04T05:00:00Z", "o": 178.0, "c": 180.23}, {"t": "2026-12-07T05:00:00Z", "o": 184.30, "c": 180.21}]
        self.assertEqual(opp.gap_of(days, "2026-12-07", "call"), 2.26)   # CRM 12-07: opened 2.3% the call's way
        self.assertEqual(opp.gap_of(days, "2026-12-07", "put"), -2.26)   # the same open is against a put
        self.assertIsNone(opp.gap_of(days, "2026-12-04", "call"))        # no bar before it: no number
        self.assertIsNone(opp.gap_of(days, "2026-12-08", "call"))        # no bar for the day
        self.assertEqual([opp.gap_bucket(g) for g in (-0.4, 1.4, 2.26, 3.0)], list(opp.GAP_BUCKETS))

        class Api:
            def daily_bars_multi(self, symbols, start, end, feed="sip"):
                return {"CRM": days}
        rows = [{"date": "2026-12-07", "symbol": "CRM", "direction": "call"},
                {"date": "2026-12-07", "symbol": "LLY", "direction": "call"},
                {"date": "2026-12-07", "symbol": "CRM", "direction": "call", "gap_pct": "9.9"}]
        opp.fill_gaps(Api(), rows)
        self.assertEqual(rows[0]["gap_pct"], 2.26)
        self.assertNotIn("gap_pct", rows[1])                              # no daily bars for it: left empty
        self.assertEqual(rows[2]["gap_pct"], "9.9")                       # filled once, never rewritten

    def test_a_pick_leads_the_idea_it_repeats(self):
        from zoh.research import opportunities as opp

        def row(time, kind, action, move, source="intraday", conviction="maybe"):
            return {"date": "2026-11-18", "time": time, "type": kind, "symbol": "TSM", "direction": "put", "action": action,
                    "source": source, "entry_close_pct": str(move), "vs_spy_pct": "0.1", "best_after_entry_pct": "1.0",
                    "grade": opp.grade_of(move), "conviction": conviction, "after_mkt_pct": str(move), "final": "1"}
        rows = [row("10:17", "sector_intraday", "none", 0.26), row("11:24", "intraday", "shadow", -0.90, conviction="yes")]
        one = opp.ideas(rows)
        self.assertEqual(len(one), 1)
        self.assertEqual((one[0]["time"], one[0]["action"], one[0]["grade"], one[0]["type"], one[0]["conviction"]),
                         ("11:24", "shadow", "wrong", "sector_intraday", "yes"))
        self.assertEqual([r["symbol"] for r in opp.to_review("2026-11-18", rows)], ["TSM"])   # the pick owes a post-mortem
        self.assertEqual(len(opp.ideas(rows[:1])), 1)                    # without a pick the first mention stands
        text = opp.scoreboard(rows, small=1)
        self.assertIn("## After the market (since 2026-11-18, all rows)", text)
        self.assertIn("| picked (sniper or intraday pick) | 1 | 0% | -0.90% |", text)

    def test_the_1316_would_be_picks_keep_their_repeats(self):
        from zoh.research import opportunities as opp

        def row(time, sym, move, conviction, source="intraday", day="2026-11-16"):
            return {"date": day, "time": time, "type": "sector_intraday", "symbol": sym, "direction": "put",
                    "action": "none", "source": source, "entry_close_pct": str(move), "vs_spy_pct": "0.26",
                    "best_after_entry_pct": "0.9", "conviction": conviction}
        rows = [row("10:19", "MU", 0.52, "maybe"), row("13:17", "MU", 0.53, "yes"),       # repeats the morning idea
                row("13:17", "AMD", 1.40, "yes", day="2026-11-17"), row("13:17", "TSM", 2.0, "maybe"),
                row("12:10", "INTC", 3.0, "yes"), row("13:20", "NVDA", 1.5, "yes", source="premarket")]
        late = opp.late_picks(rows)
        self.assertEqual([(r["date"], r["symbol"]) for r in late], [("2026-11-16", "MU"), ("2026-11-17", "AMD")])
        self.assertEqual([r["symbol"] for r in opp.ideas(rows) if r["symbol"] == "MU"], ["MU"])  # ideas() keeps the 10:19 one
        text = opp.scoreboard(rows, small=1)
        self.assertIn("## The 13:16 would-be picks (the comeback bar)", text)
        self.assertIn("So far 2 logged, 1 went 1% further.", text)
        self.assertIn("| 2026-11-16 | 13:17 | MU | put | +0.53% | +0.26% |", text)
        self.assertNotIn("would-be picks", opp.scoreboard(rows[:1], small=1))

    def test_discord_lines_grade_and_compare(self):
        import csv as _csv
        from zoh import notify
        from zoh.research.opportunities import FIELDS
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rows = [{"date": "2026-11-13", "time": "10:17", "type": "relative_weakness", "symbol": "AMD", "direction": "put",
                     "entry_close_pct": "2.10", "best_after_entry_pct": "3.00", "vs_spy_pct": "1.30", "grade": "paid"},
                    {"date": "2026-11-13", "time": "10:17", "type": "sector_intraday", "symbol": "SMH", "direction": "put",
                     "entry_close_pct": "0.40", "best_after_entry_pct": "1.50", "vs_spy_pct": "-0.20", "grade": "right"},
                    {"date": "2026-11-13", "time": "11:22", "type": "relative_weakness", "symbol": "AMD", "direction": "put",
                     "entry_close_pct": "0.10", "best_after_entry_pct": "0.70", "vs_spy_pct": "0.05", "grade": "right"},
                    {"date": "2026-11-12", "time": "09:31", "type": "analyst", "symbol": "AMD", "direction": "call",
                     "entry_close_pct": "-1.00", "best_after_entry_pct": "0.20"}]
            with (root / "opportunities.csv").open("w", newline="") as f:
                w = _csv.DictWriter(f, fieldnames=FIELDS)
                w.writeheader()
                w.writerows(rows)
            lines = notify.scored_lines("2026-11-13", root)
            old = notify.scored_lines("2026-11-12", root)
        self.assertTrue(lines[0].startswith("💰 AMD 看跌｜板块里最弱：10:17 起到收盘 +2.10%，比大盘多 1.30%"))
        self.assertIn("✅ SMH 看跌", lines[1])
        self.assertIn("比大盘少 0.20%，只是跟着大盘", lines[1])
        self.assertIn("另有 1 条是同一想法后来再提", lines[2])
        self.assertTrue(any(l.startswith("累计 3 个想法") for l in lines))
        self.assertTrue(old[0].startswith("❌ AMD 看涨｜评级变动"))       # a row from before the new columns still posts
        self.assertEqual(notify.scored_lines("2026-11-10", root), [])

    def test_collect_reads_all_three_sources(self):
        import json as _json
        from zoh.research.opportunities import collect
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bias" / "intraday").mkdir(parents=True)
            (root / "opportunities").mkdir()
            (root / "bias" / "2026-10-29.json").write_text(_json.dumps({
                "sniper": {"symbol": "V", "direction": "call", "catalyst_type": "company_news"},
                "opportunities": [{"type": "rotation_laggard", "symbol": "META", "direction": "call"}]}))
            (root / "bias" / "intraday" / "2026-10-29.json").write_text(_json.dumps({
                "picks": [{"time": "13:16", "symbol": "ORCL", "direction": "put"}]}))
            (root / "opportunities" / "2026-10-29.json").write_text(_json.dumps({
                "opportunities": [{"type": "financing_fade", "symbol": "MSFT", "direction": "put"}]}))
            got = [(o["symbol"], o["source"]) for o in collect("2026-10-29", root)]
        self.assertEqual(got, [("V", "sniper"), ("META", "premarket"), ("ORCL", "intraday"), ("MSFT", "review")])

    def test_pick_action_follows_the_variant_real_risk(self):
        import json as _json
        from zoh import journal
        from zoh.research.opportunities import collect, pick_action
        live = {"variants": [{"id": "catalyst_open", "real_risk": 0.2}, {"id": "catalyst_intraday", "real_risk": 0.2}]}
        shadow = {"variants": [{"id": "catalyst_open", "real_risk": 0}, {"id": "catalyst_intraday", "real_risk": 0}]}
        self.assertEqual(pick_action("sniper", live), "real")
        self.assertEqual(pick_action("intraday", shadow), "shadow")
        self.assertEqual(pick_action("sniper", {"variants": []}), "shadow")
        # the checked-in config has both shadow-only since 2026-11-09
        self.assertEqual(pick_action("sniper", journal.load_config()), "shadow")
        self.assertEqual(pick_action("intraday", journal.load_config()), "shadow")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bias" / "intraday").mkdir(parents=True)
            (root / "bias" / "2026-11-10.json").write_text(_json.dumps({"sniper": {"symbol": "TSM", "direction": "call"}}))
            (root / "bias" / "intraday" / "2026-11-10.json").write_text(_json.dumps(
                {"picks": [{"time": "10:18", "symbol": "AMZN", "direction": "call"}]}))
            self.assertEqual([o["action"] for o in collect("2026-11-10", root, live)], ["real", "real"])
            self.assertEqual([o["action"] for o in collect("2026-11-10", root, shadow)], ["shadow", "shadow"])


class NotifyTest(unittest.TestCase):
    def test_no_webhook_is_a_quiet_no_op(self):
        import os
        from zoh import notify
        names = list(notify.CHANNELS.values()) + [notify.FALLBACK]
        saved = {n: os.environ.pop(n) for n in names if n in os.environ}
        try:
            self.assertFalse(notify.post("hello", "premarket"))
            os.environ["DISCORD_WEBHOOK_URL"] = "https://example.invalid/fallback"
            self.assertEqual(notify.webhook("premarket"), "https://example.invalid/fallback")
            os.environ["DISCORD_WEBHOOK_PREMARKET"] = "https://example.invalid/premarket"
            self.assertEqual(notify.webhook("premarket"), "https://example.invalid/premarket")
            self.assertEqual(notify.webhook("trades"), "https://example.invalid/fallback")
        finally:
            for n in names:
                os.environ.pop(n, None)
            os.environ.update(saved)

    def test_channels_without_a_webhook_fall_back_to_the_owners_channel(self):
        import os
        from zoh import notify
        names = list(notify.CHANNELS.values()) + [notify.FALLBACK]
        saved = {n: os.environ.pop(n) for n in names if n in os.environ}
        try:
            os.environ["DISCORD_WEBHOOK_PREMARKET"] = "https://example.invalid/premarket"
            self.assertEqual(notify.webhook("review"), "https://example.invalid/premarket")
            self.assertEqual(notify.webhook("intraday"), "https://example.invalid/premarket")
            self.assertFalse(notify.has_own("review"))
        finally:
            for n in names:
                os.environ.pop(n, None)
            os.environ.update(saved)
        msg = notify.check_message({"date": "2026-11-02", "text": "大盘：不做，对。"})
        self.assertEqual(msg, "**🔎 盘后核对 2026-11-02**\n大盘：不做，对。")
        self.assertEqual(notify.check_message({"date": "2026-11-02"}), "")

    def test_messages_are_plain_chinese(self):
        from zoh import notify
        bias = {"date": "2026-11-02", "bias": "none", "p_up": 0.53, "summary": "English summary",
                "zh": {"summary": "反弹日，不做。", "heating": "医疗", "cooling": "芯片"},
                "sniper": {"symbol": "GEV", "direction": "call", "catalyst": "HSBC upgrade"},
                "opportunities": [{"type": "financing_fade", "symbol": "ORCL", "direction": "put",
                                   "why": "offering", "why_zh": "增发 $200 亿", "action": "none"}]}
        text = notify.bias_message(bias)
        self.assertIn("大盘 SPY：**不做**（收盘高于开盘的概率 53%）", text)
        self.assertIn("理由：反弹日，不做。", text)
        self.assertIn("狙击：**GEV 看涨**", text)
        self.assertIn("1. ORCL 看跌｜借钱搞 AI 被抛：增发 $200 亿（只记录）", text)
        self.assertNotIn("English summary", text)
        self.assertEqual(notify._contract("ORCL261030P00134000"), "ORCL 10-30 134 看跌")
        self.assertEqual(notify._usd(-215.0), "-$215")

    def test_long_text_is_split_under_the_limit(self):
        from zoh import notify
        parts = notify.chunks("x" * 50 + "\n" + "y" * 4000)
        self.assertTrue(all(len(p) <= 2000 for p in parts))
        self.assertEqual("".join(parts).replace("\n", ""), "x" * 50 + "y" * 4000)


class ShadowRiskTest(unittest.TestCase):
    """A shadow-only variant can size off its own fraction of the stake ("shadow_risk"): the hero
    shadows (2026-11-03) put the whole ledger on one pick; the default is the phase risk."""

    def _enter(self, variant):
        class FakeBot(botmod.Bot):
            def __init__(self):
                self.today, self.dry_run, self.underlying = date(2026, 11, 3), True, "SPY"
                self.config = {"backtest": {"start_equity": 500}}
                self.state = {"equity_start": 500.0, "risk_per_trade": 0.2, "champion": "rebound_scanner"}

            def nearest_chain(self, underlying, direction, spot, now, width):
                return [{"symbol": "MU261103P00860000", "strike": 860.0, "ask": 0.5, "bid": 0.45,
                         "delta": -0.2}]

        vstate = {}
        FakeBot().try_enter(variant, vstate, "put", 870.0, datetime(2026, 11, 3, 11, 3, tzinfo=ET),
                            underlying="MU")
        return vstate["shadow"]["qty"]

    def test_hero_shadow_takes_the_whole_stake(self):
        self.assertEqual(self._enter({"id": "catalyst_intraday_hero", "target_delta": 0.2, "shadow_risk": 1.0}), 10)
        self.assertEqual(self._enter({"id": "catalyst_intraday", "target_delta": 0.2}), 2)

    def test_hero_shadows_hold_to_the_close(self):
        config = json.loads((journal.ROOT / "config" / "strategy.json").read_text())
        heroes = [v for v in config["variants"] if v["id"].endswith("_hero")]
        self.assertEqual(len(heroes), 2)
        for v in heroes:
            self.assertEqual(v["shadow_risk"], 1.0)
            self.assertNotIn("real_risk", v)
            for k in ("take_profit", "stop_loss", "trail_after"):
                self.assertIsNone(v.get(k), k)
            self.assertNotIn("half_at", v)
        self.assertLessEqual(len(config["variants"]), 12)


class LedgerSizingTest(unittest.TestCase):
    """Owner, 2026-11-09: a ledger variant buys one contract near the money for up to half its ledger,
    and the sniper / intraday pick variants are shadow-only until their live rule turns positive."""

    def test_ledger_budget_and_contract_cap(self):
        self.assertEqual(botmod.ledger_budget({"equity": 410.0}, {"risk": 0.5}), 205.0)
        self.assertEqual(botmod.ledger_budget({"equity": 410.0}, {}), 82.0)
        self.assertEqual(botmod.cap_contracts(3, {"max_contracts": 1}), 1)
        self.assertEqual(botmod.cap_contracts(3, {}), 3)
        self.assertEqual(botmod.cap_contracts(0, {"max_contracts": 1}), 0)

    def test_config_after_2026_11_09(self):
        config = json.loads((journal.ROOT / "config" / "strategy.json").read_text())
        cfg = config["ledgers"]
        self.assertEqual(cfg["risk"], 0.5)
        self.assertEqual(cfg["max_contracts"], 1)
        self.assertLessEqual(cfg["one_contract_cap"], 0.5)
        by_id = {v["id"]: v for v in config["variants"]}
        for vid in cfg["variants"]:
            self.assertTrue(0.30 <= by_id[vid]["target_delta"] <= 0.45, vid)
        for vid in ("catalyst_open", "catalyst_intraday"):
            self.assertEqual(by_id[vid].get("real_risk", 0), 0, vid)
        # the hero shadows still put the whole ledger on the pick
        for vid in ("catalyst_open_hero", "catalyst_intraday_hero"):
            self.assertEqual(by_id[vid]["shadow_risk"], 1.0)

    def _enter_ledger(self, candidates, cfg):
        orders = []

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.api, self.dry_run, self.underlying = None, False, "SPY"
                self.today = date(2026, 11, 9)
                self.config = {"backtest": {"start_equity": 500}, "ledgers": cfg}
                self.state = {"equity_start": 457.0, "risk_per_trade": 0.2, "champion": "nvda_gapdown_put",
                              "real_underlyings": [],
                              "ledgers": {"spy_open_drive": {"equity": 410.0, "paused": False, "generation": 1}}}

            def _order(self, symbol, qty, side, kind, tag, limit=None):
                orders.append((symbol, qty, limit))
                return qty, limit

        vstate = {}
        old = botmod.chain_candidates
        botmod.chain_candidates = lambda *a, **k: candidates
        try:
            FakeBot().try_enter({"id": "spy_open_drive", "target_delta": 0.35}, vstate, "call", 747.5,
                                datetime(2026, 11, 9, 10, 1, tzinfo=ET))
        finally:
            botmod.chain_candidates = old
        return orders, vstate

    def test_an_unfilled_real_entry_is_written_down(self):
        """2026-11-09: the real order for the SPY call went unfilled and the shadow made +280%. The
        miss is recorded so the review can leave that shadow row out (SUNDAY_TESTS 83)."""
        cands = [{"symbol": "SPY261109C00750000", "strike": 750, "ask": 1.80, "bid": 1.78, "delta": 0.36, "quote_time": None}]
        cfg = {"base": 500, "dead": 50, "risk": 0.5, "one_contract_cap": 0.5, "pause_after": 5, "max_contracts": 1}
        missed = []

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.api, self.dry_run, self.underlying = None, False, "SPY"
                self.today = date(2026, 11, 9)
                self.config = {"backtest": {"start_equity": 500}, "ledgers": cfg}
                self.state = {"equity_start": 457.0, "risk_per_trade": 0.2, "champion": "nvda_gapdown_put",
                              "real_underlyings": [],
                              "ledgers": {"spy_open_drive": {"equity": 410.0, "paused": False, "generation": 1}}}

            def _buy_entry(self, symbol, qty, ask):
                return 0, None

        vstate = {}
        old, old_log = botmod.chain_candidates, botmod.journal.append_unfilled
        botmod.chain_candidates = lambda *a, **k: cands
        botmod.journal.append_unfilled = missed.append
        try:
            FakeBot().try_enter({"id": "spy_open_drive", "target_delta": 0.35}, vstate, "call", 747.5,
                                datetime(2026, 11, 9, 10, 1, tzinfo=ET))
        finally:
            botmod.chain_candidates, botmod.journal.append_unfilled = old, old_log
        self.assertNotIn("real", vstate)
        self.assertEqual(vstate["shadow"]["contract"], "SPY261109C00750000")
        self.assertEqual(missed, [{"date": "2026-11-09", "variant": "spy_open_drive",
                                   "contract": "SPY261109C00750000", "limit": 1.80}])

    def test_ledger_variant_buys_one_near_the_money_contract_off_its_ledger(self):
        """2026-11-09 10:01: SPY 747.5. The old 20% / 0.15-delta rule bought the 753C at 0.37; half the
        $410 ledger ($205) now buys the 0.35-delta 750C at 1.80, one contract, shadow and real alike."""
        cands = [{"symbol": "SPY261109C00753000", "strike": 753, "ask": 0.37, "bid": 0.36, "delta": 0.14, "quote_time": None},
                 {"symbol": "SPY261109C00750000", "strike": 750, "ask": 1.80, "bid": 1.78, "delta": 0.36, "quote_time": None},
                 {"symbol": "SPY261109C00748000", "strike": 748, "ask": 2.90, "bid": 2.85, "delta": 0.48, "quote_time": None}]
        cfg = {"base": 500, "dead": 50, "risk": 0.5, "one_contract_cap": 0.5, "pause_after": 5, "max_contracts": 1}
        orders, vstate = self._enter_ledger(cands, cfg)
        self.assertEqual(vstate["shadow"]["contract"], "SPY261109C00750000")
        self.assertEqual(vstate["shadow"]["qty"], 1)
        self.assertEqual(orders, [("SPY261109C00750000", 1, 1.80)])
        self.assertEqual(vstate["real"]["qty"], 1)
        # a cheap contract would afford several; max_contracts keeps it to one
        cheap = [{"symbol": "SPY261109C00751000", "strike": 751, "ask": 0.80, "bid": 0.78, "delta": 0.33, "quote_time": None}]
        orders, vstate = self._enter_ledger(cheap, cfg)
        self.assertEqual(vstate["shadow"]["qty"], 1)
        self.assertEqual(orders, [("SPY261109C00751000", 1, 0.80)])
        # nothing within half the ledger at the delta floor: no entry at all
        pricey = [{"symbol": "SPY261109C00748000", "strike": 748, "ask": 2.90, "bid": 2.85, "delta": 0.48, "quote_time": None}]
        orders, vstate = self._enter_ledger(pricey, cfg)
        self.assertNotIn("shadow", vstate)
        self.assertEqual(orders, [])


class RatingOpenTest(unittest.TestCase):
    """Weekly review 2026-11-15: a shadow sample of the rating-change snipers near the money. Retired on
    2026-11-22 by the bar written for it: on 260 upgrades it was not found on, its own rule made -17%
    (-20% without the best two). The fixed-contracts and classes mechanics below stay for the next sample."""

    def test_config(self):
        config = json.loads((journal.ROOT / "config" / "strategy.json").read_text())
        by_id = {v["id"]: v for v in config["variants"]}
        self.assertNotIn("rating_open", by_id)
        self.assertNotIn("rating_open", config["ledgers"]["variants"])
        self.assertNotIn("rebound_scanner", by_id)          # retired 2026-11-15
        self.assertLessEqual(len(config["variants"]), 12)

    def test_fixed_contracts_buy_the_target_delta_whatever_it_costs(self):
        """2026-11-12: AMD at 568 on an upgrade. The $78 stake found nothing at 0.06 delta or more and the day
        gave no sample; the 0.45-delta 575C cost $979."""
        cands = [{"symbol": "AMD261113C00617500", "strike": 617.5, "ask": 1.65, "bid": 1.60, "delta": 0.10, "quote_time": None},
                 {"symbol": "AMD261113C00575000", "strike": 575, "ask": 9.79, "bid": 9.60, "delta": 0.45, "quote_time": None}]
        orders = []

        class FakeBot(botmod.Bot):
            def __init__(self):
                self.api, self.dry_run, self.underlying = None, False, "SPY"
                self.today, self.earnings = date(2026, 11, 12), {}
                self.config = {"backtest": {"start_equity": 500}}
                self.state = {"equity_start": 391.0, "risk_per_trade": 0.2, "champion": "nvda_gapdown_put",
                              "real_underlyings": []}

            def nearest_chain(self, underlying, direction, spot, now, width):
                return cands

            def _order(self, symbol, qty, side, kind, tag, limit=None):
                orders.append((symbol, qty, limit))
                return qty, limit

        now = datetime(2026, 11, 12, 9, 32, tzinfo=ET)
        rating = {"id": "rating_open", "signal": "catalyst", "contracts": 2, "real_risk": 0, "target_delta": 0.45}
        vstate = {}
        FakeBot().try_enter(rating, vstate, "call", 568.0, now, underlying="AMD")
        self.assertEqual((vstate["shadow"]["contract"], vstate["shadow"]["qty"]), ("AMD261113C00575000", 2))
        self.assertNotIn("real", vstate)
        self.assertEqual(orders, [])
        # without "contracts" the same stake buys nothing near the money: the 0.10-delta contract costs $165
        vstate = {}
        FakeBot().try_enter({"id": "catalyst_open", "signal": "catalyst", "real_risk": 0, "target_delta": 0.1},
                            vstate, "call", 568.0, now, underlying="AMD")
        self.assertNotIn("shadow", vstate)
        # a variant that trades real money keeps its stake: "contracts" is for shadow samples only
        vstate = {}
        FakeBot().try_enter({**rating, "real_risk": 0.2}, vstate, "call", 568.0, now, underlying="AMD")
        self.assertNotIn("shadow", vstate)

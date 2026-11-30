"""Pure strategy logic shared by the live bot, the backtester and the tests.

Bars are dicts with keys t (aware datetime in US/Eastern), o, h, l, c.
A variant is a dict from config/strategy.json describing one strategy.
"""
import math
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
MARKET_OPEN = time(9, 30)
MARKET_CLOSE = time(16, 0)
TRADING_MINUTES_PER_YEAR = 252 * 390


def hhmm(text):
    hours, minutes = map(int, text.split(":"))
    return time(hours, minutes)


def minutes_after_open(minutes):
    return (datetime(2000, 1, 1, 9, 30) + timedelta(minutes=minutes)).time()


def parse_bar(raw):
    t = datetime.fromisoformat(raw["t"].replace("Z", "+00:00")).astimezone(ET)
    return {"t": t, "o": raw["o"], "h": raw["h"], "l": raw["l"], "c": raw["c"]}


def regular_session(bars):
    return [b for b in bars if MARKET_OPEN <= b["t"].time() < MARKET_CLOSE]


# --- day context -------------------------------------------------------------
# Facts about the day that signals and filters may use:
#   events: macro releases today (e.g. ["CPI"]), gap_pct: open vs previous close in %,
#   bias: Claude's pre-market call ({"bias": "call"|"put"|"none", ...}) or None,
#   cross: today's bars for other assets ({"TLT": [...], "USO": [...]}).

def day_context(day, events_by_date, prev_close=None, open_price=None, bias=None, cross=None):
    gap = (open_price / prev_close - 1) * 100 if prev_close and open_price else None
    return {"events": events_by_date.get(day.isoformat(), []), "gap_pct": gap, "bias": bias,
            "cross": cross or {}, "weekday": day.weekday(), "opex_week": opex_week(day)}


def opex_week(day):
    """Mon-Fri week holding the month's third Friday (monthly options expiry). Following the
    open lost there on real prices: calls -49%, puts -38% a trade (journal/research/REGIME.md)."""
    first = day.replace(day=1)
    third_friday = first + timedelta(days=(4 - first.weekday()) % 7 + 14)
    monday = day - timedelta(days=day.weekday())
    return monday <= third_friday <= monday + timedelta(days=4)


# Same-day option expiries: index ETFs daily; the largest single stocks Mon/Wed/Fri (since
# 2026-01-26); every other optionable stock only on Fridays.
DAILY_EXPIRY = {"SPY", "QQQ", "IWM"}
MWF_EXPIRY = {"AAPL", "AMZN", "MSFT", "META", "NVDA", "TSLA", "GOOGL", "AVGO", "AMD", "MU"}


def same_day_expiry(symbol, weekday):
    if symbol in DAILY_EXPIRY:
        return weekday < 5
    if symbol in MWF_EXPIRY:
        return weekday in (0, 2, 4)
    return weekday == 4


# NYSE full-day closures (nyse.com holiday calendar). Weekdays alone counted 2026-11-26 (Thanksgiving) as the
# day after 11-25, so a report on Friday 11-27 would not have been seen from the Wednesday before it (the other
# Claude found the same slip in its own expiry clock on 2026-11-27).
NYSE_HOLIDAYS = {
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25", "2026-06-19", "2026-07-03",
    "2026-09-07", "2026-11-26", "2026-12-25",
    "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05",
    "2027-09-06", "2027-11-25", "2027-12-24",
}


def is_session(day):
    """A weekday that is not an NYSE holiday (half days count as sessions)."""
    return day.weekday() < 5 and day.isoformat() not in NYSE_HOLIDAYS


def reports_soon(symbol, day, earnings):
    """True if `symbol` reports on `day` or the next trading day (config/earnings.json). A carried
    news pick must not be held into the print: reaction days averaged -1.6% (RUNUP.md), and on
    2026-10-26 the INTC intraday pick's nearest expiry (10-30) came after its 10-29 report."""
    nxt = day + timedelta(days=1)
    while not is_session(nxt):
        nxt += timedelta(days=1)
    for date_text, symbols in (earnings or {}).items():
        if symbol in symbols and datetime.fromisoformat(date_text).date() in (day, nxt):
            return True
    return False


def reported_recently(symbol, day, earnings, days):
    """True if `symbol` reported within the last `days` trading days (NYSE sessions) up to `day`.
    Post-earnings opening bounces looked like leaders and failed: NFLX 2026-10-21/22 for
    leader_follow, -88% and -55%."""
    for date_text, symbols in (earnings or {}).items():
        if symbol not in symbols:
            continue
        report = datetime.fromisoformat(date_text).date()
        if report > day:
            continue
        sessions = sum(1 for i in range((day - report).days) if is_session(report + timedelta(days=i + 1)))
        if sessions <= days:
            return True
    return False


def with_gap(ctx, prev_close, open_price):
    """The day context re-based on another stock's own overnight gap."""
    gap = (open_price / prev_close - 1) * 100 if prev_close and open_price else None
    return {**ctx, "gap_pct": gap}


def cross_assets(variants):
    return sorted({v["asset"] for v in variants if v.get("signal") == "cross"})


def passes_filters(variant, ctx):
    """Day-level filters a variant can declare in config, checked before its signal."""
    days = variant.get("days")
    if days == "event" and not ctx["events"]:
        return False
    if days == "non_event" and ctx["events"]:
        return False
    weekdays = variant.get("weekdays")  # e.g. [0, 2, 4]: single-stock same-day expiries
    if weekdays is not None and ctx.get("weekday") not in weekdays:
        return False
    if variant.get("skip_opex_week") and ctx.get("opex_week"):
        return False
    return True


def _gap_direction(ctx, min_gap_pct):
    gap = ctx.get("gap_pct")
    if gap is None or abs(gap) < min_gap_pct:
        return None
    return "call" if gap > 0 else "put"


# --- signals -------------------------------------------------------------
# Each signal sees today's closed bars so far plus the day context and returns
# "call", "put" or None.

def _flip(direction, variant):
    if direction and variant.get("fade"):
        return "put" if direction == "call" else "call"
    return direction


def signal_orb(bars, variant, ctx=None):
    """Opening-range breakout: close beyond the high/low of the first N minutes."""
    end = minutes_after_open(variant.get("or_minutes", 30))
    rng = [b for b in bars if b["t"].time() < end]
    after = [b for b in bars if b["t"].time() >= end]
    if len(rng) < 3 or not after:
        return None
    hi = max(b["h"] for b in rng)
    lo = min(b["l"] for b in rng)
    buffer = variant.get("buffer_pct", 0) / 100
    last = after[-1]["c"]
    direction = None
    if last > hi * (1 + buffer):
        direction = "call"
    elif last < lo * (1 - buffer):
        direction = "put"
    return _flip(direction, variant)


def signal_momentum(bars, variant, ctx=None):
    """Trend day: after N minutes, follow the move from the open if it exceeds a threshold."""
    if not bars or bars[-1]["t"].time() < minutes_after_open(variant.get("after_minutes", 60)):
        return None
    ret = bars[-1]["c"] / bars[0]["o"] - 1
    if variant.get("relative"):  # move beyond the index's own move since the open
        ret -= (ctx or {}).get("index_ret", 0.0)
    threshold = variant.get("threshold_pct", 0.3) / 100
    direction = None
    if ret >= threshold:
        direction = "call"
    elif ret <= -threshold:
        direction = "put"
    sides = variant.get("sides")  # e.g. ["up"]: only follow moves up
    if direction and sides and ("up" if direction == "call" else "down") not in sides:
        return None
    return _flip(direction, variant)


def rank_by_move(candidates, sides=None):
    """Scanner order for "pick": "strongest": biggest move from the open first (only the
    upward move counts when sides == ["up"]). candidates: (symbol, bars, ctx) tuples."""
    def move(c):
        bars = c[1]
        if not bars:
            return float("-inf")
        ret = bars[-1]["c"] / bars[0]["o"] - 1
        return ret if sides == ["up"] else abs(ret)
    return sorted(candidates, key=move, reverse=True)


def signal_gap(bars, variant, ctx):
    """Overnight gap: once N minutes have traded, follow (or fade) a gap of at least X%.
    With confirm_pct, the move since the open must already go the trade's way by that much
    (a gap up that has slipped below its open -> put)."""
    if not bars or bars[-1]["t"].time() < minutes_after_open(variant.get("after_minutes", 1)):
        return None
    direction = _gap_direction(ctx, variant.get("min_gap_pct", 0.3))
    sides = variant.get("sides")  # e.g. ["up"]: only act on up gaps
    if direction and sides and ("up" if direction == "call" else "down") not in sides:
        return None
    direction = _flip(direction, variant)
    confirm = variant.get("confirm_pct")  # the move since the open must already agree
    if direction and confirm is not None:
        ret = bars[-1]["c"] / bars[0]["o"] - 1
        if (direction == "call" and ret < confirm / 100) or (direction == "put"
                                                             and ret > -confirm / 100):
            return None
    return direction


def signal_bias(bars, variant, ctx):
    """Claude's pre-market call. With confirm, the move since the open must agree."""
    bias = (ctx.get("bias") or {}).get("bias")
    if bias not in ("call", "put"):
        return None
    if not bars or bars[-1]["t"].time() < minutes_after_open(variant.get("after_minutes", 5)):
        return None
    if variant.get("confirm"):
        ret = bars[-1]["c"] / bars[0]["o"] - 1
        threshold = variant.get("threshold_pct", 0.1) / 100
        if (bias == "call" and ret < threshold) or (bias == "put" and ret > -threshold):
            return None
    return _flip(bias, variant)


def signal_cross(bars, variant, ctx):
    """Another asset leads SPY: after N minutes, trade SPY on that asset's move since its open.

    sign +1: asset up -> SPY call (e.g. TLT up = yields down); -1: asset up -> SPY put (oil).
    """
    if not bars or bars[-1]["t"].time() < minutes_after_open(variant.get("after_minutes", 10)):
        return None
    other = [b for b in (ctx.get("cross") or {}).get(variant["asset"], [])
             if b["t"] <= bars[-1]["t"]]
    if len(other) < 2:
        return None
    ret = (other[-1]["c"] / other[0]["o"] - 1) * variant.get("sign", 1)
    threshold = variant.get("threshold_pct", 0.2) / 100
    direction = None
    if ret >= threshold:
        direction = "call"
    elif ret <= -threshold:
        direction = "put"
    return _flip(direction, variant)


def sniper_pick(ctx):
    """Claude's single-stock pick for today: {"symbol", "direction", "catalyst", ...} or None."""
    pick = (ctx.get("bias") or {}).get("sniper") or None
    if not pick or pick.get("direction") not in ("call", "put") or not pick.get("symbol"):
        return None
    return pick


def signal_catalyst(bars, variant, ctx):
    """Trade Claude's pre-market single-stock pick once its price confirms after the open.

    `bars` here are the picked stock's bars (the bot swaps them in); fires when the move from
    the open, in the picked direction, reaches move_pct after N minutes. A variant with `classes`
    only takes picks whose `class` (upgrade, target, news) is listed.
    """
    pick = sniper_pick(ctx)
    if not pick or not bars:
        return None
    # "classes" keeps a variant to some kinds of catalyst (rating_open, 2026-11-15: 13 rating-change
    # snipers were right on 10 and +0.9% open to close, 10 company-news ones right on 5 and -0.5%).
    classes = variant.get("classes")
    if classes and pick.get("class") not in classes:
        return None
    if bars[-1]["t"].time() < minutes_after_open(variant.get("after_minutes", 15)):
        return None
    move = bars[-1]["c"] / bars[0]["o"] - 1
    need = variant.get("move_pct", 1.0) / 100
    if (pick["direction"] == "call" and move >= need) or (pick["direction"] == "put"
                                                          and move <= -need):
        return pick["direction"]
    return None


def signal_flush(bars, variant, ctx=None):
    """Opening flush and reclaim: the first N minutes push X% beyond the open, then price
    takes back a fraction of that move -> trade the reversal (a flush down -> call).

    sides: ["down"] for flush-down/call only, ["up"] for spike-up/put only (default both).
    """
    end = minutes_after_open(variant.get("flush_minutes", 15))
    window = [b for b in bars if b["t"].time() < end]
    after = [b for b in bars if b["t"].time() >= end]
    if len(window) < 3 or not after:
        return None
    open_ = window[0]["o"]
    need = variant.get("flush_pct", 2.0) / 100
    frac = variant.get("reclaim", 0.5)
    sides = variant.get("sides") or ["down", "up"]
    last = after[-1]["c"]
    lo, hi = min(b["l"] for b in window), max(b["h"] for b in window)
    if "down" in sides and lo <= open_ * (1 - need) and last >= lo + frac * (open_ - lo):
        return _flip("call", variant)
    if "up" in sides and hi >= open_ * (1 + need) and last <= hi - frac * (hi - open_):
        return _flip("put", variant)
    return None


SIGNALS = {"orb": signal_orb, "momentum": signal_momentum, "gap": signal_gap,
           "bias": signal_bias, "cross": signal_cross, "catalyst": signal_catalyst,
           "flush": signal_flush}
LIVE_ONLY_SIGNALS = {"bias", "catalyst"}  # no history to backtest


def evaluate_signal(bars, variant, ctx=None):
    ctx = ctx or {"events": [], "gap_pct": None, "bias": None}
    if not passes_filters(variant, ctx):
        return None
    return SIGNALS[variant["signal"]](bars, variant, ctx)


# --- exits -----------------------------------------------------------------

def check_exit(entry, peak, price, variant, banked=False):
    """Exit reason for an open long option, or None. Time exits are the caller's job.
    banked: half was already sold at half_at; with "trail_after_half" (a giveback) the rest then
    trails from its peak, floored at the entry (spy_open_drive since 2026-10-26: half at 3x then
    trail +97% / +71% / +50% vs half then hold +77% / +50% / +27%, WEEK43_EXITS.md)."""
    tp = variant.get("take_profit")
    if tp is not None and price >= entry * (1 + tp):
        return "take_profit"
    sl = variant.get("stop_loss")
    if sl is not None and price <= entry * (1 - sl):
        return "stop_loss"
    give = variant.get("trail_after_half")
    if banked and give is not None and price <= max(entry, peak * (1 - give)):
        return "trail"
    trail_after = variant.get("trail_after")
    if trail_after is not None and peak >= entry * (1 + trail_after):
        floor = max(entry, peak * (1 - variant.get("trail_giveback", 0.4)))
        if price <= floor:
            return "trail"
    return None


# --- option math -----------------------------------------------------------

def norm_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def years_to_close(now, close=MARKET_CLOSE):
    minutes = (datetime.combine(now.date(), close, now.tzinfo) - now).total_seconds() / 60
    return max(minutes, 0) / TRADING_MINUTES_PER_YEAR


def years_to_expiry(now, expiry, close=MARKET_CLOSE):
    """Trading-time years from now to the close of the expiry day (weekdays only). A Friday
    option read on Thursday has a day and a half left, not the hours to today's close."""
    years = years_to_close(now, close)
    day = now.date()
    while day < expiry:
        day += timedelta(days=1)
        if day.weekday() < 5:
            years += 390 / TRADING_MINUTES_PER_YEAR
    return years


def implied_vol(price, spot, strike, years, kind, lo=0.01, hi=5.0):
    """Bisection on bs_price; None when the price is outside what the model can produce."""
    if price <= 0 or years <= 0:
        return None
    if not bs_price(spot, strike, years, lo, kind) <= price <= bs_price(spot, strike, years, hi, kind):
        return None
    for _ in range(60):
        mid = (lo + hi) / 2
        if bs_price(spot, strike, years, mid, kind) < price:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def bs_price(spot, strike, years, iv, kind):
    if years <= 0 or iv <= 0:
        return max(spot - strike, 0.0) if kind == "call" else max(strike - spot, 0.0)
    sd = iv * math.sqrt(years)
    d1 = (math.log(spot / strike) + 0.5 * sd * sd) / sd
    d2 = d1 - sd
    if kind == "call":
        return spot * norm_cdf(d1) - strike * norm_cdf(d2)
    return strike * norm_cdf(-d2) - spot * norm_cdf(-d1)


def bs_delta(spot, strike, years, iv, kind):
    if years <= 0 or iv <= 0:
        itm = spot > strike if kind == "call" else spot < strike
        return (1.0 if itm else 0.0) * (1 if kind == "call" else -1)
    sd = iv * math.sqrt(years)
    d1 = (math.log(spot / strike) + 0.5 * sd * sd) / sd
    return norm_cdf(d1) if kind == "call" else norm_cdf(d1) - 1


def parse_occ(symbol):
    """'SPY261005C00580000' -> ('SPY', '261005', 'call', 580.0)."""
    root, rest = symbol[:-15], symbol[-15:]
    kind = "call" if rest[6] == "C" else "put"
    return root, rest[:6], kind, int(rest[7:]) / 1000


# --- sizing & selection ------------------------------------------------------

def current_phase(config, equity):
    phases = sorted(config["phases"], key=lambda p: p["min_equity"])
    chosen = phases[0]
    for phase in phases:
        if equity >= phase["min_equity"]:
            chosen = phase
    return chosen


def contracts_for(budget, price):
    if price <= 0:
        return 0
    return int(budget // (price * 100))


def select_contract(candidates, target_delta, budget, min_delta=0.0):
    """Pick the affordable contract whose |delta| is closest to the target.

    candidates: dicts with symbol, strike, ask, delta (live quotes also carry bid). Returns one
    or None. A live quote with no bid has no buyer: the GEV 935C (10-30) was bought at its 2.19
    ask with bid 0 and was worth nothing from the first minute.

    min_delta: contracts below it are not the strategy, whatever the budget. On 2026-11-06 the
    $92 budget could not reach a 0.10-delta same-day LLY call and bought a 0.03-delta 1430C
    (6% out of the money) that could not pay while LLY rose 2% from its open. With a floor the
    answer is "nothing affordable", which is the honest one.
    """
    affordable = [c for c in candidates if c["ask"] > 0 and c["ask"] * 100 <= budget
                  and c["delta"] is not None and c.get("bid", 1) > 0
                  and abs(c["delta"]) >= min_delta]
    if not affordable:
        return None
    return min(affordable, key=lambda c: (abs(abs(c["delta"]) - target_delta), c["ask"]))


def round_limit(price, up=True):
    """Penny-pilot ticks: $0.01 below $3, $0.05 above."""
    tick = 0.01 if price < 3 else 0.05
    steps = math.ceil(price / tick - 1e-9) if up else math.floor(price / tick + 1e-9)
    return round(max(steps, 1) * tick, 2)

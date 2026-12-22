"""Whether a Trade run has anything left to do today (2026-12-22).

A scheduled run that starts after the day's own run has finished, or on a day the market is
closed, used to go through both bot jobs all the same: the bot exits at once, but the review
ran again and the day was posted to Discord again. On 2026-12-21 four crons arrived after the
close and posted the close four more times. The workflow's `wait` job asks here, after its
wait and before the bot jobs, and stops the run when the answer is skip=true. It is asked
before the run's own morning leg, so the run that trades a half day (whose morning leg already
finishes the day) is not stopped.

    python -m zoh.daygate >> "$GITHUB_OUTPUT"     # prints skip=true or skip=false
"""
import json
import sys
from datetime import datetime

from . import journal
from .strategy import ET


def skip_reason(state, today, trading):
    """Why this run's after-close steps should not run, or "" when they should.
    `state` is journal/state.json as found when the job starts, `today` an ISO date."""
    if not trading:
        return "market closed today"
    if state.get("date") == today and state.get("done"):
        return "today was already finished before this run"
    return ""


def main():
    today = datetime.now(ET).date()
    try:
        state = json.loads(journal.STATE_PATH.read_text())
    except (OSError, ValueError):
        state = {}
    trading = True
    try:
        from .alpaca import Alpaca
        session = Alpaca().calendar(today, today)
        trading = bool(session) and session[0]["date"] == today.isoformat()
    except Exception as e:  # no keys, no network: do what the workflow did before
        print(f"daygate: calendar not read ({e}); treated as a trading day", file=sys.stderr)
    reason = skip_reason(state, today.isoformat(), trading)
    if reason:
        print(f"daygate: {reason}", file=sys.stderr)
    print(f"skip={'true' if reason else 'false'}")


if __name__ == "__main__":
    main()

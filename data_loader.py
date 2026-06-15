"""Reads the pre-built data files and answers the questions the game asks.

The game uses ONLY the Python standard library here (csv, json, random, bisect)
-- all the slow work was already done by download_data.py. This module turns
the saved files into: a random round, current prices, a chart window, a
holding-period return, and crash detection.
"""

import bisect
import csv
import json
import os
import random

from strings import INSTRUMENTS

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data")
PRICES_DIR = os.path.join(DATA_DIR, "prices")

# Approximate trading days for each choice.
HOLD_DAYS = {"1mo": 21, "3mo": 63, "6mo": 126, "1yr": 252}
LOOKBACK_DAYS = {"1mo": 21, "6mo": 126, "1yr": 252, "5yr": 1260}
MAX_HOLD = HOLD_DAYS["1yr"]          # reserve a full year of future data
DROP_THRESHOLD = -0.15              # 15% drawdown counts as a "crash"
INDEX_SYMBOL = "INDEX_1X"          # the market, used for crash detection

_prices_cache = {}                  # symbol -> {"dates":[...], "adj":[...]}
_constituents_cache = None
_calendar_cache = None


# ---- loading -------------------------------------------------------------
def load_prices(symbol):
    """Return {"dates": [...], "adj": [...]} for a symbol (cached)."""
    if symbol in _prices_cache:
        return _prices_cache[symbol]
    path = os.path.join(PRICES_DIR, symbol + ".csv")
    dates, adj = [], []
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            dates.append(row["date"])
            adj.append(float(row["adj_close"]))
    data = {"dates": dates, "adj": adj}
    _prices_cache[symbol] = data
    return data


def load_constituents():
    global _constituents_cache
    if _constituents_cache is None:
        with open(os.path.join(DATA_DIR, "constituents.json")) as f:
            _constituents_cache = json.load(f)
    return _constituents_cache


def market_calendar():
    """Shared list of trading dates (from the index series)."""
    global _calendar_cache
    if _calendar_cache is None:
        _calendar_cache = load_prices(INDEX_SYMBOL)["dates"]
    return _calendar_cache


# ---- price lookups -------------------------------------------------------
def price_asof(symbol, date):
    """Latest adjusted close on or before `date`, or None if not listed yet."""
    data = load_prices(symbol)
    dates = data["dates"]
    i = bisect.bisect_right(dates, date) - 1
    if i < 0:
        return None
    return data["adj"][i]


def current_prices(symbols, date):
    """{symbol: price} as of `date`, skipping anything not trading yet."""
    out = {}
    for sym in symbols:
        p = price_asof(sym, date)
        if p is not None:
            out[sym] = p
    return out


# ---- round selection -----------------------------------------------------
def pick_round(min_stocks=25):
    """Choose a random month + start date and return that round's assets.

    Guarantees a full year of future data exists after the start date, so the
    player can pick any holding period (up to 1 year) without running off the
    end of the data.  Returns a dict:
        { "month": "YYYY-MM", "start_idx": int, "start_date": str,
          "stocks": [...up to 25...], "instruments": [...4...], "symbols": [...] }
    """
    cal = market_calendar()
    constituents = load_constituents()

    # Map each month to the calendar indices that fall in it AND leave a full
    # year of future data afterwards.
    month_to_indices = {}
    last_safe = len(cal) - MAX_HOLD - 1
    for idx in range(last_safe + 1):
        ym = cal[idx][:7]
        month_to_indices.setdefault(ym, []).append(idx)

    valid_months = [
        ym for ym, syms in constituents.items()
        if len(syms) >= min_stocks and ym in month_to_indices
    ]
    if not valid_months:   # relax if the universe is thin early on
        valid_months = [ym for ym in constituents if ym in month_to_indices]

    month = random.choice(valid_months)
    start_idx = random.choice(month_to_indices[month])
    stocks = list(constituents[month])

    return {
        "month": month,
        "start_idx": start_idx,
        "start_date": cal[start_idx],
        "stocks": stocks,
        "instruments": list(INSTRUMENTS),
        "symbols": stocks + list(INSTRUMENTS),
    }


# ---- chart + returns + events -------------------------------------------
def chart_window(symbol, end_idx, lookback_key):
    """List of (date, price) up to the round date, over the lookback range."""
    cal = market_calendar()
    look = LOOKBACK_DAYS.get(lookback_key, LOOKBACK_DAYS["1yr"])
    start = max(0, end_idx - look)
    points = []
    for idx in range(start, end_idx + 1):
        date = cal[idx]
        p = price_asof(symbol, date)
        if p is not None:
            points.append((date, p))
    return points


def compute_return(symbol, start_idx, hold_key):
    """(start_price, end_price, pct_return) over the holding period."""
    cal = market_calendar()
    hold = HOLD_DAYS[hold_key]
    end_idx = min(len(cal) - 1, start_idx + hold)
    start_price = price_asof(symbol, cal[start_idx])
    end_price = price_asof(symbol, cal[end_idx])
    if not start_price or not end_price:
        return start_price, end_price, 0.0
    return start_price, end_price, (end_price / start_price) - 1.0


def market_summary(start_idx, hold_key):
    """Summarize what the market (index) did during the holding window.

    Returns a dict:
        {"worst_dd": float<=0, "index_return": float,
         "is_crash": bool, "trough_month": "YYYY-MM"|None, "end_date": str}
    """
    cal = market_calendar()
    hold = HOLD_DAYS[hold_key]
    end_idx = min(len(cal) - 1, start_idx + hold)

    start_price = price_asof(INDEX_SYMBOL, cal[start_idx])
    end_price = price_asof(INDEX_SYMBOL, cal[end_idx])

    peak = None
    worst_dd = 0.0
    trough_date = None
    for idx in range(start_idx, end_idx + 1):
        p = price_asof(INDEX_SYMBOL, cal[idx])
        if p is None:
            continue
        if peak is None or p > peak:
            peak = p
        dd = (p / peak) - 1.0
        if dd < worst_dd:
            worst_dd = dd
            trough_date = cal[idx]

    index_return = 0.0
    if start_price and end_price:
        index_return = (end_price / start_price) - 1.0

    return {
        "worst_dd": worst_dd,
        "index_return": index_return,
        "is_crash": worst_dd <= DROP_THRESHOLD,
        "trough_month": trough_date[:7] if trough_date else None,
        "end_date": cal[end_idx],
    }

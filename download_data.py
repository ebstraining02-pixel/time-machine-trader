"""ONE-TIME data builder for Time Machine Trader.

Run this once (you need internet + `pip install yfinance`):

    python3 download_data.py

It downloads real NASDAQ history and writes everything the game needs into the
`data/` folder, so the game itself never touches the internet:

    data/prices/<SYMBOL>.csv   ->  date, adj_close, raw_close   (per stock)
    data/prices/INDEX_1X.csv   ->  synthetic NASDAQ index / leverage / inverse
    data/constituents.json     ->  { "YYYY-MM": [top 25 symbols by market cap] }

All the heavy lifting (point-in-time market-cap ranking, leverage synthesis)
happens HERE, so the game code stays simple: it just reads these files.

NOTE: market cap = raw_close * shares-outstanding is an approximation; old
shares data can be sparse. Good enough for a game, not for real trading.
"""

import csv
import json
import os

import yfinance as yf

# ---- configuration -------------------------------------------------------
START = "1986-01-01"
END = "2026-06-10"

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data")
PRICES_DIR = os.path.join(DATA_DIR, "prices")

# A broad pool of NASDAQ large caps spanning several decades. The more
# candidates, and the longer they have existed, the more meaningful the
# "top 25 at this date" ranking becomes.
CANDIDATES = [
    "AAPL", "MSFT", "INTC", "CSCO", "ORCL", "QCOM", "ADBE", "AMGN", "AMAT",
    "MU", "TXN", "ADI", "INTU", "ADSK", "KLAC", "LRCX", "MCHP", "SBUX",
    "COST", "PEP", "GILD", "BIIB", "REGN", "VRTX", "BKNG", "ROST", "MNST",
    "PCAR", "CTAS", "PAYX", "FAST", "CSGP", "ODFL", "DLTR", "EA", "MAR",
    "AMZN", "GOOGL", "NVDA", "META", "TSLA", "NFLX", "AVGO", "AMD", "PYPL",
    "ASML", "PDD", "MRVL", "WDAY", "TEAM",
]

# Synthetic instruments derived from the NASDAQ Composite (^IXIC). Real
# leverage/inverse ETFs are too young to offer from 1986, so we rebuild them
# from the index's daily returns exactly the way those funds work.
INDEX_TICKER = "^IXIC"
LEVERAGE = {"INDEX_1X": 1.0, "INDEX_2X": 2.0, "INVERSE_1X": -1.0, "INVERSE_2X": -2.0}


def ensure_dirs():
    os.makedirs(PRICES_DIR, exist_ok=True)


def write_price_csv(symbol, rows):
    """rows: list of (date_str, adj_close, raw_close)."""
    path = os.path.join(PRICES_DIR, symbol + ".csv")
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "adj_close", "raw_close"])
        for date_str, adj, raw in rows:
            writer.writerow([date_str, round(float(adj), 6), round(float(raw), 6)])


def download_stock(symbol):
    """Return (price_rows, shares_by_date) or (None, None) on failure."""
    try:
        df = yf.download(
            symbol, start=START, end=END, auto_adjust=False,
            progress=False, threads=False,
        )
    except Exception as exc:
        print("  ! download failed for %s: %s" % (symbol, exc))
        return None, None
    if df is None or len(df) == 0:
        print("  ! no data for %s" % symbol)
        return None, None

    # yfinance sometimes returns MultiIndex columns; flatten to plain names.
    if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
        df.columns = df.columns.get_level_values(0)

    rows = []
    for ts, row in df.iterrows():
        date_str = ts.strftime("%Y-%m-%d")
        adj = row.get("Adj Close")
        raw = row.get("Close")
        if adj is None or raw is None:
            continue
        try:
            if adj != adj or raw != raw:  # NaN check
                continue
        except Exception:
            continue
        rows.append((date_str, adj, raw))

    shares = download_shares(symbol, [r[0] for r in rows], rows)
    return rows, shares


def download_shares(symbol, dates, price_rows):
    """Best-effort shares outstanding by date (forward/back filled)."""
    series = None
    try:
        s = yf.Ticker(symbol).get_shares_full(start=START, end=END)
        if s is not None and len(s) > 0:
            series = {ts.strftime("%Y-%m-%d"): float(v) for ts, v in s.items()
                      if v == v and v > 0}
    except Exception:
        series = None

    constant = None
    if not series:
        # Fall back to a single current value if the time series is missing.
        try:
            fi = yf.Ticker(symbol).fast_info
            constant = float(fi.get("shares", 0)) or None
        except Exception:
            constant = None
        if constant is None:
            return None  # no shares info -> excluded from cap ranking
        return {d: constant for d in dates}

    # Align the (sparse) shares series onto our price dates with ffill/bfill.
    sorted_share_dates = sorted(series.keys())
    out = {}
    last = None
    si = 0
    for d in dates:
        while si < len(sorted_share_dates) and sorted_share_dates[si] <= d:
            last = series[sorted_share_dates[si]]
            si += 1
        out[d] = last
    # back-fill any leading None with the earliest known value
    first_known = series[sorted_share_dates[0]]
    for d in dates:
        if out[d] is None:
            out[d] = first_known
    return out


def synthesize_instruments():
    """Build 1x / 2x / -1x / -2x daily-rebalanced series from ^IXIC."""
    print("Downloading index %s ..." % INDEX_TICKER)
    try:
        df = yf.download(
            INDEX_TICKER, start=START, end=END, auto_adjust=False,
            progress=False, threads=False,
        )
    except Exception as exc:
        print("  ! index download failed: %s" % exc)
        return
    if df is None or len(df) == 0:
        print("  ! no index data")
        return
    if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
        df.columns = df.columns.get_level_values(0)

    closes = []
    for ts, row in df.iterrows():
        c = row.get("Close")
        if c is None or c != c:
            continue
        closes.append((ts.strftime("%Y-%m-%d"), float(c)))

    for symbol, lev in LEVERAGE.items():
        level = 100.0
        rows = [(closes[0][0], level, level)]
        for i in range(1, len(closes)):
            prev_c = closes[i - 1][1]
            cur_c = closes[i][1]
            r = (cur_c / prev_c) - 1.0 if prev_c else 0.0
            factor = 1.0 + lev * r
            if factor < 0.05:   # clamp so -2x can't go to zero in a 1-day crash
                factor = 0.05
            level *= factor
            rows.append((closes[i][0], level, level))
        write_price_csv(symbol, rows)
        print("  wrote %s (%d days)" % (symbol, len(rows)))


def build_constituents(all_raw_close, all_shares, calendar_dates):
    """Monthly point-in-time top-25 by approximate market cap.

    calendar_dates: sorted market dates from the index (shared trading days).
    """
    # First trading day of each month, from the index calendar.
    snapshot_dates = {}
    for d in calendar_dates:
        ym = d[:7]
        if ym not in snapshot_dates:
            snapshot_dates[ym] = d

    constituents = {}
    for ym, date in sorted(snapshot_dates.items()):
        caps = []
        for sym in all_raw_close:
            raw = all_raw_close[sym].get(date)
            shares = all_shares.get(sym, {}).get(date) if all_shares.get(sym) else None
            if raw is None or shares is None:
                continue
            caps.append((raw * shares, sym))
        if not caps:
            continue
        caps.sort(reverse=True)
        constituents[ym] = [sym for _, sym in caps[:25]]
    return constituents


def main():
    ensure_dirs()

    all_raw_close = {}   # symbol -> {date: raw_close}
    all_shares = {}      # symbol -> {date: shares}

    for i, symbol in enumerate(CANDIDATES, 1):
        print("[%d/%d] %s ..." % (i, len(CANDIDATES), symbol))
        rows, shares = download_stock(symbol)
        if rows is None:
            continue
        write_price_csv(symbol, rows)
        all_raw_close[symbol] = {d: raw for d, adj, raw in rows}
        if shares:
            all_shares[symbol] = shares

    # Index + leverage/inverse, and grab the shared trading calendar.
    synthesize_instruments()
    index_path = os.path.join(PRICES_DIR, "INDEX_1X.csv")
    calendar_dates = []
    if os.path.exists(index_path):
        with open(index_path) as f:
            reader = csv.DictReader(f)
            calendar_dates = [row["date"] for row in reader]

    print("Building monthly top-25 snapshots ...")
    constituents = build_constituents(all_raw_close, all_shares, calendar_dates)
    with open(os.path.join(DATA_DIR, "constituents.json"), "w") as f:
        json.dump(constituents, f, indent=0)

    months = len(constituents)
    full = sum(1 for v in constituents.values() if len(v) >= 25)
    print("Done. %d monthly snapshots (%d with a full 25)." % (months, full))


if __name__ == "__main__":
    main()

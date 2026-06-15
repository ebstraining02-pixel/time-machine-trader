# Time Machine Trader ⏳📈

![Time Machine Trader](thumbnails/thumbnail_A.png)

A stock-trading game made for the **Stanford Code in Place 2026** final project.

You start with **$10,000** and travel back to a *secret* moment in NASDAQ
history. You see the market as it looked **then** — that era's **top 25 stocks**
(ranked by their size at that date), plus **index, 2× leverage and inverse
funds**. Split up to **3 picks** (each with its own holding period), press
**SUBMIT**, and watch time fly forward to see how you did. Play **5 rounds**,
then a final **all-in bonus round** (×1.5) to flip the game. English & Korean.

> In a crash, the **inverse** funds go *up* — that's your escape hatch. 💥

## Requirements

- **Python 3** with a **modern Tk (8.6+)**. The standard library + `tkinter` is
  all the game needs — but macOS's built-in Python ships an old **Tk 8.5** that
  renders a blank window. Easiest fix:

  ```bash
  brew install python-tk      # installs a Python with Tk 9 / 8.6
  python3.14 main.py          # run with that Python (not the system python3)
  ```

  On Windows/Linux the normal `python3` (from python.org or your package
  manager) already has Tk 8.6, so just use `python3`.

## How to run

The game ships with the market data already built, so it runs **offline**:

```bash
python3.14 main.py     # macOS via brew; or `python3 main.py` elsewhere
```

(Optional) To rebuild the market data yourself you need internet + one package:

```bash
python3 -m pip install --user yfinance
python3 download_data.py
```

## How to play

1. **Click** a stock or a fund (index / leverage / inverse).
2. Set the **amount** and a **holding period** (1mo / 3mo / 6mo / 1yr), then **ADD**.
3. Split across up to **3 picks**, then press **SUBMIT**.
4. The date is revealed, time fast-forwards, and you see the result + a short
   note on the real market event of that era.
5. After 5 rounds, take the **all-in bonus round** to flip the game. Your final
   score is saved to a local leaderboard.

## Project structure

| File | What it does |
|------|--------------|
| `main.py` | Game loop: 5 rounds + bonus, cash, scoring, event cards |
| `ui.py` | All screen drawing + click hit-testing |
| `data_loader.py` | Reads the data files; picks rounds, returns, market summary |
| `download_data.py` | **One-time** builder — downloads data, ranks top-25, synthesizes funds |
| `graphics.py` | Self-contained Code-in-Place-style Canvas (built on tkinter) |
| `strings.py` | English/Korean text, fund names, historical-event timeline |
| `sound.py` | Optional macOS sound effects (silent elsewhere) |
| `scores.py` | Saves & ranks final scores (leaderboard) |
| `data/` | Real NASDAQ history (prices + monthly top-25), built once |

## How it works (a few honest notes)

- **"Top 25 at this date"** is point-in-time: each month we rank candidates by
  `price × shares-outstanding` and keep the top 25. So in 2010, for example,
  NVIDIA is *not* a top name — its size then is reflected. Market cap is an
  **approximation** (old shares data is sparse); good for a game, not trading.
- **Prices are split-adjusted**, so very old stocks can show as a few cents.
  What matters is the trend and the percentage return, not the absolute price.
- **Leverage / inverse funds** are *synthesized* from the NASDAQ index's daily
  returns (1× / 2× / −1× / −2×), exactly how real daily-rebalanced ETFs work.
  Real leverage/inverse ETFs are too young (2006–2010) to offer from 1986, so
  rebuilding them from the index lets them exist in every round.
- The **event cards** (crashes, booms) come from a small real-history timeline
  in `strings.py`, combined with the index's actual move that round.

## Concepts used (Code in Place)

Variables, conditionals, `for`/`while` loops, lists, **dictionaries**,
functions, **file I/O (CSV + JSON)**, graphics (tkinter Canvas), and user
input / events — plus a one-time data pipeline with `yfinance`.

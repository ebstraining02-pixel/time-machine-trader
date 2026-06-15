# Code in Place 2026 — Final Project Submission

Submit at: https://codeinplace.stanford.edu/cip6/handout/submitfinalproject

## ✅ Deliverables checklist

- [x] **Title** — see below
- [x] **Description** — see below
- [x] **Thumbnail image** — `thumbnails/thumbnail_B.png` (upload this file)
- [x] **Published link** — https://github.com/ebstraining02-pixel/time-machine-trader
- [ ] **YouTube link** (optional) — record gameplay with `YOUTUBE_SCRIPT.md`, then add

---

## Title

**Time Machine Trader**

## Description (paste into the form)

Time Machine Trader is a bilingual (English/Korean) stock-market time-travel
game built in Python with tkinter. You start with $10,000 and jump to a *secret*
moment in NASDAQ history. You can only see that era's top-25 stocks — ranked by
their real size at that date — plus index, 2× leverage and inverse funds. Split
your money across up to 3 picks, each with its own holding period, then press
SUBMIT. The hidden date is revealed, time fast-forwards through the charts, and
a card explains the real market event of that era (the dot-com bust, the 2008
crisis, the COVID crash, the AI boom…). Beat the market over 5 rounds, then risk
it all in an ×1.5 all-in finale. Your score is saved to a local leaderboard.

Under the hood it uses real NASDAQ price history (downloaded once with yfinance,
then played fully offline), point-in-time market-cap rankings, and
daily-rebalanced synthetic leverage/inverse funds. It practices dictionaries,
lists, loops, functions, file I/O (CSV + JSON) and event-driven graphics.

## Published link

GitHub: **https://github.com/ebstraining02-pixel/time-machine-trader**

## Thumbnail

Use a screenshot of the game as the thumbnail (1280×720 works well):
- Take it on the trading screen (chart + stock list) or the result screen with a
  big event banner — those look the most striking.
- macOS: press **⌘⇧4**, then click the game window (or drag a box). The image
  saves to your Desktop.

## YouTube demo (optional but recommended)

A 1–2 minute screen recording makes the project stand out in the showcase:
1. Record with QuickTime (File ▸ New Screen Recording) or a free Zoom call.
2. Show: language select → instructions → one round (pick, add, submit) →
   the date reveal + event card → the final leaderboard.
3. Upload to YouTube as **Public** or **Unlisted** (not Private), then paste the
   link into the form.

"""All the screen drawing for Time Machine Trader.

Each draw_* function paints one screen and returns a list of clickable buttons
as (name, x1, y1, x2, y2). main.py waits for a click, calls hit(), and reacts
to the returned name. Keeping drawing here and game logic in main.py keeps both
sides readable.
"""

import random

import data_loader
import sound
from strings import (t, instrument_label, instrument_short, instrument_desc,
                     company_name, company_desc, hold_short,
                     event_label, format_date, INSTRUMENTS)

# ---- layout / theme ------------------------------------------------------
WIDTH = 1000
HEIGHT = 720

# Retro CRT-terminal theme: green phosphor text on near-black, amber accents,
# cyan highlights -- like an 80s trading terminal.
BG = "#0a0c08"
SCANLINE = "#0e120b"
PANEL = "#101507"
TEXT = "#b8e6b8"
MUTED = "#4f7a4f"
GREEN = "#33ff66"
RED = "#ff5544"
BLUE = "#2ee6e6"
GOLD = "#ffb000"
SELECT = "#1d6b35"
FRAME = "#2e4a2e"


# ---- small helpers -------------------------------------------------------
def fmt_money(value):
    return "$" + format(int(round(value)), ",")


def fmt_price(value):
    """Format a share/level price with enough precision to never show '$0'.

    Split-adjusted prices of old stocks can be a fraction of a dollar, so we
    add decimals for small values instead of rounding them away."""
    if value is None:
        return "-"
    av = abs(value)
    if av >= 1000:
        return "$" + format(int(round(value)), ",")
    if av >= 100:
        return "$%.0f" % value
    if av >= 1:
        return "$%.2f" % value
    return "$%.3f" % value


def hit(buttons, x, y):
    """Return the name of the button containing (x, y), or None."""
    for name, x1, y1, x2, y2 in buttons:
        if x1 <= x <= x2 and y1 <= y <= y2:
            return name
    return None


def _bg(canvas):
    # Wipe previous items (they pile up otherwise), then paint the CRT look:
    # dark background, faint scanlines, and a terminal-style border frame.
    canvas.set_hover_zones([])
    canvas.clear()
    canvas.create_rectangle(0, 0, WIDTH, HEIGHT, color=BG, outline=BG)
    for y in range(0, HEIGHT, 4):
        canvas.create_line(0, y, WIDTH, y, color=SCANLINE, width=1)
    canvas.create_rectangle(4, 4, WIDTH - 4, HEIGHT - 4, color="",
                           outline=FRAME)
    canvas.create_rectangle(7, 7, WIDTH - 7, HEIGHT - 7, color="",
                           outline=FRAME)


def _retro_title(canvas, x, y, text, color=GOLD, size=34):
    """A big title with terminal-style '═' rules on both sides."""
    canvas.create_text(x, y, text="═══════ " + text + " ═══════",
                       color=color, font_size=size, anchor="center", bold=True)


def _button(canvas, name, x1, y1, x2, y2, label, fill=PANEL, fg=TEXT,
            size=13, bold=False):
    canvas.create_rectangle(x1, y1, x2, y2, color=fill, outline=MUTED)
    canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=label, color=fg,
                       font_size=size, anchor="center", bold=bold)
    return (name, x1, y1, x2, y2)


# ---- screens -------------------------------------------------------------
def draw_language_select(canvas):
    _bg(canvas)
    canvas.create_text(WIDTH / 2, 130, text="╔" + "═" * 42 + "╗", color=FRAME,
                       font_size=20, anchor="center")
    canvas.create_text(WIDTH / 2, 200, text="TIME MACHINE TRADER", color=GOLD,
                       font_size=40, anchor="center", bold=True)
    canvas.create_text(WIDTH / 2, 245, text="*  EST. 1986  ·  NASDAQ TERMINAL  *",
                       color=MUTED, font_size=14, anchor="center")
    canvas.create_text(WIDTH / 2, 290, text="Choose your language / 언어 선택",
                       color=TEXT, font_size=18, anchor="center")
    buttons = [
        _button(canvas, "en", 320, 340, 480, 410, "English", fill=PANEL,
                fg=BLUE, size=18, bold=True),
        _button(canvas, "ko", 520, 340, 680, 410, "한국어", fill=PANEL,
                fg=BLUE, size=18, bold=True),
    ]
    canvas.create_text(WIDTH / 2, 470, text="╚" + "═" * 42 + "╝", color=FRAME,
                       font_size=20, anchor="center")
    canvas.create_text(WIDTH / 2, 540, text="▶ INSERT COIN ◀", color=GREEN,
                       font_size=16, anchor="center", bold=True)
    return buttons


def draw_instructions(canvas, lang):
    _bg(canvas)
    canvas.create_text(WIDTH / 2, 80, text=t("title", lang), color=GOLD,
                       font_size=34, anchor="center", bold=True)
    canvas.create_text(WIDTH / 2, 145, text=t("how_to_play", lang), color=TEXT,
                       font_size=22, anchor="center", bold=True)
    lines = ["instr_1", "instr_2", "instr_3", "instr_4", "instr_5", "instr_6"]
    y = 205
    for key in lines:
        color = GREEN if key == "instr_5" else (MUTED if key == "instr_6" else TEXT)
        canvas.create_text(WIDTH / 2, y, text=t(key, lang), color=color,
                           font_size=15, anchor="center")
        y += 40
    return [_button(canvas, "start", 400, 510, 600, 575, t("start", lang),
                    fill=SELECT, fg="white", size=20, bold=True)]


def draw_trading_screen(canvas, state):
    """The main round screen. `state` carries everything we need to draw."""
    lang = state["lang"]
    _bg(canvas)
    buttons = []
    state["_hovers"] = []   # tooltip zones, filled by _asset_row

    # --- status bar ---
    canvas.create_rectangle(0, 0, WIDTH, 55, color=PANEL, outline=PANEL)
    total = state.get("total_rounds", 5)
    if state["round_no"] > total:
        round_text = t("bonus_short", lang)
    else:
        round_text = "%s %d / %d" % (t("round", lang), state["round_no"], total)
    canvas.create_text(20, 17, text=round_text, color=GOLD, font_size=18,
                       bold=True)
    canvas.create_text(380, 17, text="%s: %s" % (t("cash", lang),
                       fmt_money(state["cash"])), color=GREEN, font_size=18,
                       bold=True)
    canvas.create_text(720, 17, text="%s: %s" % (t("score", lang),
                       fmt_money(state["cash"])), color=TEXT, font_size=16)

    # --- chart ---
    buttons += _draw_chart_panel(canvas, state)

    # --- controls (under chart) ---
    buttons += _draw_controls(canvas, state)

    # --- asset list (right) ---
    buttons += _draw_asset_list(canvas, state)

    # --- message line ---
    if state.get("message"):
        canvas.create_text(35, 600, text=state["message"], color=RED,
                           font_size=13, bold=True)

    # hovering an asset row pops up its full name + description
    canvas.set_hover_zones(state["_hovers"], bg="#1a2410", outline=GOLD)
    return buttons


def _draw_chart_panel(canvas, state):
    lang = state["lang"]
    x1, y1, x2, y2 = 20, 70, 555, 360
    canvas.create_rectangle(x1, y1, x2, y2, color=PANEL, outline=MUTED)

    selected = state.get("selected")
    if selected is None:
        canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=t("pick_stock", lang),
                           color=MUTED, font_size=16, anchor="center")
    else:
        points = data_loader.chart_window(selected, state["start_idx"],
                                          state["lookback"])
        title = _asset_label(selected, lang)
        price = state["prices"].get(selected)
        if price is not None:
            title += "   " + fmt_price(price)
        canvas.create_text(x1 + 12, y1 + 10, text=title, color=TEXT,
                           font_size=16, bold=True)
        # one-line "what is this?" under the title (company or instrument)
        desc = (instrument_desc(selected, lang) if selected in INSTRUMENTS
                else company_desc(selected, lang))
        if desc:
            canvas.create_text(x1 + 12, y1 + 36, text="└ " + desc, color=GOLD,
                               font_size=13)
        _plot(canvas, points, x1 + 12, y1 + 60, x2 - 12, y2 - 15)

    # lookback buttons
    buttons = []
    labels = [("1mo", "1M"), ("6mo", "6M"), ("1yr", "1Y"), ("5yr", "5Y")]
    bx = 20
    for key, label in labels:
        sel = state["lookback"] == key
        buttons.append(_button(canvas, "look:" + key, bx, 368, bx + 75, 400,
                               label, fill=SELECT if sel else PANEL,
                               fg="white" if sel else MUTED, size=13))
        bx += 82
    canvas.create_text(355, 384, text=t("lookback", lang), color=MUTED,
                       font_size=12, anchor="w")
    return buttons


def _plot(canvas, points, x1, y1, x2, y2):
    _plot_prices(canvas, [p for _, p in points], x1, y1, x2, y2)


def _plot_prices(canvas, prices, x1, y1, x2, y2, labels=True):
    if len(prices) < 2:
        return
    lo, hi = min(prices), max(prices)
    if hi == lo:
        hi = lo + 1.0
    n = len(prices)
    color = GREEN if prices[-1] >= prices[0] else RED

    def sx(i):
        return x1 + (x2 - x1) * i / (n - 1)

    def sy(p):
        return y2 - (y2 - y1) * (p - lo) / (hi - lo)

    prev = (sx(0), sy(prices[0]))
    for i in range(1, n):
        cur = (sx(i), sy(prices[i]))
        canvas.create_line(prev[0], prev[1], cur[0], cur[1], color=color, width=2)
        prev = cur
    # price labels only -- dates are intentionally hidden so the player can't
    # guess which year they are in (the reveal happens on the result screen).
    if labels:
        canvas.create_text(x1, y1 - 2, text=fmt_price(hi), color=MUTED,
                           font_size=10, anchor="sw")
        canvas.create_text(x1, y2 - 2, text=fmt_price(lo), color=MUTED,
                           font_size=10, anchor="nw")


def _draw_controls(canvas, state):
    lang = state["lang"]
    buttons = []
    canvas.create_rectangle(20, 408, 555, 700, color=PANEL, outline=MUTED)

    invested = sum(p["amount"] for p in state["positions"])
    remaining = state["cash"] - invested

    # ----- left half: amount + holding period -----
    canvas.create_text(35, 416, text=t("amount", lang), color=MUTED, font_size=13)
    canvas.create_text(157, 446, text=fmt_money(state["amount"]), color=GREEN,
                       font_size=24, anchor="center", bold=True)
    amt_buttons = [("amt:-1000", "-1k"), ("amt:-100", "-100"),
                   ("amt:+100", "+100"), ("amt:+1000", "+1k"),
                   ("amt:max", "MAX"), ("amt:clear", "C")]
    bx = 30
    for name, label in amt_buttons:
        buttons.append(_button(canvas, name, bx, 468, bx + 40, 498, label,
                               size=11))
        bx += 42

    canvas.create_text(35, 508, text=t("hold_period", lang), color=MUTED,
                       font_size=13)
    hold_labels = [("1mo", t("1mo", lang)), ("3mo", t("3mo", lang)),
                   ("6mo", t("6mo", lang)), ("1yr", t("1yr", lang))]
    bx = 30
    for key, label in hold_labels:
        sel = state["hold"] == key
        buttons.append(_button(canvas, "hold:" + key, bx, 528, bx + 60, 560,
                               label, fill=SELECT if sel else PANEL,
                               fg="white" if sel else TEXT, size=11))
        bx += 63

    # ----- right half: picks list + add/submit -----
    canvas.create_text(305, 416, text="■ " + t("your_picks", lang), color=BLUE,
                       font_size=13, bold=True)
    py = 438
    for i, pos in enumerate(state["positions"]):
        canvas.create_rectangle(305, py, 545, py + 22, color="#1a2410",
                               outline=PANEL)
        tag = "%s · %s" % (_asset_label_short(pos["symbol"], lang),
                           hold_short(pos["hold"]))
        amt = fmt_money(pos["amount"])
        budget = 505 - 312 - canvas.measure_text(amt, font_size=12) - 8
        canvas.create_text(312, py + 11,
                           text=_fit_px(canvas, tag, budget, 12), color=TEXT,
                           font_size=12, anchor="w")
        canvas.create_text(505, py + 11, text=amt, color=GREEN, font_size=12,
                           anchor="e")
        canvas.create_text(536, py + 11, text="✕", color=RED, font_size=12,
                           anchor="center")
        buttons.append(("remove:%d" % i, 305, py, 545, py + 22))
        py += 25
    if not state["positions"]:
        canvas.create_text(312, 449, text="—", color=MUTED, font_size=12,
                           anchor="w")

    canvas.create_text(305, 512, text="%s %s   %s %s" % (
        t("invested", lang), fmt_money(invested),
        t("remaining", lang), fmt_money(remaining)), color=MUTED, font_size=12)

    buttons.append(_button(canvas, "add", 305, 532, 420, 572, t("add", lang),
                           fill=BLUE, fg="white", size=15, bold=True))
    buttons.append(_button(canvas, "submit", 430, 532, 545, 572,
                           t("submit", lang), fill=GREEN, fg="#06240f",
                           size=15, bold=True))
    return buttons


def _draw_asset_list(canvas, state):
    lang = state["lang"]
    buttons = []
    px1, py1, px2 = 575, 70, 985
    canvas.create_rectangle(px1, py1, px2, 700, color=PANEL, outline=MUTED)
    canvas.create_text(px1 + 12, py1 + 8, text="■ " + t("stocks", lang), color=BLUE,
                       font_size=13, bold=True)

    stocks = state["round"]["stocks"]
    ystart = py1 + 32
    row_h = 20
    for i, sym in enumerate(stocks):
        col = 0 if i < 13 else 1
        row = i if i < 13 else i - 13
        x = px1 + 10 + col * 200
        y = ystart + row * row_h
        _asset_row(canvas, buttons, state, sym, x, y, x + 190, y + row_h - 2,
                   lang, small=True)

    # instruments section
    iy = ystart + 13 * row_h + 12
    canvas.create_text(px1 + 12, iy, text="■ " + t("instruments", lang), color=GOLD,
                       font_size=13, bold=True)
    iy += 22
    for sym in INSTRUMENTS:
        _asset_row(canvas, buttons, state, sym, px1 + 10, iy, px2 - 10, iy + 26,
                   lang, small=False, instrument=True)
        iy += 30
    return buttons


def _fit_px(canvas, text, max_px, size, bold=False):
    """Truncate text (with an ellipsis) so it fits within max_px pixels."""
    if canvas.measure_text(text, font_size=size, bold=bold) <= max_px:
        return text
    while text and canvas.measure_text(text + "…", font_size=size,
                                       bold=bold) > max_px:
        text = text[:-1]
    return text + "…"


def _asset_row(canvas, buttons, state, sym, x1, y1, x2, y2, lang, small,
               instrument=False):
    selected = state.get("selected") == sym
    price = state["prices"].get(sym)
    if instrument:
        label = _asset_label(sym, lang)
    else:
        name = company_name(sym, lang)
        label = "%s %s" % (sym, name) if name else sym

    fill = SELECT if selected else PANEL
    if instrument and not selected:
        fill = "#1a2410"
    canvas.create_rectangle(x1, y1, x2, y2, color=fill, outline=PANEL)

    fg = "white" if selected else TEXT
    if instrument:
        fg = "white" if selected else (RED if "INVERSE" in sym else BLUE)
    size = 11 if small else 13
    # leave room for the price so the label never runs into it
    budget = (x2 - 6) - (x1 + 6) - 8
    price_txt = fmt_price(price) if price is not None else None
    if price_txt:
        budget -= canvas.measure_text(price_txt, font_size=size)
    canvas.create_text(x1 + 6, (y1 + y2) / 2,
                       text=_fit_px(canvas, label, budget, size,
                                    bold=instrument),
                       color=fg, font_size=size, anchor="w", bold=instrument)
    if price_txt:
        canvas.create_text(x2 - 6, (y1 + y2) / 2, text=price_txt,
                           color=MUTED if not selected else "white",
                           font_size=size, anchor="e")
    buttons.append(("asset:" + sym, x1, y1, x2, y2))

    # tooltip: full name + price on the first line, description below
    full = _asset_label(sym, lang)
    if price_txt:
        full += "   " + price_txt
    desc = (instrument_desc(sym, lang) if sym in INSTRUMENTS
            else company_desc(sym, lang))
    lines = [(full, GOLD)] + ([(desc, TEXT)] if desc else [])
    state.setdefault("_hovers", []).append((x1, y1, x2, y2, lines))


def _asset_label(sym, lang):
    if sym in INSTRUMENTS:
        return instrument_label(sym, lang)
    name = company_name(sym, lang)
    return "%s · %s" % (sym, name) if name else sym


def _asset_label_short(sym, lang):
    if sym in INSTRUMENTS:
        return instrument_short(sym, lang)
    name = company_name(sym, lang)
    return "%s %s" % (sym, name) if name else sym


# ---- animation + result + bonus + game over ------------------------------
def show_reveal_date(canvas, state):
    """Right after SUBMIT: reveal the (previously hidden) date, then pause."""
    lang = state["lang"]
    start_date = state["round"]["start_date"]
    _bg(canvas)
    canvas.create_text(WIDTH / 2, 280, text=t("that_moment", lang),
                       color=MUTED, font_size=22, anchor="center")
    canvas.create_text(WIDTH / 2, 350, text=format_date(start_date, lang),
                       color=GOLD, font_size=46, anchor="center", bold=True)
    canvas.create_text(WIDTH / 2, 430, text=t("watch_what_happens", lang),
                       color=TEXT, font_size=18, anchor="center")
    canvas.update()
    canvas.sleep(1.9)


def animate_fast_forward(canvas, state, picks, banner=None, crash=False):
    """Animate time flying forward for ALL picks side by side (no dates shown).
    If the window hit a notable event, show its banner across the top."""
    lang = state["lang"]
    cal = data_loader.market_calendar()
    start_idx = state["start_idx"]

    # each pick's price series over its own holding period
    series = []
    for pos in picks:
        hold = data_loader.HOLD_DAYS[pos["hold"]]
        end_idx = min(len(cal) - 1, start_idx + hold)
        prices = []
        for idx in range(start_idx, end_idx + 1):
            p = data_loader.price_asof(pos["symbol"], cal[idx])
            if p is not None:
                prices.append(p)
        series.append((pos["symbol"], pos["hold"], prices))

    n = max(1, len(series))
    margin, gap = 45, 22
    colw = (WIDTH - 2 * margin - (n - 1) * gap) / n
    top, bottom = 175, HEIGHT - 70
    edge = RED if crash else BLUE

    steps = 26
    for s in range(1, steps + 1):
        _bg(canvas)
        canvas.create_text(WIDTH / 2, 50, text=t("fast_forward", lang),
                           color=GOLD, font_size=22, anchor="center", bold=True)
        if banner:
            canvas.create_rectangle(220, 88, 780, 134,
                                   color="#3d1414" if crash else "#10243d",
                                   outline=edge)
            canvas.create_text(WIDTH / 2, 111,
                               text=("💥 " if crash else "📰 ") + banner,
                               color=edge, font_size=19, anchor="center",
                               bold=True)
        for i, (sym, hold, prices) in enumerate(series):
            x1 = margin + i * (colw + gap)
            x2 = x1 + colw
            canvas.create_rectangle(x1, top, x2, bottom, color=PANEL,
                                   outline=MUTED)
            head = "%s · %s" % (_asset_label_short(sym, lang),
                                hold_short(hold))
            canvas.create_text((x1 + x2) / 2, top + 18,
                               text=_fit_px(canvas, head, colw - 16, 14,
                                            bold=True),
                               color=TEXT, font_size=14, anchor="center",
                               bold=True)
            if len(prices) >= 2:
                cut = max(2, int(len(prices) * s / steps))
                _plot_prices(canvas, prices[:cut], x1 + 12, top + 42,
                             x2 - 12, bottom - 15)
        canvas.update()
        canvas.sleep(0.05)
    canvas.sleep(0.5)


def play_result_fx(canvas, lang, total_gain, total_invested):
    """A short dramatic flourish before the result screen: confetti rain and a
    zooming amount for a profit, screen shake + red flash for a loss."""
    if total_invested <= 0:
        return
    ret = total_gain / total_invested
    if total_gain >= 0:
        _fx_win(canvas, lang, total_gain, big=ret >= 0.15)
    else:
        _fx_loss(canvas, lang, total_gain, big=ret <= -0.15)


def _fx_win(canvas, lang, gain, big):
    label = t("fx_jackpot" if big else "fx_profit", lang)
    colors = [GOLD, GREEN, BLUE, "#ff66cc", TEXT]
    confetti = [(random.uniform(20, WIDTH - 20), random.uniform(2, 6),
                 random.uniform(0, HEIGHT), random.choice(colors),
                 random.randint(4, 9)) for _ in range(90 if big else 45)]
    steps = 30
    for s in range(1, steps + 1):
        _bg(canvas)
        for x, speed, y0, color, sz in confetti:
            y = (y0 + s * speed * 14) % HEIGHT
            canvas.create_rectangle(x, y, x + sz, y + sz, color=color,
                                   outline=color)
        size = int(28 + min(1.0, s / 12.0) * (44 if big else 26))
        canvas.create_text(WIDTH / 2, HEIGHT / 2 - 30,
                           text="+" + fmt_money(gain), color=GREEN,
                           font_size=size, anchor="center", bold=True)
        flash = GOLD if (s // 3) % 2 == 0 else GREEN
        canvas.create_text(WIDTH / 2, HEIGHT / 2 + 60, text="★ %s ★" % label,
                           color=flash, font_size=30 if big else 22,
                           anchor="center", bold=True)
        canvas.update()
        canvas.sleep(0.04)
    canvas.sleep(0.4)


def _fx_loss(canvas, lang, gain, big):
    label = t("fx_crash" if big else "fx_loss", lang)
    steps = 30
    for s in range(1, steps + 1):
        _bg(canvas)
        if s <= 4 and s % 2 == 1:   # opening red flash
            canvas.create_rectangle(0, 0, WIDTH, HEIGHT, color="#581111",
                                   outline="#581111")
        shake = (10 if big else 5) * max(0.0, 1.0 - s / 20.0)
        dx = random.uniform(-shake, shake)
        dy = random.uniform(-shake, shake)
        drop = (s / steps) * (90 if big else 40)   # the amount sinks down
        canvas.create_text(WIDTH / 2 + dx, HEIGHT / 2 - 120 + dy + drop,
                           text="-" + fmt_money(abs(gain)), color=RED,
                           font_size=58 if big else 40, anchor="center",
                           bold=True)
        canvas.create_text(WIDTH / 2 + dx, HEIGHT / 2 + 110 + dy,
                           text="▼ %s ▼" % label, color=RED,
                           font_size=30 if big else 22, anchor="center",
                           bold=True)
        canvas.update()
        canvas.sleep(0.04)
    canvas.sleep(0.4)


def draw_result(canvas, state, result):
    lang = state["lang"]
    _bg(canvas)
    canvas.create_text(WIDTH / 2, 42, text=t("result", lang), color=GOLD,
                       font_size=28, anchor="center", bold=True)
    if result.get("multiplier", 1.0) > 1.0:
        canvas.create_text(WIDTH / 2, 76, text="★ " + t("allin_badge", lang) %
                           result["multiplier"], color=RED, font_size=15,
                           anchor="center", bold=True)

    # --- reveal the date that was hidden during the round ---
    canvas.create_text(WIDTH / 2, 100, text="%s  %s" % (
        t("that_moment", lang), format_date(result["start_date"], lang)),
        color=TEXT, font_size=20, anchor="center", bold=True)

    # --- educational event card (always shown) ---
    card = result["card"]
    crash = card["crash"]
    edge = RED if crash else BLUE
    icon = "💥 " if crash else "📰 "
    y = 138
    canvas.create_rectangle(180, y, 820, y + 64,
                           color="#3d1414" if crash else "#10243d", outline=edge)
    canvas.create_text(WIDTH / 2, y + 21, text=icon + card["title"], color=edge,
                       font_size=19, anchor="center", bold=True)
    canvas.create_text(WIDTH / 2, y + 47, text=card["desc"], color=TEXT,
                       font_size=14, anchor="center")
    y += 86

    # --- each pick's outcome: label | period | amount | return% | gain$ ---
    y = max(y, 215)
    for pos in result["positions"]:
        is_gain = pos["gain"] >= 0
        color = GREEN if is_gain else RED
        canvas.create_text(150, y,
                           text=_fit_px(canvas,
                                        _asset_label_short(pos["symbol"], lang),
                                        395 - 150 - 10, 17, bold=True),
                           color=TEXT, font_size=17, anchor="w", bold=True)
        canvas.create_text(395, y, text=hold_short(pos["hold"]), color=MUTED,
                           font_size=14, anchor="w")
        canvas.create_text(560, y, text=fmt_money(pos["amount"]), color=MUTED,
                           font_size=15, anchor="e")
        canvas.create_text(735, y, text="%+.1f%%" % (pos["pct"] * 100),
                           color=color, font_size=17, anchor="e", bold=True)
        canvas.create_text(880, y, text="%s%s" % ("+" if is_gain else "-",
                           fmt_money(abs(pos["gain"]))), color=color,
                           font_size=17, anchor="e", bold=True)
        y += 42

    # --- totals ---
    y += 10
    canvas.create_line(150, y, 880, y, color=MUTED, width=1)
    y += 28
    tot_gain = result["total_gain"]
    tcolor = GREEN if tot_gain >= 0 else RED
    label = t("gain", lang) if tot_gain >= 0 else t("loss", lang)
    canvas.create_text(150, y, text="%s (%s)" % (t("total", lang), label),
                       color=TEXT, font_size=18, anchor="w", bold=True)
    canvas.create_text(880, y, text="%s%s" % ("+" if tot_gain >= 0 else "-",
                       fmt_money(abs(tot_gain))), color=tcolor, font_size=20,
                       anchor="e", bold=True)

    y += 46
    canvas.create_text(WIDTH / 2, y, text="%s: %s" % (t("new_cash", lang),
                       fmt_money(result["new_cash"])), color=GREEN,
                       font_size=24, anchor="center", bold=True)

    # one-line review of the player's allocation
    if result.get("review"):
        canvas.create_text(WIDTH / 2, y + 42, text="“" + result["review"] + "”",
                           color=GOLD, font_size=16, anchor="center")

    btn_label = t("finish", lang) if result.get("is_last") else t("next_round", lang)
    return [_button(canvas, "next", 400, 650, 600, 705, btn_label,
                    fill=SELECT, fg="white", size=18, bold=True)]


def draw_bonus_intro(canvas, lang, multiplier=1.5):
    _bg(canvas)
    _retro_title(canvas, WIDTH / 2, 170, t("bonus_title", lang), size=28)
    canvas.create_text(WIDTH / 2, 250, text=t("bonus_desc", lang), color=TEXT,
                       font_size=17, anchor="center")
    buttons = [
        _button(canvas, "allin", 250, 350, 470, 430, t("go_all_in", lang),
                fill=RED, fg="white", size=18, bold=True),
        _button(canvas, "normal", 530, 350, 750, 430, t("play_normal", lang),
                fill=PANEL, fg=TEXT, size=16),
    ]
    canvas.create_text(WIDTH / 2, 470, text=t("allin_note", lang) % multiplier,
                       color=RED, font_size=15, anchor="center", bold=True)
    return buttons


def _grade(final_cash, lang):
    if final_cash >= 50000:
        return t("grade_legend", lang), GOLD, 5
    if final_cash >= 20000:
        return t("grade_great", lang), GREEN, 4
    if final_cash >= 10000:
        return t("grade_ok", lang), BLUE, 3
    if final_cash >= 5000:
        return t("grade_bad", lang), RED, 2
    return t("grade_bad", lang), RED, 1


def _stars(n):
    return "★" * n + "☆" * (5 - n)


def _animate_score(canvas, lang, final_cash):
    """Tick the final score up from zero for a little game-show flourish."""
    steps = 22
    for s in range(steps + 1):
        _bg(canvas)
        _retro_title(canvas, WIDTH / 2, 200, t("game_over", lang), size=40)
        val = int(final_cash * s / steps)
        canvas.create_text(WIDTH / 2, 330, text=fmt_money(val), color=GREEN,
                           font_size=58, anchor="center", bold=True)
        canvas.update()
        if s % 4 == 0:
            sound.play("tick")
        canvas.sleep(0.045)


def draw_game_over(canvas, lang, final_cash, history, board):
    grade, gc, nstars = _grade(final_cash, lang)
    _animate_score(canvas, lang, final_cash)

    _bg(canvas)
    _retro_title(canvas, WIDTH / 2, 50, t("game_over", lang), size=34)
    canvas.create_text(WIDTH / 2, 108, text=_stars(nstars), color=GOLD,
                       font_size=28, anchor="center")
    canvas.create_text(WIDTH / 2, 146, text=grade, color=gc, font_size=24,
                       anchor="center", bold=True)
    canvas.create_text(WIDTH / 2, 188, text="%s: %s" % (t("final_cash", lang),
                       fmt_money(final_cash)), color=GREEN, font_size=26,
                       anchor="center", bold=True)
    canvas.create_text(WIDTH / 2, 218, text=t("started_with", lang),
                       color=MUTED, font_size=13, anchor="center")

    _draw_cash_journey(canvas, lang, history)
    _draw_leaderboard(canvas, lang, board, int(round(final_cash)))

    return [
        _button(canvas, "again", 300, 615, 480, 672, t("play_again", lang),
                fill=SELECT, fg="white", size=18, bold=True),
        _button(canvas, "quit", 520, 615, 700, 672, t("quit", lang),
                fill=PANEL, fg=TEXT, size=18),
    ]


def _draw_cash_journey(canvas, lang, history):
    x1, y1, x2, y2 = 55, 255, 470, 470
    canvas.create_rectangle(x1, y1, x2, y2, color=PANEL, outline=MUTED)
    canvas.create_text(x1 + 12, y1 + 10, text="■ " + t("cash_journey", lang),
                       color=BLUE, font_size=13, bold=True)
    _plot_prices(canvas, history, x1 + 18, y1 + 42, x2 - 18, y2 - 18)


def _draw_leaderboard(canvas, lang, board, final_cash):
    x1, y1, x2, y2 = 530, 255, 945, 470
    canvas.create_rectangle(x1, y1, x2, y2, color=PANEL, outline=MUTED)
    canvas.create_text(x1 + 12, y1 + 10, text="■ " + t("leaderboard", lang),
                       color=GOLD, font_size=13, bold=True)
    canvas.create_text(x2 - 12, y1 + 10, text="%s: %s" % (
        t("best_score", lang), fmt_money(board["best"])), color=MUTED,
        font_size=12, anchor="ne")

    medals = ["🥇", "🥈", "🥉"]
    highlighted = False
    y = y1 + 44
    for i, score in enumerate(board["top"]):
        tag = medals[i] if i < 3 else "%d." % (i + 1)
        mine = (not highlighted) and score == final_cash
        if mine:
            highlighted = True
            canvas.create_rectangle(x1 + 8, y - 11, x2 - 8, y + 11,
                                   color="#1f3a1f", outline=GREEN)
        color = GREEN if mine else TEXT
        canvas.create_text(x1 + 22, y, text=tag, color=color, font_size=14,
                           anchor="w")
        canvas.create_text(x1 + 70, y, text=fmt_money(score), color=color,
                           font_size=15, anchor="w", bold=mine)
        if mine:
            canvas.create_text(x2 - 18, y, text=t("you_here", lang), color=GREEN,
                               font_size=12, anchor="e", bold=True)
        y += 30

    canvas.create_text((x1 + x2) / 2, y2 - 16, text=t("your_rank", lang) % (
        board["rank"], board["total"]), color=MUTED, font_size=13,
        anchor="center")

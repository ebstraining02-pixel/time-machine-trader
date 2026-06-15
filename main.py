"""Time Machine Trader - a Code in Place final project.

Start with $10,000, travel back to a random moment in NASDAQ history, and
invest in that era's top-25 stocks (or in index / leverage / inverse funds).
Play 10 rounds plus a final all-in "flip the game" bonus round.

Run the game:        python3 main.py
(Build the data once first:  python3 download_data.py)
"""

import os

import data_loader
import scores
import sound
import ui
from graphics import Canvas
from strings import t, event_label, find_historical_event

MAX_PICKS = 3
ALLIN_MULTIPLIER = 1.5   # the all-in bonus round amplifies P&L by this factor

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "data", "constituents.json")
START_CASH = 10000
TOTAL_ROUNDS = 5


def click(canvas, buttons):
    """Wait for a click and return the button name under it (or None)."""
    x, y = canvas.wait_for_click()
    return ui.hit(buttons, x, y)


def play_round(canvas, lang, round_no, cash, force_all_in=False,
               multiplier=1.0, is_last=False):
    """Run one trading round (split across up to 3 picks). Returns new cash."""
    rnd = data_loader.pick_round()
    prices = data_loader.current_prices(rnd["symbols"], rnd["start_date"])

    state = {
        "lang": lang,
        "round_no": round_no,
        "cash": cash,
        "round": rnd,
        "prices": prices,
        "start_idx": rnd["start_idx"],
        "selected": None,
        "amount": cash if force_all_in else min(1000, cash),
        "hold": "3mo",
        "lookback": "1yr",
        "positions": [],   # list of {"symbol", "amount", "hold"}
        "total_rounds": TOTAL_ROUNDS,
        "multiplier": multiplier,
        "is_last": is_last,
        "message": "",
    }

    # --- interaction loop: select, set amount, ADD (up to 3), then SUBMIT ---
    while True:
        buttons = ui.draw_trading_screen(canvas, state)
        name = click(canvas, buttons)
        if name is None:
            continue
        state["message"] = ""
        invested = sum(p["amount"] for p in state["positions"])
        remaining = cash - invested

        if name.startswith("asset:"):
            state["selected"] = name.split(":", 1)[1]
        elif name.startswith("look:"):
            state["lookback"] = name.split(":", 1)[1]
        elif name.startswith("hold:"):
            state["hold"] = name.split(":", 1)[1]
        elif name.startswith("amt:"):
            state["amount"] = _adjust_amount(name, state["amount"], remaining)
        elif name.startswith("remove:"):
            idx = int(name.split(":", 1)[1])
            if 0 <= idx < len(state["positions"]):
                state["positions"].pop(idx)
        elif name == "add":
            if _try_add(state, lang, remaining):
                sound.play("add")
        elif name == "submit":
            if not state["positions"]:
                state["message"] = t("add_first", lang)
            else:
                sound.play("submit")
                break

    _settle_round(canvas, state, cash, lang)
    return cash + sum(p["gain"] for p in state["_results"])


def _try_add(state, lang, remaining):
    """Add the current selection as a pick. Returns True on success."""
    sym = state["selected"]
    amount = state["amount"]
    if sym is None or amount <= 0:
        state["message"] = t("select_first", lang)
    elif len(state["positions"]) >= MAX_PICKS:
        state["message"] = t("max_picks", lang)
    elif any(p["symbol"] == sym for p in state["positions"]):
        state["message"] = t("already_added", lang)
    elif remaining <= 0:
        state["message"] = t("not_enough_cash", lang)
    else:
        amount = min(amount, remaining)
        # each pick remembers the holding period chosen when it was added
        state["positions"].append({"symbol": sym, "amount": amount,
                                   "hold": state["hold"]})
        left = remaining - amount
        state["selected"] = None
        state["amount"] = min(1000, left)
        return True
    return False


def _settle_round(canvas, state, cash, lang):
    """Reveal the date, fast-forward all picks, then show an educational card."""
    # The longest-held pick defines the window for the market recap / event.
    max_hold = max((p["hold"] for p in state["positions"]),
                   key=lambda h: data_loader.HOLD_DAYS[h])
    start_date = state["round"]["start_date"]
    summ = data_loader.market_summary(state["start_idx"], max_hold)

    card = _build_event_card(start_date, summ, lang)

    # 1) reveal the hidden date  2) animate ALL picks side by side (banner ALWAYS)
    ui.show_reveal_date(canvas, state)
    if card["crash"]:
        sound.play("crash")
    ui.animate_fast_forward(canvas, state, state["positions"], card["title"],
                            card["crash"])

    # 3) settle each pick over ITS OWN period (all-in round amplifies P&L)
    mult = state.get("multiplier", 1.0)
    results = []
    for pos in state["positions"]:
        _, _, pct = data_loader.compute_return(pos["symbol"], state["start_idx"],
                                               pos["hold"])
        eff = max(-1.0, pct * mult)   # leverage upside, but never lose >stake
        results.append({"symbol": pos["symbol"], "amount": pos["amount"],
                        "hold": pos["hold"], "pct": eff,
                        "gain": pos["amount"] * eff})
    state["_results"] = results

    total_gain = sum(r["gain"] for r in results)
    total_invested = sum(r["amount"] for r in results)
    sound.play("win" if total_gain >= 0 else "loss")
    ui.play_result_fx(canvas, lang, total_gain, total_invested)
    result = {
        "positions": results,
        "total_invested": total_invested,
        "total_gain": total_gain,
        "new_cash": cash + total_gain,
        "card": card,
        "review": _build_review(results, total_gain, total_invested, card, lang),
        "multiplier": mult,
        "is_last": state.get("is_last", False),
        "start_date": start_date,
    }
    buttons = ui.draw_result(canvas, state, result)
    while click(canvas, buttons) != "next":
        pass


def _build_review(results, total_gain, total_invested, card, lang):
    """A one-line, slightly cheeky take on how the player allocated."""
    ret = total_gain / total_invested if total_invested else 0.0
    n = len(results)
    held_inverse = any("INVERSE" in r["symbol"] for r in results)
    crash = card["crash"]

    if held_inverse and crash and total_gain > 0:
        return t("rev_inverse_crash", lang)
    if crash and total_gain < 0:
        return t("rev_crash_loss", lang)
    if ret >= 0.25:
        return t("rev_big_win", lang)
    if ret <= -0.25:
        return t("rev_concentrated_loss" if n == 1 else "rev_big_loss", lang)
    if ret > 0.05:
        if n >= 3:
            return t("rev_diversified", lang) % n
        if n == 1:
            return t("rev_concentrated_win", lang)
        return t("rev_small_win", lang)
    if ret < -0.05:
        return t("rev_small_loss", lang)
    return t("rev_flat", lang)


def _build_event_card(start_date, summ, lang):
    """Always return a teaching card: a named historical event if the window
    overlaps one, otherwise a crash note or a plain market recap."""
    hist = find_historical_event(start_date, summ["end_date"], lang)
    if hist:
        crash = hist["crash"] or summ["is_crash"]
        return {"title": hist["name"], "desc": hist["desc"], "crash": crash,
                "show_in_flow": True}
    if summ["is_crash"]:
        pct = int(round(-summ["worst_dd"] * 100))
        return {"title": event_label(summ["trough_month"], lang),
                "desc": t("index_crash_desc", lang) % pct, "crash": True,
                "show_in_flow": True}
    ret = summ["index_return"]
    if ret >= 0:
        desc = t("index_up_desc", lang) % (ret * 100)
    else:
        desc = t("index_down_desc", lang) % (abs(ret) * 100)
    return {"title": t("market_recap", lang), "desc": desc, "crash": False,
            "show_in_flow": False}


def _adjust_amount(name, amount, cap):
    action = name.split(":", 1)[1]
    if action == "max":
        amount = cap
    elif action == "clear":
        amount = 0
    else:
        amount += int(action)   # "+100", "-1000", etc.
    return max(0, min(amount, max(0, cap)))


def play_game(canvas, lang):
    cash = START_CASH
    history = [cash]   # cash after each round, for the end-game chart
    for round_no in range(1, TOTAL_ROUNDS + 1):
        cash = play_round(canvas, lang, round_no, cash)
        history.append(cash)
        if cash <= 0:
            break

    # --- bonus "flip the game" round (the last round) ---
    if cash > 0:
        buttons = ui.draw_bonus_intro(canvas, lang, ALLIN_MULTIPLIER)
        choice = None
        while choice not in ("allin", "normal"):
            choice = click(canvas, buttons)
        all_in = choice == "allin"
        cash = play_round(canvas, lang, TOTAL_ROUNDS + 1, cash,
                          force_all_in=all_in,
                          multiplier=ALLIN_MULTIPLIER if all_in else 1.0,
                          is_last=True)
        history.append(cash)

    return cash, history


def main():
    canvas = Canvas(ui.WIDTH, ui.HEIGHT)

    if not os.path.exists(DATA_FILE):
        canvas.create_rectangle(0, 0, ui.WIDTH, ui.HEIGHT, color=ui.BG,
                               outline=ui.BG)
        canvas.create_text(ui.WIDTH / 2, ui.HEIGHT / 2 - 20,
                           text="No market data found.", color=ui.RED,
                           font_size=22, anchor="center", bold=True)
        canvas.create_text(ui.WIDTH / 2, ui.HEIGHT / 2 + 20,
                           text="Run:  python3 download_data.py", color=ui.TEXT,
                           font_size=18, anchor="center")
        canvas.mainloop()
        return

    try:
        while True:
            # language select
            buttons = ui.draw_language_select(canvas)
            lang = None
            while lang not in ("en", "ko"):
                lang = click(canvas, buttons)

            # instructions
            buttons = ui.draw_instructions(canvas, lang)
            while click(canvas, buttons) != "start":
                pass

            # play
            final_cash, history = play_game(canvas, lang)

            # save score + show leaderboard
            board = scores.add_score(final_cash)
            sound.play("gameover")
            buttons = ui.draw_game_over(canvas, lang, final_cash, history, board)
            choice = None
            while choice not in ("again", "quit"):
                choice = click(canvas, buttons)
            if choice == "quit":
                break
    except SystemExit:
        pass  # window closed


if __name__ == "__main__":
    main()

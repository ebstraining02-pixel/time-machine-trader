"""Persistent high-score board.

Final scores are saved to scores.json next to the game so they survive between
runs. add_score() records a run and returns the data the leaderboard needs.
"""

import json
import os

SCORES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "scores.json")


def load_scores():
    """Return the saved list of final-cash scores (most-recent format)."""
    try:
        with open(SCORES_FILE) as f:
            data = json.load(f)
        return [int(x) for x in data]
    except Exception:
        return []


def add_score(cash):
    """Record one run's final cash and return leaderboard info:

        {"top": [top 5 scores], "rank": int, "total": int, "best": int}
    """
    cash = int(round(cash))
    scores = load_scores()
    scores.append(cash)
    scores_sorted = sorted(scores, reverse=True)[:100]
    try:
        with open(SCORES_FILE, "w") as f:
            json.dump(scores_sorted, f)
    except Exception:
        pass

    rank = sum(1 for x in scores_sorted if x > cash) + 1
    return {
        "top": scores_sorted[:5],
        "rank": rank,
        "total": len(scores_sorted),
        "best": scores_sorted[0] if scores_sorted else cash,
    }

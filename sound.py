"""Tiny sound-effects helper.

On macOS it plays short built-in system sounds with `afplay` (non-blocking).
On any other system, or if the sounds are missing, it silently does nothing -
so the game never breaks because of audio.
"""

import os
import platform
import subprocess

_DIR = "/System/Library/Sounds/"
_ENABLED = platform.system() == "Darwin" and os.path.isdir(_DIR)

# game event -> macOS system sound name
_SOUNDS = {
    "add": "Pop",
    "submit": "Submarine",
    "win": "Glass",
    "loss": "Basso",
    "crash": "Funk",
    "gameover": "Hero",
    "click": "Tink",
    "tick": "Tink",
}


def play(event):
    """Play the sound mapped to `event` (no-op if audio isn't available)."""
    if not _ENABLED:
        return
    name = _SOUNDS.get(event)
    if not name:
        return
    path = _DIR + name + ".aiff"
    if not os.path.exists(path):
        return
    try:
        subprocess.Popen(["afplay", path],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

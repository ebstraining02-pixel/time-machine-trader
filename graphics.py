"""A tiny Code-in-Place-style graphics library built on tkinter.

This file is self-contained so the game runs anywhere Python + tkinter exist
(no need for the Code in Place online IDE). It exposes a small Canvas with the
handful of drawing/clicking methods the game actually uses.
"""

import os

# Silence macOS's harmless "system Tk is deprecated" warning. Must be set
# before tkinter is imported.
os.environ.setdefault("TK_SILENCE_DEPRECATION", "1")

import tkinter
import tkinter.font as tkfont


class Canvas:
    def __init__(self, width, height, title="Time Machine Trader"):
        self.width = width
        self.height = height

        self._root = tkinter.Tk()
        self._root.title(title)
        self._root.resizable(False, False)

        self._canvas = tkinter.Canvas(
            self._root, width=width, height=height, highlightthickness=0
        )
        self._canvas.pack()

        # Bring the window to the front and give it focus (macOS often opens
        # Tk windows hidden behind other apps otherwise).
        self._root.update_idletasks()
        self._root.lift()
        self._root.attributes("-topmost", True)
        self._root.after(300, lambda: self._root.attributes("-topmost", False))
        self._root.focus_force()

        # Click handling: remember the most recent click position. We use a
        # tkinter variable + wait_variable so the REAL event loop runs while we
        # block (macOS Tk does not paint reliably with a manual update() poll).
        self._last_click = None
        self._closed = False
        self._click_var = tkinter.IntVar(master=self._root, value=0)
        self._canvas.bind("<Button-1>", self._on_click)
        self._root.protocol("WM_DELETE_WINDOW", self._on_close)

        # Hover tooltips: zones registered by the UI; drawn/removed by the
        # <Motion> handler, which runs inside Tk's event loop even while the
        # game is blocked in wait_for_click().
        self._hover_zones = []
        self._tooltip_items = []
        self._hover_idx = None
        self._tooltip_bg = "#222222"
        self._tooltip_outline = "#888888"
        self._canvas.bind("<Motion>", self._on_motion)
        self._canvas.bind("<Leave>", lambda e: self._hide_tooltip())

    # ----- event handlers -----
    def _on_click(self, event):
        self._last_click = (event.x, event.y)
        self._click_var.set(self._click_var.get() + 1)  # release wait_for_click

    def set_hover_zones(self, zones, bg=None, outline=None):
        """Register hover tooltips: [(x1, y1, x2, y2, [(line, color), ...])].

        While the mouse is inside a zone, its lines are shown in a small
        popup box (first line bold). Call with [] to disable."""
        self._hover_zones = zones
        if bg is not None:
            self._tooltip_bg = bg
        if outline is not None:
            self._tooltip_outline = outline
        self._hide_tooltip()

    def _hide_tooltip(self):
        for item in self._tooltip_items:
            self._canvas.delete(item)
        self._tooltip_items = []
        self._hover_idx = None

    def _on_motion(self, event):
        idx = None
        for i, z in enumerate(self._hover_zones):
            if z[0] <= event.x <= z[2] and z[1] <= event.y <= z[3]:
                idx = i
                break
        if idx == self._hover_idx:
            return
        self._hide_tooltip()
        self._hover_idx = idx
        if idx is None:
            return
        x1, y1, x2, y2, lines = self._hover_zones[idx]
        size, pad, line_h = 13, 10, 22
        w = 2 * pad + max(self.measure_text(text, font_size=size,
                                            bold=(i == 0))
                          for i, (text, _) in enumerate(lines))
        h = 2 * pad + line_h * len(lines) - 8
        tx = min(max(event.x + 14, 5), self.width - w - 5)
        ty = y2 + 6
        if ty + h > self.height - 5:
            ty = y1 - h - 6
        items = self._tooltip_items
        items.append(self._canvas.create_rectangle(
            tx, ty, tx + w, ty + h, fill=self._tooltip_bg,
            outline=self._tooltip_outline))
        ly = ty + pad + 3
        for i, (text, color) in enumerate(lines):
            items.append(self._canvas.create_text(
                tx + pad, ly, text=text, fill=color, anchor="w",
                font=("Courier New", size, "bold" if i == 0 else "normal")))
            ly += line_h

    def _on_close(self):
        self._closed = True
        try:
            self._click_var.set(self._click_var.get() + 1)  # release any wait
        except Exception:
            pass

    # ----- drawing -----
    def create_rectangle(self, x1, y1, x2, y2, color="white", outline="black"):
        return self._canvas.create_rectangle(
            x1, y1, x2, y2, fill=color, outline=outline
        )

    def create_line(self, x1, y1, x2, y2, color="black", width=1):
        return self._canvas.create_line(x1, y1, x2, y2, fill=color, width=width)

    def create_oval(self, x1, y1, x2, y2, color="black", outline="black"):
        return self._canvas.create_oval(x1, y1, x2, y2, fill=color, outline=outline)

    def create_text(
        self, x, y, text, color="black", font="Courier New", font_size=14,
        anchor="nw", bold=False,
    ):
        weight = "bold" if bold else "normal"
        return self._canvas.create_text(
            x, y, text=text, fill=color, anchor=anchor,
            font=(font, font_size, weight),
        )

    def measure_text(self, text, font="Courier New", font_size=14, bold=False):
        """Pixel width of `text` as create_text would draw it (fonts cached)."""
        weight = "bold" if bold else "normal"
        key = (font, font_size, weight)
        if not hasattr(self, "_fonts"):
            self._fonts = {}
        f = self._fonts.get(key)
        if f is None:
            f = tkfont.Font(root=self._root, family=font, size=font_size,
                            weight=weight)
            self._fonts[key] = f
        return f.measure(text)

    def set_color(self, obj_id, color):
        self._canvas.itemconfig(obj_id, fill=color)

    def delete(self, obj_id):
        self._canvas.delete(obj_id)

    def clear(self):
        self._canvas.delete("all")

    # ----- interaction / loop -----
    def update(self):
        """Redraw pending changes once (used during animations)."""
        if self._closed:
            return
        self._root.update_idletasks()
        self._root.update()

    def wait_for_click(self):
        """Block until the user clicks, then return (x, y).

        Uses wait_variable, which runs Tk's real event loop while blocking, so
        the canvas actually paints (the manual update()-poll approach leaves the
        window blank on macOS's system Tk).
        """
        if self._closed:
            raise SystemExit
        self._last_click = None
        while self._last_click is None:
            self._root.wait_variable(self._click_var)
            if self._closed:
                self._safe_destroy()
                raise SystemExit  # window closed -> quit cleanly
        return self._last_click

    def sleep(self, seconds):
        """Pause for `seconds` while the event loop (and repaint) keeps running."""
        if self._closed:
            raise SystemExit
        timer = tkinter.IntVar(master=self._root, value=0)
        self._root.after(int(seconds * 1000), lambda: timer.set(1))
        self._root.wait_variable(timer)
        if self._closed:
            self._safe_destroy()
            raise SystemExit

    def _safe_destroy(self):
        try:
            self._root.destroy()
        except Exception:
            pass

    def mainloop(self):
        if not self._closed:
            self._root.mainloop()

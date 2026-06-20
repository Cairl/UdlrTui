"""UdlrTui — Up, Down, Left, Right TUI toolkit.

A zero-dependency Python library for building keyboard-navigable
terminal UIs on Windows.  Designed around the arrow-key interaction
model: Up/Down to navigate, Left/Right to toggle, Enter to select,
Esc to exit.

Quick start::

    from udlrtui import C, B, K, Renderer, Navigator, widgets as W
    from udlrtui import init_console, get_key

    init_console()
    renderer = Renderer()
    nav = Navigator(n_items=3)

    while True:
        lines = [
            W.top_border("My App", 40),
            W.line_sel("Option A" if nav.index == 0 else "Option A", 40) if nav.index == 0 else W.line("Option A", 40),
            W.line_sel("Option B" if nav.index == 1 else "Option B", 40) if nav.index == 1 else W.line("Option B", 40),
            W.line_sel("Option C" if nav.index == 2 else "Option C", 40) if nav.index == 2 else W.line("Option C", 40),
            W.bottom_border(40),
        ]
        renderer.render(lines)
        key = get_key()
        if key == K.ESC:
            break
        nav.handle(key)
"""

from __future__ import annotations

__version__ = "0.1.0"
__author__ = "Kairl"

# ── Colors ──
from .colors import C

# ── Box drawing ──
from .boxes import B

# ── Keyboard ──
from .keys import K

# ── Text utilities ──
from .text import strip_ansi, display_width, get_display_width, pad_to

# ── Terminal control ──
from .terminal import (
    init_console,
    clear_screen,
    hide_cursor,
    show_cursor,
    move_to,
    get_key,
    drain_keyboard,
)

# ── Incremental renderer ──
from .renderer import Renderer

# ── Widgets ──
from . import widgets

# ── Navigation ──
from .navigation import Navigator

# ── Inline editor ──
from .editor import LineEditor

__all__ = [
    # Version
    "__version__",
    # Colors
    "C",
    # Box drawing
    "B",
    # Keyboard
    "K",
    # Text
    "strip_ansi", "display_width", "get_display_width", "pad_to",
    # Terminal
    "init_console", "clear_screen", "hide_cursor", "show_cursor",
    "move_to", "get_key", "drain_keyboard",
    # Renderer
    "Renderer",
    # Widgets
    "widgets",
    # Navigation
    "Navigator",
    # Editor
    "LineEditor",
]

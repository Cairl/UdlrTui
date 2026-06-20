"""High-level widget builders for TUI panels.

All builders take a width *W* and return a single ANSI string line.
Designed for the "list inside a box" layout pattern used across
AutoReplyer, PackingStation, SeeingSort, etc.

Usage::

    from udlrtui import C, widgets as W
    lines = []
    lines.append(W.top_border("My App", 60))
    lines.append(W.line("hello", 60))
    lines.append(W.line_sel("selected", 60))
    lines.append(W.divider("Section", 60))
    lines.append(W.bottom_border(60))
"""

from __future__ import annotations

from .colors import C
from .boxes import B
from .text import display_width, pad_to

__all__ = [
    "line", "line_sel", "divider", "top_border", "bottom_border",
]


def line(content: str, W: int) -> str:
    """Normal row: ``│  content  │``"""
    inner = W - 6
    return f"{C.GRAY}{B.V}  {pad_to(content, inner)}  {C.GRAY}{B.V}{C.RESET}"


def line_sel(content: str, W: int) -> str:
    """Selected row: ``│› content  │`` (bold + pointer, no background)."""
    inner = W - 6
    return f"{C.GRAY}{B.V}{C.BOLD}\u203a {pad_to(content, inner)}  {C.GRAY}{B.V}{C.RESET}"


def divider(title: str, W: int) -> str:
    """Horizontal divider with optional embedded title.

    Renders as: ``│ ──── title ──── │``
    """
    inner = W - 4  # │ + space + content + space + │
    if title:
        t = f"\u2500\u2500\u2500\u2500 {title} \u2500\u2500\u2500\u2500"
        tw = display_width(t)
        fill = max(0, inner - tw)
        seg = f"{C.GRAY}{t}{B.H * fill}{C.RESET}"
    else:
        seg = f"{C.GRAY}{B.H * inner}{C.RESET}"
    vis = display_width(seg)
    pad = max(0, inner - vis)
    return f"{C.GRAY}{B.V} {seg}{' ' * pad} {C.GRAY}{B.V}{C.RESET}"


def top_border(title: str, W: int) -> str:
    """Top border with title: ``╭─── Title ───────╮``"""
    p = f"\u2500\u2500\u2500 {C.MAUVE}{C.BOLD}{title}{C.RESET}{C.GRAY} "
    pv = 4 + len(title) + 1
    return f"{C.GRAY}{B.TL}{p}{B.H * max(0, W - pv - 2)}{B.TR}{C.RESET}"


def bottom_border(W: int) -> str:
    """Bottom border: ``╰──────────────────╯``"""
    return f"{C.GRAY}{B.BL}{B.H * (W - 2)}{B.BR}{C.RESET}"

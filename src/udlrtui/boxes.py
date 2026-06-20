"""Box-drawing glyphs for TUI borders.

Usage::

    from udlrtui import B
    print(f"{B.TL}{B.H * 20}{B.TR}")
"""

from __future__ import annotations


class B:
    """Unicode box-drawing characters (light weight)."""

    TL = "\u256d"  # ╭ top-left
    TR = "\u256e"  # ╮ top-right
    BL = "\u2570"  # ╰ bottom-left
    BR = "\u256f"  # ╯ bottom-right
    H = "\u2500"   # ─ horizontal
    V = "\u2502"   # │ vertical

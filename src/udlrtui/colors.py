"""ANSI 24-bit color palette — Catppuccin Mocha (default).

Usage::

    from udlrtui import C
    print(f"{C.RED}error{C.RESET}")

Swap palettes by subclassing or replacing attributes at runtime.
"""

import sys as _sys

_ESC = "\033"


class C:
    """Catppuccin Mocha color scheme (default palette)."""

    # ── Reset ──
    RESET = f"{_ESC}[0m"
    BOLD = f"{_ESC}[97;1m"
    DIM = f"{_ESC}[2m"

    # ── Semantic colors (RGB 24-bit) ──
    RED = f"{_ESC}[38;2;243;139;168m"
    GREEN = f"{_ESC}[38;2;166;227;161m"
    YELLOW = f"{_ESC}[38;2;249;226;175m"
    BLUE = f"{_ESC}[38;2;137;180;250m"
    MAUVE = f"{_ESC}[38;2;203;166;247m"
    TEAL = f"{_ESC}[38;2;148;226;213m"
    PEACH = f"{_ESC}[38;2;250;179;135m"

    # ── Neutral tones ──
    GRAY = f"{_ESC}[38;2;108;112;134m"
    LABEL = f"{_ESC}[38;2;147;153;178m"
    SUBTEXT = f"{_ESC}[38;2;186;194;222m"
    WHITE = f"{_ESC}[38;2;205;214;244m"

    # ── Backgrounds ──
    BG_SELECT = f"{_ESC}[48;2;49;116;143m"
    BG_PANEL = f"{_ESC}[48;2;30;30;46m"

    # ── Decorations ──
    STRIKE = f"{_ESC}[9m"


# Enable Windows VT100 processing on import
if _sys.platform == "win32":
    import os as _os
    _os.system("")

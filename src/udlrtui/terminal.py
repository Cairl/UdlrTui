"""Low-level terminal control: screen, cursor, keyboard I/O.

Windows-only (uses ``msvcrt`` for raw keyboard input).
"""

from __future__ import annotations

import atexit
import sys

import msvcrt

from .keys import K

__all__ = [
    "clear_screen", "hide_cursor", "show_cursor", "move_to",
    "get_key", "drain_keyboard", "init_console",
]


def init_console() -> None:
    """Enable VT100 processing, clear screen, hide cursor.

    Call once at application startup.  Registers ``show_cursor`` via
    ``atexit`` so the cursor is always restored on exit.
    """
    import os
    os.system("")  # enable Windows VT100
    clear_screen()
    hide_cursor()
    atexit.register(show_cursor)


def clear_screen() -> None:
    """Clear terminal and move cursor to (1, 1)."""
    sys.stdout.write("\033[H\033[J")
    sys.stdout.flush()


def hide_cursor() -> None:
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()


def show_cursor() -> None:
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()


def move_to(row: int, col: int) -> None:
    """Move cursor to *row*, *col* (1-indexed)."""
    sys.stdout.write(f"\033[{row};{col}H")


def get_key() -> bytes:
    """Read a single keypress as raw bytes.

    Handles the ``\\xe0`` / ``\\x00`` extended-key prefix automatically
    (consumes prefix, returns the second byte).

    Uses ``msvcrt.getch()`` (bytes) — NEVER ``getwch()`` — to avoid
    CP936 multi-byte corruption of extended key sequences.
    """
    key = msvcrt.getch()
    if key in (b"\xe0", b"\x00"):
        return msvcrt.getch()
    return key


def drain_keyboard() -> None:
    """Discard all pending keystrokes in the input buffer."""
    while msvcrt.kbhit():
        msvcrt.getch()

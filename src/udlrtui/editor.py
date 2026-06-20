"""Inline text editor for TUI fields.

Handles character input, backspace, cursor movement, Enter to commit,
Esc to cancel.  Supports ASCII and GBK (CP936) multi-byte input on
Windows.

Usage::

    editor = LineEditor(initial="hello")
    while editor.active:
        raw = msvcrt.getch()
        editor.feed(raw)
        print(editor.display)  # render current state
    if editor.committed:
        result = editor.value
"""

from __future__ import annotations

import msvcrt

__all__ = ["LineEditor"]


class LineEditor:
    """Single-line inline text editor.

    After construction, ``active`` is True.  Feed raw bytes from
    ``msvcrt.getch()`` via :meth:`feed`.  When ``active`` becomes
    False, check ``committed`` to know whether the user confirmed
    (Enter) or cancelled (Esc).

    Attributes:
        value: The committed text (empty until committed).
        active: True while editing.
        committed: True if Enter was pressed (vs Esc).
        buffer: Current edit buffer (list of characters).
        cursor: Cursor position within *buffer*.
    """

    def __init__(self, initial: str = "") -> None:
        self.buffer: list[str] = list(initial)
        self.cursor: int = len(self.buffer)
        self.active: bool = True
        self.committed: bool = False
        self.value: str = ""

    @property
    def display(self) -> str:
        """Renderable string with cursor indicator (``_``)."""
        return "".join(self.buffer) + "_"

    def feed(self, raw: bytes) -> None:
        """Process one raw byte from ``msvcrt.getch()``.

        Handles:
        - Enter → commit
        - Esc → cancel
        - Backspace → delete before cursor
        - Extended key prefix (\\xe0 / \\x00) → swallow scan code
        - ASCII / GBK → insert character
        """
        if not self.active:
            return

        if raw == b"\r":
            self._commit()
            return
        if raw == b"\x1b":
            self._cancel()
            return
        if raw == b"\x08":
            if self.cursor > 0:
                self.buffer.pop(self.cursor - 1)
                self.cursor -= 1
            return

        # Swallow extended key scan codes
        if raw in (b"\x00", b"\xe0"):
            msvcrt.getch()
            return

        if len(raw) == 0:
            return

        lead = raw[0]
        if lead < 0x80:
            # Single-byte ASCII
            try:
                ch = raw.decode("ascii")
            except Exception:
                return
        elif 0x81 <= lead <= 0xFE:
            # GBK double-byte: wait for trailing byte
            try:
                tail = msvcrt.getch()
                ch = (raw + tail).decode("gbk", errors="replace")
            except Exception:
                return
        else:
            return

        if ch.isprintable():
            self.buffer.insert(self.cursor, ch)
            self.cursor += 1

    def _commit(self) -> None:
        self.value = "".join(self.buffer).strip()
        self.committed = True
        self.active = False

    def _cancel(self) -> None:
        self.value = ""
        self.committed = False
        self.active = False

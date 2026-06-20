"""Vertical list navigation with wrapping cursor.

Handles Up/Down wrapping, separator skipping, and selectable index
calculation — the universal navigation model for list-based TUIs.

Usage::

    nav = Navigator(n_items=10)
    key = get_key()
    if key == K.UP:
        nav.up()
    elif key == K.DOWN:
        nav.down()
"""

from __future__ import annotations

from .keys import K

__all__ = ["Navigator"]


class Navigator:
    """Wrapping cursor for a vertical list of items.

    Args:
        n_items: Total number of items in the list.
        skip: Set of indices to skip (e.g. separators).
              Skipped indices are never landed on.
    """

    def __init__(self, n_items: int, skip: set[int] | None = None) -> None:
        self._n = n_items
        self._skip: set[int] = skip or set()
        self.index = 0
        # Land on first selectable item
        while self.index in self._skip and self.index < self._n - 1:
            self.index += 1

    # ── Properties ──

    @property
    def n_items(self) -> int:
        return self._n

    @n_items.setter
    def n_items(self, value: int) -> None:
        self._n = value
        self.index = min(self.index, max(0, value - 1))

    @property
    def skip(self) -> set[int]:
        return self._skip

    @skip.setter
    def skip(self, value: set[int]) -> None:
        self._skip = value
        if self.index in self._skip:
            self.down()

    # ── Movement ──

    def up(self) -> None:
        """Move cursor up, wrapping around, skipping non-selectable."""
        if self._n == 0:
            return
        for _ in range(self._n):
            self.index = (self.index - 1) % self._n
            if self.index not in self._skip:
                return

    def down(self) -> None:
        """Move cursor down, wrapping around, skipping non-selectable."""
        if self._n == 0:
            return
        for _ in range(self._n):
            self.index = (self.index + 1) % self._n
            if self.index not in self._skip:
                return

    def handle(self, key: bytes) -> bool:
        """Process Up/Down key. Returns True if key was consumed."""
        if key == K.UP:
            self.up()
            return True
        if key == K.DOWN:
            self.down()
            return True
        return False

    # ── Utilities ──

    def set_index(self, index: int) -> None:
        """Set index directly, clamping to valid range."""
        self.index = max(0, min(index, self._n - 1))

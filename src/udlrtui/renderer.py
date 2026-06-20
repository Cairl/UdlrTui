"""Incremental renderer — updates only changed lines.

Avoids full-screen flicker by comparing new frame lines against the
previous frame and rewriting only the diff.

Usage::

    renderer = Renderer()
    while running:
        lines = build_frame()
        renderer.render(lines)
"""

from __future__ import annotations

import sys

from .terminal import clear_screen, move_to

__all__ = ["Renderer"]


class Renderer:
    """Terminal incremental renderer.

    Compares the new frame (list of ANSI strings) against the previous
    frame and only rewrites lines that changed.

    Attributes:
        last_lines: The previously rendered frame (for diff comparison).
    """

    def __init__(self) -> None:
        self.last_lines: list[str] = []
        self._first_render = True

    def render(self, new_lines: list[str]) -> None:
        """Render *new_lines*, updating only changed rows."""
        if self._first_render:
            clear_screen()
            self._first_render = False
            self.last_lines = []

        for i, line in enumerate(new_lines):
            if i >= len(self.last_lines) or line != self.last_lines[i]:
                move_to(i + 1, 1)
                # ESC[K clears from cursor to end of line
                sys.stdout.write(f"{line}\033[K")

        # Clear leftover lines from previous (taller) frame
        if len(new_lines) < len(self.last_lines):
            move_to(len(new_lines) + 1, 1)
            sys.stdout.write("\033[J")

        self.last_lines = new_lines
        sys.stdout.flush()

    def reset(self) -> None:
        """Force a full redraw on the next ``render()`` call."""
        self.last_lines = []
        self._first_render = True

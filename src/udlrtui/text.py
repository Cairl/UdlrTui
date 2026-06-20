"""ANSI-aware text measurement, stripping, and padding.

Handles CJK wide characters (East Asian Width W/F = 2 columns).
"""

import re as _re
import unicodedata as _ud

# ── Regex patterns ──
_CSI_RE = _re.compile(r"\x1b\[[0-9;]*[a-zA-Z]")
_OSC_RE = _re.compile(r"\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)")


def strip_ansi(text: str) -> str:
    """Remove all ANSI CSI and OSC escape sequences from *text*."""
    text = _OSC_RE.sub("", text)
    return _CSI_RE.sub("", text)


def display_width(text: str) -> int:
    """Display width in terminal columns (CJK-aware).

    East Asian Wide (W) and Fullwidth (F) characters count as 2 columns.
    ANSI escapes are stripped before measurement.
    """
    clean = strip_ansi(text)
    w = 0
    for ch in clean:
        w += 2 if _ud.east_asian_width(ch) in ("F", "W") else 1
    return w


# Backward-compatible alias used by some projects
get_display_width = display_width


def pad_to(text: str, target_width: int, align_left: bool = True) -> str:
    """Pad or truncate *text* to exactly *target_width* display columns.

    If *text* is wider than *target_width*, it is truncated with "...".
    If *align_left* is False, padding is added on the left (right-align).
    """
    current = display_width(text)
    if current == target_width:
        return text
    if current > target_width:
        return _truncate(text, target_width)
    pad = " " * (target_width - current)
    return text + pad if align_left else pad + text


# ── Internal helpers ──


def _truncate(text: str, target_width: int) -> str:
    """Truncate ANSI-colored text to *target_width* columns, adding '...'."""
    suffix = "..."
    suffix_w = 3
    if target_width <= suffix_w:
        return strip_ansi(text)[:target_width]

    clean = strip_ansi(text)
    prefix = _extract_ansi_prefix(text)

    limit = target_width - suffix_w
    w = 0
    cut = 0
    for i, ch in enumerate(clean):
        ch_w = 2 if _ud.east_asian_width(ch) in ("F", "W") else 1
        if w + ch_w > limit:
            break
        w += ch_w
        cut = i + 1
    return prefix + clean[:cut] + suffix


def _extract_ansi_prefix(text: str) -> str:
    """Extract leading ANSI sequences for re-attachment after truncation."""
    prefix = ""
    i = 0
    while i < len(text):
        if text[i] == "\033":
            m = _CSI_RE.match(text, i)
            if m:
                prefix += m.group(0)
                i = m.end()
                continue
            m = _OSC_RE.match(text, i)
            if m:
                i = m.end()
                continue
        break
    return prefix

"""Keyboard constants for msvcrt raw byte input.

Usage::

    from udlrtui import K
    key = get_key()
    if key == K.UP: ...

These are the raw bytes returned by ``msvcrt.getch()`` after the
``\\xe0`` / ``\\x00`` extended-key prefix has been consumed.
"""


class K:
    """Raw byte constants for arrow keys, Enter, Escape, etc."""

    UP = b"H"
    DOWN = b"P"
    LEFT = b"K"
    RIGHT = b"M"
    ENTER = b"\r"
    ESC = b"\x1b"
    BS = b"\x08"
    TAB = b"\t"

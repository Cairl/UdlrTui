# UdlrTui

**Up, Down, Left, Right** — a zero-dependency Python toolkit for building keyboard-navigable terminal UIs on Windows.

UdlrTui extracts the common TUI patterns found across many CLI projects into a single, reusable library.  The interaction model is simple: **arrow keys to navigate, Enter to select, Esc to exit**.

## Install

```bash
pip install udlrtui
```

Or in development (editable) mode:

```bash
git clone https://github.com/Kairl/UdlrTui
cd UdlrTui
pip install -e .
```

## Quick Start

```python
from udlrtui import C, B, K, Renderer, Navigator, widgets as W
from udlrtui import init_console, get_key

init_console()
renderer = Renderer()
items = ["Option A", "Option B", "Option C"]
nav = Navigator(n_items=len(items))

while True:
    lines = [W.top_border("My App", 40)]
    for i, item in enumerate(items):
        content = f"{C.WHITE}{item}{C.RESET}"
        if nav.index == i:
            lines.append(W.line_sel(content, 40))
        else:
            lines.append(W.line(content, 40))
    lines.append(W.bottom_border(40))

    renderer.render(lines)
    key = get_key()
    if key == K.ESC:
        break
    nav.handle(key)
```

## Modules

| Module | What it provides |
|--------|-----------------|
| `C` | Catppuccin Mocha color palette (24-bit RGB) |
| `B` | Box-drawing characters (╭╮╰╯─│) |
| `K` | Keyboard constants (UP, DOWN, LEFT, RIGHT, ENTER, ESC) |
| `text` | `strip_ansi`, `display_width`, `pad_to` |
| `terminal` | `init_console`, `clear_screen`, `hide_cursor`, `show_cursor`, `move_to`, `get_key` |
| `Renderer` | Incremental renderer (only redraws changed lines) |
| `widgets` | `line`, `line_sel`, `divider`, `top_border`, `bottom_border` |
| `Navigator` | Wrapping vertical cursor with separator skipping |
| `LineEditor` | Inline single-line text editor (GBK-aware) |

## Design Philosophy

- **Zero dependencies** — pure Python, only stdlib + `msvcrt`
- **Catppuccin Mocha default** — swap by subclassing `C`
- **Incremental rendering** — no flicker, only changed lines are redrawn
- **CJK-aware** — correct width calculation for Chinese/Japanese/Korean characters
- **Composable** — use what you need, skip what you don't

## Platform

Windows only (uses `msvcrt` for raw keyboard input).

## License

MIT

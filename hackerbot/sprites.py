"""Render roster sprites in terminal cells."""
from typing import List

from . import characters
from .term import RESET, bg, fg, is_utf8, paint


def render_pixels(grid: List[str], mode: str, palette: dict) -> List[str]:
    """Render a pixel grid into coloured terminal lines (2 pixel rows per line)."""
    if len(grid) % 2:
        grid = grid + ["." * len(grid[0])]
    lines = []
    for y in range(0, len(grid), 2):
        out, state = [], (None, None)
        for x in range(len(grid[y])):
            top, bot = grid[y][x], grid[y + 1][x]
            t, b = palette.get(top), palette.get(bot)
            if t is None and b is None:
                want, ch = (None, None), " "
            elif t is None:
                want, ch = (b, None), "▄"
            elif b is None:
                want, ch = (t, None), "▀"
            else:
                want, ch = (t, b), "▀"
            if want != state:
                seq = RESET
                if want[0] is not None:
                    seq += fg(want[0], mode)
                if want[1] is not None:
                    seq += bg(want[1], mode)
                out.append(seq)
                state = want
            out.append(ch)
        out.append(RESET)
        lines.append("".join(out))
    return lines


def sprite_lines(kind, mode, character, pose="idle"):
    if mode not in ("truecolor", "256") or not is_utf8():
        art = character.ascii_art
        return [paint(row, character.accent, mode) for row in (art[:4] if kind == "mini" else art)]
    grid = characters.grid(character.id)
    palette = characters.palette(character.id)
    if pose == "blink":
        for y in range(character.eye_rows[0], character.eye_rows[1] + 1):
            for letter in character.eye_letters:
                grid[y] = grid[y].replace(letter, character.void)
    elif pose == "hop":
        grid = grid[1:] + ["." * len(grid[0])]
    elif pose == "scan":
        palette = {key: tuple(min(255, channel + 45) for channel in rgb)
                   for key, rgb in palette.items()}
    return render_pixels(grid[:character.portrait_rows] if kind == "mini" else grid, mode, palette)


def sprite_width(mode, character):
    if mode in ("truecolor", "256") and is_utf8():
        return len(characters.grid(character.id)[0])
    return len(character.ascii_art[0])

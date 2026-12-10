"""Compose the banner and per-command messages."""

from __future__ import annotations

import datetime
import os
import random
import re
import textwrap
from typing import List

from . import __version__, characters
from .lang import en, es
from .sprites import sprite_lines, sprite_width
from .term import DIM, GRAY, NEON, is_utf8, paint, terminal_width


def _user() -> str:
    name = re.sub(r"[^A-Za-z0-9_.-]", "", os.environ.get("USER", "") or os.environ.get("LOGNAME", ""))
    return name[:24] or "hacker"


def _bar(value: int, mode: str, width: int = 10) -> str:
    filled = max(0, min(width, round(value / 100 * width)))
    full, empty = ("█", "░") if is_utf8() else ("#", "-")
    return paint(full * filled, NEON, mode) + paint(empty * (width - filled), DIM, mode)


def _lang(cfg: dict):
    return en if cfg["language"] == "en" else es


def message(text: str, cfg: dict, mode: str) -> str:
    """One bot comment. 'line' = single line, 'bubble' = mini sprite + speech bubble."""
    character = characters.get(cfg.get("character"))
    if cfg["style"] == "bubble" and terminal_width() >= 50:
        return _bubble(text, mode, character)
    prefix = paint("▟▙ " if is_utf8() else "[B] ", NEON, mode) + paint(character.name.lower(), character.accent, mode) + paint("› ", NEON, mode)
    return prefix + text + "\n"


def _bubble(text: str, mode: str, character) -> str:
    sprite = sprite_lines("mini", mode, character)
    sw = sprite_width(mode, character)
    width = min(60, terminal_width() - sw - 6)
    lines = textwrap.wrap(text, width=max(20, width)) or [text]
    inner = max(len(l) for l in lines)
    tl, tr, bl, br, h, v = ("╭", "╮", "╰", "╯", "─", "│") if is_utf8() else ("+", "+", "+", "+", "-", "|")
    box = [paint(tl + h * (inner + 2) + tr, NEON, mode)]
    box += [paint(v, NEON, mode) + " " + l.ljust(inner) + " " + paint(v, NEON, mode) for l in lines]
    box.append(paint(bl + h * (inner + 2) + br, NEON, mode))
    rows = max(len(sprite), len(box))
    top = max(0, (len(sprite) - len(box)) // 2)
    out = []
    for i in range(rows):
        left = sprite[i] if i < len(sprite) else " " * sw
        j = i - top
        right = box[j] if 0 <= j < len(box) else ""
        out.append(left + " " + right)
    return "\n".join(out) + "\n"


def banner(cfg: dict, mode: str, is_root: bool, rng: random.Random = None) -> str:
    rng = rng or random.Random()
    lang = _lang(cfg)
    hour = datetime.datetime.now().hour
    period = "morning" if 5 <= hour < 12 else "afternoon" if 12 <= hour < 19 else "night"
    character = characters.get(cfg.get("character"))
    sprite = sprite_lines("full", mode, character)
    sw = sprite_width(mode, character)
    hp, mp, xp = rng.randint(70, 100), rng.randint(40, 100), rng.randint(10, 95)
    panel: List[str] = [
        "",
        paint(character.name, character.accent, mode, bold=True) + paint(f" v{__version__}", DIM, mode) + paint("  " + character.title[cfg["language"]], GRAY, mode),
        f"{paint('HP', GRAY, mode)} {_bar(hp, mode)}  {paint('MP', GRAY, mode)} {_bar(mp, mode)}",
        f"{paint('XP', GRAY, mode)} {_bar(xp, mode)}",
        f"{lang.GREETINGS[period]}, {paint(_user(), NEON, mode)}.",
        paint(rng.choice(character.voice[cfg["language"]]), GRAY, mode),
        paint(lang.ROOT_WARNING, NEON, mode) if is_root else paint(lang.HINT, DIM, mode),
    ]
    show_panel = terminal_width() >= sw + 50
    lines = []
    for i, row in enumerate(sprite):
        lines.append(row + ("  " + panel[i] if show_panel and i < len(panel) else ""))
    if not show_panel:
        lines.append(f"{paint(character.name, character.accent, mode, bold=True)} - {lang.GREETINGS[period]}, {_user()}.")
    return "\n".join(lines) + "\n"

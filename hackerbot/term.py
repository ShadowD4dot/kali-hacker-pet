"""Terminal capability detection and colour helpers (stdlib only)."""

from __future__ import annotations

import os
import re
import shutil
import sys

ESC = "\x1b"
RESET = ESC + "[0m"

_CONTROL_RE = re.compile("[\x00-\x1f\x7f-\x9f\u202a-\u202e\u2066-\u2069\u200b-\u200f]")


def strip_controls(text: str) -> str:
    """Remove control chars / bidi overrides so text can never inject escapes."""
    return _CONTROL_RE.sub("", text)


def is_utf8() -> bool:
    enc = (getattr(sys.stdout, "encoding", None) or "").lower().replace("-", "").replace("_", "")
    return "utf8" in enc


def detect_color_mode(preference: str = "auto", env=None) -> str:
    """Return 'truecolor' | '256' | 'ansi' | 'none'."""
    env = os.environ if env is None else env
    if preference == "none" or env.get("NO_COLOR"):
        return "none"
    if preference in ("truecolor", "256", "ansi"):
        return preference
    term = env.get("TERM", "")
    if term in ("", "dumb"):
        return "none"
    if env.get("COLORTERM", "").lower() in ("truecolor", "24bit"):
        return "truecolor"
    if "256color" in term:
        return "256"
    return "ansi"


def terminal_width(default: int = 80) -> int:
    try:
        return shutil.get_terminal_size((default, 24)).columns
    except Exception:
        return default


_LEVELS = (0, 95, 135, 175, 215, 255)


def _nearest_level(v: int) -> int:
    return min(range(6), key=lambda i: abs(_LEVELS[i] - v))


def rgb_to_256(r: int, g: int, b: int) -> int:
    ri, gi, bi = _nearest_level(r), _nearest_level(g), _nearest_level(b)
    cube = (_LEVELS[ri], _LEVELS[gi], _LEVELS[bi])
    cube_idx = 16 + 36 * ri + 6 * gi + bi
    gray_i = min(23, max(0, round(((r + g + b) / 3 - 8) / 10)))
    gv = 8 + 10 * gray_i
    dist = lambda a, c: sum((x - y) ** 2 for x, y in zip(a, c))  # noqa: E731
    if dist((r, g, b), cube) <= dist((r, g, b), (gv, gv, gv)):
        return cube_idx
    return 232 + gray_i


def fg(rgb, mode: str) -> str:
    if mode == "truecolor":
        return f"{ESC}[38;2;{rgb[0]};{rgb[1]};{rgb[2]}m"
    if mode == "256":
        return f"{ESC}[38;5;{rgb_to_256(*rgb)}m"
    return ""


def bg(rgb, mode: str) -> str:
    if mode == "truecolor":
        return f"{ESC}[48;2;{rgb[0]};{rgb[1]};{rgb[2]}m"
    if mode == "256":
        return f"{ESC}[48;5;{rgb_to_256(*rgb)}m"
    return ""


NEON = (57, 255, 20)
GRAY = (130, 140, 132)
DIM = (80, 88, 82)


def paint(text: str, rgb, mode: str, bold: bool = False) -> str:
    """Colour text for any mode ('ansi' uses bright green / dim, 'none' is plain)."""
    if mode == "none":
        return text
    b = f"{ESC}[1m" if bold else ""
    if mode == "ansi":
        code = "92" if rgb == NEON else "90" if rgb in (GRAY, DIM) else "37"
        return f"{ESC}[{code}m{b}{text}{RESET}"
    return f"{fg(rgb, mode)}{b}{text}{RESET}"

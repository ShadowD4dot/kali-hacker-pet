"""Configuration, paths and safe file helpers.

Files (all private, mode 0600/0700):
  ~/.config/hackerbot/config.json    user settings
  ~/.config/hackerbot/phrases.json   optional custom phrases
  ~/.config/hackerbot/disabled       flag file: exists => bot is OFF
  ~/.cache/hackerbot/recent.json     last phrase ids (NO command data)
"""

from __future__ import annotations

import json
import os
import tempfile

from .characters import IDS

APP = "hackerbot"
MAX_FILE_BYTES = 64 * 1024

DEFAULTS = {
    "character": "",
    "animation": "on",
    "frequency": 35,          # 0-100: % chance of a comment after a command
    "security_boost": True,   # double the chance for security tools
    "banner": True,           # show the character when a new shell starts
    "style": "line",          # line | bubble
    "language": "es",         # es | en
    "color": "auto",          # auto | truecolor | 256 | ansi | none
}

CHOICES = {
    "character": tuple(IDS),
    "animation": ("on", "off"),
    "style": ("line", "bubble"),
    "language": ("es", "en"),
    "color": ("auto", "truecolor", "256", "ansi", "none"),
}

FREQ_PRESETS = {"off": 0, "low": 12, "normal": 35, "high": 65, "always": 100}


def config_dir() -> str:
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.join(os.path.expanduser("~"), ".config")
    return os.path.join(base, APP)


def cache_dir() -> str:
    base = os.environ.get("XDG_CACHE_HOME") or os.path.join(os.path.expanduser("~"), ".cache")
    return os.path.join(base, APP)


def config_path() -> str:
    return os.path.join(config_dir(), "config.json")


def phrases_path() -> str:
    return os.path.join(config_dir(), "phrases.json")


def disabled_flag() -> str:
    return os.path.join(config_dir(), "disabled")


def is_enabled() -> bool:
    return not os.path.exists(disabled_flag())


def ensure_private_dir(path: str) -> None:
    os.makedirs(path, mode=0o700, exist_ok=True)


def atomic_write(path: str, data: str) -> None:
    """Write `data` to `path` atomically with mode 0600."""
    ensure_private_dir(os.path.dirname(path))
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".tmp-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(data)
        os.chmod(tmp, 0o600)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def read_json(path: str):
    """Read a small JSON file owned by the current user; None on any problem."""
    try:
        st = os.stat(path)
        if st.st_size > MAX_FILE_BYTES or (hasattr(os, "geteuid") and st.st_uid != os.geteuid()):
            return None
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def validate(raw) -> dict:
    """Coerce arbitrary input into a valid config (unknown keys are dropped)."""
    cfg = dict(DEFAULTS)
    if not isinstance(raw, dict):
        return cfg
    freq = raw.get("frequency")
    if isinstance(freq, (int, float)) and not isinstance(freq, bool):
        cfg["frequency"] = max(0, min(100, int(freq)))
    for key in ("security_boost", "banner"):
        if isinstance(raw.get(key), bool):
            cfg[key] = raw[key]
    for key, allowed in CHOICES.items():
        if raw.get(key) in allowed:
            cfg[key] = raw[key]
    return cfg


def load() -> dict:
    return validate(read_json(config_path()))


def save(cfg: dict) -> None:
    atomic_write(config_path(), json.dumps(validate(cfg), indent=2) + "\n")


def set_enabled(enabled: bool) -> None:
    ensure_private_dir(config_dir())
    flag = disabled_flag()
    if enabled:
        try:
            os.unlink(flag)
        except FileNotFoundError:
            pass
    else:
        with open(flag, "a"):
            pass
        os.chmod(flag, 0o600)

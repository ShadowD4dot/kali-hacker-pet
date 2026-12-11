"""Decides IF the bot speaks and WHAT it says. No I/O except a tiny state file.

The state file stores only phrase ids like "nmap#3" (never commands).
"""

from __future__ import annotations

import json
import os
import random
from typing import Dict, List, Optional

from . import characters, config, dialogue
from .classify import SECURITY_CATEGORIES, STATUS_EXEMPT, Event
from .lang import en, es
from .term import strip_controls

BANKS = {"es": es, "en": en}
RECENT_LIMIT = 24
MAX_PHRASE_LEN = 200


def load_bank(language: str, character: str = "") -> Dict[str, List[str]]:
    bank = {k: list(v) for k, v in BANKS.get(language, es).PHRASES.items()}
    if character in characters.BY_ID:
        pet = characters.get(character)
        for topic, shared in bank.items():
            personal = dialogue.options(character, topic, language)
            if topic == "generic":
                bank[topic] = list(pet.voice[language])
            elif topic in dialogue.LINES[character] and topic not in dialogue.SYSTEM_TOPICS:
                bank[topic] = personal
            else:
                aside = dialogue.line(character, "aside", language)
                bank[topic] = personal + [f"{phrase} {aside}" for phrase in shared]
        bank["talk"] = dialogue.options(character, "talk", language) + list(pet.voice[language])
        bank["mission"] = dialogue.options(character, "mission", language)
    custom = config.read_json(config.phrases_path())
    if isinstance(custom, dict):
        for key, items in custom.items():
            if isinstance(key, str) and isinstance(items, list):
                clean = [strip_controls(i)[:MAX_PHRASE_LEN] for i in items if isinstance(i, str) and i.strip()]
                if clean:
                    bank.setdefault(key, []).extend(clean)
    return bank


def speak_probability(event: Event, status: int, cfg: dict, command: Optional[str] = None) -> float:
    p = float(cfg["frequency"])
    if p <= 0:
        return 0.0
    if event.category == "generic":
        p *= 0.4
    elif event.category in SECURITY_CATEGORIES and cfg.get("security_boost", True):
        p = min(100.0, p * 2)
    if "rootwipe" in event.tags:
        p = 100.0
    if status in (126, 127):
        p = max(p, 70.0)
    elif status == 130:
        p = max(p, 40.0)
    elif status != 0 and event.command not in STATUS_EXEMPT:
        p = min(100.0, p + 15.0)
    return p / 100.0


def _status_key(status: int, event: Event, rng: random.Random, trust_generic: bool) -> Optional[str]:
    if status == 127:
        return "notfound"
    if status == 126:
        return "denied"
    if status == 130:
        return "interrupt"
    if status != 0 and trust_generic and event.command not in STATUS_EXEMPT and rng.random() < 0.5:
        return "fail"
    return None


def _recent_path() -> str:
    return os.path.join(config.cache_dir(), "recent.json")


def _load_recent() -> List[str]:
    data = config.read_json(_recent_path())
    if isinstance(data, list):
        return [x for x in data if isinstance(x, str)][-RECENT_LIMIT:]
    return []


def _save_recent(items: List[str]) -> None:
    try:
        config.atomic_write(_recent_path(), json.dumps(items[-RECENT_LIMIT:]))
    except OSError:
        pass


def pick(event: Event, status: int, cfg: dict, rng: Optional[random.Random] = None,
         is_root: bool = False, remember: bool = True, trust_generic_status: bool = True) -> Optional[str]:
    """Return a phrase or None (stay silent)."""
    rng = rng or random.Random()
    if rng.random() >= speak_probability(event, status, cfg):
        return None
    bank = load_bank(cfg["language"], cfg.get("character", ""))

    key = _status_key(status, event, rng, trust_generic_status)
    if key is None and is_root and rng.random() < 0.2:
        key = "root"
    if key is None and event.via_sudo and rng.random() < 0.2:
        key = "sudo"
    if key is None:
        tag_keys = [f"{event.category}:{t}" for t in event.tags if f"{event.category}:{t}" in bank]
        if tag_keys and rng.random() < 0.75:
            key = tag_keys[0]
        else:
            key = event.category if event.category in bank else "generic"
    return choose_phrase(bank, key, cfg, rng, remember)


def choose_phrase(bank, key, cfg, rng, remember=True):
    pool = bank.get(key) or bank["generic"]
    prefix = f"{cfg.get('character', '')}/{cfg['language']}/{key}#"
    recent = _load_recent() if remember else []
    # Pick unused entries first, then reuse the least recently seen entry.
    fresh = [i for i in range(len(pool)) if prefix + str(i) not in recent]
    if fresh:
        idx = rng.choice(fresh)
    else:
        idx = max(range(len(pool)), key=lambda i: recent[::-1].index(prefix + str(i)))
    if remember:
        _save_recent(recent + [prefix + str(idx)])
    return strip_controls(pool[idx])[:MAX_PHRASE_LEN]

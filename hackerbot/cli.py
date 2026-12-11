"""HACKER-BOT command line.

User commands:  on | off | status | freq | style | lang | color | banner |
                say | config | reset | doctor | version | help
Internal (shell hook): react --status N   (command line on stdin, never argv)
"""

from __future__ import annotations

import argparse
import random
import os
import sys
import time
import shutil

from . import __version__, brain, characters, config, render
from .classify import classify
from .term import detect_color_mode, is_utf8

IGNORED = {"hackerbot"}


def _silent_guard() -> bool:
    return sys.stdout.isatty() and config.is_enabled() and not os.environ.get("HACKERBOT_DISABLE")


def cmd_react(args) -> int:
    """Called by the shell hook after each command. Must never fail loudly."""
    try:
        if not _silent_guard():
            return 0
        line = sys.stdin.buffer.readline(2048).decode("utf-8", "replace")
        event = classify(line)
        if event is None or event.command in IGNORED:
            return 0
        cfg = config.load()
        status = args.status if 0 <= args.status <= 255 else 0
        text = brain.pick(event, status, cfg, is_root=os.geteuid() == 0,
                          trust_generic_status=not args.status_unreliable)
        if text:
            sys.stdout.write(render.message(text, cfg, detect_color_mode(cfg["color"])))
            sys.stdout.flush()
    except Exception:
        if os.environ.get("HACKERBOT_DEBUG"):
            raise
    return 0


def choose_character(value=None):
    cfg = config.load()
    if value is None:
        if not (sys.stdin.isatty() and sys.stdout.isatty()):
            return 2
        es = cfg["language"] == "es"
        print("Elige tu personaje" if es else "Choose your character")
        for number, pet in enumerate(characters.ROSTER, 1):
            print(f"{number}. {pet.name} - {pet.tagline[cfg['language']]}")
        while True:
            current = characters.get(cfg["character"])
            try:
                value = input(f"[1-6, Enter = {current.name}] ").strip() or current.id
            except (EOFError, KeyboardInterrupt):
                print()
                return 0
            if characters.match(value):
                break
            print("Elige del 1 al 6." if es else "Choose 1 to 6.")
    selected = characters.match(value)
    if selected is None:
        print("1-6: " + ", ".join(characters.IDS), file=sys.stderr)
        return 2
    return _set("character", selected)


def animate(cfg, mode):
    size = shutil.get_terminal_size()
    if (cfg["animation"] == "off" or not sys.stdout.isatty() or
            mode not in ("truecolor", "256") or not is_utf8() or
            size.columns < 18 or size.lines < 12 or os.environ.get("TERM") == "dumb"):
        return
    pet = characters.get(cfg["character"])
    for pose in ("scan", "hop", "blink", "idle"):
        rows = render.sprite_lines("full", mode, pet, pose)
        print("\n".join(rows), flush=True)
        time.sleep(0.075)
        print(f"\033[{len(rows)}F", end="")


def cmd_banner(args) -> int:
    try:
        cfg = config.load()
        if getattr(args, "redraw", False) and not _silent_guard():
            return 0
        if args.startup and not (cfg["banner"] and _silent_guard()):
            return 0
        if args.startup and not cfg["character"] and sys.stdin.isatty():
            choose_character()
            cfg = config.load()
        mode = detect_color_mode(cfg["color"])
        if not getattr(args, "redraw", False):
            animate(cfg, mode)
        sys.stdout.write(render.banner(cfg, mode, getattr(os, "geteuid", lambda: -1)() == 0))
        sys.stdout.flush()
    except Exception:
        if os.environ.get("HACKERBOT_DEBUG"):
            raise
    return 0


def _set(key, value) -> int:
    cfg = config.load()
    cfg[key] = value
    config.save(cfg)
    print(f"{key} = {config.load()[key]}")
    return 0


def cmd_freq(args) -> int:
    val = args.value.lower()
    if val in config.FREQ_PRESETS:
        return _set("frequency", config.FREQ_PRESETS[val])
    try:
        n = int(val.rstrip("%"))
    except ValueError:
        print("freq: use 0-100 or off|low|normal|high|always", file=sys.stderr)
        return 2
    if not 0 <= n <= 100:
        print("freq: must be between 0 and 100", file=sys.stderr)
        return 2
    return _set("frequency", n)


def cmd_choice(key):
    def run(args) -> int:
        if args.value not in config.CHOICES[key]:
            print(f"{key}: choose one of {', '.join(config.CHOICES[key])}", file=sys.stderr)
            return 2
        return _set(key, args.value)
    return run


def cmd_banner_toggle(args) -> int:
    if args.value is None:
        return cmd_banner(argparse.Namespace(startup=False))
    return _set("banner", args.value == "on")


def cmd_commands(args):
    from .classify import _GROUPS
    for category, names in sorted(_GROUPS.items()):
        if args.category is None or args.category == category:
            print(f"{category}: {names}")
    return 0


def cmd_say(args) -> int:
    cfg = config.load()
    cfg["character"] = cfg["character"] or characters.DEFAULT_ID
    mode = detect_color_mode(cfg["color"])
    bank = brain.load_bank(cfg["language"], cfg["character"])
    topic = args.category if args.category in bank else "generic"
    text = brain.choose_phrase(bank, topic, cfg, random)
    sys.stdout.write(render.message(text, cfg, mode))
    return 0


def cmd_onoff(enabled: bool):
    def run(_args) -> int:
        config.set_enabled(enabled)
        print("HACKER-BOT is now " + ("ON" if enabled else "OFF (shell hook stays installed but idle)"))
        return 0
    return run


def cmd_status(_args) -> int:
    cfg = config.load()
    print(f"HACKER-BOT v{__version__}: {'ON' if config.is_enabled() else 'OFF'}")
    for k, v in cfg.items():
        print(f"  {k:15} {v}")
    print(f"  config file     {config.config_path()}")
    return 0


def cmd_config(args) -> int:
    if args.action == "path":
        print(config.config_path())
    elif args.action == "init":
        if not os.path.exists(config.config_path()):
            config.save(config.DEFAULTS)
    else:
        print(open(config.config_path()).read() if os.path.exists(config.config_path()) else "(defaults)")
    return 0


def cmd_reset(_args) -> int:
    config.save(config.DEFAULTS)
    config.set_enabled(True)
    print("Configuration reset to defaults.")
    return 0


def cmd_doctor(_args) -> int:
    cfg = config.load()
    print(f"python        {sys.version.split()[0]}")
    print(f"enabled       {config.is_enabled()}")
    print(f"stdout tty    {sys.stdout.isatty()}")
    print(f"utf-8         {is_utf8()}")
    print(f"TERM          {os.environ.get('TERM')}  COLORTERM={os.environ.get('COLORTERM')}")
    print(f"colour mode   {detect_color_mode(cfg['color'])}  (set `hackerbot color truecolor` to force)")
    print(f"shell hook    {'loaded' if os.environ.get('HACKERBOT_LOADED') else 'not loaded in this shell'}")
    return 0


def cmd_version(_args) -> int:
    print(__version__)
    return 0


HELP = """HACKER-BOT - tiny pixel-art terminal companion

  hackerbot on | off          enable / disable (persistent, all shells)
  hackerbot status            show state and settings
  hackerbot freq <N|preset>   chance of a comment per command: 0-100,
                              or off | low | normal | high | always
  hackerbot style line|bubble one-line comment or mini sprite + speech bubble
  hackerbot character [1-6|id]  select your companion
  hackerbot animation on|off    toggle entrance animation
  hackerbot lang es|en        phrase language
  hackerbot color <mode>      auto | truecolor | 256 | ansi | none
  hackerbot banner [on|off]   show the character now / toggle it at shell start
  hackerbot commands [category] list recognised command names
  hackerbot talk                chat with your current character
  hackerbot mission             get a short personal challenge
  hackerbot say [category]    preview a random phrase (nmap, ls, git, ...)
  hackerbot config [path|init] show config / its path / create it
  hackerbot reset             restore default settings
  hackerbot doctor            diagnose terminal support
  hackerbot version

Per-session off:  export HACKERBOT_DISABLE=1
Custom phrases:   ~/.config/hackerbot/phrases.json  {"nmap": ["my line", ...]}
"""


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="hackerbot", add_help=False)
    sub = p.add_subparsers(dest="cmd")
    r = sub.add_parser("react")
    r.add_argument("--status", type=int, default=0)
    r.add_argument("--status-unreliable", action="store_true")
    r.set_defaults(func=cmd_react)
    sub.add_parser("on").set_defaults(func=cmd_onoff(True))
    sub.add_parser("off").set_defaults(func=cmd_onoff(False))
    sub.add_parser("status").set_defaults(func=cmd_status)
    f = sub.add_parser("freq"); f.add_argument("value"); f.set_defaults(func=cmd_freq)
    for key, name in (("style", "style"), ("language", "lang"), ("color", "color"), ("animation", "animation")):
        s = sub.add_parser(name); s.add_argument("value"); s.set_defaults(func=cmd_choice(key))
    for command in ("talk", "mission"):
        sub.add_parser(command).set_defaults(func=cmd_say, category=command)
    from .classify import _GROUPS
    listing = sub.add_parser("commands")
    listing.add_argument("category", nargs="?", choices=sorted(_GROUPS))
    listing.set_defaults(func=cmd_commands)
    pet = sub.add_parser("character")
    pet.add_argument("value", nargs="?")
    pet.set_defaults(func=lambda args: choose_character(args.value))
    b = sub.add_parser("banner")
    b.add_argument("value", nargs="?", choices=["on", "off"])
    b.add_argument("--startup", action="store_true")
    b.add_argument("--redraw", action="store_true", help=argparse.SUPPRESS)
    b.set_defaults(func=lambda a: cmd_banner(a) if a.startup or a.redraw else cmd_banner_toggle(a))
    s = sub.add_parser("say"); s.add_argument("category", nargs="?", default="generic"); s.set_defaults(func=cmd_say)
    c = sub.add_parser("config"); c.add_argument("action", nargs="?", default="show", choices=["show", "path", "init"]); c.set_defaults(func=cmd_config)
    sub.add_parser("reset").set_defaults(func=cmd_reset)
    sub.add_parser("doctor").set_defaults(func=cmd_doctor)
    sub.add_parser("version").set_defaults(func=cmd_version)
    return p


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("help", "-h", "--help"):
        print(HELP)
        return 0
    try:
        args = build_parser().parse_args(argv)
    except SystemExit:
        print(HELP, file=sys.stderr)
        return 2
    if not getattr(args, "func", None):
        print(HELP)
        return 0
    try:
        return args.func(args)
    except OSError as exc:
        print(f"hackerbot: {exc}", file=sys.stderr)
        return 1

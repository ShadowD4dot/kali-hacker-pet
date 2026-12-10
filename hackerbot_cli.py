#!/usr/bin/env python3
"""Entry point. Run as: python3 -S -E -s hackerbot_cli.py <command>."""
import os
import sys

# Only the directory of this file is trusted (never the CWD).
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))

from hackerbot.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())

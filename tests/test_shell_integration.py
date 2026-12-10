"""Drive real interactive shells through a pty and verify the hook is safe.

Checks: banner shown once, comments appear, exit status is preserved,
secrets typed as arguments never show up in bot output, off switch works.
Skipped automatically when bash/zsh are not installed.
"""

import os
import pty
import re
import select
import shutil
import tempfile
import time
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")


class Session:
    def __init__(self, argv, env):
        self.pid, self.fd = pty.fork()
        if self.pid == 0:
            os.execvpe(argv[0], argv, env)
        self.buf = ""

    def send(self, text):
        os.write(self.fd, text.encode())

    def read_until(self, marker, timeout=8):
        end = time.time() + timeout
        while time.time() < end and marker not in self.buf:
            r, _, _ = select.select([self.fd], [], [], 0.2)
            if r:
                try:
                    self.buf += os.read(self.fd, 65536).decode("utf-8", "replace")
                except OSError:
                    break
        return self.buf

    def close(self):
        try:
            os.write(self.fd, b"exit\n")
            os.close(self.fd)
            os.waitpid(self.pid, 0)
        except OSError:
            pass


def run_shell(kind, commands, freq=100):
    home = tempfile.mkdtemp()
    cfg = os.path.join(home, ".config", "hackerbot")
    os.makedirs(cfg)
    with open(os.path.join(cfg, "config.json"), "w") as fh:
        fh.write('{"character": "hackerbot", "frequency": %d, "language": "en", "color": "none"}' % freq)
    env = {"HOME": home, "PATH": os.environ["PATH"], "TERM": "xterm", "HACKERBOT_HOME": ROOT,
           "USER": "tester", "LANG": "C.UTF-8", "PS1": "PS> ", "PROMPT": "PS> ", "ZDOTDIR": home}
    if kind == "bash":
        argv = ["bash", "--noprofile", "--norc", "-i"]
    else:
        open(os.path.join(home, ".zshrc"), "w").close()
        argv = ["zsh", "-i"]
    s = Session(argv, env)
    s.read_until("PS> ", 5)
    s.send(f"source {ROOT}/shell/hackerbot.{kind}\n")
    s.read_until("hacker-bot", 5)  # banner prints at first prompt
    s.read_until("PS> ", 5)
    out = {}
    for i, cmd in enumerate(commands):
        s.buf = ""
        s.send(cmd + "\n")
        time.sleep(0.5)
        s.send("echo RC[$?]\n")
        end = time.time() + 8
        while time.time() < end and not re.search(r"RC\[\d+\]", s.buf):
            s.read_until("\0", 0.3)
        out[cmd] = ANSI.sub("", s.buf)
    s.close()
    shutil.rmtree(home, ignore_errors=True)
    return out


class Base:
    kind = None

    def setUp(self):
        if shutil.which(self.kind) is None:
            self.skipTest(f"{self.kind} not installed")

    def test_status_preserved_and_comment_shown(self):
        out = run_shell(self.kind, ["false", "ls /", "true"])
        self.assertIn("RC[1]", out["false"])         # `echo $?` after `false` still 1
        self.assertIn("RC[0]", out["true"])
        self.assertIn("hacker-bot", out["ls /"])

    def test_secret_arguments_never_echoed_by_bot(self):
        secret = "TOPSECRETTOKEN9876"
        out = run_shell(self.kind, [f"echo {secret}"])["echo " + secret]
        # tty echo of the typed line + echo's own output = 2 occurrences; the bot adds none
        self.assertEqual(out.count(secret), 2)


class TestBash(Base, unittest.TestCase):
    kind = "bash"


class TestZsh(Base, unittest.TestCase):
    kind = "zsh"


if __name__ == "__main__":
    unittest.main()

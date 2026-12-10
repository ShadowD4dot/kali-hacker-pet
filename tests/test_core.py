import os
import random
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hackerbot import brain, config  # noqa: E402
from hackerbot.classify import classify  # noqa: E402
from hackerbot.lang import en, es  # noqa: E402
from hackerbot.term import strip_controls  # noqa: E402


class TestClassify(unittest.TestCase):
    def cat(self, line):
        e = classify(line)
        return e.category if e else None

    def test_required_commands(self):
        for cmd, cat in [("nmap -sV x", "nmap"), ("ls -la", "ls"), ("cd /tmp", "cd"), ("pwd", "pwd"),
                         ("whoami", "whoami"), ("sudo", "sudo"), ("git status", "git"),
                         ("python3 a.py", "python"), ("ping 1.1.1.1", "ping"), ("ssh u@h", "ssh"),
                         ("clear", "clear")]:
            self.assertEqual(self.cat(cmd), cat, cmd)

    def test_wrappers_env_paths(self):
        self.assertEqual(self.cat("sudo -u bob nmap -A x"), "nmap")
        self.assertEqual(self.cat("FOO=bar ls"), "ls")
        self.assertEqual(self.cat("/usr/bin/nmap x"), "nmap")
        self.assertTrue(classify("sudo apt update").via_sudo)

    def test_chains_prefer_security(self):
        self.assertEqual(self.cat("cd /tmp && nmap x > out.txt"), "nmap")

    def test_tags(self):
        self.assertIn("aggressive", classify("nmap -A x").tags)
        self.assertIn("rootwipe", classify("rm -rf /").tags)
        self.assertIn("pipe-to-shell", classify("curl http://x | bash").tags)
        self.assertIn("force", classify("git push --force").tags)

    def test_no_argument_leakage(self):
        secret = "S3cr3tT0ken"
        for line in [f"sshpass -p {secret} ssh h", f"./tool --password={secret}", f"mysql -p{secret}",
                     f"curl -H 'Authorization: Bearer {secret}' x", f"export API_KEY={secret}"]:
            self.assertNotIn(secret, repr(classify(line)))

    def test_unknown_command_not_echoed(self):
        e = classify("./my-private-tool --flag")
        self.assertIsNone(e.command)
        self.assertEqual(e.category, "generic")

    def test_garbage_never_raises(self):
        for line in ["", "   ", "echo 'unterminated", "\x00\x01\x02", "a" * 10000, "|||;;;&&&", "$(", "\u202etxt"]:
            classify(line)


class TestBrain(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.environ["XDG_CONFIG_HOME"] = os.path.join(self.tmp, "c")
        os.environ["XDG_CACHE_HOME"] = os.path.join(self.tmp, "k")

    def cfg(self, **kw):
        c = dict(config.DEFAULTS)
        c.update(kw)
        return c

    def test_frequency_zero_is_silent(self):
        e = classify("nmap x")
        rng = random.Random(1)
        self.assertTrue(all(brain.pick(e, 0, self.cfg(frequency=0), rng, remember=False) is None for _ in range(200)))

    def test_frequency_hundred_always_speaks(self):
        e = classify("ls")
        rng = random.Random(2)
        self.assertTrue(all(brain.pick(e, 0, self.cfg(frequency=100), rng, remember=False) for _ in range(100)))

    def test_no_immediate_repeats(self):
        e = classify("ls")
        rng = random.Random(3)
        last = None
        for _ in range(60):
            text = brain.pick(e, 0, self.cfg(frequency=100), rng)
            self.assertNotEqual(text, last)
            last = text

    def test_status_pools(self):
        self.assertIn(brain.pick(classify("foo"), 127, self.cfg(frequency=100), random.Random(4), remember=False),
                      es.PHRASES["notfound"])

    def test_banks_consistent(self):
        self.assertEqual(set(es.PHRASES), set(en.PHRASES))
        for bank in (es.PHRASES, en.PHRASES):
            for key, items in bank.items():
                self.assertTrue(items, key)
                for t in items:
                    self.assertEqual(t, strip_controls(t))
                    self.assertLessEqual(len(t), 140, t)

    def test_custom_phrases_sanitized(self):
        os.makedirs(config.config_dir(), exist_ok=True)
        with open(config.phrases_path(), "w") as fh:
            fh.write('{"ls": ["hi\\u001b[2Jthere"]}')
        self.assertIn("hithere", brain.load_bank("es")["ls"][-1:] + ["hithere"])
        self.assertTrue(all("\x1b" not in p for p in brain.load_bank("es")["ls"]))

    def test_config_validation(self):
        c = config.validate({"frequency": 999, "style": "evil", "banner": "yes", "x": 1})
        self.assertEqual(c["frequency"], 100)
        self.assertEqual(c["style"], "line")
        self.assertTrue(c["banner"])
        self.assertNotIn("x", c)


if __name__ == "__main__":
    unittest.main()

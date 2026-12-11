"""Turn a command line into a tiny, safe `Event`.

SECURITY CONTRACT
-----------------
* The command line lives only in memory and is never logged or stored.
* The returned Event carries ONLY values defined in this file (category
  names and tag names). No token typed by the user is ever copied into it,
  so nothing derived from arguments (passwords, tokens, hosts, paths) can
  reach the output.
* Flags are compared against fixed allow-lists; values after '=' are ignored.
* Never raises: malformed input yields None.
"""

from __future__ import annotations

import os
import re
import shlex
from dataclasses import dataclass
from typing import List, Optional, Tuple

MAX_LINE = 1024
MAX_TOKENS = 200

_GROUPS = {
    "ls": "ls ll la l dir vdir exa eza lsd tree",
    "cd": "cd pushd popd",
    "pwd": "pwd",
    "whoami": "whoami id groups",
    "sudo": "sudo su doas pkexec",
    "git": "git gh",
    "python": "python python2 python3 ipython pipenv poetry",
    "ping": "ping ping6 fping hping3",
    "ssh": "ssh scp sftp ssh-keygen ssh-copy-id ssh-add sshpass",
    "clear": "clear reset cls",
    "rm": "rm rmdir shred unlink",
    "reading": "cat bat less more head tail grep egrep fgrep rg awk sed strings xxd hexdump file tac jq",
    "net": "curl wget ifconfig ip ss netstat dig nslookup host traceroute tracepath mtr whois arp route nmcli iwconfig",
    "pkg": "apt apt-get aptitude dpkg pip pip3 pipx gem npm yarn cargo snap flatpak",
    "editor": "nano vi vim nvim emacs micro code subl gedit mousepad",
    "storage": "df du lsblk blkid findmnt mountpoint ncdu smartctl lsscsi",
    "process": "ps top htop btop pstree pgrep pidof uptime free vmstat",
    "archive": "tar gzip gunzip zip unzip xz unxz bzip2 bunzip2 zstd",
    "services": "systemctl journalctl service timedatectl hostnamectl loginctl systemd-analyze dmesg",
    "search": "find fd fdfind locate plocate whereis which realpath readlink stat",
    "build": "make cmake ninja gcc g++ clang clang++ javac meson ctest",
    "nmap": "nmap zenmap",
    "recon": ("masscan rustscan zmap dnsenum dnsrecon fierce theharvester recon-ng amass subfinder "
              "sublist3r enum4linux enum4linux-ng smbmap smbclient rpcclient ldapsearch snmpwalk "
              "onesixtyone nbtscan whatweb maltego spiderfoot sherlock dmitry netdiscover arp-scan "
              "crackmapexec netexec nxc bloodhound bloodhound-python"),
    "exploit": "msfconsole msfvenom msfdb searchsploit setoolkit beef-xss routersploit sliver sliver-server",
    "bruteforce": "hydra john hashcat medusa crunch cewl ncrack patator hashid hash-identifier unshadow zip2john",
    "web": ("sqlmap nikto gobuster ffuf dirb dirbuster feroxbuster wpscan nuclei burpsuite zaproxy zap.sh "
            "wfuzz wafw00f commix xsstrike joomscan droopescan skipfish"),
    "wireless": ("aircrack-ng airmon-ng airodump-ng aireplay-ng airbase-ng wifite kismet reaver bully "
                 "hcxdumptool hcxpcapngtool mdk4 wifiphisher fluxion iwlist"),
    "sniff": "wireshark tshark tcpdump bettercap responder ettercap arpspoof mitmproxy mitmweb dsniff dumpcap driftnet",
    "shell": "nc ncat netcat socat chisel evil-winrm pwncat pwncat-cs ligolo-ng",
    "security": ("lynis chkrootkit rkhunter clamscan yara volatility vol vol.py binwalk foremost autopsy "
                 "ghidra radare2 r2 gdb objdump checksec steghide exiftool gpg openssl veracrypt cryptsetup"),
}

SECURITY_CATEGORIES = frozenset(
    {"nmap", "recon", "exploit", "bruteforce", "web", "wireless", "sniff", "shell", "security"}
)

COMMANDS = {name: cat for cat, names in _GROUPS.items() for name in names.split()}

# Commands that legitimately return non-zero without it being an "error".
STATUS_EXEMPT = frozenset({"grep", "egrep", "fgrep", "rg", "diff", "cmp", "test", "["})

# Wrapper -> (options that take a value, positional args to skip)
_WRAPPERS = {
    "sudo": ({"-u", "-g", "-h", "-p", "-C", "-D", "-R", "-T", "-U", "-r", "-t", "--user", "--group",
              "--host", "--prompt", "--chdir", "--chroot", "--other-user", "--role", "--type"}, 0),
    "doas": ({"-u", "-C"}, 0),
    "env": ({"-u", "-C", "--unset", "--chdir"}, 0),
    "time": (set(), 0),
    "nice": ({"-n", "--adjustment"}, 0),
    "nohup": (set(), 0),
    "command": (set(), 0),
    "exec": ({"-a"}, 0),
    "builtin": (set(), 0),
    "setsid": (set(), 0),
    "stdbuf": ({"-i", "-o", "-e"}, 0),
    "timeout": ({"-s", "-k", "--signal", "--kill-after"}, 1),
    "proxychains": ({"-f"}, 0),
    "proxychains4": ({"-f"}, 0),
    "torsocks": ({"-a", "-u", "-p", "-P"}, 0),
}
_ELEVATORS = {"sudo", "doas"}

_ENV_ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]{0,39}$")
_RESERVED = {"if", "then", "else", "elif", "do", "while", "until", "!", "{", "}", "time"}
_SEPARATORS = {";", "&&", "||", "|", "|&", "&", ";;", "(", ")", "$"}
_REDIRECT_RE = re.compile(r"^[0-9]*[<>][<>&|]*$|^&>>?$")
_PUNCT_ONLY = re.compile(r"^[();<>|&$]+$")
_SHELLS = {"sh", "bash", "zsh", "dash", "ksh", "python", "python3", "perl", "ruby"}
_FETCHERS = {"curl", "wget"}
_DANGEROUS_TARGETS = {"/", "/*", "~", "~/", "~/*", "$HOME", "$HOME/*", "/home", "/etc", "/boot", "/usr", "/var"}

_NMAP_FLAGS = {"-A": "aggressive", "-p-": "all-ports", "-sU": "udp", "-sC": "scripts", "--script": "scripts"}
_GIT_SUBCOMMANDS = {"push", "pull", "commit", "clone"}
_GIT_VALUE_OPTS = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}


@dataclass(frozen=True)
class Event:
    command: Optional[str]      # canonical allow-listed name, else None
    category: str               # phrase-bank key ("generic" if unknown)
    tags: Tuple[str, ...] = ()  # constants from this module only
    via_sudo: bool = False


def _canonical(token: str) -> Optional[str]:
    name = os.path.basename(token).lower()
    if not _NAME_RE.match(name):
        return None
    return name


def _category_of(name: str) -> str:
    if name in COMMANDS:
        return COMMANDS[name]
    if re.match(r"^python[0-9.]*$|^pypy[0-9]*$", name):
        return "python"
    if re.match(r"^pip[0-9.]*$", name):
        return "pkg"
    if name.startswith("impacket-"):
        return "security"
    return "generic"


def _tokenize(line: str) -> List[str]:
    line = line.split("\n", 1)[0][:MAX_LINE]
    try:
        lex = shlex.shlex(line, posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        tokens = []
        for tok in lex:
            tokens.append(tok)
            if len(tokens) >= MAX_TOKENS:
                break
        return tokens
    except ValueError:
        return line.split()[:MAX_TOKENS]


def _split_segments(tokens: List[str]) -> List[Tuple[str, List[str]]]:
    """Split on control operators; drop redirection targets."""
    segments: List[Tuple[str, List[str]]] = []
    current: List[str] = []
    op = ""
    skip_next = False
    for tok in tokens:
        if skip_next:
            skip_next = False
            continue
        if _REDIRECT_RE.match(tok):
            skip_next = True
            continue
        if tok in _SEPARATORS or _PUNCT_ONLY.match(tok):
            if current:
                segments.append((op, current))
            current, op = [], tok
            continue
        current.append(tok)
    if current:
        segments.append((op, current))
    return segments


def _peel(tokens: List[str]):
    """Skip env assignments, reserved words and wrappers.

    Returns (remaining_tokens, wrappers_seen, wrapper_flags_seen).
    """
    i, wrappers, flags = 0, [], set()
    while i < len(tokens):
        tok = tokens[i]
        if _ENV_ASSIGN.match(tok) or tok in _RESERVED:
            i += 1
            continue
        name = _canonical(tok)
        spec = _WRAPPERS.get(name) if name else None
        if spec is None:
            break
        wrappers.append(name)
        i += 1
        value_opts, positional = spec
        while i < len(tokens) and tokens[i].startswith("-") and tokens[i] != "--":
            opt = tokens[i]
            flags.add(opt)
            i += 1
            if opt in value_opts and i < len(tokens):
                i += 1
        if i < len(tokens) and tokens[i] == "--":
            i += 1
        i += positional
    return tokens[i:], wrappers, flags


def _flag_names(args: List[str]) -> List[str]:
    """Option names only (value after '=' dropped)."""
    return [a.split("=", 1)[0] for a in args if a.startswith("-") and len(a) > 1]


def _tags_for(name: str, category: str, args: List[str]) -> List[str]:
    tags: List[str] = []
    flags = _flag_names(args)
    if category == "nmap":
        tags += [_NMAP_FLAGS[f] for f in flags if f in _NMAP_FLAGS]
    elif category == "git":
        i = 0
        while i < len(args):
            a = args[i]
            if a in _GIT_VALUE_OPTS:
                i += 2
                continue
            if a.startswith("-"):
                i += 1
                continue
            if a in _GIT_SUBCOMMANDS:
                tags.append(a)
                if a == "push" and any(f in ("--force", "-f", "--force-with-lease") for f in flags):
                    tags.append("force")
            break
    elif category == "rm":
        r = f = False
        for a in args:
            if a.startswith("--"):
                r |= a == "--recursive"
                f |= a == "--force"
                if a == "--no-preserve-root":
                    tags.append("rootwipe")
            elif a.startswith("-") and len(a) > 1:
                letters = set(a[1:])
                r |= bool(letters & {"r", "R"})
                f |= "f" in letters
        if r and f:
            tags.append("recursive-force")
        if r and any(a in _DANGEROUS_TARGETS for a in args):
            tags.append("rootwipe")
    return tags


def _priority(category: str, tags: List[str]) -> int:
    if "rootwipe" in tags:
        return 4
    if category in SECURITY_CATEGORIES:
        return 3
    if category in ("rm", "sudo"):
        return 2
    return 0 if category == "generic" else 1


def classify(line: str) -> Optional[Event]:
    """Classify one command line. Never raises."""
    try:
        return _classify(line)
    except Exception:
        return None


def _classify(line: str) -> Optional[Event]:
    segments = _split_segments(_tokenize(line))
    candidates = []  # (priority, -index, Event)
    cmd_names: List[str] = []
    ops: List[str] = []
    for index, (op, tokens) in enumerate(segments):
        rest, wrappers, wflags = _peel(tokens)
        via_sudo = bool(_ELEVATORS & set(wrappers))
        if not rest:
            if not wrappers:
                cmd_names.append("")
                ops.append(op)
                continue
            tags = ["rootshell"] if wflags & {"-i", "-s"} else []
            event = Event("sudo", "sudo", tuple(tags), via_sudo)
            cmd_names.append("sudo")
            ops.append(op)
            candidates.append((2, -index, event))
            continue
        name = _canonical(rest[0])
        if name is None:
            cmd_names.append("")
            ops.append(op)
            continue
        category = _category_of(name)
        tags = _tags_for(name, category, rest[1:])
        if via_sudo and name in ("su", "bash", "sh", "zsh"):
            tags.append("rootshell")
        known = name in COMMANDS or category != "generic"
        event = Event(name if known else None, category, tuple(dict.fromkeys(tags)), via_sudo)
        cmd_names.append(name)
        ops.append(op)
        candidates.append((_priority(category, tags), -index, event))
    if not candidates:
        return None
    # curl|wget piped into a shell/interpreter
    pipe_to_shell = any(
        ops[i] in ("|", "|&") and cmd_names[i - 1] in _FETCHERS and cmd_names[i] in _SHELLS
        for i in range(1, len(cmd_names))
    )
    best = max(candidates, key=lambda c: (c[0], c[1]))[2]
    if pipe_to_shell:
        net_event = next((e for _, _, e in candidates if e.category == "net"), best)
        best = Event(net_event.command, "net", tuple(dict.fromkeys(net_event.tags + ("pipe-to-shell",))), best.via_sudo)
    return best

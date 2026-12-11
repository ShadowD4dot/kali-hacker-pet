"""English phrase bank (same keys as es.py)."""

PHRASES = {
    "storage": [
        'A percentage tells half the story. Which volume are you looking at?',
        'Disks have a seating capacity too.',
    ],
    "process": [
        'The list changes while you read it.',
        'A system snapshot lasts until the next process arrives.',
    ],
    "archive": [
        'Before sealing the parcel, check what is inside.',
        'Compressing an entire Monday would be my favourite feature.',
    ],
    "services": [
        'The system clock and the report should tell the same story.',
        'Every service has its shift and its journal.',
    ],
    "search": [
        'An absolute path saves a lot of guessing.',
        'Between two matches, the parent directory can break the tie.',
    ],
    "build": [
        'The first diagnostic often saves more time than the last.',
        'Even binaries started out as text.',
    ],
    "nmap": [
        "Nmap: look but don't touch... until the IDS disagrees.",
        "That scan will leave more logs than a college party.",
        "Scope signed and rules of engagement handy? Great. If not, close the terminal with dignity.",
        "Open ports are unlocked doors: tempting, but not yours.",
    ],
    "nmap:aggressive": ["-A: the 'while we're at it' scan. Loud but thorough.", "Aggressive scan. Subtle as a brick."],
    "nmap:all-ports": ["-p-: 65535 ports. Patience, hero.", "Every port. Except the filtered ones, obviously."],
    "nmap:udp": ["UDP: slow, thankless, sometimes the only way in.", "UDP scan. Bring snacks."],
    "nmap:scripts": ["NSE scripts: extra power, extra responsibility.", "Read what those scripts do. Some are very loud."],
    "ls": [
        "ls: the sysadmin's window-gazing.",
        "Listing files: the thrill never ends.",
        "Tip: `ls -la` shows what `ls` hides. Like good secrets.",
        "Lots of files, little organization. Classic.",
    ],
    "cd": [
        "Directory change. Epic quest, level 1.",
        "cd: the only trip that needs no passport.",
        "New zone unlocked. +1 exploration.",
        "Lost? `cd -` takes you back.",
    ],
    "pwd": [
        "Lost? Normal. At least now you know where.",
        "pwd: compass for those who don't trust their prompt.",
        "You are here. Red dot on the filesystem map.",
        "Location confirmed. Mission: no `rm -rf` from here.",
    ],
    "whoami": [
        "Identity crisis? I have days like that too.",
        "whoami: the shell's most philosophical question.",
        "If it says 'root', you have power. You know the rest.",
        "It's you. What a relief, I thought I'd been hacked.",
    ],
    "sudo": [
        "With great power comes great avoided `Permission denied`.",
        "sudo: because 'please' doesn't work on the kernel.",
        "Remember: sudo is not a personality.",
        "Do you really need root, or do you just want it?",
    ],
    "sudo:rootshell": ["Root shell: comfy until the first typo.", "sudo -i: laziness with privileges. Respect."],
    "git": [
        "Git: a time machine that sometimes leaves you in detached HEAD.",
        "Commit messages like 'fix'. Nobody will notice. I will.",
        "Never commit secrets. Not `.env`. Not tokens. Not your dignity.",
        "Version control like a pro. Or faking it really well.",
    ],
    "git:push": ["Push: tests passed? Checked for secrets?", "Off to the remote. May CI be merciful."],
    "git:force": ["push --force: driving without a seatbelt.", "Rewriting history. Your team will notice."],
    "git:clone": ["Cloning. Read the code before running anything from it.", "New repo: 3% useful code, 97% promising README."],
    "git:commit": ["Commit done. May the message explain why, not what.", "Another save point in the dev RPG."],
    "python": [
        "Python: 10 lines for what bash does in 200, worse.",
        "Importing `os` and crossing fingers.",
        "Venv active? Future you says thanks.",
        "Wrong indentation in 3... 2... 1...",
    ],
    "ping": [
        "Ping: the network's 'anybody home?'.",
        "ICMP blocked by some paranoid firewall, surely.",
        "If it doesn't answer, it's down or smarter than you.",
        "64 bytes of pure hope.",
    ],
    "ssh": [
        "SSH: opening remote doors with encryption. Elegant.",
        "Public keys > passwords. Not an opinion.",
        "Verify host fingerprints. Everyone says they do.",
        "Tip: `ssh -J` to hop bastions like a ninja.",
    ],
    "clear": [
        "Screen cleared. History remembers, but it looks nice.",
        "Ctrl+L exists and saves 4 keystrokes.",
        "Clean slate... visually.",
        "Clean screen, clean mind? So optimistic.",
    ],
    "rm": [
        "rm: no trash can, only faith.",
        "Deleting... did you back up? Of course not.",
        "Tip: `ls` first, `rm` after. Always.",
        "File deleted. It left without saying goodbye.",
    ],
    "rm:recursive-force": ["`rm -rf` engaged. Breathe and re-read the path.", "No safety net mode. The red button we all press once."],
    "rm:rootwipe": ["STOP! That targets a critical path. Hope it was a test.", "If that works, you just deleted your system. I'm a witness."],
    "reading": [
        "Reading files like a good analyst: paranoid.",
        "cat: Swiss army knife of editor avoiders.",
        "grep: if you can't find it, it doesn't exist (or your regex is wrong).",
        "Tip: `less` > `cat` for long files.",
    ],
    "net": [
        "Looking at the network: hobby of the curious and of attackers.",
        "`ip a` > `ifconfig`. Yes, I know you still use ifconfig.",
        "curl: opening a browser is for beginners.",
        "DNS: it's always DNS.",
    ],
    "net:pipe-to-shell": ["curl | bash: blind trust with extra risk.", "Download and run unread? Brave. Or reckless. Or both."],
    "pkg": [
        "Updating packages: `apt update` and pray.",
        "Kali rolling: every update is an adventure.",
        "Dependencies: the attack surface you install yourself.",
        "`apt full-upgrade` and a coffee. In that order.",
    ],
    "editor": [
        "Editor open. Exiting vim: god-tier quest.",
        "nano: simple, no drama. Respect.",
        "Save before closing. I say it because I care.",
        "Pro tip: `:wq` or cry.",
    ],
    "recon": [
        "Recon: 80% of hacking is knowing where to look.",
        "Enumerate, enumerate, enumerate. The eternal mantra.",
        "OSINT: when Google is your best exploit.",
        "Document every finding. Report-you will thank you.",
    ],
    "exploit": [
        "Metasploit: the golden hammer. Don't make it your only nail.",
        "Loading exploits... remember scope and authorization.",
        "An exploit without authorization is a crime with good documentation.",
        "Payload ready. And the report? Always the report.",
    ],
    "bruteforce": [
        "Brute force: zero elegance, surprising efficiency.",
        "Your favorite wordlist is rockyou. Mine too.",
        "Hashcat and your GPU: a serious relationship.",
        "If the password is 'password123', it's not a challenge: it's a confession.",
    ],
    "web": [
        "Web auditing: did you try a single quote?",
        "Directory fuzzing: hunting `/admin` since 1999.",
        "Confirm the scope: that's not your server.",
        "A forgotten `/backup.zip`: the gift that keeps giving.",
    ],
    "wireless": [
        "Monitor mode ON. Only your own networks or with permission, please.",
        "Wi-Fi pentesting: 90% waiting for a handshake, 10% luck.",
        "Deauth without permission is rude and also illegal.",
        "Handshake captured? Now pray to the GPU.",
    ],
    "sniff": [
        "Sniffing: listening to others' conversations... with permission.",
        "Wireshark: 100,000 packets and none says 'password'. Or one does.",
        "tcpdump: the network's stethoscope.",
        "Right filter = 1 packet. Wrong filter = 1 million. Welcome.",
    ],
    "shell": [
        "Netcat: the network's Swiss army knife. And of reverse shells.",
        "Listening on a port. Your own listener, I hope.",
        "Shell ready. Now the hard part: the report.",
        "Stabilize the shell (pty, `stty raw -echo`). You know the ritual.",
    ],
    "security": [
        "Security tool detected. Ethical, right?",
        "Pentester mode on. Coffee: critical level.",
        "Another tool from the arsenal. Keep the scope in check.",
        "Kali: 600 tools and you use 5. Like everyone.",
    ],
    "notfound": [
        "Command not found. Typo, not installed, or hallucination?",
        "127: the shell doesn't know that command. Neither do I.",
        "Try `apt search`: maybe it's named differently.",
        "Check PATH and spelling. In that order or the reverse.",
    ],
    "denied": ["Exists but won't run. A `chmod +x` classic.", "126: permission denied. `sudo`... or rethink life?"],
    "interrupt": ["Ctrl+C: every hero's emergency exit.", "Interrupted. Surely you had already won... or not."],
    "fail": [
        "Exited with an error. The exit code is a hint, not an insult.",
        "Failed. Breathe and read the error message: it usually says it all.",
        "Non-zero exit. I don't judge, but a little.",
        "Try `man` before the forum.",
    ],
    "generic": [
        "Uncatalogued command. I trust you.",
        "Don't know that one, but I like it.",
        "Done. Next.",
        "The terminal won't hack itself.",
    ],
    "root": [
        "You're root. What could go wrong?",
        "As root, every typo is an incident. Your call.",
        "Total privileges. Total responsibility. Total caffeine.",
        "Root: now you can break EVERYTHING, not just your stuff.",
    ],
}

QUESTS = [
    "Quest of the day: find a critical finding without breaking production.",
    "Quest: document while you work (yes, really).",
    "Side quest: update Kali without breaking the environment.",
    "Quest: apply least privilege.",
    "Quest: write a report someone will actually read.",
    "Quest: validate the scope BEFORE scanning.",
]

GREETINGS = {"morning": "Good morning", "afternoon": "Good afternoon", "night": "Good evening"}

ROOT_WARNING = "WARNING: root session. Even typos have superpowers."
HINT = "Type `hackerbot help` for commands."

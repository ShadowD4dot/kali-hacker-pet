#!/usr/bin/env bash
# HACKER-BOT installer. No root needed. Safe to re-run (idempotent).
#
#   ./install.sh [--shell zsh|bash|all] [--no-rc] [--allow-root]
#
# What it does:
#   1. copies the program to  ~/.local/share/hackerbot
#   2. creates               ~/.config/hackerbot/config.json (if missing)
#   3. backs up your rc file(s), then adds ONE clearly marked block:
#        # >>> hackerbot >>>  ...  # <<< hackerbot <<<
set -Eeuo pipefail
umask 077

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INSTALL_DIR="${HACKERBOT_HOME:-$HOME/.local/share/hackerbot}"
CONF_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/hackerbot"
BEGIN="# >>> hackerbot >>>"
END="# <<< hackerbot <<<"
SHELLS="auto"; EDIT_RC=1; ALLOW_ROOT=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --shell) SHELLS="${2:-}"; shift 2 ;;
    --no-rc) EDIT_RC=0; shift ;;
    --allow-root) ALLOW_ROOT=1; shift ;;
    -h|--help) sed -n '2,12p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
done

die() { echo "ERROR: $*" >&2; exit 1; }
[[ $EUID -ne 0 || $ALLOW_ROOT -eq 1 ]] || die "run as your normal user (use --allow-root to install for root on purpose)"
command -v python3 >/dev/null || die "python3 not found (sudo apt install python3)"
python3 -c 'import sys; sys.exit(sys.version_info < (3, 8))' || die "Python >= 3.8 required"
[[ -f $SRC/hackerbot_cli.py && -d $SRC/hackerbot && -d $SRC/shell ]] || die "run install.sh from the project directory"
[[ -n $INSTALL_DIR && $INSTALL_DIR == "$HOME"/* ]] || die "install dir must live under \$HOME (got '$INSTALL_DIR')"

has_block() { grep -qxF "$BEGIN" "$1" && grep -qxF "$END" "$1"; }

strip_block() {  # remove our block from $1, refusing to touch a half-written one
  local rc="$1" tmp
  [[ -f $rc ]] || return 0
  if grep -qxF "$BEGIN" "$rc" || grep -qxF "$END" "$rc"; then
    has_block "$rc" || die "$rc has only one hackerbot marker; fix it by hand first"
    tmp="$(mktemp)"
    awk -v b="$BEGIN" -v e="$END" '$0==b{s=1;next} $0==e{s=0;next} !s' "$rc" > "$tmp"
    cat "$tmp" > "$rc"; rm -f "$tmp"   # cat > keeps permissions and symlinks
  fi
}

patch_rc() {  # $1 = rc file, $2 = shell name
  local rc="$1" kind="$2" stamp
  [[ -e $rc ]] || : > "$rc"
  stamp="$(date +%Y%m%d-%H%M%S)"
  [[ -e $rc.hackerbot-original ]] || cp -p "$rc" "$rc.hackerbot-original"   # first-ever pristine copy
  cp -p "$rc" "$rc.hackerbot-backup-$stamp"
  strip_block "$rc"
  [[ -s $rc && -n "$(tail -c1 "$rc")" ]] && echo >> "$rc"   # ensure trailing newline
  {
    echo "$BEGIN"
    echo "# Managed by HACKER-BOT. Remove with ./uninstall.sh or delete this block."
    echo "HACKERBOT_HOME=\"$INSTALL_DIR\""
    echo "[ -r \"\$HACKERBOT_HOME/shell/hackerbot.$kind\" ] && . \"\$HACKERBOT_HOME/shell/hackerbot.$kind\""
    echo "$END"
  } >> "$rc"
  echo "  patched $rc  (backup: $rc.hackerbot-backup-$stamp)"
}

echo "==> Installing files to $INSTALL_DIR"
mkdir -p "$INSTALL_DIR"
rm -rf "$INSTALL_DIR/hackerbot" "$INSTALL_DIR/shell" "$INSTALL_DIR/hackerbot_cli.py"
cp -R "$SRC/hackerbot" "$SRC/shell" "$INSTALL_DIR/"
cp "$SRC/hackerbot_cli.py" "$INSTALL_DIR/"
find "$INSTALL_DIR" -name '__pycache__' -prune -exec rm -rf {} + 2>/dev/null || true
chmod -R go-rwx "$INSTALL_DIR"

echo "==> Creating config in $CONF_DIR"
mkdir -p "$CONF_DIR"
python3 -S -E -s "$INSTALL_DIR/hackerbot_cli.py" config init

targets=()
case "$SHELLS" in
  zsh) targets=(zsh) ;;
  bash) targets=(bash) ;;
  all) targets=(zsh bash) ;;
  auto)
    [[ -f $HOME/.zshrc ]] && targets+=(zsh)
    [[ -f $HOME/.bashrc ]] && targets+=(bash)
    if [[ ${#targets[@]} -eq 0 ]]; then targets=("$(basename "${SHELL:-bash}")"); fi ;;
  *) die "--shell must be zsh, bash or all" ;;
esac

if [[ $EDIT_RC -eq 1 ]]; then
  echo "==> Updating shell startup files"
  for k in "${targets[@]}"; do
    case "$k" in
      zsh) patch_rc "$HOME/.zshrc" zsh ;;
      bash) patch_rc "$HOME/.bashrc" bash ;;
      *) echo "  skipping unsupported shell '$k'" ;;
    esac
  done
else
  echo "==> --no-rc: add this to your rc file yourself:"
  echo "    HACKERBOT_HOME=\"$INSTALL_DIR\""
  echo "    . \"\$HACKERBOT_HOME/shell/hackerbot.zsh\"   # or hackerbot.bash"
fi

cat <<MSG

Done. Open a NEW terminal (or run: exec \$SHELL) to meet HACKER-BOT.
  hackerbot help      all commands        hackerbot off   disable
Restore your shell config:  see README "Restaurar" or run ./uninstall.sh
MSG

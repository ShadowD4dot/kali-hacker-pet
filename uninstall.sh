#!/usr/bin/env bash
# HACKER-BOT uninstaller.
#   ./uninstall.sh [--purge] [--allow-root]
# Removes the marked block from ~/.zshrc and ~/.bashrc and deletes the program.
# Your settings (~/.config/hackerbot) and cache are kept unless you pass --purge.
# Backups made by install.sh (*.hackerbot-backup-*, *.hackerbot-original) are never deleted.
set -Eeuo pipefail

INSTALL_DIR="${HACKERBOT_HOME:-$HOME/.local/share/hackerbot}"
CONF_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/hackerbot"
CACHE_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/hackerbot"
BEGIN="# >>> hackerbot >>>"
END="# <<< hackerbot <<<"
PURGE=0; ALLOW_ROOT=0
for a in "$@"; do
  case "$a" in --purge) PURGE=1 ;; --allow-root) ALLOW_ROOT=1 ;; -h|--help) sed -n '2,5p' "$0"; exit 0 ;; *) echo "Unknown option: $a" >&2; exit 2 ;; esac
done
die() { echo "ERROR: $*" >&2; exit 1; }
[[ $EUID -ne 0 || $ALLOW_ROOT -eq 1 ]] || die "run as the user that installed it (or pass --allow-root)"
[[ -n $INSTALL_DIR && $INSTALL_DIR == "$HOME"/* ]] || die "refusing to remove '$INSTALL_DIR' (must be under \$HOME)"

for rc in "$HOME/.zshrc" "$HOME/.bashrc"; do
  [[ -f $rc ]] || continue
  if grep -qxF "$BEGIN" "$rc" && grep -qxF "$END" "$rc"; then
    tmp="$(mktemp)"
    awk -v b="$BEGIN" -v e="$END" '$0==b{s=1;next} $0==e{s=0;next} !s' "$rc" > "$tmp"
    cat "$tmp" > "$rc"; rm -f "$tmp"
    echo "cleaned $rc"
  elif grep -qxF "$BEGIN" "$rc" || grep -qxF "$END" "$rc"; then
    echo "WARNING: $rc has a single hackerbot marker; remove the lines by hand." >&2
  fi
done

rm -rf "$INSTALL_DIR/hackerbot" "$INSTALL_DIR/shell" "$INSTALL_DIR/hackerbot_cli.py"
rmdir "$INSTALL_DIR" 2>/dev/null || true
echo "removed program files from $INSTALL_DIR"
if [[ $PURGE -eq 1 ]]; then
  rm -rf "$CONF_DIR" "$CACHE_DIR"
  echo "purged $CONF_DIR and $CACHE_DIR"
else
  echo "kept settings in $CONF_DIR (use --purge to delete)"
fi
ls "$HOME"/.zshrc.hackerbot-* "$HOME"/.bashrc.hackerbot-* 2>/dev/null | sed 's/^/backup: /' || true
echo "Open a new terminal. To fully restore an rc file: cp <backup> ~/.zshrc"

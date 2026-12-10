# HACKER-BOT integration for Zsh (Kali's default shell). Sourced from ~/.zshrc.
#
# Design rules: same as the Bash version. preexec only remembers the typed line
# in memory; precmd (runs before the next prompt) asks Python for a comment.
# The line is piped through stdin, never argv. Exit status is saved/restored.

[[ -o interactive && -t 1 ]] || return 0
[[ -n ${HACKERBOT_LOADED-} ]] && return 0

HACKERBOT_HOME="${HACKERBOT_HOME:-$HOME/.local/share/hackerbot}"
_HACKERBOT_CONF="${XDG_CONFIG_HOME:-$HOME/.config}/hackerbot"
_HACKERBOT_PY=/usr/bin/python3
[[ -x $_HACKERBOT_PY ]] || _HACKERBOT_PY="$(command -v python3 2>/dev/null)"
[[ -x $_HACKERBOT_PY && -r $HACKERBOT_HOME/hackerbot_cli.py ]] || return 0
typeset -g HACKERBOT_LOADED=1   # not exported
typeset -g _HACKERBOT_PENDING='' _HACKERBOT_INIT=''

hackerbot() { HACKERBOT_LOADED=1 command "$_HACKERBOT_PY" -S -E -s "$HACKERBOT_HOME/hackerbot_cli.py" "$@"; }

# Redraw at the point of the clear, even when history ignores repeated commands.
if (( ! $+functions[clear] )) && ! alias clear >/dev/null 2>&1; then
    function clear {
        command clear "$@" || return $?
        if [[ $# == 0 && -t 1 && -z ${HACKERBOT_DISABLE-} && ! -e $_HACKERBOT_CONF/disabled ]]; then
            command "$_HACKERBOT_PY" -S -E -s "$HACKERBOT_HOME/hackerbot_cli.py" banner --redraw 2>/dev/null
        fi
        return 0
    }
fi


_hackerbot_preexec() {
    _HACKERBOT_PENDING="${1[1,512]}"             # typed line, kept in memory only
}

_hackerbot_precmd() {
    local ec=$?                                  # first statement: last command status
    local line=$_HACKERBOT_PENDING
    _HACKERBOT_PENDING=''
    if [[ -z $_HACKERBOT_INIT ]]; then
        _HACKERBOT_INIT=1
        [[ -z ${HACKERBOT_DISABLE-} && ! -e $_HACKERBOT_CONF/disabled ]] &&
            command "$_HACKERBOT_PY" -S -E -s "$HACKERBOT_HOME/hackerbot_cli.py" banner --startup 2>/dev/null
        return $ec
    fi
    [[ -n ${HACKERBOT_DISABLE-} || -e $_HACKERBOT_CONF/disabled || -z $line ]] && return $ec

    # Another precmd (e.g. Kali's own `precmd()`) may have run first and
    # clobbered $?. In that case only trust the unmistakable codes.
    local -a extra=()
    if (( $+functions[precmd] )) && (( ec != 126 && ec != 127 && ec != 130 )); then
        extra=(--status-unreliable)
    fi
    print -r -- "$line" |
        command "$_HACKERBOT_PY" -S -E -s "$HACKERBOT_HOME/hackerbot_cli.py" react --status "$ec" "${extra[@]}" 2>/dev/null
    return $ec
}

autoload -Uz add-zsh-hook
add-zsh-hook preexec _hackerbot_preexec
add-zsh-hook precmd _hackerbot_precmd

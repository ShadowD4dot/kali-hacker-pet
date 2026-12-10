# HACKER-BOT integration for Bash. Sourced from ~/.bashrc (see install.sh).
#
# Design rules:
#   * interactive shells attached to a terminal only
#   * runs AFTER each command via PROMPT_COMMAND; never wraps/alters commands
#   * saves and restores $? so exit codes are untouched
#   * the command line goes to Python through a pipe (stdin), never argv
#   * every failure is swallowed; the prompt must always come back

case $- in *i*) ;; *) return 0 2>/dev/null ;; esac
[[ -t 1 ]] || return 0 2>/dev/null
[[ -n ${HACKERBOT_LOADED-} ]] && return 0 2>/dev/null

HACKERBOT_HOME="${HACKERBOT_HOME:-$HOME/.local/share/hackerbot}"
_HACKERBOT_CONF="${XDG_CONFIG_HOME:-$HOME/.config}/hackerbot"
_HACKERBOT_PY=/usr/bin/python3
[[ -x $_HACKERBOT_PY ]] || _HACKERBOT_PY="$(command -v python3 2>/dev/null)"
[[ -x $_HACKERBOT_PY && -r $HACKERBOT_HOME/hackerbot_cli.py ]] || return 0 2>/dev/null
HACKERBOT_LOADED=1   # not exported: child shells load their own copy

# User-facing control command.
hackerbot() { HACKERBOT_LOADED=1 command "$_HACKERBOT_PY" -S -E -s "$HACKERBOT_HOME/hackerbot_cli.py" "$@"; }

# Redraw at the point of the clear, even when history ignores repeated commands.
if ! declare -F clear >/dev/null && ! alias clear >/dev/null 2>&1; then
    function clear {
        command clear "$@" || return $?
        if [[ $# == 0 && -t 1 && -z ${HACKERBOT_DISABLE-} && ! -e $_HACKERBOT_CONF/disabled ]]; then
            command "$_HACKERBOT_PY" -S -E -s "$HACKERBOT_HOME/hackerbot_cli.py" banner --redraw 2>/dev/null
        fi
        return 0
    }
fi


_hackerbot_hook() {
    local ec=$?                                  # MUST stay the first statement
    if [[ -z ${_HACKERBOT_INIT-} ]]; then        # first prompt of this shell
        _HACKERBOT_INIT=1
        _HACKERBOT_LAST_NUM=$HISTCMD             # ignore history inherited from older sessions
        [[ -z ${HACKERBOT_DISABLE-} && ! -e $_HACKERBOT_CONF/disabled ]] &&
            command "$_HACKERBOT_PY" -S -E -s "$HACKERBOT_HOME/hackerbot_cli.py" banner --startup 2>/dev/null
        return $ec
    fi
    [[ -n ${HACKERBOT_DISABLE-} || -e $_HACKERBOT_CONF/disabled ]] && return $ec
    [[ $HISTCMD == "${_HACKERBOT_LAST_NUM-}" ]] && return $ec   # empty Enter / ignored by HISTCONTROL
    _HACKERBOT_LAST_NUM=$HISTCMD

    local line
    line=$(HISTTIMEFORMAT= builtin history 1 2>/dev/null)
    [[ $line =~ ^[[:space:]]*[0-9]+[[:space:]]+(.*)$ ]] && line=${BASH_REMATCH[1]} || return $ec
    printf '%s\n' "$line" |
        command "$_HACKERBOT_PY" -S -E -s "$HACKERBOT_HOME/hackerbot_cli.py" react --status "$ec" 2>/dev/null
    return $ec                                   # restore the original exit status
}

# Prepend (so $? is still the user's command status) and avoid double registration.
if [[ "${PROMPT_COMMAND[*]-}" != *_hackerbot_hook* ]]; then
    if [[ ${PROMPT_COMMAND@a} == *a* ]]; then
        PROMPT_COMMAND=(_hackerbot_hook "${PROMPT_COMMAND[@]}")
    else
        PROMPT_COMMAND="_hackerbot_hook${PROMPT_COMMAND:+;$PROMPT_COMMAND}"
    fi
fi

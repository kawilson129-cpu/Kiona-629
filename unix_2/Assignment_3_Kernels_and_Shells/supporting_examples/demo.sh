#!/usr/bin/env bash
set -eu
PS4='$ '
set -x
uname -srm
sed -n 's/^PRETTY_NAME=//p' /etc/os-release
getent passwd "$(id -u)" | cut -d: -f7
printf 'Inherited SHELL=%s\n' "${SHELL-(unset)}"
printf 'Starting process: '
ps -p "$$" -o comm=
command -v dash
dash <<'DASH'
set -eu
PS4='$ '
set -x
printf 'Child process: '
ps -p "$$" -o comm=
printf 'Inherited SHELL in child=%s\n' "${SHELL-(unset)}"
test "$(ps -p "$$" -o comm=)" = dash
exit
DASH
printf 'Returned process: '
ps -p "$$" -o comm=
test "$(ps -p "$$" -o comm=)" = bash
printf '%s\n' 'PASS: Bash launched Dash and resumed after Dash exited.'

#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.."
PS4='$ '
set -x
TERM=dumb INPUTRC=/dev/null HISTFILE=/dev/null \
    script -qec 'stty cols 160; exec bash --noprofile --norc -i' /dev/null \
    < Assignment_4_Environment/supporting_examples/session.txt
if alias sds-note 2>/dev/null; then
    exit 1
fi
printf '%s\n' 'PASS: The alias did not carry back to the parent shell.'

#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
work=$(mktemp -d ./practice.XXXXXXXX)
cd -- "$work"
PS4='$ '
set -x
mkdir review
cp ../../../../unix_1/Assignment_01_Commands/project-note.txt review/project-copy.txt
cmp ../../../../unix_1/Assignment_01_Commands/project-note.txt review/project-copy.txt
TERM=vt100 script -qec 'LESSSECURE=1 LESS= less -FX review/project-copy.txt' /dev/null </dev/null
mv review/project-copy.txt review/checkout-note.txt
test ! -e review/project-copy.txt
cmp ../../../../unix_1/Assignment_01_Commands/project-note.txt review/checkout-note.txt
rm -- review/checkout-note.txt
test ! -e review/checkout-note.txt
rmdir -- review
cd ..
rmdir -- "$work"
printf '%s\n' 'PASS: Directory creation, copy, pager exit, rename and removal verified.'

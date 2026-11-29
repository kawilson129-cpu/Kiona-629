#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.."
PS4='$ '
set -x
wc -l ../docs/stay-data-stay.md ../unix_1/Assignment_01_Commands/project-note.txt
head -n 5 ../docs/stay-data-stay.md
test "$(head -n 5 ../docs/stay-data-stay.md | wc -l)" -eq 5
printf '%s\n' 'PASS: Both operands were counted and head returned five lines.'

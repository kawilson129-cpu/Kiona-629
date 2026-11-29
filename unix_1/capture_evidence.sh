#!/usr/bin/env bash
# Run from unix_1 using Bash. All generated files stay in this course folder.
set -eu
export LC_ALL=C
PS4='$ '

capture() (
    cd "$1"
    set -x
    uname -s
    "$2"
) > "$1/terminal_evidence.txt" 2>&1

commands() {
    pwd
    ls
    ls ../stay_data_stay.py
    cat project-note.txt
    touch command-marker.txt
    wc -c command-marker.txt
}

options() {
    ls
    ls -l
    ls -a
}

arguments() {
    ls ..
    ls -l ../stay_data_stay.py
    cat ../Assignment_01_Commands/project-note.txt
}

edit_note() {
    cat before.txt
    cat edit-note.vim
    vim -Nu NONE -i NONE -n -es -S edit-note.vim
    cat after.txt
    diff -u before.txt after.txt || test "$?" -eq 1
    printf '%s\n' 'Stay Data Stay checkout reminder' 'Review where you signed in.' 'Sign out of shared devices before checkout.' | cmp - after.txt
    printf '%s\n' 'PASS: Vim wrote the expected file.'
}

permissions() {
    ls -l permission-demo.sh
    chmod 444 permission-demo.sh
    ls -l permission-demo.sh
    cat permission-demo.sh
    if (printf '\n' >> permission-demo.sh); then
        printf '%s\n' 'Write succeeded at mode 444 on this filesystem.'
    else
        printf '%s\n' 'Write denied at mode 444.'
    fi
    chmod 644 permission-demo.sh
    ls -l permission-demo.sh
    printf '\n# Owner write check\n' >> permission-demo.sh
    tail -n 1 permission-demo.sh
    chmod u+x permission-demo.sh
    ls -l permission-demo.sh
    if ./permission-demo.sh; then
        printf '%s\n' 'PASS: Direct invocation succeeded.'
    else
        printf '%s\n' 'Direct invocation failed. Checking script content through Bash.'
        bash permission-demo.sh
    fi
}

capture Assignment_01_Commands commands
capture Assignment_02_Options options
capture Assignment_03_Arguments arguments
capture Assignment_04_Text_Editors edit_note
capture Assignment_05_Permissions permissions

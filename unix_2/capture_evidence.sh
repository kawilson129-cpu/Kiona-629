#!/usr/bin/env bash
# Run from unix_2 in Ubuntu WSL. Save the terminal stream without CR line endings.
set -euo pipefail
export LC_ALL=C
status=0
for assignment in Assignment_1_Commands Assignment_2_Arguments \
    Assignment_3_Kernels_and_Shells Assignment_4_Environment; do
    {
        printf 'Environment: %s\n' "$(uname -srm)"
        printf '$ bash %s/supporting_examples/demo.sh\n' "$assignment"
        if bash "$assignment/supporting_examples/demo.sh"; then
            printf 'Demonstration exit status: 0\n'
        else
            result=$?
            printf 'Demonstration exit status: %s\n' "$result"
            exit "$result"
        fi
    } 2>&1 | tr -d '\r' > "$assignment/terminal_evidence.txt" || status=1
done
exit "$status"

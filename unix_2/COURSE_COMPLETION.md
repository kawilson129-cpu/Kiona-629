# UNIX 2 · Course completion

All four assignments were executed in **Ubuntu 26.04.1 LTS on WSL2**, using Bash and the Linux kernel on x86-64. Each terminal log records actual commands and output.

| Assignment and rubric requirements | Evidence | Status and result |
| --- | --- | --- |
| [1 · Commands](Assignment_1_Commands/README.md) — `cp`, `mkdir`, `less`, `mv`, `rm` | [Terminal log](Assignment_1_Commands/terminal_evidence.txt) | **Completed.** Verified creation, matching file contents, pager output and exit, rename, and removal of the disposable copy. |
| [2 · Arguments](Assignment_2_Arguments/README.md) — multiple operands and an option with a value | [Terminal log](Assignment_2_Arguments/terminal_evidence.txt) | **Completed.** `wc -l` counted both files and showed a total. `head -n 5` returned five lines. |
| [3 · Kernels and Shells](Assignment_3_Kernels_and_Shells/README.md) — identify OS, kernel, account and active shell, distinguish `$SHELL`, switch and return | [Terminal log](Assignment_3_Kernels_and_Shells/terminal_evidence.txt) | **Completed.** Verified the Ubuntu and kernel details, configured Bash, and Bash → Dash → Bash process sequence. `$SHELL` stayed `/bin/bash` in Dash. |
| [4 · Environment](Assignment_4_Environment/README.md) — define and execute an alias and customize the prompt temporarily | [Terminal log](Assignment_4_Environment/terminal_evidence.txt) | **Completed.** The alias displayed the Stay Data Stay note. The prompt changed to `[Stay Data Stay unix_2]$`, and the alias was absent in the parent shell. |

## Source evidence

- The original [Stay Data Stay submission](stay_data_stay.py) was added in commit `21d098c`. The demonstrations used the [project case study](../docs/stay-data-stay.md) and a [safe note from UNIX 1](../unix_1/Assignment_01_Commands/project-note.txt) in place of displaying the application's source.
- The existing [September 2 screenshot](Screenshot%202026-09-02%20at%202.45.10%E2%80%AFPM.png) and [September 8 screenshot](Screenshot%202026-09-08%20at%2011.26.15%E2%80%AFAM.png) are historical coursework, recorded in commits `46d53ce` and `c301f91`. They supplement the arguments and shell examples. They match the copies in UNIX 1 by SHA-256.

## Reproduction and screenshots

Run `bash ./capture_evidence.sh` from `unix_2` in Ubuntu to regenerate all four transcripts. Each assignment contains its demo script in `supporting_examples/`.

The Ubuntu runs used a headless command session with pseudo-terminals for `less` and interactive Bash. No new terminal-window screenshots were captured. The historical screenshots cover parts of Assignments 2 and 3. If fresh screenshots are required for the reports, each assignment README specifies what to capture in a visible Ubuntu terminal. No manual execution is pending for the supplied command rubric.

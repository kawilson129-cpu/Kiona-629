# Assignment 04 · Text Editors

**Objective and rubric.** Edit a Stay Data Stay checkout reminder with Vim, save a new text file, and preserve before-and-after evidence.

1. `cat before.txt` displayed the two-line starter reminder.
2. `vim -Nu NONE -i NONE -n -es -S edit-note.vim` ran Vim in scripted Ex mode. The options skip user configuration and history, disable swap, and run the saved commands in `edit-note.vim`. This was an actual batch edit without interactive keystrokes.
3. Inside Vim, `edit before.txt` opened the starter. `$append` began adding text after the last line. A line containing only `.` ended text entry. `write! after.txt` saved the edited buffer under the new name and `quit!` closed Vim.
4. `cat after.txt` displayed the result. `diff -u before.txt after.txt` showed one added line, and `cmp` verified the full expected text.

**Conclusion.** Vim created [after.txt](after.txt) with the sign-out reminder and retained [before.txt](before.txt) as the baseline. [Vim commands](edit-note.vim) · [Terminal evidence](terminal_evidence.txt)

# UNIX 1 · Stay Data Stay

These five assignments use Stay Data Stay, a Python privacy project that helps travelers remember where they signed in and sign out before checkout.

| Assignment | Rubric coverage | Verification |
| --- | --- | --- |
| [01 · Commands](Assignment_01_Commands/) | `pwd`, `ls`, `cat`, and `touch` | Verified current directory, listing, text output, and empty marker creation. |
| [02 · Options](Assignment_02_Options/) | Default `ls`, `ls -l`, and `ls -a` | Verified long format and dotfile visibility. |
| [03 · Arguments](Assignment_03_Arguments/) | Directory and filename arguments | Verified all three relative paths. |
| [04 · Text Editors](Assignment_04_Text_Editors/) | Vim edit with before-and-after evidence | Verified the actual batch edit and the full saved output. |
| [05 · Permissions](Assignment_05_Permissions/) | `ls -l`, `chmod`, read, write, and execute | Verified reading, denied and restored writing, and direct execution. Native execute-bit transition remains unverified. |

## Sources

- [Original UNIX 1 submission](stay_data_stay.py). Git history records its addition in commit `21d098c`. The new logs use its filename and listing metadata.
- [Portfolio case study](../docs/stay-data-stay.md). It provides the project context for the new practice notes and reminder script.
- Two existing UNIX 1 screenshots appear in commits `46d53ce` and `c301f91`. Their Git records establish coursework provenance. Specific historical commands or results are unverified.

## Environment and evidence

The new demonstrations ran in Git Bash on Windows (`MINGW64_NT-10.0-26200`). Each `terminal_evidence.txt` contains Bash's command trace and actual output. The [capture script](capture_evidence.sh) ran from the course directory. The logs reflect the initial run, so later directory listings and timestamps can differ. Rerunning also updates the marker timestamp and appends another write-check comment to the practice script.

WSL access was denied in this session. To complete the optional native execute-bit verification, follow the steps in [Assignment 05](Assignment_05_Permissions/README.md).

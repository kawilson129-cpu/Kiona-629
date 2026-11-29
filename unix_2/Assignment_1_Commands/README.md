# Assignment 1 · Commands

**Objective.** Practice creating a directory and reviewing, copying, renaming, and removing a file.

The demonstration uses the short [Stay Data Stay project note](../../unix_1/Assignment_01_Commands/project-note.txt) from UNIX 1. The [demo script](supporting_examples/demo.sh) creates a unique disposable directory under `supporting_examples/`. The commands below run inside that directory.

| Rubric command | Syntax and purpose | Verification |
| --- | --- | --- |
| `mkdir` | `mkdir review` creates the review directory. | The copy into `review/` then succeeds. |
| `cp` | `cp SOURCE review/project-copy.txt` copies the note to a second file. | `cmp` verifies identical bytes. |
| `less` | `less -FX review/project-copy.txt` opens the copy in a pager. `-F` exits if the text fits on one screen, and `-X` keeps the displayed text visible. | A pseudo-terminal captures the displayed note and successful pager exit. In a regular `less FILE` session, press `q` to quit. |
| `mv` | `mv review/project-copy.txt review/checkout-note.txt` renames the copy. | `test` checks the old name is gone, and `cmp` checks the renamed file. |
| `rm` | `rm -- review/checkout-note.txt` removes the disposable copy. `--` ends option parsing. | `test` checks the file is gone. `rmdir` removes the empty practice directories. |

**Conclusion.** The checks cover creation, byte-for-byte copying, pager output, renaming, and removal. Review the [actual output and exit status](terminal_evidence.txt).

**Screenshot target.** In a visible Ubuntu terminal, run `bash Assignment_1_Commands/supporting_examples/demo.sh` from `unix_2` and capture the command trace and final PASS line.

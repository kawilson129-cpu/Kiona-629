# Assignment 05 · Permissions

**Objective and rubric.** View and change permissions on an isolated shell script, then verify reading, writing and direct execution.

In an `ls -l` mode such as `-rwxr-xr-x`, the first character identifies a regular file. The next three sets of characters apply to the **owner**, **group**, and **other users**. For a file, `r` means read, `w` means write, `x` means execute, and `-` means the corresponding bit is absent. Numeric modes add `r=4`, `w=2`, and `x=1` within each set. In symbolic notation, `u+x` means add execute permission for the owner.

| Command | Intended UNIX behavior | Observed in Git Bash on Windows |
| --- | --- | --- |
| `ls -l permission-demo.sh` | View the mode and ownership fields. | Initial display was `-rwxr-xr-x`. |
| `chmod 444 permission-demo.sh` | Give all three classes read permission only. | The display changed to `-r-xr-xr-x`. `cat` succeeded and an append attempt returned `Permission denied`. |
| `chmod 644 permission-demo.sh` | Give the owner read and write, and everyone else read. | The display returned to `-rwxr-xr-x`. Appending the owner write check succeeded and `tail -n 1` confirmed it. |
| `chmod u+x permission-demo.sh` | Add the owner's execute bit. | The reported execute bits stayed the same. `./permission-demo.sh` ran and printed the checkout reminder. |

**Conclusion.** The current shell verified reading, write denial, restored writing, and direct execution. Git Bash's Windows filesystem mapping kept the script's execute bits visible throughout. To verify the execute-bit transition, use a native Linux or macOS filesystem, set the practice script to `644`, check that direct execution fails, then run `chmod u+x permission-demo.sh` and confirm that it succeeds. Separate group and other-user access was outside this single-user demonstration. [Practice script](permission-demo.sh) · [Terminal evidence](terminal_evidence.txt)

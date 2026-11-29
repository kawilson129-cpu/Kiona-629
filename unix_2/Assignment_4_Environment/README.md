# Assignment 4 · Environment

**Objective.** Create and run a Stay Data Stay alias and change the visible Bash prompt for one session.

The alias opens the existing [Stay Data Stay project note](../../unix_1/Assignment_01_Commands/project-note.txt). The [demo script](supporting_examples/demo.sh) starts a fresh interactive Bash in a pseudo-terminal from `unix_2` and feeds it the [session commands](supporting_examples/session.txt).

| Rubric requirement | Command and result |
| --- | --- |
| Check the starting state | Print `PS1` and run `type sds-note`. The fresh shell begins with a simple Bash prompt and no project alias. |
| Create and run the alias | `alias sds-note='cat ../unix_1/Assignment_01_Commands/project-note.txt'` defines the shortcut. `type sds-note` shows its definition and `sds-note` prints the note. Run from `unix_2` so the relative path resolves. |
| Change the prompt | `PS1='[Stay Data Stay \W]\$ '` adds a project label. In Bash, `\W` displays the current directory name and `\$` displays the privilege marker. |
| Verify session scope | The transcript shows commands following the new prompt. `exit` closes the child shell, and the parent checks that the alias is absent. Startup files are skipped and history is directed to `/dev/null`. |

**Conclusion.** The transcript records the working alias and the visible prompt change in the same temporary Bash session. [Terminal evidence](terminal_evidence.txt)

**Screenshot target.** In a visible Ubuntu terminal, run the commands in `session.txt` in a fresh Bash, or run `bash Assignment_4_Environment/supporting_examples/demo.sh` from `unix_2`. Capture the original prompt, alias output, and new prompt in view.

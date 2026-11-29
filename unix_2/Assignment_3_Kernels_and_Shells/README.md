# Assignment 3 · Kernels and Shells

**Objective.** Identify the current OS, kernel, configured account shell and running shell. Launch a second shell and return to the first.

The **kernel** manages processes, memory, and access to devices. A **shell** interprets command lines and starts programs. A Linux distribution such as Ubuntu includes the kernel, shells and other tools. This extends the earlier [UNIX 1 command demonstration](../../unix_1/Assignment_01_Commands/README.md) by identifying the program that interprets commands.

| Rubric requirement | Command and interpretation |
| --- | --- |
| OS and kernel | `uname -srm` reports the kernel name, release and machine architecture. Reading `PRETTY_NAME` from `/etc/os-release` identifies the distribution. |
| Configured default shell | `getent passwd "$(id -u)" \| cut -d: -f7` reads only the configured shell field for the current account. |
| Inherited shell variable | `printf '%s\n' "${SHELL-(unset)}"` reports the value of `$SHELL`, which a child process can inherit. |
| Running shell | `ps -p "$$" -o comm=` asks the process table which program is running at the current shell PID. |
| Switch and return | Bash launches `dash` with commands supplied through a here-document. The child reports its process name and inherited variable, then `exit` returns control to Bash. A final process check verifies the return. |

**Conclusion.** Ubuntu 26.04.1 LTS reported the Linux WSL2 kernel on x86-64. The account shell and inherited `$SHELL` were both `/bin/bash`. The running process changed from `bash` to `dash` and back. Inside Dash, `$SHELL` still displayed `/bin/bash`. [Terminal evidence](terminal_evidence.txt) · [Demo script](supporting_examples/demo.sh)

**Historical evidence.** The September 8 terminal title shows a separate Zsh session. [Coursework screenshot](../Screenshot%202026-09-08%20at%2011.26.15%E2%80%AFAM.png)

**Screenshot target.** Run `bash Assignment_3_Kernels_and_Shells/supporting_examples/demo.sh` from `unix_2` and capture the Ubuntu/kernel identification and Bash → Dash → Bash output.

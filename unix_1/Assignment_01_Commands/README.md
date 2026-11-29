# Assignment 01 · Commands

**Objective and rubric.** Use `pwd`, `ls`, `cat`, and `touch` to find, read, and create files from a UNIX-compatible shell.

The existing Stay Data Stay Python submission sits one directory above this assignment. The new `project-note.txt` describes its purpose and provides safe text to display.

| Command | What it does | Observed result |
| --- | --- | --- |
| `pwd` | Prints the current working directory. | The path ended in `unix_1/Assignment_01_Commands`. |
| `ls` | Lists visible entries in the current directory. | It showed the note and the log being recorded. |
| `ls ../stay_data_stay.py` | Lists a named file in the parent directory. | It showed the existing project path. |
| `cat project-note.txt` | Prints the contents of a text file. | It printed the Stay Data Stay summary. |
| `touch command-marker.txt` | Creates an empty file if it is missing. For an existing file, it updates timestamps. | The marker was absent from the initial listing. `wc -c command-marker.txt` then reported zero bytes. |

**Conclusion.** Git Bash located the existing submission, displayed the practice note, and created the empty marker. [Terminal evidence](terminal_evidence.txt)

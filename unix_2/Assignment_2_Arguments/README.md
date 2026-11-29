# Assignment 2 · Arguments

**Objective.** Pass multiple file operands to one command and pass a value to an option.

Both examples run from `unix_2` and use existing Stay Data Stay material, the [portfolio case study](../../docs/stay-data-stay.md) and the [UNIX 1 practice note](../../unix_1/Assignment_01_Commands/project-note.txt).

| Example | Command | Option | Option argument | File operands |
| --- | --- | --- | --- | --- |
| `wc -l ../docs/stay-data-stay.md ../unix_1/Assignment_01_Commands/project-note.txt` | `wc` | `-l` counts lines | None | Two paths, with a count for each and a combined total |
| `head -n 5 ../docs/stay-data-stay.md` | `head` | `-n` sets the line limit | `5` | One path, with the first five lines displayed |

An **option** changes what the command does. An **option argument** supplies the option's value. An **operand** identifies the file the command acts on.

**Conclusion.** The `wc` output reports 145 and 1 lines, totaling 146. The `head` check counts five output lines, including the blank fifth line. [Terminal evidence](terminal_evidence.txt) · [Demo script](supporting_examples/demo.sh)

**Historical evidence.** The September 2 activity history shows `banner -w30 "Hello Kiona"`, where `30` is the value for `-w`. The September 8 activity shows the error when that option's value is omitted. [September 2 screenshot](../Screenshot%202026-09-02%20at%202.45.10%E2%80%AFPM.png) · [September 8 screenshot](../Screenshot%202026-09-08%20at%2011.26.15%E2%80%AFAM.png)

**Screenshot target.** Run `bash Assignment_2_Arguments/supporting_examples/demo.sh` from `unix_2` in a visible Ubuntu terminal and capture both commands and their output.

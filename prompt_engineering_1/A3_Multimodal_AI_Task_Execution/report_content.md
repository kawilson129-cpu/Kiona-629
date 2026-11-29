# A3 · Multimodal AI Task Execution

**Objective.** Demonstrate AI assistance in two rubric-approved domains, programming and text composition.

**Concepts and methodology.** A programming response explains how a program should behave or how to check its logic. A composition response produces wording or organizes ideas for a reader. The rubric accepts both task domains in a text conversation. Evidence was selected from the original student messages, assistant output, and Python source.

| Domain | Original student evidence | Original assistant output and resulting artifact |
| --- | --- | --- |
| Programming and scripting | M13: “i changed it to an If/else combo instead and that took away all errors” | M14 uses a conditional example and says “I'd test these three scenarios:” before proposing trip status `1`, `0`, and `9`. The full response and preceding diagnosis are the artifacts. The script has corresponding active, no-trip, and invalid branches. The student's editor result is self-reported. [M09–M14](../source_transcripts/Stay_Data_Stay_Algorithm.md#m09) · [Trip branches](../stay_data_stay.py#L61) |
| Text composition and creative ideation | M15: “And then, yeah, then I guess a thank you message or thank you for using Stay Dadder Stay, or a little sweet message like, oh, and now you can leave in peace.” | M16: “Thanks for using Stay Dadder Stay — now you can leave in peace, and your data won’t stay behind!” The generated closing is part of the saved algorithm response. The code uses its own humorous privacy wording, “Leave with your memories...” followed by “not your data.” [M15–M16](../source_transcripts/Stay_Data_Stay_Algorithm.md#m15) · [Console copy, lines 598–600](../stay_data_stay.py#L598) |

**Results and lessons.** For programming, the assistant proposed branch-specific checks and a way to inspect the surrounding code. For composition, it converted tone and message goals into a line the student could evaluate. Code suggestions need behavior checks, while interface copy should match what the program can actually promise.

**Status — VERIFIED.** Two approved domains have authentic prompts and outputs. The saved user attachments are contextual references with unavailable image bytes. [Artifact map](evidence/domain_artifacts.md)

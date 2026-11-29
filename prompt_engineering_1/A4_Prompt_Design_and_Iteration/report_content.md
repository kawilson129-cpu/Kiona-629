# A4 · Prompt Design and Iteration

**Objective.** Evaluate at least three original prompts or follow-ups and show how adding context, constraints, and observations changed the assistant's output.

**Concepts and methodology.** An unguided prompt leaves the approach or deliverable largely to the assistant. A guided prompt specifies the starting point, goal, constraints, or examples. Iteration adds feedback after a response. These are retrospective labels applied to historical messages. The saved excerpts provide separate examples of prompting and do not establish one timeline across chats.

| Historical input | Prompt technique | Response and outcome |
| --- | --- | --- |
| **M09** begins `print("🏨 Hotel Name:      ", hotel_name)` and then shows the start of the trip-status input. | Minimally guided diagnostic input. It supplies code without an explicit question or a complete surrounding block. | M10 inferred a duplication and suggested reorganization. The fragment was enough for a hypothesis, with uncertainty about cause and block boundaries. [Full M09–M10](../source_transcripts/Stay_Data_Stay_Algorithm.md#m09) |
| **M11** is an attachment-only turn. **M13:** “i changed it to an If/else combo instead and that took away all errors” | Iterative follow-up. The student tried an alternative and reported the observed editor result. | M12 asked for surrounding lines. After the reported change, M14 shifted to a three-input behavior checklist. The record contains the suggested checks and the student-reported editor outcome. [M11–M14](../source_transcripts/Stay_Data_Stay_Algorithm.md#m11) |
| **M15:** “So the next, step five, I'm a little stumped, but I can at least talk about the steps that I want to do so we can put together enough algorithm step list before I make my flowchart.” | Guided algorithm-development prompt. It specifies existing steps, the next point to develop, user inputs, branching behavior, reminder intent and tone. | M16 returned a sequenced algorithm with flowchart decisions and sample creative text. The code implements a subset of the planned behavior. [Full M15–M16](../source_transcripts/Stay_Data_Stay_Algorithm.md#m15) |
| **M03** asks the assistant to “remind me to come back to that in incremental/approachable steps for another time”. | A specific constraint on sequencing and scope for a future project-documentation task. | M04 provided a five-step repository documentation plan. The text is documented, with future reminders unconfirmed. [Full M03–M04](../source_transcripts/Stay_Data_Stay_Algorithm.md#m03) |

**Before and after.** In the debugging excerpt, the early code fragment prompted a broad causal guess. The student's follow-up supplied a concrete edit and outcome, so the assistant could propose specific inputs to check. In the separate algorithm excerpt, an initial prompt with a defined deliverable and representative examples yielded an answer the student could transfer to a flowchart.

**Lessons learned.** A troubleshooting prompt benefits from the exact error, a bounded code excerpt, and expected behavior for each input. A planning prompt benefits from identifying finished steps and the desired artifact. Distinguishing a passing editor check from correct branching makes the follow-up more informative.

**Status — VERIFIED.** The export documents minimally guided and guided inputs, multiple variations, and a student-led refinement. [Sequence map](evidence/iteration_map.md)

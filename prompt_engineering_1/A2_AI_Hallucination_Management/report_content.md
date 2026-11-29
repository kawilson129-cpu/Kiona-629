# A2 · AI Hallucination Management

**Objective.** Identify unsupported assistant claims, verify them against source evidence, and record which corrections the historical conversation actually documents.

**Concepts and methodology.** A hallucination is an unsupported model statement presented as fact. A wrong hypothesis about a coding error can become an overclaim when stated as a known cause. A proposed feature or a mistake in student code requires a different judgment. This review compared verbatim assistant statements with adjacent student turns, inspected the Python control flow, and checked relevant Git metadata. It is a static review.

### Original evidence and verification

| Claim or issue | Check and correction | Outcome |
| --- | --- | --- |
| **M10:** “That means when you were copying code around, you accidentally pasted the entire "Trip Status" section into the middle of your summary loop.” | M09 shows two neighboring fragments. It supports investigating a duplicate or misplaced block. It cannot establish the editing operation or the full extent of the block. M12 calls duplication a hypothesis and asks for more lines. | The cause remained unconfirmed. M13 reports a student edit and disappearance of errors. The missing attachment and earlier source prevent independent confirmation of the diagnosis. |
| **M14:** “works provided you've already handled the "1" case earlier in the program.” | The assistant's standalone `if/else` can still print “Invalid entry” for `1` if the earlier branch falls through. A mutually exclusive chain, explicit early exit, or guarded invalid condition fixes that logic. The checked-in file uses a separate invalid guard at line 688. | The student reported the syntax outcome in M13. M14 suggested three behavior checks. The save contains no results of those tests or later model acknowledgment of the condition. |
| **M04:** “It's officially in memory now.” | The saved response contains the claim. The derived transcript has no independent confirmation that a preference was stored or that a future reminder was scheduled. | Unsupported operation claim. Its truth cannot be determined from this export. |
| **M15–M16:** monitor activity, send a final-day notification, and confirm logout | M15 supplies the desired behavior. M16 translates it into an algorithm. The code collects the student's manual selections and prints reminders after console input. No external account check, notification delivery, or logout verification appears in the submitted script. | Scope correction for the report. The algorithm was a proposal. Its proposed features are evidence of design intent. |

**Lesson learned.** Ask the assistant to identify which claims come from the pasted lines and what additional evidence would verify each inference. Ask for test inputs that exercise every branch. For a notification, distinguish a console message from a timed event and verify what triggers it. Reserve claims about monitoring and logout for functionality that has a corresponding data source and verification step.

**Status — PARTIALLY VERIFIED.** Authentic unsupported assertions, a concrete insufficiency in the sample condition, and retrospective corrections are documented. A verified historical hallucination-and-correction exchange is still missing. [Claim checks](evidence/claim_checks.md) · [Debugging exchange](../source_transcripts/Stay_Data_Stay_Algorithm.md#m09)

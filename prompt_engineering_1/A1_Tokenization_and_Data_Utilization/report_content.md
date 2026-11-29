# A1 · Tokenization and Data Utilization

**Objective.** Measure an authentic Stay Data Stay interaction and explain how context helped the assistant turn the student's work into an algorithm and troubleshooting guidance.

**Concepts.** A tokenizer splits input into units a system can count or process. Language models commonly use subword tokens. The same sentence can have different token counts under different encodings. A context window is the material available to a model for a response, which can include preceding turns. A saved conversation shows references to earlier messages and decisions. It does not reveal the exact context or token usage of each historical request.

**Methodology.** Python's HTML parser selected student message bubbles and assistant message bodies by their markup and deduplicated message IDs. Project-relevant excerpts were kept in saved-page order. Python's Unicode `re` tokenizer counted each run of word characters and each individual non-whitespace, non-word character with `[\w]+|[^\w\s]`. It excluded editorial labels, markup, ancillary assets, attachment bytes, redaction placeholders, and visible list markers. The assistant outputs were counted once each, with no re-counting of earlier conversation history. [Extractor](../source_transcripts/extract_transcript.py) · [Counting details](evidence/counting_method.md)

| Message body | Counted units | Interpretation |
| --- | ---: | --- |
| Student input | 546 | Estimated model tokens across five text-bearing turns and one zero-text attachment turn |
| Assistant output | 2,664 | Estimated model tokens across six response bodies |
| **Total** | **3,210** | Exact count under the proxy rules. Historical model token use remains unknown. |

**Original evidence.** In M15 the student said, “So the next, step five, I'm a little stumped, but I can at least talk about the steps that I want to do so we can put together enough algorithm step list before I make my flowchart.” M16 responds, “Absolutely — this is a great flow. I’d structure Step 5 onward like this:” The response retains credential verification and the welcome branch, then organizes the trip, account, and reminder decisions into a sequence. M12 also says, “Remember when I told you your code got duplicated?” after M10 raised that diagnosis. [M15–M16](../source_transcripts/Stay_Data_Stay_Algorithm.md#m15) · [M10–M12](../source_transcripts/Stay_Data_Stay_Algorithm.md#m10)

**Results and lessons.** The student supplied the existing steps, example streaming services, and the desired end state. Those details let the assistant continue the student's plan and reuse project vocabulary. The Python submission separately supports manual account selections and a console reminder demonstration. Maintaining a short statement of goals and a current code excerpt helps the assistant ground suggestions and makes later claims easier to check. [Account choices, lines 178–237](../stay_data_stay.py#L178) · [Reminder demo, lines 535–604](../stay_data_stay.py#L535)

**Status — VERIFIED using the permitted estimate.** The cleaned interaction exceeds 3,000 under the stated tokenizer. If the instructor requires a named model encoding, rerun the extraction with `tiktoken` available and report the reference encoding's counts separately.

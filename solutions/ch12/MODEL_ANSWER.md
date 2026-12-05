# Model answer: lifecycle order and symptom mapping

Source for the order: Microsoft Learn, "GitHub Copilot user prompt process flow"
(https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/3-github-copilot-user-prompt-process-flow),
read 2026-12-04. The machine-checkable key is `answers.json`.

## Part A
**Order: E, C, G, A, F, B, D**

| Step | Letter | Name on Microsoft Learn | Flow |
|---|---|---|---|
| 1 | E | Secure prompt transmission and context gathering | Inbound |
| 2 | C | Proxy filter | Inbound |
| 3 | G | Toxicity filtering | Inbound |
| 4 | A | Code generation with LLM | Inbound |
| 5 | F | Post-processing and response validation | Outbound |
| 6 | B | Suggestion delivery and feedback loop initiation | Outbound |
| 7 | D | Repeat for subsequent prompts | Outbound |

Memory aid: **gather, guard, generate, check, deliver, repeat.** "Guard" covers the two inbound filters (proxy,
then toxicity). "Check" is post-processing: the toxicity filter again, a code quality check and the optional
matching-public-code check. A response that fails is truncated or discarded.

## Part B

| Symptom | Key | Why | Official source |
|---|---|---|---|
| S1 deprecated library call | **L2** | "Public code may contain insecure coding patterns, bugs, or references to outdated APIs or idioms", and suggestions can reproduce them. | https://github.com/features/copilot (FAQ, Responsible AI) |
| S2 function that does not exist | **L4** | Hallucination: output that "sounds plausible but is factually incorrect, unsupported by the provided context, or entirely fabricated". | https://docs.github.com/en/copilot/responsible-use/chat |
| S3 completion stops short or is missing with Block set | **L5** | In post-processing a response that fails a check, including the optional matching-public-code check, "is either truncated or discarded". | Microsoft Learn URL above |
| S4 rule from message 1 forgotten at message 40 | **L1** | The context window limits how much surrounding code and text the model can process at once. | https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/4-github-copilot-data |
| S5 weak suggestions in a small in-house language | **L3** | Limited scope: "the quality of suggestions depends on the volume and diversity of training data for that language". | https://docs.github.com/en/copilot/responsible-use/inline-suggestions |

Common mix-ups:
- S1 versus S2: a deprecated function is real (it exists, or existed); a hallucinated function never existed.
- S3 versus S4: S3 is a filter acting on the **output**; S4 is a limit on the **input** the model can consider.
- S5 is not hallucination by itself. Weak coverage of a language makes wrong output more likely, but the documented
  cause is the amount of training data.

## Part C: one mitigation each (examples)

| Symptom | Mitigation |
|---|---|
| S1 | Check the library's current documentation or changelog; name the version you use in the prompt; let tests and deprecation warnings run in CI. |
| S2 | Search the codebase and the package registry before accepting; run the code; ask the assistant to cite where the function is defined and verify that yourself. |
| S3 | Expected behaviour of the filter, so nothing is broken. Write the code with more of your own context, or (if policy allows) use the Allow setting and review the code references shown for matches. |
| S4 | Start a new conversation for a new task, restate the key rules, or move lasting rules into a custom instructions file. Break large tasks into smaller prompts. |
| S5 | Give examples in the prompt (few-shot), keep related files open, review more carefully and rely on tests. |

Note on numbers: Microsoft Learn still gives specific context-window sizes for Copilot, and GitHub Docs describe
much larger windows for current models. The sizes change with the model; the principle (the window is finite, so
choose context deliberately) is the stable part.

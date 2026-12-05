# Chapter 12 exercise: order the lifecycle, explain the symptoms

**Goal.** Practise the exam objectives "visualize code suggestion lifecycle" and "describe limitations of LLMs and
Copilot". **Time.** 15-20 minutes. No GitHub Copilot access is needed.

## Part A: put the lifecycle in order
Microsoft Learn describes the path of a prompt as an inbound flow and an outbound flow with seven numbered steps
(https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/3-github-copilot-user-prompt-process-flow).
The steps below are shuffled. Write the letters in the correct order, first step first.

| Letter | Step |
|---|---|
| A | Code generation with the LLM |
| B | Suggestion delivery and feedback loop initiation |
| C | Proxy filter |
| D | Repeat for subsequent prompts |
| E | Secure prompt transmission and context gathering |
| F | Post-processing and response validation |
| G | Toxicity filtering |

Then answer: which letters belong to the **inbound** flow and which to the **outbound** flow?

## Part B: map each symptom to its explanation
A team at the fictional Trailhead Gear Rentals wrote down five things they observed while using an AI coding
assistant. For each symptom choose the ONE explanation that fits best. Each explanation is used once.

| # | Observed symptom |
|---|---|
| S1 | The assistant suggests a call to a library function that the library's maintainers deprecated some time ago. |
| S2 | The assistant suggests calling `pricing.apply_loyalty_bonus()`. No such function exists in the project or in any installed package. |
| S3 | With suggestions matching public code set to Block, a completion for a very common algorithm stops short or does not appear at all. |
| S4 | Forty messages into one chat, the assistant no longer follows the naming rule given in the first message. |
| S5 | Suggestions for the team's small in-house scripting language are much weaker than those for their JavaScript code. |

| Key | Explanation |
|---|---|
| L1 | **Limited context window**: only part of the conversation and code can be considered at once. |
| L2 | **Training data contains outdated APIs and idioms**, and suggestions can reproduce them. |
| L3 | **Limited scope**: quality depends on the volume and diversity of training data for each language. |
| L4 | **Hallucination**: plausible output that is not supported by the context or is made up. |
| L5 | **Post-processing filters**: a response that fails a check is truncated or discarded. |

## Part C: one mitigation each
For every symptom write one action the developer can take.

## How to record and check your answers
Copy `answers_template.json` to `my_answers.json`, fill it in, then run from the repository root:

```bash
python solutions/ch12/check_answers.py exercises/ch12/my_answers.json
```

The script prints which parts are right. Part C is not machine-checked; compare it with
`solutions/ch12/MODEL_ANSWER.md`.

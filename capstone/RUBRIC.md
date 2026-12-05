# Capstone rubric: late-return settlement

Score yourself, or ask a colleague to score you from the evidence folder alone. 100 points. The score describes this
project only. It is practice material and does not predict an exam result.

A point is earned only when the evidence exists. "It worked" without a file does not count.

| # | Milestone | Points | Exam domains practised |
|---|---|---|---|
| 1 | Design prompt | 10 | D4 prompt engineering |
| 2 | Instructions respected | 10 | D2 features (instruction files) |
| 3 | Agent-mode implementation in Python and C# | 20 | D2 features, D5 productivity |
| 4 | Tests from the contract cases | 20 | D5 productivity, D1 validation |
| 5 | Security review | 15 | D5 productivity, D1 responsible use |
| 6 | Pull request summary and Copilot code review | 10 | D2 features |
| 7 | Responsible-use record | 15 | D1 responsible use, D3 data, D6 safeguards |

## 1. Design prompt (10)
Evidence: `capstone/evidence/01-design-prompt.md`.

| Points | Criterion |
|---|---|
| 3 | The prompt states the goal, names the files to read and the files to create, and asks for a plan, not code. |
| 3 | The prompt carries the rules R1 to R8 or points at them, and gives at least two cases from the JSON file as examples. |
| 2 | The accepted plan reuses `quote` and `late_fee` (or `GetQuote` and `LateFee`) and adds no dependency. |
| 2 | The file records at least one thing you corrected or clarified in the plan, or says why nothing needed correcting. |

## 2. Instructions respected (10)
Evidence: `capstone/evidence/02-instructions-check.md`.

| Points | Criterion |
|---|---|
| 4 | Five rules are listed, each with the instruction file it comes from. |
| 4 | Each rule has a check you did in the diff (file and line, or a command) and a pass or fail. |
| 2 | Every fail is fixed, and the file says how. If nothing failed, the file says how you know. |

## 3. Agent-mode implementation in Python and C# (20)
Evidence: `capstone/evidence/03-agent-session.md` and the diff.

| Points | Criterion |
|---|---|
| 6 | `settle_late_return` exists in Python with type hints, a docstring, `Decimal` money and `PricingError` codes. |
| 6 | `LateReturns.Settle` exists in C# with XML summaries, `decimal` money and `PricingException` codes. |
| 4 | The session file lists every terminal command the agent proposed and whether you approved it. |
| 2 | The diff touches only the files in the brief plus your tests and evidence. |
| 2 | The session file records what you undid or rejected, or says that nothing needed it. |

## 4. Tests from the contract cases (20)
Evidence: `capstone/evidence/04-test-output.txt` and the test files.

| Points | Criterion |
|---|---|
| 5 | The pytest module loads `capstone/late_return_cases.json` and runs all 15 cases and 6 error cases. |
| 5 | The xUnit class loads the same file and runs the same cases. |
| 4 | `python -m pytest -q solutions/ch18 --impl src/python/trailhead` reports 24 passed. |
| 3 | Both full suites pass (`src/python` and `src/dotnet`), and the real last lines are in the evidence file. |
| 3 | You list at least two edge cases that Copilot proposed, with your decision on each (already covered, added as a test, or rejected because the specification does not say). |

## 5. Security review (15)
Evidence: `capstone/evidence/05-security-review.md`.

| Points | Criterion |
|---|---|
| 4 | The review prompt and a summary of Copilot's findings are recorded. |
| 6 | You checked the list below yourself and recorded a result for each line. |
| 3 | Every accepted finding has a fix and a test, or a reason why a test is not possible. |
| 2 | Every rejected finding has a reason. |

Checklist for your own review:
- Money never passes through `float` or `double`.
- Invalid input raises a pricing error with a stable code. No bare `ValueError`, no catch-all handler.
- Very large date gaps cannot produce an unbounded fee (the cap) or an unhandled exception.
- No new dependency, no network call, no file access.
- No credential, token or real personal data in code, tests, evidence or the pull request text.
- No contract file changed, and no assertion was deleted or weakened.
- If your editor showed a code reference for a suggestion that matches public code, you recorded it and decided what to do.

## 6. Pull request summary and Copilot code review (10)
Evidence: `capstone/evidence/06-pull-request.md`.

| Points | Criterion |
|---|---|
| 3 | The generated summary and your corrected summary are both recorded, with what you changed. |
| 4 | Every Copilot review comment is listed with your answer: fixed (commit) or declined (reason). |
| 3 | The file names the human reviewer, or says that no human reviewed it and that the change should not merge until one does. |

On Copilot Free, write the summary by hand and use **Review selection** in VS Code. Record that. Full points are
still available.

## 7. Responsible-use record (15)
Evidence: `capstone/evidence/07-responsible-use-record.md`.

| Points | Criterion |
|---|---|
| 5 | All ten template items are answered with what happened, including skipped steps. |
| 4 | Item 2 names the verification for each kept piece of AI output (a test, a case, a line you read). |
| 3 | Item 3 names at least one wrong or risky output and your response, or states that you found none and how hard you looked. |
| 3 | Item 10 lists real limits of your verification. |

## Reading your score
| Score | Meaning for this project |
|---|---|
| 85 to 100 | The process is complete and another person could audit it from the evidence. |
| 65 to 84 | The feature works; some decisions are not recorded. Fill the gaps while you still remember them. |
| Below 65 | Repeat the weakest milestone. A missing evidence file is the usual cause. |

## Evidence checklist
```text
capstone/evidence/01-design-prompt.md
capstone/evidence/02-instructions-check.md
capstone/evidence/03-agent-session.md
capstone/evidence/04-test-output.txt
capstone/evidence/05-security-review.md
capstone/evidence/06-pull-request.md
capstone/evidence/07-responsible-use-record.md
```

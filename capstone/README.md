# Capstone: ship the late-return feature the responsible way

Chapter 18 of the GitHub Copilot Certification Masterclass 2027 (independent exam preparation for GH-300; not
affiliated with GitHub or Microsoft). Trailhead Gear Rentals is fictional and all data is invented.

You add one small feature to the sample application, end to end, with GitHub Copilot. The feature is easy on
purpose. The work is in the process: you prompt with a design, you make Copilot follow the repository rules, you
verify what it wrote, and you leave a record that another person could audit.

GitHub Copilot's responses vary from run to run. Your code will differ from the video and from the reference
solution. The contract cases and the tests decide whether your result is correct, whatever Copilot produced.

## Brief
Today `late_fee(item, days_late)` returns 1.5 daily rates for each late day. The shop wants a **late-return
settlement**: one call that says what a customer owes when an item comes back.

### Specification
Python: `settle_late_return(item, start, due, returned, member=False)` in `src/python/trailhead/late_returns.py`.
C#: `LateReturns.Settle(item, start, due, returned, member = false)` in `src/dotnet/Trailhead.Rentals/LateReturns.cs`.

| # | Rule |
|---|---|
| R1 | The rental itself is priced by the existing `quote` / `GetQuote` for `start` to `due`, with the member flag. The settlement never changes that price. |
| R2 | `days_late` is the number of days from `due` to `returned`. A return on or before the due date has 0 late days: no fee and no refund. |
| R3 | A **member's first late day is not charged** (one grace day). `chargeable_days` is `days_late` minus the grace day, never below 0. Non-members have no grace day. |
| R4 | The fee is 1.5 daily rates for each chargeable day (the existing `late_fee` / `LateFee`). Round **once**, after multiplying by the days, half away from zero. |
| R5 | The fee is **capped at 10 daily rates** of the item. `capped` is true only when the cap reduced the fee. |
| R6 | Weekly and member discounts apply to the rental only. They never reduce the fee. |
| R7 | `total_due` is the rental total plus the fee. |
| R8 | Errors use the existing codes and no new ones: unknown item `UNKNOWN_ITEM` (checked first); due date not after the start date `INVALID_DATES`; rental longer than 30 days `TOO_LONG`; returned before the start date `INVALID_DATES`. |

The result carries seven values: `item`, `days_late`, `chargeable_days`, `fee`, `capped`, `rental_total`,
`total_due` (C#: a record with the same names in PascalCase). Money is `Decimal` / `decimal`. The result is immutable.

`capstone/late_return_cases.json` holds 15 cases and 6 error cases for these rules. It is the source of truth for
this feature. `contract/pricing_cases.json` does not change.

### Out of scope
No database, no web API, no new dependency, no change to `quote`, `late_fee`, the error codes or the files that are
flawed on purpose.

## Before you start
- Your own copy of this repository on GitHub, and a branch such as `capstone/late-return`.
- A supported editor with GitHub Copilot and agent mode. Agent mode uses your plan's usage allowance for every
  prompt, so plan your prompts before you send them.
- Python 3.11 or later with pytest, and the .NET SDK 10, so that both test suites run locally.
- Tell the agent not to open `solutions/`. An instruction is not a security boundary. If you want to be sure that the
  reference solution cannot become context, move `solutions/ch18` out of your working copy until you finish.
- Create a folder `capstone/evidence/` on your branch. Every milestone puts one file there.

## Milestones
Do them in order. Each one names the evidence you keep (details and points: `RUBRIC.md`).

1. **Design prompt.** Do not ask for code yet. In plan mode or ask mode, give Copilot the specification above and
   `capstone/late_return_cases.json`, and ask for a plan: files to add, functions to reuse, edge cases, open
   questions. Correct the plan until it reuses `quote` and `late_fee` and touches only the files in the brief.
   Evidence: `01-design-prompt.md` (your final prompt, the plan you accepted, what you corrected).
2. **Instructions respected.** Read `.github/copilot-instructions.md`, the two files in `.github/instructions/` that
   match `*.py` and `*.cs`, and `AGENTS.md`. Write down five rules that this feature could break. After milestone 3,
   check each one in the diff. Evidence: `02-instructions-check.md` (rule, where you checked it, pass or fail).
3. **Agent-mode implementation in Python and C#.** In agent mode, ask for the feature in both languages from the
   accepted plan. Read every proposed terminal command before you approve it. Reject any edit to a contract file, to
   `solutions/` or to an existing test. Evidence: `03-agent-session.md` (prompts sent, commands you approved or
   refused, files changed, anything you undid).
4. **Tests from the contract cases.** Ask Copilot for a pytest module and an xUnit class that load
   `capstone/late_return_cases.json` and check every case and every error code. Then ask which edge cases the file
   does not cover, and judge the answer yourself. Run both suites and the capstone check (below).
   Evidence: `04-test-output.txt` (the commands and their real last lines).
5. **Security review.** Ask Copilot to review the new code as a security reviewer: input validation, money types,
   error handling, dependencies, secrets and personal data in tests. Then review the diff yourself with the checklist
   in `RUBRIC.md`. Evidence: `05-security-review.md` (findings, what you changed, what you rejected and why).
6. **Pull request summary and Copilot code review.** Open a pull request in your copy of the repository. Generate a
   summary with Copilot, correct it, and request a review from Copilot. Answer every comment: fix it or explain why
   not. Copilot's review is a comment, not an approval. On Copilot Free, pull request summaries and pull request
   reviews are not included: write the summary by hand, use **Review selection** in VS Code, and say so in the record.
   Evidence: `06-pull-request.md` (the summary as generated, your corrected version, each review comment and your answer).
7. **Responsible-use record.** Fill in the template below. Evidence: `07-responsible-use-record.md`.

## Acceptance criteria
- [ ] `python -m pytest -q` in `src/python` passes, including your new test module.
- [ ] `dotnet test` in `src/dotnet` passes, including your new test class.
- [ ] `python -m pytest -q solutions/ch18 --impl src/python/trailhead` (from the repository root) reports 24 passed.
- [ ] Your C# tests load `capstone/late_return_cases.json` and run all 15 cases and 6 error cases.
- [ ] `git diff main -- contract/ solutions/` is empty, and `capstone/late_return_cases.json` is unchanged.
- [ ] No existing test was deleted or weakened, and no dependency was added.
- [ ] The rule lives in both languages and gives the same results for every case.
- [ ] `capstone/evidence/` holds the seven files, and none of them contains a token, a password or real personal data.

### How the capstone check loads your Python file
`solutions/ch18/test_late_returns.py` loads `late_returns.py` from the folder you pass with `--impl`. Import the
pricing rules with `from trailhead.pricing import ...` (an absolute import), not with a relative import.

## Responsible-use record (template for milestone 7)
Copy this into `capstone/evidence/07-responsible-use-record.md` and answer in your own words. Keep it to one page.

```markdown
# Responsible-use record: late-return settlement
Date:                      Editor and Copilot surface(s) used:

1. What I asked Copilot to do (features used: plan, chat, agent mode, code review, summary):
2. What Copilot produced that I kept, and how I verified it (tests run, cases checked, lines read):
3. What Copilot produced that was wrong or risky, and what I did about it:
4. Rules from the instruction files that I checked by hand, and the result:
5. Commands the agent proposed that I refused or changed, and why:
6. Data: what context Copilot could read (files, folders). Anything I kept out of context, and how:
7. Security review: findings, fixes, and what is still open:
8. Public code: my setting for suggestions matching public code, and any code references I saw:
9. Human review: who else reviewed the pull request, or who should before it merges:
10. Limits: what I did not verify, and what I would check before this ran for real customers:
```

Write only what happened. If you skipped a step, say that you skipped it.

## Reference solution
`solutions/ch18/` holds a hand-written reference in Python and C# with tests; `solutions/ch18/VERIFIED.md` records
the runs. Look at it after you finish. Your solution does not have to look like it: it has to satisfy the cases.

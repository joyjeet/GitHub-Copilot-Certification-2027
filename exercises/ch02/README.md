# Chapter 2 exercise: a risk register for one AI-assisted change

**Goal.** Practise the exam objectives "describe risks and limitations of generative AI tools", "describe ethical
and responsible AI usage" and "identify potential harms and mitigation strategies" on a concrete change.

**Time.** 25-35 minutes. **Tools.** A text editor. Python and pytest are optional (for the evidence step).
GitHub Copilot is not required.

## Task
1. Read `change_under_review.md` (a fictional scenario about real code in this repository).
2. Open `src/python/trailhead/search.py` and read lines 11-15 and 26-28.
3. Copy `risk_register_template.md` to `my_risk_register.md` and fill in at least four risks. Cover all three areas:
   - an **insecure pattern** in the accepted code,
   - **bias or gaps in the sample data** (who is missing from the three seeded customers?),
   - **over-reliance** (what did the people in the scenario skip?).
4. For every risk, name the responsible AI principle(s) it touches and one mitigation that a team could apply.
5. Finish with a five to seven item yes/no checklist for the next AI-assisted change, and a decision.

## Rules
- Use the six principle names exactly as given in the template.
- Evidence must be something another person can check: a file and line range, or a command and its result.
- A mitigation must be an action with an owner, not a wish ("be careful" does not count).
- Do not fix the code. The fix belongs to the security lab in a later chapter.

## Optional evidence step
From the repository root, with pytest installed:

```bash
python -m pytest -q -p no:cacheprovider solutions/ch02
```

Each test name starts with the risk it supports (`test_r1_...`, `test_r2_...`). Read the test bodies only after you
have written your own register.

## Check your work
Compare with `solutions/ch02/RISK_REGISTER.md`. Your wording will differ. You have met the goal if:
- you found the SQL injection and tied it to **Privacy and security**;
- you found at least one way the sample data fails real customers and tied it to **Fairness** or **Inclusiveness**;
- you named over-reliance and tied it to **Accountability** (people stay responsible for accepted code);
- every mitigation is a concrete action (parameterized query, extra test data, required human review, scanning).

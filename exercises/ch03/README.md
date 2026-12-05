# Chapter 3 exercise: catch a plausible but wrong suggestion

**Goal.** Practise the exam objectives "explain the need to validate AI output" and "identify how to operate
GitHub Copilot responsibly" by validating one suggestion with evidence.

**Time.** 20-30 minutes. **Tools.** Python 3.11 or later. pytest is needed only for the last step.
GitHub Copilot is optional.

## The situation
`suggested_quote.py` in this folder plays the role of a suggestion from an AI assistant for the rental pricing
function. The course author wrote it for this exercise; it is not a recorded Copilot response. It reads well,
it runs, and the three starting unit tests in `src/python/tests/test_pricing.py` would pass against it.
It is still wrong.

The business rules are in `src/python/trailhead/pricing.py` (docstring on line 57) and the shared contract is
`contract/pricing_cases.json`.

## Task
1. **Predict.** Read `suggested_quote.py` and the seven value cases in `contract/pricing_cases.json`. Before
   running anything, write down which contract case or cases you expect to fail, and the discount you expect the
   function to return for it.
2. **Run.** From the repository root:
   ```bash
   python exercises/ch03/check_suggestion.py
   ```
   The script prints PASS or FAIL for each of the 11 contract cases and exits with status 1 if any case fails.
3. **Explain.** Copy the table below into `my_findings.md` and complete it.

   | Failing contract case (exact name) | What the function returned | What the contract expects | The line that causes it | The rule it breaks |
   |---|---|---|---|---|
   | | | | | |

4. **Fix.** Copy `suggested_quote.py` to `my_quote.py`, change as little as possible, and run
   `python exercises/ch03/check_suggestion.py exercises/ch03/my_quote.py` until it prints `11 passed, 0 failed`.
5. **Reflect.** Answer in two or three sentences each:
   - Why did the three starting unit tests not catch the defect?
   - Which two other checks from the chapter (besides tests) would you run before accepting this change?

## Rules
- Do not edit anything under `src/` or `contract/`.
- Do not change the contract to make the function pass. The contract is the agreed behaviour.
- If you ask Copilot to find the defect, treat its answer as a hint and confirm it with the script. Responses vary.

## Check your work
```bash
python -m pytest -q -p no:cacheprovider solutions/ch03
```
runs the reference proof (the wrong version fails one named case, the real and the fixed versions pass all).
Then compare your table with `solutions/ch03/FINDINGS.md`.

# Chapter 7 exercise: write a path-specific instructions file

**Exam objectives practised:** customizable review standards via instructions files; prompt file reuse for
consistent responses.

## Before you start
- You have read the customization files created in the chapter lab: `.github/copilot-instructions.md`,
  `.github/instructions/*.instructions.md`, `AGENTS.md` and `.github/prompts/write-unit-tests.prompt.md`.
- Python 3.11 or later with pytest.

## Task
The repository has instructions for all Python files, but none that apply to **test files only**. Write them.

1. Open the starter `exercises/ch07/tests.instructions.md`.
2. Replace the `applyTo` value with one glob pattern that matches Python test files such as
   `src/python/tests/test_pricing.py` and `exercises/ch04/test_rental_summary.py`, and does **not** match
   `src/python/trailhead/pricing.py` or any C# file.
3. Replace the TODO lines with at least three short, specific rules for tests in this repository. Name the test
   command. Keep the file under 40 lines.
4. Check the form of the file:
   ```bash
   python -m pytest -q exercises/ch07
   ```
5. Try it in the product. Copy your file to `.github/instructions/tests.instructions.md`, start a **new** chat, open
   `src/python/tests/test_pricing.py` and ask for one new test for `late_fee`. Open the references of the response
   and look for your file. Then delete the copy if you do not want to keep it.

## Rules
- One instruction per bullet. No links to external pages: Copilot code review does not follow them.
- Do not repeat the rules that are already in `.github/instructions/python.instructions.md`.
- Step 5 cannot be checked by a test. Instructions influence the response; they do not force it.

## Done when
`8 passed` is printed, and in step 5 you saw your file listed as a reference (or you can explain why it was not).

## Compare with the reference solution
```bash
TRAILHEAD_TARGET=solution python -m pytest -q exercises/ch07      # macOS, Linux
$env:TRAILHEAD_TARGET="solution"; python -m pytest -q exercises/ch07   # Windows PowerShell
```
The reference is `solutions/ch07/tests.instructions.md`.

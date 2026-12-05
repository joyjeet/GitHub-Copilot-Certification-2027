# Chapter 1 exercise: your first inline suggestion

**Exam objectives practised:** enable Copilot in the IDE; trigger Copilot through inline suggestions and chat.

## Before you start
- GitHub Copilot is set up in your editor and the status icon shows that it is ready (chapter lab, steps 1 to 3).
- Python 3.11 or later with pytest (`python -m pip install pytest`).

## Task
1. Open `exercises/ch01/first_suggestion.py`.
2. Read the docstring of `describe_quote`. It is the prompt: Copilot reads it as context.
3. Delete the `raise NotImplementedError(...)` line and wait. A suggestion appears as grey text.
4. Read the suggestion. Accept it with `Tab`, or look at alternatives first (`Alt+]` / `Option+]` in VS Code).
5. Run the tests from the repository root:
   ```bash
   python -m pytest -q exercises/ch01
   ```
6. If a test fails, do not edit the test. Ask in the Chat view why it fails, or improve the code yourself.
7. Open the Chat view and ask one question about the file, for example: `Explain what describe_quote returns for a
   one-day rental.` Compare the answer with the code.

## Rules
- Do not change `test_first_suggestion.py` or anything under `src/`.
- Your suggestion will differ from the video and from the reference solution. That is expected. The tests are the check.

## Done when
`3 passed` is printed. Then write down, in your own words, the four ways to trigger Copilot named in the exam outline
and which two you used here.

## Compare with the reference solution
```bash
TRAILHEAD_TARGET=solution python -m pytest -q exercises/ch01      # macOS, Linux
$env:TRAILHEAD_TARGET="solution"; python -m pytest -q exercises/ch01   # Windows PowerShell
```
The reference is `solutions/ch01/first_suggestion.py`.

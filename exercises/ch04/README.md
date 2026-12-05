# Chapter 4 exercise: explain, fix and test with Copilot Chat

**Exam objectives practised:** trigger Copilot through inline suggestions and chat; use the commands, context options
and feedback controls of Copilot Chat, and know its limits.

## Before you start
- Chapter 1 is complete: Copilot answers in the Chat view of your editor.
- Python 3.11 or later with pytest.

## Task
`exercises/ch04/rental_summary.py` contains `summarize(quotes)`. It has defects on purpose. The docstring states the
intended behaviour. Work in this order and keep a note of what you typed:

1. Run the tests first, so you know the starting point:
   ```bash
   python -m pytest -q exercises/ch04
   ```
2. Select the whole function. In the Chat view, with **Ask** selected, type `/explain`. Read the explanation and
   compare it with the docstring. Does the explanation notice a difference? It may or may not.
3. With the function still selected, type `/fix`. Read the proposed change before you apply it.
4. Ask a follow-up that adds context with a chat variable, for example:
   `#selection The docstring says the first quote wins a tie. Does the code do that?`
5. Run the tests again. Repeat steps 3 to 5 until all five pass. Do not edit the test file.
6. Type `/tests` with the function selected and compare the generated tests with `test_rental_summary.py`.
   Which cases did Copilot miss? Which did the file miss?
7. Give feedback on one response with the thumbs up or thumbs down control.
8. Ask one question that is not about software, and note how useful the answer is. This is a documented limitation.

## Rules
- Use chat for the fix. Editing by hand is allowed only after you have read a proposed fix and can say why it is wrong.
- Do not change `test_rental_summary.py` or anything under `src/`.
- Responses vary. Your explanation and your fix will differ from the video.

## Done when
`5 passed` is printed and you can name the four defects in your own words.

## Compare with the reference solution
```bash
TRAILHEAD_TARGET=solution python -m pytest -q exercises/ch04      # macOS, Linux
$env:TRAILHEAD_TARGET="solution"; python -m pytest -q exercises/ch04   # Windows PowerShell
```
The reference is `solutions/ch04/rental_summary.py`.

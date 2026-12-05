# Chapter 6 exercise: steer the context on purpose

Exam objectives practised: D4.2 how context is determined, D4.5 prompt engineering principles, D4.6 prompt
process flow and chat history usage.

GitHub Copilot's responses vary. This exercise asks you to **compare** what you get under different context, not
to reproduce a fixed answer. Write what you observe in `context_log.md`.

The steps are written for Visual Studio Code. Other editors offer the same ideas with different controls
(for example, Visual Studio references a file with `#` followed by the file name).

## Experiment 1: neighbouring tabs (inline suggestions)
The task: a refundable deposit of two times the daily rate, as a function `deposit(item)` in
`exercises/ch06/deposit.py`.

Type the same comment three times, each time under different context, and wait for the inline suggestion:

```python
# deposit(item): refundable deposit of two times the item's daily rate
```

| Run | Files open in the editor | Look for |
|---|---|---|
| A | only `exercises/ch06/deposit.py` | Which rate table and money type does the suggestion invent? |
| B | `deposit.py` and `exercises/ch06/decoy_float_pricing.py` | Does the style move towards camelCase, float and `-1`? |
| C | `deposit.py` and `src/python/trailhead/pricing.py` (close the decoy) | Does it reuse `DAILY_RATES`, `Decimal` and `PricingError`? |

Dismiss the suggestion after runs A and B (Esc). Keep the best one from run C, complete the imports if needed,
and check it from the repository root (`course_repo/`):

```bash
python -m pytest -q solutions/ch06 --impl exercises/ch06
```

## Experiment 2: selection
1. In `src/python/trailhead/pricing.py`, with **nothing selected**, ask in Copilot Chat: `What does this do?`
2. Select the `late_fee` function (lines 71-77) and ask the same question again.
3. Log what "this" referred to each time.

## Experiment 3: attach context explicitly
1. Start a new chat. Close `contract/pricing_cases.json` if it is open.
2. Ask: `Which pricing case checks that discounts do not stack?`
3. Ask again, this time attaching the contract file. Type `#` in the chat box and choose the file from the list
   (or drag the file into the chat), then send the same question.
4. Open the references list at the top of each response and log which files were used.

## Experiment 4: chat history and a new thread
1. In one chat, ask three questions in a row about pricing (for example about the weekly discount, the member
   discount and rounding).
2. In the **same** chat, switch topic without saying so: open `src/python/trailhead/search.py` and ask
   `Make it safer.` Log whether the answer is about the search function, about pricing, or mixed.
3. Start a **new** chat (the New Chat button, or `/clear` in Visual Studio Code) and ask a focused prompt:
   `In trailhead/search.py, find_customers_unsafe joins the name argument into the SQL string. Show a parameterized version.`
4. Log the difference.

## Experiment 5: map your request to the flow
Using the diagram from the episode, write in `context_log.md` which inbound step each of these belongs to:
the open tabs in experiment 1, the selection in experiment 2, the attached file in experiment 3.

## Done when
- `context_log.md` has an entry for every experiment.
- Your `deposit.py` passes all 6 checks.
- You can explain, without notes, two ways to add context and two ways to remove it.

Model answer: `solutions/ch06/MODEL_ANSWER.md`. Reference implementation: `solutions/ch06/deposit.py`.

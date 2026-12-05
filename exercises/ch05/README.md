# Chapter 5 exercise: one task, three prompts

Exam objectives practised: D4.1 prompt structure and context, D4.3 zero-shot and few-shot prompting, D4.4 best
practices for prompt crafting.

GitHub Copilot's responses vary. Your results will differ from the video and from other learners. The test in
`solutions/ch05/` is how you judge a result, whatever Copilot produced.

## The task
Trailhead Gear Rentals (fictional) wants a **weekend surcharge**:

- 25% of the item's daily rate for every **charged** day that is a Saturday or a Sunday.
- The end date is the return date and is not charged (same rule as `rental_days` in `src/python/trailhead/pricing.py`).
- Unknown items and invalid dates raise `PricingError` with the same codes as `quote`.
- Money is a `Decimal`, rounded half up to cents.

The function must be named `weekend_surcharge(item, start, end)` and live in `exercises/ch05/weekend_pricing.py`.

## Part A: prompt the same task three ways
Open `src/python/trailhead/pricing.py` and `exercises/ch05/weekend_pricing.py` in your editor. Use Copilot Chat in
ask mode, or write the prompt as a comment in `weekend_pricing.py` and let Copilot complete it. Start a new chat
for each attempt so that one attempt does not become context for the next.

| Attempt | Prompt | What it tests |
|---|---|---|
| 1. Vague | `three_prompts.md`, prompt 1 | What Copilot has to guess when the prompt is not Single and Specific |
| 2. Zero-shot, specific | `three_prompts.md`, prompt 2 | A clear instruction with no examples |
| 3. Few-shot | `three_prompts.md`, prompt 3 | The same instruction plus input and output examples from the contract |

After each attempt, put the generated function into `exercises/ch05/weekend_pricing.py` and run, from the repository
root (`course_repo/`):

```bash
python -m pytest -q solutions/ch05 --impl exercises/ch05
```

Record the result in `results_log.md`: how many tests passed, which ones failed, and what Copilot had to guess.
Then delete the function and start the next attempt in a new chat.

There are 16 checks: 7 contract cases, 3 extra cases, 4 error codes, one format check and one data check.
The starter file fails 15 of them until a function named `weekend_surcharge` exists.

## Part B: prompt cards
`prompt_cards.md` holds six weak prompts about this repository. For each card:

1. Name the problem using the vocabulary of the chapter (the 4 Ss, the GitHub Docs strategies).
2. Rewrite the prompt.
3. Compare with `solutions/ch05/prompt_cards_improved.md`. Your wording will differ; check that you fixed the same problem.

## Done when
- The few-shot attempt (or a later iteration of it) passes all 16 checks.
- `results_log.md` has one row per attempt.
- You have rewritten all six cards.

## If you get stuck
- A float result fails with "money must be a Decimal". Say so in the prompt: "Return a Decimal. Do not use float."
- `3.12` instead of `3.13` means the rounding mode is wrong. Add the stove example from prompt 3.
- Compare with the hand-written reference in `solutions/ch05/weekend_pricing.py` only after your own attempts.

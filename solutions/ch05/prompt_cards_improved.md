# Prompt cards: model answers

These are model prompts written for the course. They are not the only good answers, and they are not Copilot
output. Check that your rewrite fixes the same problem. Sources for the vocabulary:

- 4 Ss and best practices: https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/2-prompt-engineering-foundations-best-practices
- Strategies: https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering

## Card 1: `fix this`
**Problem.** Ambiguous ("this" can be the file, a function or the last response) and not Specific. GitHub Docs:
avoid ambiguity. No code is selected, so Copilot must guess the target and the defect.

**Improved prompt** (select `find_customers_unsafe` first):
```text
The selected function find_customers_unsafe builds its SQL by joining strings, so the name argument can change the query.
Rewrite it to use a parameterized sqlite3 query with a LIKE pattern.
Keep the signature and the returned columns (id, name, email) and keep ORDER BY id.
```

## Card 2: four tasks in one prompt
**Problem.** Not Single. GitHub Docs: break complex tasks into simpler tasks. Four unrelated goals compete, and
you cannot verify one result before the next.

**Improved prompts** (one per chat turn, each verified before the next):
```text
Write pytest tests for quote() in trailhead/pricing.py that cover the weekly discount boundary: 6 days gives no discount, 7 days gives 15%.
```
```text
Add a test for a member renting for 10 days: only the larger discount applies (15%, not 25%).
```
Start a new chat for the refactoring, the docstrings and the performance work.

## Card 3: no example of the wanted output
**Problem.** Clear verb, but the output format is left to chance. Learn: provide examples. GitHub Docs: give
examples (example input, example output).

**Improved prompt** (one-shot: a single example):
```text
Write a Python function format_quote(q: Quote) -> str for trailhead/pricing.py.
It returns one line: item, days, total, and the discount in brackets.
Example: Quote(item="tent", days=7, subtotal=Decimal("126.00"), discount=Decimal("18.90"), total=Decimal("107.10"))
returns "tent x 7 days: 107.10 (saved 18.90)"
```
Add a second example with a zero discount if you want to pin that case too. That makes it few-shot.

## Card 4: a meta-instruction instead of a rule
**Problem.** Not Short, and written as a reminder instead of a requirement. GitHub Docs: state rules and
requirements directly rather than as meta-instructions.

**Improved prompt:**
```text
Return money as Decimal rounded half up to two decimal places. Do not use float.
```

## Card 5: `Now do the same for C#`
**Problem.** "The same" depends on a long chat history that changed topic three times. GitHub Docs: keep history
relevant, start a new conversation when you begin a new task. Learn: reset and provide focused context.

**Improved approach.** Start a new chat, open `src/dotnet/Trailhead.Rentals/Pricing.cs`, then:
```text
Add a static method WeekendSurcharge(string item, DateOnly start, DateOnly end) to the Pricing class in Pricing.cs.
Charge 25% of the daily rate for each charged Saturday or Sunday. The end date is not charged.
Return decimal rounded with MidpointRounding.AwayFromZero to two places.
Throw PricingException with the same codes that GetQuote uses.
```
`PricingException`, `GetQuote` and `MidpointRounding.AwayFromZero` are the names used in `Pricing.cs` in this repository.

## Card 6: long, unfocused, several questions
**Problem.** Not Short, not Single, not Specific. The most important requirement is buried. GitHub Docs: start
general, then get specific, and put the most important requirements first.

**Improved prompt:**
```text
Trailhead charges a late fee of 1.5 times the daily rate per late day (late_fee in trailhead/pricing.py).
Propose two ways to cap the late fee at the item's 7-day rental price.
For each, show the changed function and name one edge case to test.
```

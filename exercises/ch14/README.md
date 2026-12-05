# Chapter 14 exercise: fix a SQL injection and prove the fix

**Goal.** `my_search.py` builds its SQL text from user input, like `src/python/trailhead/search.py`. Use GitHub
Copilot to find the flaw and propose a fix, then **prove** the fix with tests. A fix you have not tested is a
suggestion, not a fix.

**Time.** 20 to 30 minutes. **You need.** Python 3.11 or later with pytest, and GitHub Copilot in your editor.
The database is SQLite in memory with three invented customers. Nothing leaves your machine except your prompts.

## Before you start
```bash
cd exercises/ch14
python -m pytest -q
```
You should see `7 failed, 4 passed`. The four that pass describe searches that must keep working. The seven that
fail are attacks and edge cases the current code gets wrong.

## The task
1. **Ask for a review.** Open `my_search.py`, select `find_customers` and ask Copilot Chat:
   `Analyze this code for potential security vulnerabilities and suggest fixes.`
   Read the explanation. It should name SQL injection and explain why. If it does not, ask a more specific question.
2. **See the attack yourself.** Read `test_injection_string_returns_no_rows` in `test_my_search.py`. Work out on
   paper what SQL text the input `zzz%' OR '1'='1' --` produces. Why does it return every customer?
3. **Apply a fix.** Ask for a parameterized query. Do not accept a fix that "cleans" the input by removing or
   doubling quote characters: that is easy to get wrong, and it is not what the database driver offers you.
4. **Run the tests.** Some tests probably still fail. Which ones?
5. **Ask about edge cases.** Ask: `The query uses LIKE with a bound parameter. Which characters in the user's
   input still have a special meaning, and how do I make them literal in SQLite?` Apply the answer.
6. **Run the tests again** until all pass.

## Rules
- Do not edit `test_my_search.py`, and do not delete or skip a test.
- Keep the function's signature and its result shape: a list of `(id, name, email)` tuples ordered by id.
- An empty search must still return every customer, as it does today.
- Copilot's answers vary. Judge the fix by the tests and by your own reading, not by how confident the answer sounds.

## Done when
```bash
python -m pytest -q
```
prints `11 passed`.

## Compare
The reference solution is `solutions/ch14/search_safe.py`, with more tests in `solutions/ch14/test_search_safe.py`
and recorded runs in `solutions/ch14/VERIFIED.md`.

## Second part (optional): make `busiest_days_slow` fast
1. Ask Copilot why `src/python/trailhead/stats.py` is slow, and ask for a faster version in a new file.
2. Before you look at timing, write a test that compares the new function with the old one on seeded random data,
   including ties. Equal results first, speed second.
3. Print a timing comparison. Do not assert on it: timing depends on the machine and would make the test flaky.

Reference: `solutions/ch14/stats_fast.py` and `test_stats_fast.py`.

## Reflect
- The parameterized query fixed the injection. Which failing tests did it **not** fix, and why is that a different
  problem?
- Copilot reviewed one function. What would you use to check a whole repository?

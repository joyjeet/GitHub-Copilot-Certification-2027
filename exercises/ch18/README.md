# Chapter 18 exercise: the capstone

The exercise of this chapter is the capstone project. There is no separate starter file.

1. Read the brief, the specification and the milestones in [`capstone/README.md`](../../capstone/README.md).
2. Read the cases in [`capstone/late_return_cases.json`](../../capstone/late_return_cases.json). They decide what is correct.
3. Work through the seven milestones on your own branch and keep one evidence file per milestone in `capstone/evidence/`.
4. Check your Python implementation from the repository root:

   ```bash
   python -m pytest -q solutions/ch18 --impl src/python/trailhead
   ```

   Before you write `src/python/trailhead/late_returns.py`, this command reports 1 passed and 23 errors. The one
   passing check is a data check that needs no implementation. When your implementation is correct it reports 24 passed.
5. Check your C# implementation with your own xUnit class in `src/dotnet/Trailhead.Rentals.Tests`, then run
   `dotnet test` in `src/dotnet`.
6. Score yourself with [`capstone/RUBRIC.md`](../../capstone/RUBRIC.md).

GitHub Copilot's responses vary. Your code will differ from the video and from the reference solution in
`solutions/ch18/`. Open the reference only after you finish.

Exam objectives practised: D1.4 and D1.5 (validate output, operate Copilot responsibly), D2.9 to D2.11 (agent mode,
code review, pull request summaries and instruction files), D4.4 (prompt crafting), D5.1 and D5.4 to D5.6
(generation, tests, edge cases, security improvements).

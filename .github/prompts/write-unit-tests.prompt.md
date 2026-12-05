---
name: write-unit-tests
description: Write unit tests for one Trailhead pricing function, in pytest or xUnit
argument-hint: "file or function to test, for example src/python/trailhead/pricing.py late_fee"
agent: agent
---
Write unit tests for the code the user names. If no file or function is named, ask which one to test and stop.

Follow these steps:

1. Read the function and its docstring or XML comment. List the behaviours you will test before you write code.
2. Read the conventions for the language:
   [Python](../instructions/python.instructions.md) or [C#](../instructions/csharp.instructions.md).
3. Cover, where they apply: one typical case, each boundary (1 day, 6 and 7 days, 30 and 31 days), each error code,
   and one rounding case that ends in half a cent.
4. Take expected amounts from `contract/pricing_cases.json` when a matching case exists. Otherwise show the
   arithmetic in a comment beside the assertion.
5. Add the tests to the existing test file for that language. Do not change the code under test.
6. Run the tests and report the command and the result. If a test fails, say whether the test or the code is wrong
   and wait for a decision.

Return a short summary: the behaviours covered, the behaviours left out and why, and the test command you ran.

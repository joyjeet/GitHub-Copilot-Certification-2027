# The change under review (fictional scenario)

This scenario is invented for the exercise. Trailhead Gear Rentals is a fictional company and no real team made
this change. The code it refers to is real and is in this repository.

## What happened
A developer at Trailhead Gear Rentals needed a customer search for the front-desk tool. They typed a comment in the
editor, accepted the first suggestion an AI coding assistant offered, and opened a pull request the same hour.

| Item | Where to look |
|---|---|
| The accepted function | `src/python/trailhead/search.py`, lines 26-28 (`find_customers_unsafe`) |
| The sample data used to try it | `src/python/trailhead/search.py`, lines 11-15 (`SEED`, three invented customers) |
| The only functional check in the pull request | `src/python/tests/test_inventory_search_stats.py`, lines 21-22 |
| The pull request description | "Added customer search. Generated with AI, looks good, test passes." |

The reviewer approved after reading the description. Nobody ran the function with unusual input, nobody asked
where the pattern came from, and no security tool ran on the branch.

## Your role
You are the second reviewer, asked to do a structured risk review before the feature reaches the front desk.
Use `risk_register_template.md`. You do not need GitHub Copilot for this exercise.

## Facts you may rely on
- The function builds its SQL text by joining strings with the search term (line 27).
- The three seeded names are Avery Stone, Blake Rivers and Casey O'Neil.
- `test_search_is_injectable_today` (lines 25-28 of the same test file) was added later by the course to document
  the weakness. It was not part of the fictional pull request.

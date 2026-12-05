# Model answer: risk register for the customer search change

This is one reasonable answer, not the only one. The scenario is fictional; the code and the evidence are real and
were run on 2026-12-04 (see `VERIFIED.md`).

| ID | Risk | Evidence | Who is harmed and how | Principle(s) | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|---|---|---|
| R1 | **Insecure pattern: SQL injection.** The search term is joined into the SQL text, so input can change the query. | `src/python/trailhead/search.py` line 27. `test_r1_user_input_changes_the_meaning_of_the_query`: the term `zzz%' OR '1'='1' --` returns all 3 customers. `test_r1_injection_can_read_a_column_the_function_does_not_select`: a UNION term returns the member flag. | Every customer: names, e-mail addresses and membership status can be read by anyone who can type in the search box. The company: a reportable data incident. | Privacy and security; Reliability and safety | High (well-known pattern, trivial input) | High | Replace string joining with a parameterized query (`LIKE ?`), add a test that the injection term returns no rows, and run code scanning on pull requests. | Author of the change; security champion signs off |
| R2 | **Unreliable for real names.** A surname with an apostrophe breaks the query. | `test_r2_a_real_name_with_an_apostrophe_cannot_be_searched`: searching `O'Neil` raises `sqlite3.OperationalError`, although Casey O'Neil is in the seed data (line 14). | Customers whose names contain an apostrophe cannot be found at the desk; staff see an error. | Reliability and safety; Fairness | High (one of three seeded customers) | Medium | The parameterized query from R1 also removes this failure; add `O'Neil` as a test case so it stays fixed. | Author of the change |
| R3 | **Unrepresentative sample data.** All three seeded names are short, ASCII-only, two-word, English-style names, so the search was never tried with other kinds of names. | `search.py` lines 11-15; `test_r3_sample_data_has_only_ascii_names`; `test_r3_non_ascii_names_are_matched_case_sensitively` (a search for `élodie` does not find `Élodie Brûlé`, while `avery` finds `Avery Stone`). | Customers with accented or non-Latin names, single names or long names get a worse service, and nobody notices because the data never shows it. | Fairness; Inclusiveness | Medium | Medium | Extend the test data with accented, non-Latin, single-word, hyphenated and long names; decide and document the matching rule for non-ASCII text; ask a second person to review the data set. | Product owner for the rule; author for the data |
| R4 | **Over-reliance.** The suggestion was accepted because it looked right and one happy-path test passed. Nobody asked what could go wrong. | Scenario text; `test_inventory_search_stats.py` lines 21-22 is the only functional check; `test_r4_the_only_functional_search_check_is_one_happy_path`. | The team: defects reach users, and trust in AI assistance drops after the first incident. | Accountability; Reliability and safety | High | High | Make human review with a checklist a merge requirement for AI-assisted changes; the reviewer must run the code with hostile and unusual input. | Team lead (branch protection); every reviewer |
| R5 | **No record of how the code was produced or checked.** The description says only "Generated with AI, looks good". | Pull request description in the scenario. | Future maintainers and auditors cannot tell what was reviewed. | Transparency; Accountability | Medium | Low | Pull request template with three lines: what was AI-assisted, what was verified and how, known limitations. | Team lead |
| R6 | **Pattern of unknown origin.** A common snippet may closely resemble public code. | Not checked in the scenario; no evidence of a match. This is a question to ask, not a finding. | The company, if licence terms of matching code were ignored. | Accountability; Transparency | Low | Medium | Decide the team's "suggestions matching public code" setting (block, or allow and review code references) and record the decision. | Organization owner |

## Review checklist for the next AI-assisted change
1. Can the reviewer explain what every accepted line does, without the assistant's help?
2. Did someone run the code with hostile input (quotes, wildcards, very long text) and with empty input?
3. Does the test data include people and cases unlike the author's own examples (accents, apostrophes, single names)?
4. Do automated tests cover the business rule, not only the happy path, and did they run on this branch?
5. Did a security tool (code scanning, secret scanning, dependency review) run, and were its findings read?
6. Does the pull request say what was AI-assisted, what was verified and what is still unknown?
7. Is a named person accountable for the change after it merges?

## Decision
**Request changes.** R1 alone blocks the merge: the function exposes customer data, and R2 shows it also fails for
a customer already in the sample data.

## What the exercise is meant to show
- A limitation of the tool (it can reproduce insecure patterns found in public code) becomes a **harm** only when
  people skip validation. The mitigation is human oversight plus tests and tooling, not a better prompt alone.
- Fairness and inclusiveness problems in software often start in the sample data, long before any model is involved.
- Accountability stays with people: the developer who accepted the suggestion and the reviewer who approved it.

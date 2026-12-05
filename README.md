# GitHub Copilot Certification Masterclass 2027 (GH-300) — course repository

Hands-on material for a free, independent preparation course for the GitHub Copilot certification exam (GH-300).
Not affiliated with, endorsed by or sponsored by GitHub or Microsoft.

**Status: in production (Part 1, chapters 1-6, recording December 2026).** Episode tags (`epNN-start` / `epNN-end`) are cut when
the episodes are produced.

## The sample application: Trailhead Gear Rentals (fictional)
A small rental-pricing library implemented twice, with the same rules, so every lab can be done in Python or C#.

| Path | What it is | Used in |
|---|---|---|
| `contract/pricing_cases.json` | Shared pricing cases both implementations must satisfy | chapters 13-14, capstone |
| `src/python/trailhead/pricing.py` | Pricing rules (Python) | prompting, tests, review labs |
| `src/python/trailhead/inventory.py` | Stock reservations, deliberately undocumented | documentation lab |
| `src/python/trailhead/legacy_report.py` | Deliberately old-style code with pinned behaviour | refactoring / modernization lab |
| `src/python/trailhead/search.py` | **Intentionally vulnerable** SQL query (SQLite, in memory) | security lab |
| `src/python/trailhead/stats.py` | Deliberately quadratic function | performance lab |
| `src/dotnet/Trailhead.Rentals/` | The same pricing rules and a legacy class in C# | C# variants of the labs |
| `exercises/chNN/` and `solutions/chNN/` | One exercise per chapter with a checked solution | every chapter |

All names, customers, e-mail addresses and prices are invented. `example.com` addresses are reserved for documentation.

## Run the tests
```bash
# Python 3.11 or later
cd src/python
python -m venv .venv && . .venv/bin/activate     # Windows: .venv\Scripts\activate
python -m pip install pytest
python -m pytest -q
```
```bash
# .NET SDK 10
cd src/dotnet
dotnet test
```
Recorded on 2026-12-04 (macOS, Python 3.15.2, pytest 9.2.0, .NET SDK 10.0.107): `23 passed` (Python) and
`Passed! - Failed: 0, Passed: 14, Skipped: 0, Total: 14` (C#).

## What you need for the Copilot labs
A GitHub account with access to GitHub Copilot and a supported editor. Organization-administration topics (policies,
audit log, REST API, content exclusion) are demonstrated in the videos; you need organization-owner rights and a
Copilot Business or Enterprise plan to repeat them, so those labs are marked as optional.

GitHub Copilot's responses vary. Wherever a lab says "ask Copilot", your result will differ from the video. The tests
in this repository are how you check a result, whatever Copilot produced.

## Licence
Code and tests: [MIT](LICENSE). Original educational content: [CC BY 4.0](LICENSE-CONTENT.md).
Third-party development dependencies keep their own licences: pytest (MIT), xunit (Apache-2.0), Microsoft.NET.Test.Sdk (MIT).

Practice questions in this course are independent preparation material, not official exam questions.


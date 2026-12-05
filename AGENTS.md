# Instructions for coding agents

This repository is the sample application for a GitHub Copilot certification course. Trailhead Gear Rentals is a
fictional company and all data is invented.

## Before you change anything
- Read `README.md` for the layout and the reason some files are flawed on purpose.
- Read `contract/pricing_cases.json`. It is the source of truth for pricing behaviour.

## How to verify your work
- Python: `cd src/python && python -m pytest -q`
- C#: `cd src/dotnet && dotnet test`
- An exercise: `python -m pytest -q exercises/chNN` from the repository root.
- Do not report a task as complete while a test you can run is failing. Report the failure instead.

## Boundaries
- Keep a change small and inside the files the task names.
- Change a pricing rule in Python and in C#, or in neither.
- Do not edit `contract/pricing_cases.json`, `solutions/` or the files that are flawed on purpose (`search.py`,
  `stats.py`, `legacy_report.py`, `LegacyInvoice.cs`) unless the task asks for it.
- Do not add dependencies, network calls, credentials or real personal data.
- Ask before you delete a file or rewrite a test.

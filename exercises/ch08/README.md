# Chapter 8 exercise: let agent mode build a feature, with tests as the stop condition

Trailhead Gear Rentals is fictional. Copilot's responses vary, so your session will not look like the video.
The tests are how you check the result, whatever Copilot produced.

## The task
Customers want to rent several items together. Two starter files in this folder raise `NotImplementedError`:

| File | What it must do |
|---|---|
| `bundle.py` | `bundle_quote(items, start, end, member=False)` prices every item with `trailhead.pricing.quote`, sums the totals, and takes 5% off (rounded half up to cents) when the bundle has three or more items. An empty list raises `PricingError` with the code `EMPTY_BUNDLE`. |
| `receipt.py` | `format_receipt(bundle)` returns one line per item, a `Bundle discount:` line only when the discount is not zero, and a final `Total:` line. |

The stop condition is this command, run from the repository root. It fails 9 tests before you start:

```bash
python -m pytest -q solutions/ch08 --impl exercises/ch08
```

## Steps
1. Open the repository folder in your editor, open Copilot Chat and select **Agent**.
2. Give the agent the task and the stop condition in one prompt, for example:
   `Implement bundle_quote in exercises/ch08/bundle.py and format_receipt in exercises/ch08/receipt.py. Follow the rules in the two docstrings and reuse trailhead.pricing. Do not edit anything under src/ or solutions/. Run "python -m pytest -q solutions/ch08 --impl exercises/ch08" and keep going until all 9 tests pass.`
3. Read every terminal command before you approve it. Reject anything that is not needed for this task.
4. Review the pending edits file by file. Keep what is correct and undo what is not.
5. Delegate one research question to a subagent, for example:
   `Use a subagent to find every place in src/python and src/dotnet that rounds money, without changing files. Return the file paths and the rounding rule in five lines or fewer.`
   Note how much text comes back to the main chat compared with what the subagent had to read.
6. Connect the Microsoft Learn MCP server (`.mcp.json` in the repository root already defines it) and ask one
   documentation question that names the server. Expand the tool call and check that the server was really called.
7. Open the sessions list, rename or find your session, and note where you would resume it tomorrow.

## Constraints
- Do not edit `src/`, `contract/` or `solutions/`. The agent must not edit them either: tell it so.
- Money is `Decimal`. Errors use `PricingError` with a stable code.
- You approve commands. Do not switch on automatic approval for this exercise.

## Done when
- The stop-condition command reports `9 passed`.
- You can name one edit you kept, one command you approved, and what the subagent returned.
- You can say which file would hold a shared MCP server definition and why no secret belongs in it.

The reference implementation is in `solutions/ch08/` (one correct answer, written by hand).

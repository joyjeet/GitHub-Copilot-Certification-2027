# Chapter 11 solution: what was verified, and how

Recorded 2026-12-04.

## Nothing to execute for the worksheet
The exercise is a worksheet. There is no code to run and no test. The model answer in
`trace_model_answer.md` was checked sentence by sentence against the official pages listed in its "Sources"
section, as fetched on 2026-12-04. It summarizes documentation; it is not a network capture, and nobody inspected
Copilot traffic for this course.

## The two optional connectivity commands
Run here on macOS without any sign-in, HTTP status only:

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://copilot-proxy.githubusercontent.com/_ping
curl -s -o /dev/null -w "%{http_code}\n" https://api.githubcopilot.com/_ping
```
Output:
```text
200
200
```
The worksheet uses the `curl --verbose` form from GitHub Docs. The verbose form was not captured here; its output
depends on your network, proxy and curl version.

## Not verified here
- The Copilot settings page (Suggestions matching public code, "Allow GitHub to use my data for AI model
  training") was not opened: that needs a signed-in account. The setting names are quoted from GitHub Docs.
- The GitHub Copilot Trust Center and the Copilot product-specific legal terms were not read.
- Retention for individual plans is not stated in the pages read, so the model answer says "not documented".

## Note on a cross-reference in the sample application
`src/python/trailhead/search.py` and `stats.py` mention `solutions/ch11/search_safe.py` and
`solutions/ch11/stats_fast.py`. Those files belong to the security and performance lab, which is not this
chapter. They are not provided here.

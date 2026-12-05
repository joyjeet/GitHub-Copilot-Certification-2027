# Chapter 11 exercise: trace the request

Exam objectives practised: D3.1 data usage, flow and sharing; D3.2 input processing and prompt building;
D3.3 proxy filtering and post-processing.

This is a paper exercise. You need no Copilot subscription to complete it. An optional check at the end uses
`curl` and your own Copilot settings page.

## What to do
1. Open `trace_worksheet.md`.
2. For each of the four scenarios, fill in the five columns:
   - **Leaves the editor**: what is gathered and sent with the prompt.
   - **Inbound checks**: what happens before the model sees the prompt.
   - **Outbound checks**: what happens to the model's response before you see it.
   - **Comes back**: what you receive, and what can be cut or dropped.
   - **Kept or used afterwards**: retention and model-training use, **for the plan named in the scenario**.
3. For every cell, write the source: `Learn` (the Microsoft Learn module), `Docs` (GitHub Docs), `FAQ` or
   `Changelog`. If you cannot name an official source, write `not documented` instead of guessing.
4. Mark each place where the Learn module and the current GitHub pages say different things.
5. Compare with `solutions/ch11/trace_model_answer.md`.

## Rules
- Use the step names of the Learn unit "GitHub Copilot user prompt process flow" for the flow.
- Do not write numbers for context-window size as fact: the official sources disagree (see the chapter).
- Do not assume that a statement about Copilot Business also holds for Copilot Free or Copilot Pro.

## Optional checks on your own machine
These read information only. They change nothing.

```bash
curl --verbose https://copilot-proxy.githubusercontent.com/_ping
curl --verbose https://api.githubcopilot.com/_ping
```
GitHub Docs lists these two commands for testing a network path to Copilot. A blocked or intercepted connection
shows up here as a TLS or proxy error.

Then open your Copilot settings on GitHub (profile picture, then **Copilot settings**) and note, without changing
anything:
- the value of **Suggestions matching public code** (or the note that your organization controls it);
- whether **Allow GitHub to use my data for AI model training** is shown. GitHub Docs says it is not displayed for
  accounts with a Copilot Business or Copilot Enterprise licence.

## Done when
- All 20 cells have an answer and a source.
- You have marked at least three Learn-versus-current differences.
- You can draw the inbound and outbound flow from memory.

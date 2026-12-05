# Chapter 16 exercise — Triage six Copilot support tickets

**Exam objectives:** D6.4, D6.3, D6.2 · **Time:** about 20 minutes · **Needs Copilot:** no (a paper exercise;
an optional connection check at the end needs only `curl`)

## Scenario
You run the developer-experience desk at Trailhead Gear Rentals (fictional). Six tickets arrive on one morning.
For each ticket write down, in `exercises/ch16/my-triage.md`:

1. the most likely cause,
2. the **first** check you would make (where exactly you would look),
3. the fix, and who is able to make it (the developer, a repository administrator, an organization owner, or IT).

| # | Ticket |
|---|---|
| 1 | "Inline suggestions work in `pricing.py` but never appear in `contract/pricing_cases.json`. I have a Copilot Business seat." |
| 2 | "Copilot completes my Python but does nothing in any YAML file, in every repository, also in my personal projects." |
| 3 | "After I joined the office VPN the extension says it could not connect to the server: `read ECONNRESET`." |
| 4 | "My log shows `unable to verify the first certificate`. A colleague told me to switch off certificate checks." |
| 5 | "I want to see which public repository a suggestion matched, but my settings page does not let me change *Suggestions matching public code*." |
| 6 | "Copilot generated a 40-line function for the invoice module. Legal asks: who owns it, and who is responsible if it copies licensed code?" |

## Optional connection check (documented by GitHub)
```bash
curl --verbose https://copilot-proxy.githubusercontent.com/_ping
```
If you are able to connect, you should receive an HTTP 200 response. For chat problems use
`https://api.githubcopilot.com/_ping` instead. Your network decides the result, so the course does not show "the" output.

## Compare
Open `solutions/ch16/ANSWERS.md` only after you wrote all six rows. Each answer links the official page it comes from.

## Hints
- Two tickets look the same ("no suggestions in some files") but have different owners: one is an organization
  rule, one is a personal editor setting.
- For ticket 4, the documentation contains a warning. Find it before you answer.
- For ticket 6, separate three questions: ownership, responsibility, and what the public code filter does.

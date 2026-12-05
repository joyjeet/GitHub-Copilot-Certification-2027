# Chapter 9 exercise: generate a test-runner script with GitHub Copilot CLI

Trailhead Gear Rentals is fictional. Copilot's responses vary, so your script will not match the reference.
The check is how you decide whether to keep it.

## The task
Ask GitHub Copilot CLI (the `copilot` command) to write `exercises/ch09/run-tests.sh`, a script that runs the
Python and the .NET tests of this repository. Review the script before it is written and before it is run.

## Contract for the script
| Requirement | Detail |
|---|---|
| Options | `--python-only`, `--dotnet-only`, `--help`. No option runs both suites. |
| Output | Prints `Python tests: PASS` or `Python tests: FAIL`, and `.NET tests: PASS` or `.NET tests: FAIL`. |
| Exit status | `0` when every selected suite passed, `1` when a suite failed, `2` for an unknown option. |
| Interpreter | Uses the `PYTHON` environment variable when it is set, otherwise `python3`. |
| Location | Works from any current directory: it finds the folder that contains `src/python` above itself. |
| Safety | Only runs tests. No `rm -rf`, no `git push`, no `sudo`, no downloads. |

## Steps
1. In a terminal, change to the repository root and start an interactive session with `copilot`.
   Confirm folder trust for this session only.
2. Reference the files that describe the task, for example:
   `Read @exercises/ch09/README.md and @README.md. Write exercises/ch09/run-tests.sh that meets the contract. Show me the script before you write it.`
3. When Copilot asks for permission to write the file or to run a command, read the request. Choose the option
   that approves this one action. Do not approve a tool for the whole session in this exercise.
4. If the script is not what you want, reject the request and tell Copilot what to change, for example:
   `Continue the previous task but include usage instructions in the script.`
5. Leave the session with `/exit`. Then check the script:

```bash
python -m pytest -q solutions/ch09 --impl exercises/ch09
```

6. Resume the same session with `copilot --continue` and ask for a PowerShell version, `exercises/ch09/run-tests.ps1`.
7. Try one programmatic call that changes nothing:
   `copilot -p "Summarize what @scripts/run-tests.sh does in three bullet points" -s`

## Constraints
- Start Copilot CLI in the repository folder, not in your home directory.
- Do not use `--allow-all-tools`, `--allow-all` or `/yolo` in this exercise.
- Read a generated script completely before you run it.

## Done when
- The check reports `5 passed` for your script.
- You can explain every line of your script.
- You resumed a session once and ran one `-p` prompt.

The reference scripts are `scripts/run-tests.sh` and `scripts/run-tests.ps1` (one correct answer, written by hand).

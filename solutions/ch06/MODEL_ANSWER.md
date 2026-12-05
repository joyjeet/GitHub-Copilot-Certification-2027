# Chapter 6 model answer

This describes what to look for and why. It does **not** quote Copilot output: responses vary, and no product
session was run when this file was written (see `VERIFIED.md`).

Sources:
- Prompt engineering for GitHub Copilot: https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering
- GitHub Copilot user prompt process flow: https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/3-github-copilot-user-prompt-process-flow
- Prompt engineering foundations and best practices: https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/2-prompt-engineering-foundations-best-practices
- GitHub Copilot Chat cheat sheet: https://docs.github.com/en/copilot/reference/chat-cheat-sheet
- Asking GitHub Copilot questions in your IDE: https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/chat-with-copilot/chat-in-ide

## Experiment 1: neighbouring tabs
What the documentation says: for code completions, "open any relevant files and close irrelevant ones. Copilot
uses your open files to understand your request" (GitHub Docs). The Learn module lists "information about
adjacent open tabs" among the context details gathered with the prompt, next to the code before and after the
cursor and the file name and type.

What to look for:
- Run A has only a file name, a docstring and your comment. Any rate table in the suggestion is invented.
- Run B gives Copilot a neighbouring file with float money, camelCase names and `-1` for unknown items. A
  suggestion that copies those conventions fails the test with "money must be a Decimal, not a float" or on the
  error-code check.
- Run C gives it the real module. A suggestion that reuses `DAILY_RATES`, `Decimal` and `PricingError` has a
  good chance of passing. If it does not, iterate: add one example to the comment and try again.

If you see no difference between the runs, that is a valid observation. Context raises the chance of a fitting
suggestion; it does not fix the result. Log it and repeat run B and run C once.

## Experiment 2: selection
GitHub Docs: avoid ambiguous terms such as "this", and "highlight the code that you want Copilot to reference".
With nothing selected, "this" has to be guessed (often the whole active file). With `late_fee` selected the
question has one clear target. The `#selection` chat variable names the same context explicitly.

## Experiment 3: attached context
The references list ("Used n references") shows which files were used for the response. With the contract file
attached, look for the case named "member and weekly: only the larger discount applies". Without it, Copilot
has to work from `pricing.py` or guess. Chat variables start with `#`; chat participants start with `@`; slash
commands start with `/`.

## Experiment 4: chat history
Conversational surfaces use your conversation history as context (GitHub Docs, "Keep history relevant"). After
three pricing questions, "Make it safer." is ambiguous twice: "it" has no clear target, and the history points at
pricing. The new chat with a focused prompt removes the stale history and names the file and the function.
The Learn module gives the same advice in other words: summarize context when conversations become lengthy, and
reset with focused context for new features.

## Experiment 5: where each context source enters the flow
All three belong to inbound step 1, "secure prompt transmission and context gathering". Context is collected in
the editor and sent with the prompt over HTTPS. The proxy filter (step 2) and the toxicity filter (step 3) come
after that, before the model generates code (step 4).

## Two ways to add context, two ways to remove it
- Add: open the relevant file; select code; attach a file or use a `#` chat variable; write a comment with details.
- Remove: close irrelevant tabs; start a new chat when the topic changes; clear the selection; delete a stale
  suggestion and re-prompt.

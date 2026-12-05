# Chapter 8: what was verified

Checked on 2026-12-04 (macOS, Python 3.15.2, pytest 9.2.0), from the `course_repo` folder.

## Reference implementation
Command:

```
python -m pytest -q solutions/ch08 -p no:cacheprovider
```

Last lines of the real output:

```
.........                                                                [100%]
9 passed in 0.05s
```

## Starter files (the stop condition before the agent starts)
Command:

```
python -m pytest -q solutions/ch08 --impl exercises/ch08 -p no:cacheprovider
```

Last line of the real output:

```
9 failed in 0.07s
```

All nine fail with `NotImplementedError`, which is intended: the agent's job is to make them pass.

## `.mcp.json`
The file was parsed as JSON without errors. Its format (`mcpServers`, `type: http`, `url`, `tools`) follows the
"Portable configuration" section of https://code.visualstudio.com/docs/agents/reference/mcp-configuration and the
per-repository section of
https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers (both read 2026-12-04).

## Not verified here
The product steps were NOT run: agent mode, the subagent, the MCP connection to
`https://learn.microsoft.com/api/mcp` and the sessions list all need a signed-in GitHub Copilot session in an
editor. No Copilot output in the chapter is quoted as fact. These steps must be recorded by the course owner.

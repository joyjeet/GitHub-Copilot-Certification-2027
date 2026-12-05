"""Format check and a SIMPLE path-matching approximation for repository-level content exclusion lists.

Teaching aid only. GitHub's own matcher is the authority (fnmatch patterns, case insensitive):
https://docs.github.com/en/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot

Rules implemented here, taken from the documented examples:
- a line is a comment (#), blank, or  - "PATTERN"
- a pattern that starts with "/" is anchored at the repository root
- a pattern without any "/" matches a file name in any folder
- "**" crosses folder boundaries, "*" and "?" stay inside one path segment
"""
from __future__ import annotations

import re
from pathlib import Path

LINE = re.compile(r'^- "([^"]+)"\s*$')


def read_patterns(path: str | Path) -> list[str]:
    """Return the patterns in the file. Raise ValueError for a line that is not in the documented format."""
    patterns = []
    for number, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        match = LINE.match(line)
        if not match:
            raise ValueError(f'line {number}: expected - "PATH", got: {raw!r}')
        patterns.append(match.group(1))
    return patterns


def _to_regex(pattern: str) -> str:
    out = []
    i = 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out.append("(?:.*/)?")
            i += 3
        elif pattern.startswith("**", i):
            out.append(".*")
            i += 2
        elif pattern[i] == "*":
            out.append("[^/]*")
            i += 1
        elif pattern[i] == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return "".join(out)


def is_excluded(repo_path: str, patterns: list[str]) -> bool:
    """True if repo_path (relative to the repository root, forward slashes) matches any pattern."""
    repo_path = repo_path.lstrip("/")
    name = repo_path.rsplit("/", 1)[-1]
    for pattern in patterns:
        regex = _to_regex(pattern)
        if pattern.startswith("/"):
            target = "/" + repo_path
        elif "/" not in pattern:
            target = name
        else:
            target = repo_path
        if re.fullmatch(regex, target, flags=re.IGNORECASE):
            return True
    return False

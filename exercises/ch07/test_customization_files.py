"""Checks for the Chapter 7 exercise. Run from the repository root:  python -m pytest -q exercises/ch07

These tests check the FORM of the customization files (location, frontmatter keys, glob patterns). They cannot check
whether GitHub Copilot follows the instructions: that needs the product, and its responses vary.
"""
import re
from pathlib import Path


def frontmatter(path: Path) -> tuple[dict[str, str], str]:
    """Split a Markdown file into its YAML frontmatter (simple `key: value` lines only) and its body."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text
    header, _, body = text[4:].partition("\n---\n")
    keys = {}
    for line in header.splitlines():
        key, sep, value = line.partition(":")
        if sep:
            keys[key.strip()] = value.strip().strip("\"'")
    return keys, body


def glob_matches(patterns: str, path: str) -> bool:
    """True if `path` matches one of the comma-separated glob patterns (`**` crosses folders, `*` does not)."""
    for pattern in (p.strip() for p in patterns.split(",")):
        regex = ""
        i = 0
        while i < len(pattern):
            if pattern.startswith("**/", i):
                regex += "(?:.*/)?"
                i += 3
            elif pattern.startswith("**", i):
                regex += ".*"
                i += 2
            elif pattern[i] == "*":
                regex += "[^/]*"
                i += 1
            elif pattern[i] == "?":
                regex += "[^/]"
                i += 1
            else:
                regex += re.escape(pattern[i])
                i += 1
        if re.fullmatch(regex, path):
            return True
    return False


PY_SOURCE = "src/python/trailhead/pricing.py"
PY_TEST = "src/python/tests/test_pricing.py"
CS_SOURCE = "src/dotnet/Trailhead.Rentals/Pricing.cs"
CS_TEST = "src/dotnet/Trailhead.Rentals.Tests/PricingTests.cs"


# ---- the files created in the chapter lab -------------------------------------------------------------------------
def test_repository_wide_instructions_are_plain_markdown(repo):
    keys, body = frontmatter(repo / ".github" / "copilot-instructions.md")
    assert keys == {}, "copilot-instructions.md needs no frontmatter"
    assert "python -m pytest" in body and "dotnet test" in body


def test_path_specific_files_are_scoped_by_language(repo):
    py, _ = frontmatter(repo / ".github" / "instructions" / "python.instructions.md")
    cs, _ = frontmatter(repo / ".github" / "instructions" / "csharp.instructions.md")
    assert glob_matches(py["applyTo"], PY_SOURCE) and glob_matches(py["applyTo"], PY_TEST)
    assert not glob_matches(py["applyTo"], CS_SOURCE)
    assert glob_matches(cs["applyTo"], CS_SOURCE) and glob_matches(cs["applyTo"], CS_TEST)
    assert not glob_matches(cs["applyTo"], PY_SOURCE)


def test_review_standards_are_hidden_from_the_cloud_agent(repo):
    keys, body = frontmatter(repo / ".github" / "instructions" / "review.instructions.md")
    assert glob_matches(keys["applyTo"], PY_SOURCE) and glob_matches(keys["applyTo"], CS_SOURCE)
    assert keys["excludeAgent"] == "cloud-agent"
    assert "## Security and privacy" in body


def test_prompt_file_has_documented_frontmatter(repo):
    path = repo / ".github" / "prompts" / "write-unit-tests.prompt.md"
    keys, body = frontmatter(path)
    assert path.name.endswith(".prompt.md")
    assert keys["name"] == "write-unit-tests"
    assert keys["description"]
    assert keys["agent"] in {"ask", "agent", "plan"}
    assert set(keys) <= {"name", "description", "argument-hint", "agent", "model", "tools"}
    assert "../instructions/python.instructions.md" in body


def test_agents_file_is_at_the_repository_root(repo):
    keys, body = frontmatter(repo / "AGENTS.md")
    assert keys == {}
    assert "dotnet test" in body


# ---- your file ----------------------------------------------------------------------------------------------------
def test_your_file_matches_python_tests_only(learner_file):
    keys, _ = frontmatter(learner_file)
    assert "applyTo" in keys, "add an applyTo key to the frontmatter"
    assert glob_matches(keys["applyTo"], PY_TEST)
    assert glob_matches(keys["applyTo"], "exercises/ch04/test_rental_summary.py")
    assert not glob_matches(keys["applyTo"], PY_SOURCE)
    assert not glob_matches(keys["applyTo"], CS_TEST)


def test_your_file_has_short_specific_rules(learner_file):
    _, body = frontmatter(learner_file)
    rules = [line for line in body.splitlines() if line.startswith("- ")]
    assert "TODO" not in learner_file.read_text(encoding="utf-8"), "replace every TODO"
    assert len(rules) >= 3, "write at least three rules as a bulleted list"
    assert "pytest" in body, "name the test command"
    assert len(body.splitlines()) <= 40, "keep the file short"


def test_glob_helper_follows_the_documented_examples():
    assert glob_matches("src/*.py", "src/foo.py") and not glob_matches("src/*.py", "src/foo/bar.py")
    assert glob_matches("src/**/*.py", "src/foo.py") and glob_matches("src/**/*.py", "src/foo/bar/baz.py")
    assert glob_matches("**/*.ts,**/*.tsx", "web/app.tsx") and not glob_matches("**/*.ts,**/*.tsx", "web/app.js")
    assert glob_matches("**/subdir/**/*.py", "subdir/foo.py") and not glob_matches("**/subdir/**/*.py", "foo.py")

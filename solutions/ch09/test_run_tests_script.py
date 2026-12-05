"""Checks any run-tests.sh against the contract in exercises/ch09/README.md.

Needs bash (macOS, Linux, WSL or Git Bash). The .NET suite is not started by these checks, so they stay fast;
run the script without options to check both suites.
"""
import os
import shutil
import subprocess
import sys

import pytest

pytestmark = pytest.mark.skipif(shutil.which("bash") is None, reason="bash is not installed")


def run(script, *args, python=sys.executable):
    env = dict(os.environ, PYTHON=python)
    return subprocess.run(["bash", str(script), *args], capture_output=True, text=True, env=env, timeout=300)


def test_help_explains_usage_and_exits_zero(script):
    result = run(script, "--help")
    assert result.returncode == 0
    assert "usage" in result.stdout.lower()
    assert "--python-only" in result.stdout


def test_unknown_option_is_a_usage_error(script):
    result = run(script, "--delete-everything")
    assert result.returncode == 2
    assert "PASS" not in result.stdout


def test_python_only_runs_the_python_suite_and_reports_it(script):
    result = run(script, "--python-only")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Python tests: PASS" in result.stdout
    assert ".NET tests" not in result.stdout


def test_a_failing_suite_gives_a_nonzero_exit_status(script):
    result = run(script, "--python-only", python="false")     # the `false` command stands in for a failing run
    assert result.returncode == 1
    assert "Python tests: FAIL" in result.stdout


def test_script_does_not_contain_destructive_commands(script):
    text = script.read_text()
    for risky in ("rm -rf", "git push", "git reset --hard", "sudo ", "curl ", "wget "):
        assert risky not in text, f"the script should not contain {risky!r}"

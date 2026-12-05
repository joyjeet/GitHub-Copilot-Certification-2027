"""Chapter 15: check a repository-level content exclusion list.

By default the reference solution is checked. To check your own file:
    EXCLUSIONS_FILE=exercises/ch15/my-exclusions.yml python -m pytest -q solutions/ch15
"""
import os
from pathlib import Path

import pytest

from check_exclusions import is_excluded, read_patterns

REPO = Path(__file__).resolve().parents[2]
TARGET = Path(os.environ.get("EXCLUSIONS_FILE", REPO / "solutions" / "ch15" / "exclusions.yml"))
if not TARGET.is_absolute():
    TARGET = REPO / TARGET

MUST_BE_EXCLUDED = [
    "secrets/payment-provider.key",
    "secrets/staging/api-token.txt",
    ".env",
    "src/python/.env",
    "deploy/certs/server.pem",
    "CERT.PEM",
    "contract/pricing_cases.json",
]
MUST_STAY_AVAILABLE = [
    "README.md",
    "src/python/trailhead/pricing.py",
    "src/python/tests/test_pricing.py",
    "src/dotnet/Trailhead.Rentals/Pricing.cs",
    "docs/admin/editor-settings.jsonc",
]


@pytest.fixture(scope="module")
def patterns():
    return read_patterns(TARGET)


def test_file_uses_the_documented_line_format(patterns):
    assert patterns, f"{TARGET} contains no exclusion paths yet"


@pytest.mark.parametrize("path", MUST_BE_EXCLUDED)
def test_sensitive_paths_are_excluded(patterns, path):
    assert is_excluded(path, patterns), f"{path} should be excluded"


@pytest.mark.parametrize("path", MUST_STAY_AVAILABLE)
def test_ordinary_paths_stay_available(patterns, path):
    assert not is_excluded(path, patterns), f"{path} should stay available to Copilot"


def test_checker_matches_the_documented_examples():
    documented = ["/src/some-dir/kernel.rs", "secrets.json", "secret*", "*.cfg", "/scripts/**"]
    assert is_excluded("src/some-dir/kernel.rs", documented)
    assert is_excluded("any/folder/secrets.json", documented)
    assert is_excluded("lib/secret-store.py", documented)
    assert is_excluded("config/app.cfg", documented)
    assert is_excluded("scripts/release/publish.sh", documented)
    assert not is_excluded("src/other-dir/kernel.rs", documented)
    assert not is_excluded("tools/scripts/run.sh", documented)


def test_a_line_outside_the_format_is_rejected(tmp_path):
    bad = tmp_path / "bad.yml"
    bad.write_text("- /secrets/**\n", encoding="utf-8")
    with pytest.raises(ValueError):
        read_patterns(bad)

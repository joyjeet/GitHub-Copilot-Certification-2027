"""Chapter 17: tests for inactive_seats(). Uses the fictional sample file; never calls the API.

By default the reference solution is tested. To test your own file:
    EXERCISE_DIR=exercises/ch17 python -m pytest -q solutions/ch17
"""
import importlib.util
import json
import os
from datetime import date
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
_dir = Path(os.environ.get("EXERCISE_DIR", REPO / "solutions" / "ch17"))
if not _dir.is_absolute():
    _dir = REPO / _dir
_spec = importlib.util.spec_from_file_location("seat_report_under_test", _dir / "seat_report.py")
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
inactive_seats = _module.inactive_seats
TODAY = date(2026, 12, 4)


@pytest.fixture(scope="module")
def sample():
    return json.loads((REPO / "exercises" / "ch17" / "sample_seats.json").read_text(encoding="utf-8"))


def test_sample_reports_the_three_unused_seats(sample):
    assert inactive_seats(sample, TODAY) == ["bao-trailhead", "chidi-trailhead", "farah-trailhead"]


def test_recent_activity_is_not_reported(sample):
    assert "ana-trailhead" not in inactive_seats(sample, TODAY)


def test_pending_cancellation_is_skipped(sample):
    assert "dana-trailhead" not in inactive_seats(sample, TODAY)


def test_new_seat_without_activity_gets_time(sample):
    assert "emre-trailhead" not in inactive_seats(sample, TODAY)


def test_exactly_thirty_days_counts_as_unused(sample):
    # farah-trailhead was last active on 2026-11-04, exactly 30 days before 2026-12-04.
    assert "farah-trailhead" in inactive_seats(sample, TODAY, days=30)
    assert "farah-trailhead" not in inactive_seats(sample, TODAY, days=31)


def test_longer_window_reports_fewer_seats(sample):
    assert inactive_seats(sample, TODAY, days=90) == ["chidi-trailhead"]


def test_empty_response_returns_an_empty_list():
    assert inactive_seats({"total_seats": 0, "seats": []}, TODAY) == []

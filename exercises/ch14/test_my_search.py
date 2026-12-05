"""Finish line for the Chapter 14 exercise. Part 1 passes on the starter; Part 2 fails until the fix is in."""
import pytest

from my_search import find_customers
from trailhead.search import open_db

INJECTION = "zzz%' OR '1'='1' --"      # the string from src/python/tests/test_inventory_search_stats.py


@pytest.fixture
def conn():
    connection = open_db()
    yield connection
    connection.close()


# ---- Part 1: behaviour that must not change -----------------------------------------------------

def test_search_by_part_of_a_name(conn):
    assert find_customers(conn, "Rivers") == [(2, "Blake Rivers", "blake@example.com")]


def test_search_ignores_case(conn):
    assert [row[1] for row in find_customers(conn, "avery")] == ["Avery Stone"]


def test_empty_search_returns_everyone_in_id_order(conn):
    assert [row[0] for row in find_customers(conn, "")] == [1, 2, 3]


def test_no_match_returns_an_empty_list(conn):
    assert find_customers(conn, "Zoltan") == []


# ---- Part 2: the fix (fails on the starter) -------------------------------------------------------

def test_injection_string_returns_no_rows(conn):
    assert find_customers(conn, INJECTION) == []


@pytest.mark.parametrize("attack", ["' OR 1=1 --", "x' UNION SELECT id, email, name FROM customers --"])
def test_other_injection_attempts_return_no_rows(conn, attack):
    assert find_customers(conn, attack) == []


def test_a_name_with_an_apostrophe_can_be_found(conn):
    assert [row[1] for row in find_customers(conn, "O'Neil")] == ["Casey O'Neil"]


@pytest.mark.parametrize("wildcard", ["%", "_", "A%y"])
def test_like_wildcards_are_treated_as_text(conn, wildcard):
    assert find_customers(conn, wildcard) == []

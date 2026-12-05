"""Prove the fix: the injection string that returns every row from the legacy function returns none
from the safe one, and ordinary searches still work."""
import sqlite3

import pytest

from search_safe import QUERY, escape_like, find_customers
from trailhead.search import find_customers_unsafe, open_db

# The same string as test_search_is_injectable_today in src/python/tests/test_inventory_search_stats.py.
INJECTION = "zzz%' OR '1'='1' --"


@pytest.fixture
def conn():
    connection = open_db()
    yield connection
    connection.close()


def names(rows):
    return [row[1] for row in rows]


def test_the_legacy_function_is_still_injectable(conn):
    assert len(find_customers_unsafe(conn, INJECTION)) == 3


def test_injection_string_returns_no_rows(conn):
    assert find_customers(conn, INJECTION) == []


@pytest.mark.parametrize("attack", [
    "' OR 1=1 --",
    "x' UNION SELECT id, email, name FROM customers --",
    "x'; DROP TABLE customers; --",
    "\\' OR 1=1 --",
])
def test_other_injection_attempts_are_treated_as_text(conn, attack):
    assert find_customers(conn, attack) == []
    assert conn.execute("SELECT COUNT(*) FROM customers").fetchone() == (3,)


def test_normal_search_still_works(conn):
    assert names(find_customers(conn, "Rivers")) == ["Blake Rivers"]
    assert find_customers(conn, "Rivers") == find_customers_unsafe(conn, "Rivers")
    assert find_customers(conn, "Avery") == [(1, "Avery Stone", "avery@example.com")]


def test_search_ignores_case_like_the_legacy_function(conn):
    assert names(find_customers(conn, "rivers")) == names(find_customers_unsafe(conn, "rivers")) == ["Blake Rivers"]


def test_results_are_ordered_by_id(conn):
    assert names(find_customers(conn, "e")) == ["Avery Stone", "Blake Rivers", "Casey O'Neil"]


def test_empty_search_returns_everyone_as_before(conn):
    assert find_customers(conn, "") == find_customers_unsafe(conn, "")
    assert len(find_customers(conn, "")) == 3


def test_no_match_returns_an_empty_list(conn):
    assert find_customers(conn, "Zoltan") == []


def test_apostrophe_in_a_name_now_works(conn):
    """A second, visible symptom of the same bug: the legacy function cannot search for O'Neil at all."""
    with pytest.raises(sqlite3.OperationalError):
        find_customers_unsafe(conn, "O'Neil")
    assert names(find_customers(conn, "O'Neil")) == ["Casey O'Neil"]


@pytest.mark.parametrize("wildcard", ["%", "_", "A%y", "Blake_Rivers", "%%"])
def test_like_wildcards_are_literal(conn, wildcard):
    assert find_customers(conn, wildcard) == []


def test_wildcard_characters_can_be_found_when_they_are_in_the_data(conn):
    conn.execute("INSERT INTO customers VALUES (4, '100% Outdoors_Club \\ Co', 'club@example.com', 0)")
    assert names(find_customers(conn, "100%")) == ["100% Outdoors_Club \\ Co"]
    assert names(find_customers(conn, "s_C")) == ["100% Outdoors_Club \\ Co"]
    assert names(find_customers(conn, "\\ Co")) == ["100% Outdoors_Club \\ Co"]


def test_escape_like():
    assert escape_like("50%_off\\now") == "50\\%\\_off\\\\now"
    assert escape_like("plain") == "plain"


def test_the_sql_text_is_a_constant_with_one_placeholder():
    assert QUERY.count("?") == 1
    assert "%" not in QUERY and "+" not in QUERY and "{" not in QUERY

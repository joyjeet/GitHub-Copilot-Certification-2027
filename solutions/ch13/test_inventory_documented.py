"""The documented copy must behave exactly like the original, and every public name must have a docstring."""
import ast
import doctest
import inspect
from datetime import date
from pathlib import Path

import pytest

import inventory_documented as documented
from trailhead import inventory as original


def _code_without_docstrings(path: Path) -> str:
    """Return the module's syntax tree as text with all docstrings removed (comments are not part of the tree)."""
    tree = ast.parse(path.read_text())
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) \
                    and isinstance(body[0].value.value, str):
                node.body = body[1:] or [ast.Pass()]
    return ast.dump(tree)


def test_only_documentation_was_added():
    assert _code_without_docstrings(Path(documented.__file__)) == _code_without_docstrings(Path(original.__file__))


def test_every_public_name_has_a_docstring():
    assert documented.__doc__
    for cls in (documented.OutOfStock, documented.Inventory):
        assert inspect.getdoc(cls), cls.__name__
    for name in ("__init__", "available", "reserve", "release"):
        assert getattr(documented.Inventory, name).__doc__, name


def test_docstring_example_runs():
    assert doctest.testmod(documented).failed == 0


@pytest.mark.parametrize("module", [original, documented], ids=["original", "documented"])
def test_same_behaviour(module):
    inv = module.Inventory({"tent": 2})
    days = inv.reserve("tent", date(2027, 3, 1), date(2027, 3, 3), quantity=2)
    assert days == [date(2027, 3, 1), date(2027, 3, 2)]
    assert inv.available("tent", date(2027, 3, 1)) == 0
    assert inv.available("tent", date(2027, 3, 3)) == 2          # the return date is not reserved
    assert inv.available("canoe", date(2027, 3, 1)) == 0         # unknown item: 0, no exception
    with pytest.raises(module.OutOfStock, match="tent is not available on 2027-03-02"):
        inv.reserve("tent", date(2027, 3, 2), date(2027, 3, 4))
    assert inv.available("tent", date(2027, 3, 3)) == 2          # the failed reservation changed nothing
    with pytest.raises(ValueError, match="end must be after start"):
        inv.reserve("tent", date(2027, 3, 5), date(2027, 3, 5))
    with pytest.raises(ValueError, match="quantity must be at least 1"):
        inv.reserve("tent", date(2027, 3, 5), date(2027, 3, 6), quantity=0)
    inv.release("tent", days, quantity=2)
    assert inv.available("tent", date(2027, 3, 2)) == 2
    with pytest.raises(ValueError, match="only 0 reserved"):
        inv.release("tent", days)
    with pytest.raises(ValueError, match="negative stock for tent"):
        module.Inventory({"tent": -1})

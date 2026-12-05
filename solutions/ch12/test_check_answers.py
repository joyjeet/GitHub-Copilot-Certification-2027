"""Chapter 12: the answer checker accepts the model answers and rejects the untouched template.

Run from the repository root:
    python -m pytest -q -p no:cacheprovider solutions/ch12
"""
import importlib.util
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("check_answers", REPO / "solutions" / "ch12" / "check_answers.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

KEY = json.loads((REPO / "solutions" / "ch12" / "answers.json").read_text())
TEMPLATE = json.loads((REPO / "exercises" / "ch12" / "answers_template.json").read_text())


def test_model_answers_pass_every_check():
    rows = checker.check(KEY)
    assert len(rows) == 7 and all(ok for _, ok, _ in rows)


def test_untouched_template_fails_every_check():
    assert not any(ok for _, ok, _ in checker.check(TEMPLATE))


def test_key_is_a_permutation_of_the_seven_steps_and_uses_each_explanation_once():
    assert sorted(KEY["part_a_order"]) == list("ABCDEFG")
    assert KEY["part_a_order"][:4] == KEY["part_a_inbound"]
    assert sorted(KEY["part_b"].values()) == ["L1", "L2", "L3", "L4", "L5"]


def test_one_swapped_pair_is_reported_without_revealing_the_key():
    answers = json.loads(json.dumps(KEY))
    answers["part_a_order"][1], answers["part_a_order"][2] = answers["part_a_order"][2], answers["part_a_order"][1]
    rows = dict((part, (ok, text)) for part, ok, text in checker.check(answers))
    assert rows["Part A order"] == (False, "5 of 7 positions correct")


def test_lower_case_and_spaces_are_accepted():
    answers = {"part_a_order": [x.lower() + " " for x in KEY["part_a_order"]],
               "part_a_inbound": [x.lower() for x in reversed(KEY["part_a_inbound"])],
               "part_b": {k: v.lower() for k, v in KEY["part_b"].items()}}
    assert all(ok for _, ok, _ in checker.check(answers))


def test_command_line_exit_codes(tmp_path):
    assert checker.main(["check_answers.py", str(REPO / "solutions" / "ch12" / "answers.json")]) == 0
    assert checker.main(["check_answers.py", str(REPO / "exercises" / "ch12" / "answers_template.json")]) == 1
    assert checker.main(["check_answers.py", str(tmp_path / "missing.json")]) == 2

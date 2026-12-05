"""Check a learner's Chapter 12 answers against solutions/ch12/answers.json. Standard library only.

    python solutions/ch12/check_answers.py exercises/ch12/my_answers.json

Exit status 0 when Part A and Part B are fully correct, 1 otherwise, 2 for a file that cannot be read.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

KEY = json.loads((Path(__file__).resolve().parent / "answers.json").read_text())


def check(answers: dict) -> list[tuple[str, bool, str]]:
    """Return (part, correct, feedback) rows. Feedback never reveals the full key."""
    rows = []
    order = [str(x).strip().upper() for x in answers.get("part_a_order", [])]
    right = sum(1 for got, want in zip(order, KEY["part_a_order"]) if got == want)
    ok = order == KEY["part_a_order"]
    rows.append(("Part A order", ok, "all 7 steps in order" if ok else f"{right} of 7 positions correct"))
    inbound = sorted(str(x).strip().upper() for x in answers.get("part_a_inbound", []))
    ok = inbound == sorted(KEY["part_a_inbound"])
    rows.append(("Part A inbound steps", ok, "correct" if ok else "the inbound flow has 4 steps and ends with generation"))
    got_b = {k: str(v).strip().upper() for k, v in (answers.get("part_b") or {}).items()}
    for symptom, want in KEY["part_b"].items():
        ok = got_b.get(symptom) == want
        rows.append((f"Part B {symptom}", ok, "correct" if ok else "not the best explanation; read the chapter concept again"))
    return rows


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        answers = json.loads(Path(argv[1]).read_text())
    except (OSError, ValueError) as err:
        print(f"Cannot read {argv[1]}: {err}")
        return 2
    rows = check(answers)
    for part, ok, feedback in rows:
        print(f"{'OK ' if ok else 'NO '} {part}: {feedback}")
    wrong = sum(1 for _, ok, _ in rows if not ok)
    print(f"{len(rows) - wrong} of {len(rows)} checks correct")
    return 1 if wrong else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

"""Make the checker in this folder and the course package importable for the chapter 15 test."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for extra in (HERE, HERE.parents[1] / "src" / "python"):
    if str(extra) not in sys.path:
        sys.path.insert(0, str(extra))

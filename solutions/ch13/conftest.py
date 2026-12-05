"""Makes the sample application importable from this folder: adds course_repo/src/python to sys.path."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "python"))

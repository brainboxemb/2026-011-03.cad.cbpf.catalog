"""Native length-driven rail edits and persistence."""
from pathlib import Path
from runpy import run_path

exercise = run_path(str(Path(__file__).resolve().parents[1] / "length_driven_checks.py"))["exercise"]


def test_length_driven_rail(model):
    exercise(model, 50, (100, 50), (100, 50))

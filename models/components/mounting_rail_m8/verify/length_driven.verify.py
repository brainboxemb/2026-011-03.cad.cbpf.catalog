"""Native length-driven rail edits and persistence."""
from pathlib import Path
from runpy import run_path

exercise = run_path(str(Path(__file__).with_name("length_driven_checks.py")))["exercise"]


def test_length_driven_rail(model):
    exercise(model, 250, (50, 68.74, 68.75, 68.76, 91.69, 91.7, 91.71, 100, 142.49, 142.5, 142.51, 150, 350, 1000, 2000, 150, 142.51, 142.5, 142.49, 100, 91.71, 91.7, 91.69, 68.76, 68.75, 68.74, 50, 250), (2000, 50))

"""Independent turned-profile volume and exact historical occurrence."""
from math import isclose, pi
from pathlib import Path
from runpy import run_path

compare_part = run_path(str(Path(__file__).resolve().parents[1] / "reference_checks.py"))["compare_part"]


def test_shank_edit_and_reference(model):
    for diameter, state in zip(
        (3.2, 3.1),
        model.edit_sequence((("shank_diameter_mm", 3.2),
                             ("shank_diameter_mm", 3.1))),
        strict=True,
    ):
        radius = diameter / 2
        # Integrate the source cylinders and conical frusta, not the sketch.
        segments = ((1.95, 1.95, 0.37), (radius, radius, 2.35), (2.15, 2.15, 0.32), (2.15, 1.85, 0.2),)
        volume = sum(pi * h * (a*a + a*b + b*b) / 3 for a, b, h in segments)
        assert isclose(state.volume, volume, rel_tol=0, abs_tol=0.05)
    compare_part(model, Path(__file__).resolve().parents[2] / "cbpf" / "qualification" / "locking_rivet.py",
                 "locking_rivet", [0, 0, 1], 0, [9,0,0])

"""Independent turned-profile volume and exact historical occurrence."""
from math import isclose, pi
from pathlib import Path
from runpy import run_path

compare_part = run_path(str(Path(__file__).resolve().parents[1] / "reference_checks.py"))["compare_part"]


def test_shank_edit_and_reference(model):
    for diameter, state in zip(
        (4.1, 4),
        model.edit_sequence((("shank_diameter_mm", 4.1),
                             ("shank_diameter_mm", 4))),
        strict=True,
    ):
        radius = diameter / 2
        # Integrate the source cylinders and conical frusta, not the sketch.
        segments = ((2.2, 2.45, 0.2), (2.45, 2.45, 0.18), (radius, radius, 3.84), (2.6, 2.6, 0.45), (2.6, 2.25, 0.2),)
        volume = sum(pi * h * (a*a + a*b + b*b) / 3 for a, b, h in segments)
        assert isclose(state.volume, volume, rel_tol=0, abs_tol=0.05)
    compare_part(model, Path(__file__).resolve().parents[2] / "cbpf" / "qualification" / "bail_rivet_right.py",
                 "bail_rivet_right", [0, 0, 1], 0, [-3,0,6])

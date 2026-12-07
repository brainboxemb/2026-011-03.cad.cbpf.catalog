"""Independent pin size and original occurrence check."""
from math import isclose, pi
from pathlib import Path
from runpy import run_path

compare_part = run_path(str(Path(__file__).resolve().parents[1] / "reference_checks.py"))["compare_part"]


def test_pin_edits_and_reference(model):
    for diameter, length, state in (
        (d, l, state)
        for (d, l), state in zip(
            ((4.0, 16.9), (3.8, 16.9), (3.8, 17.9), (3.8, 16.9)),
            model.edit_sequence((("diameter_mm", 4.0), ("diameter_mm", 3.8),
                                 ("length_mm", 17.9), ("length_mm", 16.9))),
            strict=True,
        )
    ):
        assert isclose(state.volume, pi * (diameter / 2)**2 * length,
                       rel_tol=0, abs_tol=0.05)
    compare_part(model, Path(__file__).resolve().parents[2] / "cbpf" / "qualification" / "hinge_pin.py",
                 "hinge_pin", [0, 0, 1], 0, [-16, 0, 7.3])

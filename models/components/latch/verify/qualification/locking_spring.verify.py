"""Verify the native rolls, ordinary hole and original STEP."""
from math import isclose, pi
from pathlib import Path
from runpy import run_path

from cad_model_build.snapshot_batch import query

compare_part = run_path(str(Path(__file__).resolve().parents[1] / "reference_checks.py"))["compare_part"]

# Exact source flat pattern independently recovered from original latch.sc.
FLAT_LENGTH_MM = 13.85 + 12.8 + 1.15 * pi / 2 + 1.35 * 262 * pi / 180


def test_native_rolls_and_source_reference(model):
    for width, state in zip(
        (9.4, 8.4),
        model.edit_sequence((("width_mm", 9.4), ("width_mm", 8.4))),
        strict=True,
    ):
        assert isclose(state.volume, (FLAT_LENGTH_MM * width - pi * 1.6**2) * 0.7,
                       rel_tol=0, abs_tol=0.05)
        flat = query(model.backend, "sheet.flat_pattern", {"body": state.body["name"]})
        assert flat["rolls"] == 2
        for roll, (angle, radius) in zip(flat["roll_table"],
                                       ((90, 0.8), (262, 1.0)), strict=True):
            assert isclose(roll["angle_deg"], angle, rel_tol=0, abs_tol=1e-7)
            assert isclose(roll["radius"], radius, rel_tol=0, abs_tol=1e-7)
            assert isclose(roll["length"], width, rel_tol=0, abs_tol=1e-7)
        assert all(isclose(a, e, rel_tol=0, abs_tol=1e-7)
                   for a, e in zip(flat["flat_size_mm"],
                                   (FLAT_LENGTH_MM, width, 0.7), strict=True))
        (hole,) = flat["cutout_shapes"]
        assert isclose(hole["circle"]["radius"], 1.6, rel_tol=0, abs_tol=1e-7)
        assert all(isclose(a, b, rel_tol=0, abs_tol=1e-6)
                   for a, b in zip(hole["circle"]["center"], (2.5, -width / 2), strict=True))
        assert not flat["pockets"]
        model.edits[-1]["checks"].append({"kind": "native_contour_rolls_with_hole",
                                           "observed": flat})

    compare_part(model, Path(__file__).resolve().parents[2] / "cbpf" / "qualification" / "locking_spring.py",
                 "locking_spring", [1, 0, 0], 180, [-36.5, -4.2, 0])

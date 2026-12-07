"""Compare the standalone bail with its original assembly occurrence."""
from math import isclose, pi
from pathlib import Path
from runpy import run_path

from cad_model_build.snapshot_batch import query

# Independent source blank area plus neutral-axis correction of six folds.
BLANK_AREA_MM2 = 677.6771571767292
FOLD_VOLUME_CORRECTION_MM3 = 2 * 2 * (1 - 0.40 * 2) * (
    2 * 25 * pi / 180 * 9.3 + pi / 2 * 4.9
)
compare_part = run_path(str(Path(__file__).resolve().parents[1] / "reference_checks.py"))["compare_part"]


def test_pin_hole_edit_and_reference(model):
    # Existing source pin diameter remains native editable. Restore before
    # comparing against the immutable original assembly, never candidate bytes.
    for diameter, state in zip(
        (4.3, 4.1),
        model.edit_sequence((("pin_hole_diameter_mm", 4.3),
                             ("pin_hole_diameter_mm", 4.1))),
        strict=True,
    ):
        volume = 2 * (BLANK_AREA_MM2 - 2 * pi * (diameter / 2)**2)
        volume += FOLD_VOLUME_CORRECTION_MM3
        assert isclose(state.volume, volume, rel_tol=0, abs_tol=0.05)
        for actual, expected in ((state.minimum, (-11.75, 2.2, 0)),
                                 (state.maximum, (11.75, 11.5, 38.15))):
            assert all(isclose(a, e, rel_tol=0, abs_tol=0.0001)
                       for a, e in zip(actual, expected, strict=True))
        flat = query(model.backend, "sheet.flat_pattern", {"body": state.body["name"]})
        assert flat["rule"] == "Pull bail 2 mm"
        assert len(flat["bends"]) == 6
        model.edits[-1]["checks"].append({"kind": "six_folds", "observed": flat})

    compare_part(model, Path(__file__).resolve().parents[2] / "cbpf" / "qualification" / "pull_bail.py",
                 "bail", [1, 1, 1], 120, [-36.5, 0, 0])


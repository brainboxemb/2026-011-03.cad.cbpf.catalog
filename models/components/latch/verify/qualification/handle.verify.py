"""Independent operating-handle rule edit and original occurrence check."""
from math import isclose, pi
from pathlib import Path
from runpy import run_path

from cad_model_build.snapshot_batch import query

compare_part = run_path(str(Path(__file__).resolve().parents[1] / "reference_checks.py"))["compare_part"]

# Original outline polygon plus two R3.6 semicircles, less six circular
# pivot openings and the 3.8 x 9 mm rectangular locking opening.
BLANK_AREA_MM2 = 1656.3401539379224
OPENING_AREA_MM2 = 4 * pi * 2.05**2 + 2 * pi * 1.95**2 + 3.8 * 9
THICKNESS_MM = 1.6


def test_sheet_rule_and_reference(model):
    for k_factor, state in zip(
        (0.39, 0.40),
        model.edit_sequence((("k_factor", 0.39), ("k_factor", 0.40))),
        strict=True,
    ):
        volume = THICKNESS_MM * (BLANK_AREA_MM2 - OPENING_AREA_MM2)
        volume += 2 * 47.7 * THICKNESS_MM * (
            THICKNESS_MM / 2 - k_factor * THICKNESS_MM
        ) * pi / 2
        assert isclose(state.volume, volume, rel_tol=0, abs_tol=0.05)
        flat = query(model.backend, "sheet.flat_pattern", {"body": state.body["name"]})
        assert flat["rule"] == "Operating handle 1.6 mm"
        assert isclose(flat["k_factor"], k_factor, rel_tol=0, abs_tol=1e-8)
        assert len(flat["bends"]) == 2
        model.edits[-1]["checks"].append({"kind": "sheet_rule", "observed": flat})

    compare_part(model, Path(__file__).resolve().parents[2] / "cbpf" / "qualification" / "handle.py",
                 "handle", [1, 0, 0], 180, [-36.5, 0, 14.5])

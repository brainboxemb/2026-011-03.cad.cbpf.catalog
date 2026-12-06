"""Verify the developed foot and isolate the missing shallow seat."""
from math import isclose, pi
from pathlib import Path
from runpy import run_path

from cad_model_build.snapshot_batch import query

compare_part = run_path(str(Path(__file__).with_name("reference_checks.py")))["compare_part"]

# Independent source flat pattern, recovered from latch.sc. Exact line/arc
# area with four neutral-axis bend corrections; no candidate geometry input.
BLANK_AREA_MM2 = 979.9776772595618
BEND_CORRECTION_MM3 = 26.643529605936163
SEAT_VOLUME_MM3 = pi * (2**2 - 1.6**2) * 0.4


def test_flat_holes_and_formed_reference(model):
    for diameter, state in zip(
        (4.4, 4.2),
        model.edit_sequence((("mounting_hole_diameter_mm", 4.4),
                             ("mounting_hole_diameter_mm", 4.2))),
        strict=True,
    ):
        hole_area = pi * (2 * (diameter / 2)**2 + 1.6**2 + 2 * 2.05**2 + 2 * 1.95**2)
        expected = 2 * (BLANK_AREA_MM2 - hole_area) + BEND_CORRECTION_MM3
        assert isclose(state.volume, expected, rel_tol=0, abs_tol=0.05)
        flat = query(model.backend, "sheet.flat_pattern", {"body": state.body["name"]})
        assert len(flat["bends"]) == 4 and len(flat["cutout_shapes"]) == 7
        assert all(isclose(b["radius"], 0.6, rel_tol=0, abs_tol=1e-7)
                   and isclose(abs(b["angle_deg"]), 90, rel_tol=0, abs_tol=1e-7)
                   for b in flat["bends"])
        expected_holes = {(38.5, 0, diameter / 2), (52.5, 0, diameter / 2), (45.5, 0, 1.6)}
        for side in (-1, 1):
            expected_holes.add((45.5, round(side * 15.299114858, 6), 2.05))
            expected_holes.add((20.5, round(side * 10.699114858, 6), 1.95))
        observed = {(round(c["circle"]["center"][0], 6),
                     round(c["circle"]["center"][1], 6),
                     round(c["circle"]["radius"], 6))
                    for c in flat["cutout_shapes"]}
        assert observed == expected_holes
        assert not flat["pockets"]
        model.edits[-1]["checks"].append({"kind": "flat_stock_without_seat", "observed": flat})

    # DIAGNOSTIC ONLY: isolate the precise 0.4 mm pocket on the verification
    # copy. It lies in the fixed central web, hence forming cannot change it.
    # This is not CBPF model code, not a surrogate for native pocket support.
    (before,) = model.engine.measure()
    query(model.backend, "solid.cylinder", {
        "diameter": 4.0, "height": 0.4, "base": [45.5, 0, 0], "axis": "Z",
        "operation": "cut", "targets": [before.name],
    })
    (after,) = model.engine.measure()
    assert after.closed and isclose(before.volume_mm3 - after.volume_mm3,
                                    SEAT_VOLUME_MM3, rel_tol=0, abs_tol=0.05)
    model.edits[-1]["checks"].append({
        "kind": "verification_only_shallow_seat", "removed_mm3": before.volume_mm3 - after.volume_mm3,
    })
    compare_part(model, Path(__file__).resolve().parents[1] / "cbpf" / "mounting_foot.py",
                 "mounting_foot_with_verification_only_seat", [0, 0, 1], 0, [-36.5, 0, 0])

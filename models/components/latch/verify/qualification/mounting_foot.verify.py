"""Verify the developed foot, real underside seat and original STEP."""
from math import isclose, pi
from pathlib import Path
from runpy import run_path

from cad_model_build.snapshot_batch import query

compare_part = run_path(str(Path(__file__).resolve().parents[1] / "reference_checks.py"))["compare_part"]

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
        expected = 2 * (BLANK_AREA_MM2 - hole_area) + BEND_CORRECTION_MM3 - SEAT_VOLUME_MM3
        assert isclose(state.volume, expected, rel_tol=0, abs_tol=0.05)
        flat = query(model.backend, "sheet.flat_pattern", {"body": state.body["name"], "summary": True})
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
        (pocket,) = flat["pockets"]
        assert isclose(pocket["depth_mm"], 0.4, rel_tol=0, abs_tol=1e-7)
        assert isclose(pocket["z0_mm"], 0, rel_tol=0, abs_tol=1e-7)
        assert isclose(pocket["z1_mm"], 0.4, rel_tol=0, abs_tol=1e-7)
        outline = pocket["outline_shape"]["circle"]
        assert all(isclose(a, b, rel_tol=0, abs_tol=1e-6)
                   for a, b in zip(outline["center"], (45.5, 0), strict=True))
        assert isclose(outline["radius"], 2, rel_tol=0, abs_tol=1e-7)
        (inner,) = pocket["cutout_shapes"]
        assert isclose(inner["circle"]["radius"], 1.6, rel_tol=0, abs_tol=1e-7)
        model.edits[-1]["checks"].append({"kind": "flat_stock_with_native_seat", "observed": flat})

    compare_part(model, Path(__file__).resolve().parents[2] / "cbpf" / "qualification" / "mounting_foot.py",
                 "mounting_foot", [0, 0, 1], 0, [-36.5, 0, 0])

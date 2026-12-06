"""Compare the standalone bail with its original assembly occurrence."""
from hashlib import sha256
from math import isclose, pi
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.reference_verification import reference_bytes, verify_comparison
from cad_model_build.snapshot_batch import query

# Independent source blank area plus neutral-axis correction of six folds.
BLANK_AREA_MM2 = 677.6771571767292
FOLD_VOLUME_CORRECTION_MM3 = 2 * 2 * (1 - 0.40 * 2) * (
    2 * 25 * pi / 180 * 9.3 + pi / 2 * 4.9
)
REFERENCE = {
    "file": "reference/production-reference.step",
    "git_blob": "e0e1f05b2071a966fbcdfdae24a2d72f7726f58f",
    "tolerance_mm": 0.05,
    "volume_tolerance_mm3": 0.05,
    "spacing_mm": 0.25,
}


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

    # This rigid placement is the exact original assembly occurrence.
    # It is performed only in the verification document, not the model.
    (local,) = model.engine.measure()
    query(model.backend, "solid.move", {
        "bodies": [local.name], "axis": [1, 1, 1],
        "angle": 120, "origin": [0, 0, 0],
    })
    query(model.backend, "solid.move", {
        "bodies": [local.name], "translate": [-36.5, 0, 0],
    })
    (candidate,) = model.engine.measure()
    source = Path(__file__).resolve().parents[1] / "cbpf" / "pull_bail.py"
    data = reference_bytes(source, REFERENCE)
    with TemporaryDirectory(prefix="latch-reference-", dir=model.saved.parent) as tmp:
        target = Path(tmp) / "production-reference.step"
        target.write_bytes(data)
        imported = query(model.backend, "file.insert_step", {
            "path": str(target.resolve()), "name": "ProductionReference", "link": False,
        })
        assert imported["content_sha256"] == sha256(data).hexdigest()
        bodies = model.engine.measure()
        assert len(bodies) == 9 and candidate in bodies
        def matches(body):
            return body.name != candidate.name and all(
                isclose(a, b, rel_tol=0, abs_tol=0.0001)
                for limit in ("minimum", "maximum")
                for a, b in zip(getattr(body, limit), getattr(candidate, limit), strict=True)
            )
        (reference,) = [body for body in bodies if matches(body)]
        assert reference.closed
        comparison = query(model.backend, "inspect.compare", {
            "a": candidate.name, "b": reference.name,
            "tolerance": REFERENCE["tolerance_mm"],
            "spacing": REFERENCE["spacing_mm"], "measure_regions": False,
        })
        verify_comparison(comparison, REFERENCE)
        print(f"Latch bail original STEP comparison: {comparison}", flush=True)
        model.edits[-1]["checks"].append({
            "kind": "independent_original_latch_bail_step", "status": "passed",
            "reference_git_blob": REFERENCE["git_blob"], "comparison": comparison,
        })

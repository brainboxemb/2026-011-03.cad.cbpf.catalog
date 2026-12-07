"""Shared model-local comparison against the full immutable latch STEP."""
from hashlib import sha256
from math import isclose
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.reference_verification import reference_bytes, verify_comparison
from cad_model_build.snapshot_batch import query

REFERENCE = {
    "file": "reference/production-reference.step",
    "git_blob": "e0e1f05b2071a966fbcdfdae24a2d72f7726f58f",
    "tolerance_mm": 0.05,
    "volume_tolerance_mm3": 0.05,
    "spacing_mm": 0.25,
}


def compare_part(model, source, part, axis, angle, translation):
    """Use the original rigid pose only in the verification document."""
    (local,) = model.engine.measure()
    if angle:
        query(model.backend, "solid.move", {
            "bodies": [local.name], "axis": axis,
            "angle": angle, "origin": [0, 0, 0],
        })
    query(model.backend, "solid.move", {
        "bodies": [local.name], "translate": translation,
    })
    (candidate,) = model.engine.measure()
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
        print(f"Latch {part} original STEP comparison: {comparison}", flush=True)
        model.edits[-1]["checks"].append({
            "kind": f"independent_original_latch_{part}_step", "status": "passed",
            "reference_git_blob": REFERENCE["git_blob"], "comparison": comparison,
        })

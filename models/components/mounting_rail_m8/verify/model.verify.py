"""Native length-driven rail edits and persistence."""
from hashlib import sha256
from math import isclose, pi
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.reference_verification import reference_bytes
from cad_model_build.snapshot_batch import query
from runpy import run_path

exercise = run_path(str(Path(__file__).with_name("length_driven_checks.py")))["exercise"]


def test_length_driven_rail(model):
    exercise(model, 250, (50, 68.74, 68.75, 68.76, 91.69, 91.7, 91.71, 100, 142.49, 142.5, 142.51, 150, 350, 1000, 2000, 150, 142.51, 142.5, 142.49, 100, 91.71, 91.7, 91.69, 68.76, 68.75, 68.74, 50, 250), (2000, 50))
    _check_original_repeat_reference(model)


def _check_original_repeat_reference(model):
    """Preserve the exact old STEP and require precisely two extra openings."""
    (candidate,) = model.engine.measure()
    assert candidate.closed
    source = Path(__file__).resolve().parents[1] / "cbpf" / "model.py"
    data = reference_bytes(source, {
        "file": "reference/production-reference.step",
        "git_blob": "8c382d51da3b1c5527d904ff881b5def628e8a7b",
    })
    with TemporaryDirectory(prefix="rail-reference-", dir=model.saved.parent) as tmp:
        target = Path(tmp) / "production-reference.step"
        target.write_bytes(data)
        imported = query(model.backend, "file.insert_step", {
            "path": str(target.resolve()), "name": "OriginalExplicitRepeat", "link": False,
        })
        assert imported["content_sha256"] == sha256(data).hexdigest()
        bodies = model.engine.measure()
        assert len(bodies) == 2
        (original,) = [b for b in bodies if b.name != candidate.name]
        assert original.closed
        assert all(isclose(a, b, rel_tol=0, abs_tol=0.0001)
                   for key in ("minimum", "maximum")
                   for a, b in zip(getattr(original, key), getattr(candidate, key), strict=True))
        round_area = pi * 6.25**2
        slot_area = 3.6 * 6.4 + pi * 3.2**2
        transverse_area = 6.6 * 8.4 + pi * 4.2**2
        section = 55 * 1.25 + pi * (2.5**2 - 1.25**2)
        assert isclose(original.volume_mm3,
                       250 * section - 1.25 * (4 * round_area + 2 * slot_area + 2 * transverse_area),
                       rel_tol=0, abs_tol=0.05)
        delta = 1.25 * (round_area + slot_area)
        assert isclose(original.volume_mm3 - candidate.volume_mm3,
                       delta, rel_tol=0, abs_tol=0.05)
        comparison = query(model.backend, "inspect.compare", {
            "a": candidate.name, "b": original.name, "tolerance": 0.05,
            "spacing": 0.25, "measure_regions": False,
        })
        assert comparison["identical"] is False
        assert comparison["only_in_a"]["regions"] == 0
        assert comparison["only_in_b"]["regions"] == 2
        assert comparison.get("unlisted_regions") == 0
        assert isclose(comparison["difference"]["volume_mm3"], delta,
                       rel_tol=0, abs_tol=0.05)
        regions = comparison["regions"]
        assert len(regions) == 2
        y_bounds = sorted((r["bbox"]["min"][1], r["bbox"]["max"][1]) for r in regions)
        for actual, expected in zip(y_bounds, ((206.25, 218.75), (232.5, 242.5)), strict=True):
            assert all(isclose(a, b, rel_tol=0, abs_tol=0.05)
                       for a, b in zip(actual, expected, strict=True))
        model.edits[-1]["checks"].append({
            "kind": "approved_complete_opening_delta", "comparison": comparison,
        })
        print(f"Length-driven rail source delta: {comparison}", flush=True)

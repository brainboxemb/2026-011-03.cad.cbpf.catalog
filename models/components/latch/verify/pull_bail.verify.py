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
compare_part = run_path(str(Path(__file__).with_name("reference_checks.py")))["compare_part"]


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

    compare_part(model, Path(__file__).resolve().parents[1] / "cbpf" / "pull_bail.py",
                 "bail", [1, 1, 1], 120, [-36.5, 0, 0])


    # Temporary source inspection for the remaining formed sheet parts.
    # This runs after the complete bail assertions and never writes to the
    # historical source. Remove it once the inverse-development evidence
    # has been captured in the owner qualification report.
    from hashlib import sha1
    from tempfile import TemporaryDirectory
    from cad_model_build.snapshot_batch import reset_document
    source = Path(__file__).resolve().parents[1] / "reference" / "latch.sc"
    data = source.read_bytes()
    assert sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == "2abc16a624e0ff51e95b38e3bbdcc349524df5c1"
    with TemporaryDirectory(prefix="latch-source-audit-", dir=model.saved.parent) as tmp:
        target = Path(tmp) / "original-latch.sc"
        target.write_bytes(data)
        reset_document(model.engine, model.backend)
        query(model.backend, "doc.open", {"path": str(target.resolve())})
        bodies = model.engine.measure()
        print("Original native latch body inventory:", [(b.name, b.closed, b.volume_mm3) for b in bodies], flush=True)
        for body in bodies:
            try:
                flat = query(model.backend, "sheet.flat_pattern", {"body": body.name})
            except Exception as exc:
                print("Original latch flat pattern unavailable:", body.name, str(exc), flush=True)
                continue
            print("Original latch flat pattern:", body.name, flat, flush=True)
            model.edits[-1]["checks"].append({"kind": "original_native_source_flat_pattern", "body": body.name, "data": flat})

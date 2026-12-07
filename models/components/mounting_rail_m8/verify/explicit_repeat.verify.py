"""Independent source-derived rail checks; no repeated edit transactions."""
from hashlib import sha256
from math import isclose, pi
from runpy import run_path
from cad_model_build.reference_verification import reference_bytes
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.snapshot_batch import query, reset_document


_profile = run_path(str(Path(__file__).with_name("folded_rail_profile.py")))
observe_rail = _profile["observe_rail"]
length_stations = _profile["length_stations"]
repeat_stations = _profile["repeat_stations"]

# Independent outer section and punch geometry, not imported from the model.
CROSS_SECTION_MM2 = 55 * 1.25 + pi * (2.5**2 - 1.25**2)
REPEAT_AREA_MM2 = (2 * pi * 6.25**2 + 3.6 * 6.4 + pi * 3.2**2
                   + 6.6 * 8.4 + pi * 4.2**2)
FLAT_WIDTH_MM = 55 + 4 * pi / 2 * (1.25 + 0.4 * 1.25)


def check_state(model, body_name, length, count, pitch):
    (body,) = model.engine.measure()
    assert body.closed
    for actual, expected in ((body.minimum, (-13.5, 0, 0)),
                             (body.maximum, (13.5, length, 18))):
        assert all(isclose(a, e, rel_tol=0, abs_tol=0.0001)
                   for a, e in zip(actual, expected, strict=True))
    volume = CROSS_SECTION_MM2 * length - count * REPEAT_AREA_MM2 * 1.25
    assert isclose(body.volume_mm3, volume, rel_tol=0, abs_tol=0.05)
    flat = query(model.backend, "sheet.flat_pattern", {"body": body_name})
    assert flat["rule"] == "Mounting Rail M8 Rule"
    assert isclose(flat["thickness"], 1.25, rel_tol=0, abs_tol=0.0001)
    assert isclose(flat["k_factor"], 0.4, rel_tol=0, abs_tol=0.0001)
    assert len(flat["bends"]) == 4
    for bend in flat["bends"]:
        assert isclose(abs(bend["angle_deg"]), 90, rel_tol=0, abs_tol=0.0001)
        assert isclose(bend["radius"], 1.25, rel_tol=0, abs_tol=0.0001)
        assert isclose(bend["length"], length, rel_tol=0, abs_tol=0.0001)
    assert all(isclose(a, b, rel_tol=0, abs_tol=0.0001)
               for a, b in zip(sorted(flat["flat_size_mm"][:2]),
                               sorted((FLAT_WIDTH_MM, length)), strict=True))
    faces = query(model.backend, "model.faces", {"body": body_name})["faces"]
    cylinders = [face["cylinder"] for face in faces if face.get("cylinder")]
    # The hole and slot radii are distinct from the sheet bend radii.
    observed = {(round(c["origin"][0], 5), round(c["origin"][1], 5),
                 round(c["radius"], 5))
                for c in cylinders
                if any(isclose(c["radius"], r, rel_tol=0, abs_tol=0.0001)
                       for r in (6.25, 3.2, 4.2))}
    expected = {(round(x, 5), round(y + station * pitch, 5), radius)
                for station in range(count)
                for x, y, radius in ((0, 12.5, 6.25), (0, 35.7, 3.2),
                                      (0, 39.3, 3.2), (0, 62.5, 6.25),
                                      (-3.3, 87.5, 4.2), (3.3, 87.5, 4.2))}
    assert observed == expected, (observed, expected)
    return {"kind": "rail_sheet_and_openings", "length_mm": length,
            "repeat_count": count, "repeat_pitch_mm": pitch,
            "physical_openings": 4 * count, "volume_mm3": body.volume_mm3}


def _baseline_reference(model):
    reset_document(model.engine, model.backend)
    query(model.backend, "doc.open", {"path": str(model.saved.resolve())})
    (candidate,) = model.engine.measure()
    source = Path(__file__).resolve().parents[1] / "cbpf" / "explicit_repeat.py"
    data = reference_bytes(source, {
        "file": "reference/production-reference.step",
        "git_blob": "8c382d51da3b1c5527d904ff881b5def628e8a7b",
    })
    stations = repeat_stations(2)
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
        return {"kind": "saved_baseline_reference",
                "candidate": observe_rail(model.backend, candidate, length=250, stations=stations),
                "reference": observe_rail(model.backend, original, length=250, stations=stations)}


def test_saved_rail_edits(model):
    baseline = _baseline_reference(model)
    cases = (
        ("length_mm", 1000, 1000, 2, 100),
        ("repeat_count", 10, 1000, 10, 100),
        ("repeat_pitch_mm", 95, 1000, 10, 95),
        ("repeat_pitch_mm", 100, 1000, 10, 100),
        ("repeat_count", 2, 1000, 2, 100),
        ("length_mm", 250, 250, 2, 100),
        # One original repeat, no copies: S114 now accepts this boundary.
        ("repeat_count", 1, 250, 1, 100),
        ("length_mm", 100, 100, 1, 100),
        ("length_mm", 2000, 2000, 1, 100),
        ("repeat_count", 20, 2000, 20, 100),
        ("repeat_count", 2, 2000, 2, 100),
        ("length_mm", 250, 250, 2, 100),
    )
    states = model.edit_sequence(tuple((name, value) for name, value, *_ in cases))
    for (name, value, length, count, pitch), state in zip(cases, states, strict=True):
        body_name = state.body["name"]
        evidence = check_state(model, body_name, length, count, pitch)
        model.edits[-1]["checks"].append(evidence)
        if (name, value) == ("length_mm", 1000):
            model.edits[-1]["checks"].append(baseline)
        if name == "repeat_count" and value in (10, 20):
            with TemporaryDirectory(prefix="rail-edit-", dir=model.saved.parent) as tmp:
                checkpoint = Path(tmp) / "edited.sc"
                model.engine.save(checkpoint)
                reset_document(model.engine, model.backend)
                query(model.backend, "doc.open", {"path": str(checkpoint.resolve())})
                reopened = check_state(model, body_name, length, count, pitch)
                model.edits[-1]["checks"].append(
                    {**reopened, "kind": "edited_reopen"})

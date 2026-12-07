"""Independent corner assembly fit and retained historical geometry."""
from dataclasses import asdict
from hashlib import sha256
from math import isclose, pi
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.reference_verification import reference_bytes, verify_comparison
from cad_model_build.snapshot_batch import query
from cad_model_build.profile_verification import matches_profile_bounds
from runpy import run_path
from pathlib import Path
_shared = run_path(str(Path(__file__).resolve().parents[3] / "components" /
                       "mounting_rail_m8" / "verify" / "folded_rail_profile.py"))
expectation = _shared["expectation"]
observe_rail = _shared["observe_rail"]
length_stations = _shared["length_stations"]
repeat_stations = _shared["repeat_stations"]
RAIL_PLACEMENTS = {
    "x": ((0,0,-13.5), (0,0,-1), (1,0,0), (0,-1,0)),
    "y": ((0,0,-13.5), (0,0,1), (0,1,0), (-1,0,0)),
}


CROSS_SECTION_MM2 = 55 * 1.25 + pi * (2.5**2 - 1.25**2)
REPEAT_AREA_MM2 = (2 * pi * 6.25**2 + 3.6 * 6.4 + pi * 3.2**2
                   + 6.6 * 8.4 + pi * 4.2**2)
REFERENCE = {
    "file": "reference/production-reference.step",
    "git_blob": "c4fb39ba3440a55e04aa8b9548ef52bd835ca01e",
    "tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05, "spacing_mm": 0.25,
}


def near(actual, expected, tolerance=0.0001):
    assert isclose(actual, expected, abs_tol=tolerance, rel_tol=0), (actual, expected)


def test_rail_length_and_fit(model):
    # Both linked rail occurrences must respond to one saved length edit.
    for length, state in zip(
        (175, 150), model.edit_sequence((("rail_length_mm", 175), ("rail_length_mm", 150))),
        strict=True,
    ):
        x_rail, y_rail = state.part("X rail"), state.part("Y rail")
        assert x_rail.component == y_rail.component
        volume = CROSS_SECTION_MM2 * length - REPEAT_AREA_MM2 * 1.25
        for rail, axis in ((x_rail, 0), (y_rail, 1)):
            near(rail.size[axis], length)
            near(rail.maximum[2], 0)
            near(rail.minimum[2], -27)
            near(rail.volume, volume, 0.05)
            rail.require_bores([
                {"axis": "z", "point_mm": [0, y, 0], "radius_mm": 6.25}
                for y in (12.5, 62.5)
            ])
        bracket, insert = state.part("Corner bracket"), state.part("Corner insert")
        near(bracket.maximum[2], 0)
        near(bracket.minimum[2], -33)
        near(bracket.volume, 49683.07342572093, 0.05)
        near(insert.minimum[2], -26.8)
        near(insert.volume, 6544.030830062914, 0.05)
        bracket.require_bores([
            {"axis": axis, "point_mm": point, "radius_mm": 4.25}
            for p in (12.5, 62.5)
            for axis, point in (("x", [0, p, 19.5]), ("y", [p, 0, 19.5]))
        ])

    _check_original_assembly_reference(model)


def _check_original_assembly_reference(model):
    # Original SCPF assembly has no lower gusset screwdriver clearance
    # (catalog #28 is the intentional subsequent design change).
    # All other bodies must independently match the old world-space STEP.
    candidates = model.engine.measure()
    assert len(candidates) == 4 and all(body.closed for body in candidates)
    source = Path(__file__).resolve().parents[1] / "cbpf" / "explicit_repeat.py"
    data = reference_bytes(source, REFERENCE)
    with TemporaryDirectory(prefix="mft-corner-reference-", dir=model.saved.parent) as tmp:
        target = Path(tmp) / "production-reference.step"
        target.write_bytes(data)
        imported = query(model.backend, "file.insert_step", {
            "path": str(target.resolve()), "name": "OriginalMFTCorner", "link": False,
        })
        assert imported["content_sha256"] == sha256(data).hexdigest()
        bodies = model.engine.measure()
        assert len(bodies) == 8
        remaining = [body for body in bodies if body.name not in {b.name for b in candidates}]
        used_rails = set()
        for candidate in candidates:
            (reference,) = [b for b in remaining if all(
                isclose(a, e, abs_tol=0.0001, rel_tol=0)
                for key in ("minimum", "maximum")
                for a, e in zip(getattr(candidate, key), getattr(b, key), strict=True)
            )]
            remaining.remove(reference)
            assert reference.closed
            stations = repeat_stations(1)
            matches = [k for k,p in RAIL_PLACEMENTS.items() if matches_profile_bounds(
                asdict(candidate), expectation(150, p, stations))]
            if matches:
                (position,) = matches
                assert position not in used_rails
                used_rails.add(position)
                placement = RAIL_PLACEMENTS[position]
                model.edits[-1]["checks"].append({
                    "kind": "independent_folded_rail", "position": position,
                    "candidate": observe_rail(model.backend, candidate, length=150,
                                              placement=placement, stations=stations),
                    "reference": observe_rail(model.backend, reference, length=150,
                                              placement=placement, stations=stations),
                })
                continue
            comparison = query(model.backend, "inspect.compare", {
                "a": candidate.name, "b": reference.name,
                "tolerance": 0.05, "spacing": 0.25,
                "measure_regions": False,
            })
            if isclose(candidate.volume_mm3, 49683.07342572093, abs_tol=0.05, rel_tol=0):
                # The present bracket has the approved Ø14 x 5 driver opening;
                # no historical-identical assertion for that changed design.
                near(reference.volume_mm3 - candidate.volume_mm3, pi * 7**2 * 5, 0.05)
                assert comparison["identical"] is False
                kind = "approved_bracket_driver_access_delta"
            else:
                verify_comparison(comparison, REFERENCE)
                kind = "original_unchanged_assembly_body"
            model.edits[-1]["checks"].append({"kind": kind, "comparison": comparison})
            print(f"MFT corner {kind}: {comparison}", flush=True)

        assert used_rails == set(RAIL_PLACEMENTS)
        assert not remaining

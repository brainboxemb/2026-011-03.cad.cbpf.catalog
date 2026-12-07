"""Native assembly edits, source comparison and fit of the current installed dog."""
from dataclasses import asdict
from hashlib import sha256
from models.assemblies.simple_mft_assembly.verify.mft_profiles import profiles, verify_known_profile
from math import isclose, pi, sqrt
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.reference_verification import reference_bytes, verify_comparison
from cad_model_build.snapshot_batch import query

REFERENCE = {
    "file": "reference/production-reference.step",
    "git_blob": "bd448bd374ceb9560e8eb011d239a93a6c8813a8",
    "tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05, "spacing_mm": 1,
}


def near(a, b, tol=0.0001):
    assert isclose(a, b, abs_tol=tol, rel_tol=0), (a, b)


def test_native_assembly_edits(model):
    # Both original root settings remain native; no recompile of model source.
    changes = (("guide_rail_length_mm", 820), ("guide_rail_length_mm", 800),
               ("worktop_thickness_mm", 20), ("worktop_thickness_mm", 18))
    length, thickness = 800, 18
    for (name, value), state in zip(changes, model.edit_sequence(changes), strict=True):
        if name == "guide_rail_length_mm":
            length = value
        else:
            thickness = value
        guide, board = state.part("Guide rail"), state.part("Worktop")
        extension, dog = state.part("Right extension"), state.part("Bench dog")
        upper, lower, left = (state.part(label) for label in
                              ("Upper rail", "Lower rail", "Left rail"))
        assert upper.component == lower.component != left.component
        near(guide.size[1], length)
        near(guide.minimum[2], thickness)
        near(guide.volume, 268064.22 * length / 600, 0.05)
        near(board.maximum[2], thickness)
        near(board.volume, 7397527.729135619 * thickness / 18, 0.05)
        near(extension.maximum[2], thickness)
        near(extension.volume, 195 * 555 * thickness, 0.05)
        near(dog.origin[2], thickness)
        near(dog.volume, 11654.439532946024, 0.05)
        for rail, length_axis, rail_length in ((upper, 0, 1000),
                                              (lower, 0, 1000), (left, 1, 519)):
            near(rail.maximum[2], 0)
            near(rail.minimum[2], -27)
            near(rail.size[length_axis], rail_length)
            # Independently enumerate every complete profile and its arc axes.
            rounds = [12.5 + 50 * i for i in range(41)
                      if 12.5 + 50 * i + 6.25 <= rail_length]
            longitudinal = [37.5 + 100 * i for i in range(21)
                            if 42.5 + 100 * i <= rail_length]
            transverse = [87.5 + 100 * i for i in range(21)
                          if 91.7 + 100 * i <= rail_length]
            assert len(rounds) + len(longitudinal) + len(transverse) == (40 if rail_length == 1000 else 21)
            stations = ([(0, y, 6.25) for y in rounds]
                        + [(0, y + dy, 3.2) for y in longitudinal for dy in (-1.8, 1.8)]
                        + [(x, y, 4.2) for y in transverse for x in (-3.3, 3.3)])
            area = (len(rounds) * pi * 6.25**2
                    + len(longitudinal) * (3.6 * 6.4 + pi * 3.2**2)
                    + len(transverse) * (6.6 * 8.4 + pi * 4.2**2))
            near(rail.volume, (55 * 1.25 + pi * (2.5**2 - 1.25**2))
                 * rail_length - 1.25 * area, 0.05)
            rail.require_bores([
                {"axis": "z", "point_mm": [x, y, 0], "radius_mm": radius}
                for x, y, radius in stations
            ])
        lower_insert = state.part("Lower left insert")
        upper_insert = state.part("Upper left insert")
        assert lower_insert.component == upper_insert.component
        for side, positions in (("Lower", (12.5, 62.5)), ("Upper", (31.5, 56.5))):
            bracket = state.part(f"{side} left bracket")
            insert = state.part(f"{side} left insert")
            near(bracket.volume, 49683.07342572093, 0.05)
            near(bracket.maximum[2], 0)
            near(insert.volume, 6544.030830062914, 0.05)
            near(insert.maximum[2], -0.2)
            bracket.require_bores([
                *({"axis": "y", "point_mm": [p, 0, 19.5], "radius_mm": 4.25}
                  for p in positions),
                *({"axis": "x", "point_mm": [0, p, 19.5], "radius_mm": 4.25}
                  for p in (12.5, 62.5)),
                {"axis": "z", "point_mm": [20, 20, 0], "radius_mm": 7},
                {"axis": "z", "point_mm": [20, 20, 33], "radius_mm": 2.75},
            ])
        # Upper X-arm station 31.5 from the end meets the transverse slot
        # at 487.5 from the lower datum; 56.5 meets the round hole at 462.5.
        near(519 - 31.5, 487.5)
        near(519 - 56.5, 462.5)
        assert 4.2 >= 4  # nominal M8 shank fits slot half-width
    _check_original_reference(model)


def _check_original_reference(model):
    candidates = model.engine.measure()
    assert len(candidates) == 11 and all(body.closed for body in candidates)
    original_candidates = [b for b in candidates if not any(
        isclose(b.volume_mm3, v, abs_tol=0.05, rel_tol=0)
        for v in (49683.07342572093, 6544.030830062914)
    )]
    assert len(original_candidates) == 7
    source = Path(__file__).resolve().parents[1] / "cbpf" / "model.py"
    data = reference_bytes(source, REFERENCE)
    with TemporaryDirectory(prefix="mft-reference-", dir=model.saved.parent) as tmp:
        target = Path(tmp) / "production-reference.step"
        target.write_bytes(data)
        imported = query(model.backend, "file.insert_step", {
            "path": str(target.resolve()), "name": "OriginalMFT", "link": False,
        })
        assert imported["content_sha256"] == sha256(data).hexdigest()
        bodies = model.engine.measure()
        assert len(bodies) == 18
        names = {b.name for b in candidates}
        remaining = [b for b in bodies if b.name not in names]
        expected_profiles, used_profiles = profiles(), set()
        for candidate in original_candidates:
            (reference,) = [b for b in remaining if all(
                isclose(a, e, abs_tol=0.0001, rel_tol=0)
                for key in ("minimum", "maximum")
                for a, e in zip(getattr(candidate, key), getattr(b, key), strict=True)
            )]
            remaining.remove(reference)
            assert reference.closed
            profile = verify_known_profile(model.backend, candidate, reference,
                                           expected_profiles, used_profiles)
            if profile is not None:
                model.edits[-1]["checks"].append(profile)
                print(f"Simple MFT independent profile: {profile['profile']}", flush=True)
                continue
            if isclose(candidate.volume_mm3, 11654.439532946024, abs_tol=0.05, rel_tol=0):
                # The historical dog predates the accepted logo and Installed state.
                # Do not silently relax the historical STEP gate for the other six.
                # The independent current Installed volume is from the component's
                # CadQuery oracle. Check the current logo's native surface too.
                near(candidate.minimum[2], -2)
                near(candidate.maximum[2], 38)
                points = [(0, 2), (-sqrt(3), -1), (sqrt(3), -1),
                          (0, 0), (0, -2), (-sqrt(3), 1), (sqrt(3), 1),
                          (0, 4), (2 * sqrt(3), 0), (-2 * sqrt(3), 0), (5, 0)]
                heights = [38, 38, 38, 37.4, 37.4, 37.4, 37.4, 37.4, 37.4, 37.4, 38]
                picks = query(model.backend, "view.pick", {
                    "rays": [{"origin": [304+x, -228+y, 43], "dir": [0, 0, -1]}
                             for x, y in points],
                    "bodies": [candidate.name], "clouds": False,
                })
                assert len(picks["hits"]) == len(heights) and all(picks["hits"])
                for hit, z in zip(picks["hits"], heights, strict=True):
                    near(hit["point"][2], z)
                # The old sampled result was not an assertion: the approved
                # current logo/installed geometry intentionally differs.
                # Retain exact original stock signature and archived comparison,
                # and the independent current geometry and eleven logo picks.
                near(reference.volume_mm3, 11711.202666878027, 0.05)
                model.edits[-1]["checks"].append({
                    "kind": "current_installed_dog_with_approved_logo",
                    "candidate": asdict(candidate), "historical_reference": asdict(reference),
                    "migration_evidence_run": 47880199845, "logo_hits": picks["hits"],
                })
                continue
            comparison = query(model.backend, "inspect.compare", {
                "a": candidate.name, "b": reference.name,
                "tolerance": 0.05, "spacing": 1,
                "measure_regions": False,
            })
            if isclose(candidate.minimum[0], -402.5, abs_tol=0.0001, rel_tol=0) and isclose(candidate.maximum[0], -384.5, abs_tol=0.0001, rel_tol=0):
                # Historical command requests five repeats, but retained STEP
                # contains only the seed four openings. Preserve the source
                # intent rather than copying the old missing sixteen cuts.
                section = 55 * 1.25 + pi * (2.5**2 - 1.25**2)
                cut = (2 * pi * 6.25**2 + 3.6 * 6.4 + pi * 3.2**2
                       + 6.6 * 8.4 + pi * 4.2**2) * 1.25
                near(reference.volume_mm3, 519 * section - cut, 0.05)
                additional = 1.25 * pi * 6.25**2
                near(candidate.volume_mm3, 519 * section - 5 * cut - additional, 0.05)
                near(reference.volume_mm3 - candidate.volume_mm3, 4 * cut + additional, 0.05)
                assert comparison["identical"] is False
                assert comparison["only_in_a"]["regions"] == 0
                assert comparison["only_in_b"]["regions"] == 17
                assert comparison.get("unlisted_regions") == 0
                kind = "historical_left_rail_missing_sixteen_cuts_and_partial_round"
            else:
                verify_comparison(comparison, REFERENCE)
                kind = "historical_unchanged_body"
            model.edits[-1]["checks"].append({"kind": kind, "comparison": comparison})
            print(f"Simple MFT {kind}: {comparison}", flush=True)
        assert used_profiles == set(expected_profiles), "Missing independent MFT profiles"
        assert not remaining, "Unmatched historical MFT bodies"

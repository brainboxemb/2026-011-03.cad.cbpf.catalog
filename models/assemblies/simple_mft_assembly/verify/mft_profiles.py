"""Independent retained MFT extension and measured GuideRail profile."""
from dataclasses import asdict
from pathlib import Path

from models.components.guide_rail.verify.profile import guide_expectation

from cad_model_build.verification_paths import load_expectations
from cad_model_build.profile_verification import (
    matches_profile_bounds, observe_profile, prism_expectation,
)


def _line_loop(points):
    return {"start": points[0],
            "segments": [{"line": point} for point in points[1:] + points[:1]]}


def profiles():
    # Explicit default assembly datums, independent of CBPF model constants.
    guide = guide_expectation("festool", 800, x=321.9, z=18)
    extension = [(402.5, 0), (597.5, 0), (597.5, 18), (402.5, 18)]
    # Worktop is the declared shared SimpleMFT component at the identity pose.
    # Reuse its independently authored design contract, not the native output.
    worktop_contract = (Path(__file__).resolve().parents[3] / "components" /
                        "simple_mft" / "verify" / "model.expected.yml")
    (worktop,) = load_expectations(worktop_contract)["reference_step"]["profile_prisms"]
    if worktop["id"] != "simple-mft-worktop" or worktop["axis"] != "z" or worktop["extent"] != [0, 18]:
        raise RuntimeError("Unexpected independent shared worktop profile")
    expected = {p["id"]: prism_expectation(p) for p in (
        worktop,
        {"id": "right-extension", "axis": "y", "extent": [-277.5, 277.5],
         "loops": [_line_loop(extension)]},
    )}
    expected["festool-guide"] = guide
    return expected


def verify_known_profile(backend, candidate, reference, expected_profiles, used):
    actual, original = asdict(candidate), asdict(reference)
    matches = [name for name, expected in expected_profiles.items()
               if matches_profile_bounds(actual, expected)]
    if not matches:
        return None
    if len(matches) != 1 or matches[0] in used:
        raise RuntimeError("Ambiguous independent MFT profile")
    name = matches[0]
    expected = expected_profiles[name]
    evidence = {"kind": "independent_profile", "profile": name,
                "candidate": observe_profile(backend, actual, expected, volume_tolerance=0.05),
                "reference": observe_profile(backend, original, expected, volume_tolerance=0.05)}
    used.add(name)
    return evidence

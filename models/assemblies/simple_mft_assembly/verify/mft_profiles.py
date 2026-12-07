"""Independent retained MFT extension and measured GuideRail profile."""
import ast
from dataclasses import asdict
from hashlib import sha1
from math import isclose
from pathlib import Path

from cad_model_build.verification_paths import load_expectations
from cad_model_build.profile_verification import (
    matches_profile_bounds, observe_profile, prism_expectation,
)


def _line_loop(points):
    return {"start": points[0],
            "segments": [{"line": point} for point in points[1:] + points[:1]]}


def profiles():
    # The retained measured source coordinates are independent design data,
    # not the current CBPF model or its native output. Pin the exact blob.
    path = (Path(__file__).resolve().parents[3] / "components" / "guide_rail"
            / "scpf" / "profiles" / "festool.py")
    data = path.read_bytes()
    blob = sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if blob != "bdc9595202ad73b0c62f4d421bde38aafe915481":
        raise RuntimeError("Independent GuideRail profile revision changed")
    (literal,) = [node.value for node in ast.parse(data).body
                  if isinstance(node, ast.Assign)
                  and any(isinstance(t, ast.Name) and t.id == "POINTS" for t in node.targets)]
    points = list(ast.literal_eval(literal))
    area = sum(a[0]*b[1] - b[0]*a[1]
               for a, b in zip(points, points[1:] + points[:1], strict=True)) / 2
    if len(points) != 59 or not isclose(area, 446.7737, rel_tol=0, abs_tol=1e-8):
        raise RuntimeError("Independent GuideRail source profile mismatch")
    # Explicit default assembly datums, independent of CBPF model constants.
    guide = [(321.9 + x, 18 + z) for x, z in points]
    extension = [(402.5, 0), (597.5, 0), (597.5, 18), (402.5, 18)]
    # Worktop is the declared shared SimpleMFT component at the identity pose.
    # Reuse its independently authored design contract, not the native output.
    worktop_contract = (Path(__file__).resolve().parents[3] / "components" /
                        "simple_mft" / "verify" / "model.expected.yml")
    (worktop,) = load_expectations(worktop_contract)["reference_step"]["profile_prisms"]
    if worktop["id"] != "simple-mft-worktop" or worktop["axis"] != "z" or worktop["extent"] != [0, 18]:
        raise RuntimeError("Unexpected independent shared worktop profile")
    return {p["id"]: prism_expectation(p) for p in (
        worktop,
        {"id": "right-extension", "axis": "y", "extent": [-277.5, 277.5],
         "loops": [_line_loop(extension)]},
        {"id": "festool-guide", "axis": "y", "extent": [-400, 400],
         "loops": [_line_loop(guide)]},
    )}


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

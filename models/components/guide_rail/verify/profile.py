"""Read the pinned measured design inputs without importing model code."""

import ast
from hashlib import sha1
from math import isclose
from pathlib import Path

from cad_model_build.profile_verification import prism_expectation

# Original historical source blobs, vertex counts and signed areas.
# The historical files are retained unchanged, independent of CBPF authoring.
_PROFILES = {
    "festool": ("bdc9595202ad73b0c62f4d421bde38aafe915481", 59, 446.7737),
    "makita": ("762dc7606e49dceeb77d68cece78f668ea981b1c", 99, -461.2817955),
}


def guide_expectation(profile, length, *, x=0, z=0):
    """Expected full boundary of a rail centered in Y, translated in X/Z."""
    points = _source_points(profile)
    points = [(x + u, z + v) for u, v in points]
    return prism_expectation({
        "id": f"{profile}-guide",
        "axis": "y",
        "extent": [-length / 2, length / 2],
        "loops": [{
            "start": points[0],
            "segments": [{"line": point} for point in points[1:] + points[:1]],
        }],
    })


def _source_points(profile):
    """Read the literal outline from its immutable historical file."""
    blob, count, signed_area = _PROFILES[profile]
    path = Path(__file__).resolve().parents[1] / "scpf" / "profiles" / f"{profile}.py"
    data = path.read_bytes()
    actual_blob = sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if actual_blob != blob:
        raise RuntimeError(f"Independent {profile} profile revision changed")
    (literal,) = [
        node.value for node in ast.parse(data).body
        if isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "POINTS" for t in node.targets)
    ]
    points = list(ast.literal_eval(literal))
    area = sum(a[0] * b[1] - b[0] * a[1]
               for a, b in zip(points, points[1:] + points[:1], strict=True)) / 2
    if len(points) != count or not isclose(area, signed_area, rel_tol=0, abs_tol=1e-8):
        raise RuntimeError(f"Independent {profile} source profile mismatch")
    # The boundary oracle requires counter-clockwise perimeter order.
    return points if area > 0 else list(reversed(points))

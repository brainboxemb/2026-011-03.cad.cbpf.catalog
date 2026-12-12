"""Independent geometry and historical boundary proof of the Simple MFT."""

from dataclasses import asdict
from math import dist, isclose, pi, sqrt
from pathlib import Path

from cad_model_build.profile_verification import (
    observe_profile, prism_expectation, verify_prism_geometry,
)
from cad_model_build.snapshot_batch import query
from cad_model_build.verification_paths import load_expectations

NOMINAL = {
    "width_mm": 805, "depth_mm": 555, "thickness_mm": 18,
    "hole_diameter_mm": 20, "corner_chamfer_mm": 20,
    "hole_pitch_mm": 76, "hole_chamfer_mm": 0.5,
}


def historical_reference():
    """The independently authored unchamfered profile and immutable STEP pin."""
    return load_expectations(
        Path(__file__).with_name("historical-worktop.yml")
    )["reference_step"]


DOG_COUNT = 46


def central_cross(pitch):
    """Five stations removed by the approved central layout correction."""
    return {(0, 0), (-pitch, 0), (pitch, 0), (0, -pitch), (0, pitch)}


def lead_in_volume(radius, chamfer):
    """Additional material removed by all 46 conical entries."""
    return DOG_COUNT * pi * chamfer**2 * (radius + chamfer / 3)


def dog_centers(pitch):
    """Finished stations, independent of the model's pattern and exclusions."""
    return {(round(i * pitch, 6), round(j * pitch, 6))
            for i in range(-4, 5) for j in range(-3, 4)
            if not 1 <= abs(i) == abs(j) <= 3 and abs(i) + abs(j) > 1}


def check_cones(faces, centers, h, r, c):
    """Verify every conical face by its axis, apex, angle, area and station."""
    cones = [face for face in faces if face.get("cone")]
    assert len(cones) == len(centers) == DOG_COUNT
    assert {tuple(round(v, 6) for v in face["cone"]["apex"][:2])
            for face in cones} == centers
    for face in cones:
        cone = face["cone"]
        assert isclose(cone["apex"][2], h - r - c, rel_tol=0, abs_tol=0.0001)
        assert all(isclose(abs(a), b, rel_tol=0, abs_tol=0.0001)
                   for a, b in zip(cone["axis"], (0, 0, 1), strict=True))
        assert isclose(cone["half_angle_deg"], 45, rel_tol=0, abs_tol=0.0001)
        assert isclose(face["area"], pi * (2 * r + c) * c * sqrt(2),
                       rel_tol=1e-7, abs_tol=0.01)
    return cones


def check_board(body, values):
    """Check all edited stations, open axes, cones and slots."""
    w, d, h = (values[key] for key in ("width_mm", "depth_mm", "thickness_mm"))
    p, diameter, c = (values[key] for key in
                      ("hole_pitch_mm", "hole_diameter_mm", "hole_chamfer_mm"))
    r = diameter / 2
    corner = values["corner_chamfer_mm"]
    for actual, expected in ((body.minimum, (-w / 2, -d / 2, 0)),
                             (body.maximum, (w / 2, d / 2, h))):
        assert all(isclose(a, e, rel_tol=0, abs_tol=0.0001)
                   for a, e in zip(actual, expected, strict=True))
    area = w * d - 2 * corner**2 - 8 * (80 * 24 + pi * 12**2)
    volume = (area - DOG_COUNT * pi * r**2) * h - lead_in_volume(r, c)
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=0.05)
    expected_walls = walls(p, diameter, h)
    for wall in expected_walls:
        if wall.get("through"):
            wall["axial_interval_mm"] = [0, h - c]
    body.require_cylindrical_walls(expected_walls)
    faces = query(body.backend, "model.faces", {"body": body.body["name"]})["faces"]
    cylinders = [face for face in faces if face.get("cylinder")]
    assert len(cylinders) == DOG_COUNT + 16
    centers = dog_centers(p)
    cones = check_cones(faces, centers, h, r, c)
    body.observations.append({
        "kind": "dog_hole_lead_in", "bore_count": len(centers),
        "cone_count": len(cones), "slot_caps": len(cylinders) - len(centers),
        "expected_volume_mm3": volume, "volume_mm3": body.volume,
    })


def walls(pitch: float, diameter: float, thickness: float) -> list[dict]:
    """Derive circular and slot-end wall contracts from the grid."""
    common = {"axis": "z", "axial_interval_mm": [0, thickness],
              "axial_centroid_tolerance_mm": 0.02}
    result = [
        {**common, "center_mm": [i * pitch, j * pitch],
         "radius_mm": diameter / 2, "through": True}
        for i in range(-4, 5) for j in range(-3, 4)
        if not (abs(i) == abs(j) and 1 <= abs(i) <= 3)
        and abs(i) + abs(j) > 1
    ]
    half_diagonal = 80 / sqrt(2)
    ends = ((pitch, -1), (pitch + half_diagonal, 1),
            (3 * pitch - half_diagonal, -1), (3 * pitch, 1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            for distance, sign in ends:
                result.append({**common, "center_mm": [sx * distance, sy * distance],
                               "radius_mm": 12, "sweep_deg": 180,
                               "radial_direction": [sx * sign / sqrt(2), sy * sign / sqrt(2)]})
    return result


def _corrected_prism():
    """Derive the 46-hole prism from the immutable 51-hole reference."""
    (profile,) = historical_reference()["profile_prisms"]
    omitted = central_cross(76)
    removed = [loop for loop in profile["loops"]
               if "circle" in loop and tuple(loop["circle"]["center"]) in omitted]
    assert len(removed) == 5
    assert {tuple(loop["circle"]["center"]) for loop in removed} == omitted
    assert all(loop["circle"]["radius"] == 10 for loop in removed)
    return prism_expectation({
        **profile, "loops": [loop for loop in profile["loops"] if loop not in removed],
    })


def _chamfered_boundary(original):
    """Adjust only analytically known changed boundary elements."""
    expected = dict(original)
    h, r, c = 18, 10, 0.5
    centers = dog_centers(76)
    expected["volume_mm3"] -= lead_in_volume(r, c)
    expected["faces"] = [
        (normal, point, area - DOG_COUNT * pi * ((r+c)**2-r**2), *rest)
        if normal == (0, 0, 1) else (normal, point, area, *rest)
        for normal, point, area, *rest in original["faces"]
    ]
    expected["cylinders"] = [
        (axis, center, radius, area - 2*pi*r*c)
        if center[:2] in centers and radius == r
        else (axis, center, radius, area)
        for axis, center, radius, area in original["cylinders"]
    ]
    # Retain all original bottom rings and the cylindrical seams below the
    # chamfer; add the throat and mouth circles for each lead-in.
    expected["circle_edges"] = [
        (axis, center, radius) for axis, center, radius in original["circle_edges"]
        if center[2] == 0
    ]
    for x, y in sorted(centers):
        expected["circle_edges"].extend([
            ((0, 0, 1), (x, y, h-c), r),
            ((0, 0, 1), (x, y, h), r+c),
        ])
    expected["circle_seams"] = [
        (axis, center, radius, depth-c)
        for axis, center, radius, depth in original["circle_seams"]
    ]
    return expected


def _cone_seam(edge, centers, h=18, r=10, c=0.5):
    """Return a station only for an exact straight generatrix of its cone."""
    eps = 1e-5
    a, b = sorted((edge["start"], edge["end"]), key=lambda p: p[2])
    if not (abs(a[2]-(h-c)) <= eps and abs(b[2]-h) <= eps
            and abs(edge["length"]-c*sqrt(2)) <= eps):
        return None
    if dist(edge["mid"], tuple((x+y)/2 for x, y in zip(a, b, strict=True))) > eps:
        return None
    # The apex projection follows from similar triangles; azimuth is free.
    center = tuple(a[i]-(b[i]-a[i])*r/c for i in range(2))
    matching = [p for p in centers if dist(center, p) <= eps
                and abs(dist(a[:2], p)-r) <= eps
                and abs(dist(b[:2], p)-(r+c)) <= eps]
    return matching[0] if len(matching) == 1 else None


def verify_worktop_pair(backend, candidate, reference, original=None):
    """Prove the old complete prism and the current boundary including bevels."""
    actual, old = asdict(candidate), asdict(reference)
    if original is None:
        (profile,) = historical_reference()["profile_prisms"]
        original = prism_expectation(profile)
    reference_evidence = observe_profile(backend, old, original, volume_tolerance=0.05)
    expected = _chamfered_boundary(_corrected_prism())
    restored_volume = 5 * pi * 10**2 * 18 - lead_in_volume(10, 0.5)
    assert isclose(actual["volume_mm3"] - old["volume_mm3"], restored_volume,
                   rel_tol=0, abs_tol=0.05)
    faces = query(backend, "model.faces", {"body": actual["name"]})["faces"]
    edges = query(backend, "model.edges", {"body": actual["name"]})["edges"]
    centers = dog_centers(76)
    cones = check_cones(faces, centers, 18, 10, 0.5)
    seam_stations, other_edges = [], []
    for edge in edges:
        station = _cone_seam(edge, centers)
        if station is None:
            other_edges.append(edge)
        else:
            seam_stations.append(station)
    assert len(seam_stations) == DOG_COUNT and set(seam_stations) == centers
    # Only independently proved conical faces and seams are removed from
    # the existing complete boundary verifier. Every other face and edge
    # must match the analytically adjusted historical expectation.
    verify_prism_geometry(actual, [f for f in faces if not f.get("cone")],
                          other_edges, expected, 0.05)
    return {
        "kind": "independent_worktop_layout_and_lead_in_delta",
        "profile": "simple-mft-worktop",
        "candidate": {"body": actual, "faces": faces, "edges": edges},
        "reference": reference_evidence,
        "cone_count": len(cones),
        "cone_seam_count": len(seam_stations),
        "removed_hole_count": 5,
        "expected_restored_volume_mm3": restored_volume,
        "observed_restored_volume_mm3": actual["volume_mm3"] - old["volume_mm3"],
    }

"""Independent design checks shared by all three corner bracket variants.

No Forge model imports: these are retained independent geometry expectations.
The volume calculation uses the independent nominal YAML and S70 geometry
formulas, not measured candidate output.
"""
from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING
from math import isclose, pi, sqrt

from cad_model_build.model_probe import single_body
from cad_model_build.parameter_verification import verify_table
from cad_model_build.snapshot_batch import query, reset_document

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

CHANGES = (
    ("bolt_spacing_mm", 19),
    ("bolt_y_offset_mm", 1),
    ("bolt_offset_mm", 13),
    ("material_thickness_mm", 13),
    ("bolt_clearance_mm", 0.5),
    ("head_clearance_mm", 0.5),
    ("head_recess_mm", 1.2),
    ("bolt_hole_edge_relief_mm", 0.25),
    ("inner_corner_size_mm", 5),
    ("horizontal_arm_length_mm", 62),
    ("vertical_arm_length_mm", 63),
    ("arm_width_mm", 26),
)

# Sharp has no corner-size input; this is only the profile sampling datum.
SHARP_PROFILE_DATUM_MM = 4


def check_sequence(model: NativeModelProbe, variant: str) -> None:
    """Run all qualified cumulative edits for one variant."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    values = nominal.copy()
    nominal_volume = model.contract["bodies"][0]["volume_mm3"]
    nominal_walls = model.contract["cylindrical_walls"]
    changes = tuple((name, value) for name, value in CHANGES
                    if variant != "sharp" or name != "inner_corner_size_mm")
    for index, ((name, value), body) in enumerate(
            zip(changes, model.edit_sequence(changes), strict=True)):
        values[name] = value
        volume = expected_volume(values, nominal, nominal_volume, variant)
        check_bracket(body, values, volume, model.contract["tolerance_mm3"],
                      nominal_walls, state=f"{variant}: {name}={value}")
        # Nominal-size, changed corner size and final changed envelope.
        # Screw-seat-only changes cannot establish a different corner type.
        if index == 0 or name in ("inner_corner_size_mm", "arm_width_mm"):
            check_inner_profile(body, values, variant)


def check_direct_diameters(model: NativeModelProbe, variant: str) -> None:
    """Supplementary design proof for direct diameters and edited persistence."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    values = nominal.copy()
    nominal_volume = model.contract["bodies"][0]["volume_mm3"]
    nominal_walls = model.contract["cylindrical_walls"]
    tolerance = model.contract["tolerance_mm3"]
    changes = (("bolt_diameter_mm", 5.5), ("head_diameter_mm", 10.5))
    # Only the seat changes; use the independent exact seat-volume difference.
    for (name, value), body in zip(changes, model.edit_sequence(changes), strict=True):
        values[name] = value
        volume = nominal_volume - (seat_volume(values) - seat_volume(nominal))
        check_bracket(body, values, volume, tolerance, nominal_walls,
                      state=f"{variant}: {name}={value}")
    expected = {name: {**row, "value": values[name]}
                for name, row in model.contract["parameters"].items()}
    with TemporaryDirectory(prefix="corner-seat-edit-", dir=model.saved.parent) as tmp:
        checkpoint = Path(tmp) / "edited.sc"
        model.engine.save(checkpoint)
        reset_document(model.engine, model.backend)
        query(model.backend, "doc.open", {"path": str(checkpoint.resolve())})
        table = {}
        for kind in ("user", "all"):
            response = query(model.backend, "parameters.list", {"filter": kind})
            assert not response["cycles"]
            table[kind] = {row["name"]: row for row in response["parameters"]}
        verify_table(table, expected, model.contract.get("forbidden_parameters", []))
        reopened = single_body([asdict(body) for body in model.engine.measure()],
                               model.backend, model.contract["tolerance_mm"])
        reopened.observations = []
        check_bracket(reopened, values, volume, tolerance, nominal_walls,
                      state=f"{variant}: reopened edited seat")
        check_inner_profile(reopened, values, variant)
        model.edits[-1]["checks"].append({
            "kind": "edited_reopen", "status": "passed",
            "parameters": dict(changes), "volume_mm3": reopened.volume,
            "checks": reopened.observations,
        })
        print(f"Diagnostic edited diameter reopen: {variant}, {reopened.volume:.9f} mm3",
              flush=True)


def check_bracket(body: Body, p: dict[str, float], volume: float,
                  volume_tolerance: float, nominal_walls: list[dict], *, state: str) -> None:
    """Verify changed-state bounds, volume and all screw seats."""
    wall = p["arm_height_mm"]
    half_width = p["arm_width_mm"] / 2
    for actual, expected in (
        (body.minimum, (-wall, -half_width, -p["vertical_arm_length_mm"])),
        (body.maximum, (p["horizontal_arm_length_mm"], half_width, wall)),
    ):
        assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                   for a, b in zip(actual, expected, strict=True)), (
                       f"CB-01 {state}: bounds {actual}, expected {expected}")
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=volume_tolerance), (
        f"CB-02 {state}: volume {body.volume} mm³, expected {volume} mm³")
    walls, cones = screw_seats(p)
    for wall, nominal_wall in zip(walls, nominal_walls, strict=True):
        wall["axial_centroid_tolerance_mm"] = nominal_wall["axial_centroid_tolerance_mm"]
    body.require_cylindrical_walls(walls, cones=cones)


def check_inner_profile(body: Body, p: dict[str, float], variant: str) -> None:
    """Observe three exact surface intersections, not a rendered silhouette."""
    expected = inner_profile_points(p, variant)
    name = body.body["name"]
    outside = p["horizontal_arm_length_mm"] + 1
    result = query(body.backend, "view.pick", {
        "rays": [{"origin": [outside, y, z], "dir": [-1, 0, 0]}
                 for _, y, z in expected],
        "bodies": [name], "clouds": False,
    })
    hits = result.get("hits")
    assert result.get("frame") == "rays" and not result.get("warnings"), (
        f"CB-06 {variant}: invalid surface rays {result}")
    assert isinstance(hits, list) and len(hits) == len(expected), (
        f"CB-06 {variant}: missing corner intersections")
    actual = []
    for hit, point in zip(hits, expected, strict=True):
        assert hit and hit["body"] == name, f"CB-06 {variant}: missing corner surface {point}"
        observed = hit["point"]
        assert all(isclose(a, e, rel_tol=0, abs_tol=body.tolerance)
                   for a, e in zip(observed, point, strict=True)), (
                       f"CB-06 {variant}: corner point {observed}, expected {point}")
        actual.append(observed)
    body.observations.append({"kind": "inner_corner_profile", "requirement": "CB-06",
                              "variant": variant, "size_mm": corner_sampling_size(p, variant),
                              "expected_mm": expected, "observed_mm": actual})


def expected_volume(p: dict[str, float], nominal: dict[str, float],
                    nominal_volume: float, variant: str) -> float:
    """Independent delta oracle for the qualified edit domain, not all inputs."""
    fixed = nominal.keys() - {name for name, _ in CHANGES}
    if any(p[name] != nominal[name] for name in fixed):
        raise ValueError("Bracket volume oracle does not cover changed fixed dimensions")
    wall = nominal["arm_height_mm"]
    width = nominal["arm_width_mm"]
    side = nominal["side_edge_chamfer_mm"]
    relief = nominal["elephant_foot_relief_mm"]
    length = p["horizontal_arm_length_mm"] + p["vertical_arm_length_mm"]
    nominal_length = nominal["horizontal_arm_length_mm"] + nominal["vertical_arm_length_mm"]
    # Extra arm length has constant cross section at nominal width.
    length_delta = (length - nominal_length) * (width * wall - side**2 - relief**2)
    # Extra width adds the sharp XZ profile area at the changed arm lengths.
    profile_area = ((length + wall) * wall - nominal["outer_corner_chamfer_mm"]**2 / 2
                    - nominal["arm_end_chamfer_mm"]**2 - relief**2)
    width_delta = (p["arm_width_mm"] - width) * profile_area
    corner_delta = inner_corner_volume(p, variant) - inner_corner_volume(nominal, variant)
    return (nominal_volume + length_delta + width_delta + corner_delta
            - (seat_volume(p) - seat_volume(nominal)))


def seat_volume(p: dict[str, float]) -> float:
    """Material removed by four screw seats: cylinders and conical frusta."""
    wall = p["arm_height_mm"]
    bore = (p["bolt_diameter_mm"] + p["bolt_clearance_mm"]) / 2
    head = (p["head_diameter_mm"] + p["head_clearance_mm"]) / 2
    relief = p["bolt_hole_edge_relief_mm"]
    recess = p["head_recess_mm"]
    lower = wall - recess - (head - bore)
    cylinders = (bore**2 * (lower - relief)
                 + (bore + relief)**2 * relief
                 + head**2 * (recess - relief)
                 + (head + relief)**2 * relief)
    frustum = (head - bore) * (bore**2 + bore * head + head**2) / 3
    return 4 * pi * (cylinders + frustum)


def inner_corner_volume(p: dict[str, float], variant: str) -> float:
    """Added material relative to the sharp corner, including print relief."""
    if variant == "sharp":
        return 0
    width = p["arm_width_mm"]
    size = p["inner_corner_size_mm"]
    relief = p["elephant_foot_relief_mm"]
    if variant == "fillet":
        return (1 - pi / 4) * (width * size**2 + 2 * size * relief**2 + 2 * relief**3 / 3)
    if variant == "chamfer":
        factor = 2 - sqrt(2)
        return width * size**2 / 2 + size * factor * relief**2 + factor**2 * relief**3 / 3
    raise ValueError(f"Unknown independent corner variant: {variant}")


def corner_sampling_size(p: dict[str, float], variant: str) -> float:
    """Return the corner dimension or the fixed Sharp sampling datum."""
    return SHARP_PROFILE_DATUM_MM if variant == "sharp" else p["inner_corner_size_mm"]


def inner_profile_points(p: dict[str, float], variant: str) -> list[tuple[float, float, float]]:
    """Independent mid-width section of the inside corner in the XZ plane."""
    size = corner_sampling_size(p, variant)
    result = []
    for z in (-size / 4, -3 * size / 4, -size - 1):
        if variant == "sharp" or z < -size:
            x = 0
        elif variant == "fillet":
            x = size - sqrt(size**2 - (z + size)**2)
        elif variant == "chamfer":
            x = size + z
        else:
            raise ValueError(f"Unknown independent corner variant: {variant}")
        result.append((x, 0, z))
    return result


def screw_seats(p: dict[str, float]) -> tuple[list[dict], list[dict]]:
    """Derive the four stepped cylindrical and conical seat contracts."""
    wall = p["arm_height_mm"]
    bore = (p["bolt_diameter_mm"] + p["bolt_clearance_mm"]) / 2
    head = (p["head_diameter_mm"] + p["head_clearance_mm"]) / 2
    edge = p["bolt_hole_edge_relief_mm"]
    top = wall - p["head_recess_mm"]
    lower = top - (head - bore)
    apex = top - head
    area = pi * (head + bore) * (head - bore) * sqrt(2)
    first = p["material_thickness_mm"] + p["bolt_offset_mm"]
    y = p["bolt_y_offset_mm"]
    sections = (
        (bore, edge, lower, True),
        (bore + edge, 0, edge, False),
        (head, top, wall - edge, False),
        (head + edge, wall - edge, wall, False),
    )
    walls, cones = [], []
    for position in (first, first + p["bolt_spacing_mm"]):
        for axis in ("z", "x"):
            center = [position, y] if axis == "z" else [y, -position]
            for radius, low, high, through in sections:
                interval = [low, high] if axis == "z" else [-high, -low]
                row = {"axis": axis, "center_mm": center, "radius_mm": radius,
                       "axial_interval_mm": interval}
                if through:
                    row["through"] = True
                walls.append(row)
            cones.append({
                "apex_mm": [position, y, apex] if axis == "z" else [-apex, y, -position],
                "axis": [0, 0, 1] if axis == "z" else [-1, 0, 0],
                "half_angle_deg": 45, "area_mm2": area,
            })
    return walls, cones

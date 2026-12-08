"""Independent design checks shared by all three corner bracket variants.

No Forge model imports: these are retained independent geometry expectations.
The volume delta oracle uses the independently derived S70 geometry formulas
and accepted sharp baseline, not measured candidate output.
"""
from math import isclose, pi, sqrt

from cad_model_build.snapshot_batch import query

DEFAULTS = {
    "arm_width_mm": 24,
    "arm_height_mm": 12,
    "horizontal_arm_length_mm": 60,
    "vertical_arm_length_mm": 60,
    "outer_corner_chamfer_mm": 6,
    "arm_end_chamfer_mm": 3,
    "side_edge_chamfer_mm": 2,
    "elephant_foot_relief_mm": 0.6,
    "inner_corner_size_mm": 4,
    "material_thickness_mm": 12,
    "bolt_offset_mm": 12,
    "bolt_spacing_mm": 18,
    "bolt_y_offset_mm": 0,
    "bolt_diameter_mm": 5,
    "bolt_clearance_mm": 0.4,
    "head_diameter_mm": 10,
    "head_clearance_mm": 0.4,
    "head_recess_mm": 1,
    "bolt_hole_edge_relief_mm": 0.2,
}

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

# Independent accepted sharp baseline; see verification.md (S70) and
# the historical production STEP provenance for the fillet.
SHARP_NOMINAL_VOLUME_MM3 = 35053.328422281185
DIMENSION_TOLERANCE_MM = 0.0001
VOLUME_TOLERANCE_MM3 = 0.01


def seat_volume(p):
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


def inner_corner_volume(p, variant):
    """Added material relative to the sharp corner, including print relief."""
    width = p["arm_width_mm"]
    size = p["inner_corner_size_mm"]
    relief = p["elephant_foot_relief_mm"]
    if variant == "sharp":
        return 0
    if variant == "fillet":
        return (1 - pi / 4) * (width * size**2 + 2 * size * relief**2 + 2 * relief**3 / 3)
    if variant == "chamfer":
        factor = 2 - sqrt(2)
        return width * size**2 / 2 + size * factor * relief**2 + factor**2 * relief**3 / 3
    raise ValueError(f"Unknown independent corner variant: {variant}")


def expected_volume(p, variant):
    """Independent delta oracle for the qualified edit domain, not all inputs."""
    fixed = DEFAULTS.keys() - {name for name, _ in CHANGES}
    if any(p[name] != DEFAULTS[name] for name in fixed):
        raise ValueError("Bracket volume oracle does not cover changed fixed dimensions")
    wall = DEFAULTS["arm_height_mm"]
    width = DEFAULTS["arm_width_mm"]
    side = DEFAULTS["side_edge_chamfer_mm"]
    relief = DEFAULTS["elephant_foot_relief_mm"]
    length = p["horizontal_arm_length_mm"] + p["vertical_arm_length_mm"]
    nominal_length = DEFAULTS["horizontal_arm_length_mm"] + DEFAULTS["vertical_arm_length_mm"]
    # Extra arm length has constant cross section at nominal width.
    length_delta = (length - nominal_length) * (width * wall - side**2 - relief**2)
    # Extra width adds the sharp XZ profile area at the changed arm lengths.
    profile_area = ((length + wall) * wall - DEFAULTS["outer_corner_chamfer_mm"]**2 / 2
                    - DEFAULTS["arm_end_chamfer_mm"]**2 - relief**2)
    width_delta = (p["arm_width_mm"] - width) * profile_area
    return (SHARP_NOMINAL_VOLUME_MM3 + length_delta + width_delta
            + inner_corner_volume(p, variant)
            - (seat_volume(p) - seat_volume(DEFAULTS)))



def check_sequence(model, variant):
    values = DEFAULTS.copy()
    changes = tuple((name, value) for name, value in CHANGES
                    if variant != "sharp" or name != "inner_corner_size_mm")
    for index, ((name, value), body) in enumerate(
            zip(changes, model.edit_sequence(changes), strict=True)):
        values[name] = value
        check_bracket(body, values, expected_volume(values, variant),
                      state=f"{variant}: {name}={value}")
        # Nominal-size, changed corner size and final changed envelope.
        # Screw-seat-only changes cannot establish a different corner type.
        if index == 0 or name in ("inner_corner_size_mm", "arm_width_mm"):
            check_inner_profile(body, values, variant)


def check_requalification_sequence(model, variant):
    """Experimental recurring scope; retain the complete development sequence."""
    if variant == "fillet":
        return check_sequence(model, variant)
    if variant not in ("sharp", "chamfer"):
        raise ValueError(f"Unknown independent corner variant: {variant}")

    # The canonical fillet variant still exercises every existing input in
    # a separate transaction. The other roots share its native screw-seat
    # and outer profile construction. Keep distinct chamfer size behavior.
    groups = [
        dict(CHANGES[:4]),       # screw position, stock and offset
        dict(CHANGES[4:8]),      # screw seat radii, recess and edge relief
    ]
    if variant == "chamfer":
        groups.append(dict(CHANGES[8:9]))
    groups.append(dict(CHANGES[9:]))  # both arm lengths and symmetric width
    values = DEFAULTS.copy()
    for index, (changes, body) in enumerate(
            zip(groups, model.edit_sequence(groups), strict=True)):
        values.update(changes)
        check_bracket(body, values, expected_volume(values, variant),
                      state=f"{variant}: {changes}")
        if index == 0 or "inner_corner_size_mm" in changes or "arm_width_mm" in changes:
            check_inner_profile(body, values, variant)


def check_bracket(body, p, volume, *, state):
    wall = p["arm_height_mm"]
    half_width = p["arm_width_mm"] / 2
    for actual, expected in (
        (body.minimum, (-wall, -half_width, -p["vertical_arm_length_mm"])),
        (body.maximum, (p["horizontal_arm_length_mm"], half_width, wall)),
    ):
        assert all(isclose(a, b, rel_tol=0, abs_tol=DIMENSION_TOLERANCE_MM)
                   for a, b in zip(actual, expected, strict=True)), (
                       f"CB-01 {state}: bounds {actual}, expected {expected}")
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=VOLUME_TOLERANCE_MM3), (
        f"CB-02 {state}: volume {body.volume} mm³, expected {volume} mm³")
    walls, cones = screw_seats(p)
    body.require_cylindrical_walls(walls, cones=cones)


def inner_profile_points(p, variant):
    """Independent mid-width section of the inside corner in the XZ plane."""
    size = p["inner_corner_size_mm"]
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


def check_inner_profile(body, p, variant):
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
        f"CB-06 {variant}: invalid native corner rays {result}")
    assert isinstance(hits, list) and len(hits) == len(expected), (
        f"CB-06 {variant}: missing native corner intersections")
    actual = []
    for hit, point in zip(hits, expected, strict=True):
        assert hit and hit["body"] == name, f"CB-06 {variant}: missing corner surface {point}"
        observed = hit["point"]
        assert all(isclose(a, e, rel_tol=0, abs_tol=DIMENSION_TOLERANCE_MM)
                   for a, e in zip(observed, point, strict=True)), (
                       f"CB-06 {variant}: corner point {observed}, expected {point}")
        actual.append(observed)
    body.observations.append({"kind": "inner_corner_profile", "requirement": "CB-06",
                              "variant": variant, "size_mm": p["inner_corner_size_mm"],
                              "expected_mm": expected, "observed_mm": actual})


def screw_seats(p):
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
                       "axial_interval_mm": interval,
                       "axial_centroid_tolerance_mm": 0.02}
                if through:
                    row["through"] = True
                walls.append(row)
            cones.append({
                "apex_mm": [position, y, apex] if axis == "z" else [-apex, y, -position],
                "axis": [0, 0, 1] if axis == "z" else [-1, 0, 0],
                "half_angle_deg": 45, "area_mm2": area,
            })
    return walls, cones

"""Verify bracket interfaces and independent analytic volume in each design state."""

from __future__ import annotations

from math import isclose, pi, sqrt
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

CHANGES = (
    ("arm_length_mm", 80),
    ("foot_thickness_mm", 7),
    ("wall_thickness_mm", 6),
    ("rail_bolt_diameter_mm", 9),
    ("rail_hole_second_mm", 65),
    ("top_gusset_thickness_mm", 6),
    ("screwdriver_clearance_diameter_mm", 15),
    ("mft_screw_x_mm", 19),
    ("mft_screw_y_mm", 19),
    ("bottom_gusset_thickness_mm", 6),
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check all ten bracket cumulative design states against independent expectations."""
    p = {name: row["value"] for name, row in model.contract["parameters"].items()}
    # Confirm the analytic design also agrees with the independent nominal contract.
    assert isclose(
        _volume_mm3(p), model.contract["bodies"][0]["volume_mm3"],
        rel_tol=0, abs_tol=model.contract["tolerance_mm3"],
    )
    for (name, value), body in zip(CHANGES, model.edit_sequence(CHANGES), strict=True):
        p[name] = value
        _check_design(body, p, model.contract)


def _check_design(body: Body, p: dict[str, float], contract: dict) -> None:
    """Check the requested state's independent envelope, surfaces and material."""
    foot = p["foot_thickness_mm"]
    wall = p["wall_thickness_mm"]
    arm = p["arm_length_mm"]
    top = 27 + foot
    assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
               for actual, expected in ((body.minimum, (-18, -18, 0)),
                                        (body.maximum, (arm, arm, top)))
               for a, b in zip(actual, expected, strict=True))
    assert isclose(
        body.volume, _volume_mm3(p), rel_tol=0,
        abs_tol=contract["tolerance_mm3"],
    )
    bore = p["mft_screw_diameter_mm"] / 2
    head = p["mft_screw_head_diameter_mm"] / 2
    underside = top - p["top_gusset_thickness_mm"]
    screw = [p["mft_screw_x_mm"], p["mft_screw_y_mm"]]
    diagonal = -1 / sqrt(2)
    walls = [
        {"axis": axis, "center_mm": [position, foot + 13.5],
         "radius_mm": p["rail_bolt_diameter_mm"] / 2,
         "axial_interval_mm": [0, wall], "through": True}
        for axis in ("x", "y")
        for position in (p["rail_hole_first_mm"], p["rail_hole_second_mm"])
    ]
    walls.extend([
        {"axis": "z", "center_mm": [0, 0], "radius_mm": 18,
         "axial_interval_mm": [0, foot], "sweep_deg": 90,
         "radial_direction": [diagonal, diagonal]},
        {"axis": "z", "center_mm": screw, "radius_mm": bore,
         "axial_interval_mm": [underside + head - bore, top],
         "axial_centroid_tolerance_mm": 0.01, "through": True},
        {"axis": "z", "center_mm": screw,
         "radius_mm": p["screwdriver_clearance_diameter_mm"] / 2,
         "axial_interval_mm": [foot, foot + p["bottom_gusset_thickness_mm"]],
         "axial_centroid_tolerance_mm": 0.01},
    ])
    cones = [{"apex_mm": [*screw, underside + head], "axis": [0, 0, -1],
              "half_angle_deg": 45, "area_mm2": pi * (head + bore) * (head - bore) * sqrt(2)}]
    body.require_cylindrical_walls(walls, cones=cones)
    body.require_presentation(contract["presentation"])


def _volume_mm3(p: dict[str, float]) -> float:
    """Calculate volume from the design, not from the measured CAD body.

    Valid for the tested states: each hole is inside its own plate, the
    two gussets do not overlap one another and the countersink fits the
    upper plate thickness.
    """
    arm = p["arm_length_mm"]
    wall = p["wall_thickness_mm"]
    foot = p["foot_thickness_mm"]
    top_thickness = p["top_gusset_thickness_mm"]
    bottom_thickness = p["bottom_gusset_thickness_mm"]
    # Account for the overlap between the perpendicular walls only once.
    walls = (2 * arm * wall - wall**2) * (27 + foot)
    # Only the triangular area outside both walls adds material.
    top = (p["top_gusset_leg_mm"] - 2 * wall)**2 / 2 * top_thickness
    bottom = (p["bottom_gusset_leg_mm"] - 2 * wall)**2 / 2 * bottom_thickness
    support = (2 * arm * 18 + pi * 18**2 / 4) * foot

    rail_bores = 4 * pi * (p["rail_bolt_diameter_mm"] / 2)**2 * wall
    core = p["mft_screw_diameter_mm"] / 2
    head = p["mft_screw_head_diameter_mm"] / 2
    screw_bore = pi * core**2 * top_thickness
    # Extra countersink volume beyond the cylindrical through bore.
    countersink = pi * (head - core) * (head**2 + head * core - 2 * core**2) / 3
    driver_access = pi * (p["screwdriver_clearance_diameter_mm"] / 2)**2 * bottom_thickness

    return walls + top + bottom + support - rail_bores - screw_bore - countersink - driver_access

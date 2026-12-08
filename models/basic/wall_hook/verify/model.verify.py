"""Check the Wall Hook after screw-hole parameter changes.

The nominal volume comes from the retained production STEP reference.
See verification.md for the design and test cases.
"""

from __future__ import annotations

from math import isclose, pi
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

DEFAULTS = {
    "overall_height_mm": 57,
    "thickness_mm": 15,
    "rib_mm": 6,
    "opening_width_mm": 20,
    "opening_depth_mm": 25,
    "short_tip_rise_mm": 10,
    "short_outer_height_mm": 16,
    "hole_diameter_mm": 4.2,
    "upper_hole_from_top_mm": 10,
    "lower_hole_from_bottom_mm": 17,
    "front_hole_chamfer_mm": 1,
    "rear_hole_relief_mm": 0.3,
    "tool_access_diameter_mm": 8,
    "face_chamfer_mm": 1.5,
    "profile_fillet_mm": 2,
    "window_fillet_mm": 2,
}

CHANGES = (
    ("hole_diameter_mm", 4.4, 10125.367003349547),
    ("hole_diameter_mm", 4.2, 10142.262488640554),
    ("front_hole_chamfer_mm", 0.8, 10148.034641542748),
    ("front_hole_chamfer_mm", 1, 10142.262488640554),
    ("rear_hole_relief_mm", 0.4, 10141.26136778161),
    ("rear_hole_relief_mm", 0.3, 10142.262488640554),
    ("upper_hole_from_top_mm", 11, 10142.262488640554),
    ("upper_hole_from_top_mm", 10, 10142.262488640554),
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check four screw-hole edit/restore pairs against the independent reference."""
    p = DEFAULTS.copy()
    changes = tuple((row[0], row[1]) for row in CHANGES)
    for row, body in zip(CHANGES, model.edit_sequence(changes), strict=True):
        p[row[0]] = row[1]
        _check_design(body, p, row[2])


def test_combined_parameters(model: NativeModelProbe) -> None:
    """TC-03: Change the four tested screw-hole inputs together."""
    changes = {
        "hole_diameter_mm": 4.4,
        "front_hole_chamfer_mm": 0.8,
        "rear_hole_relief_mm": 0.4,
        "upper_hole_from_top_mm": 11,
    }
    p = {**DEFAULTS, **changes}
    body = next(model.edit_sequence((changes,)))
    volume = 10142.262488640554 - 2 * (_hole_volume(p) - _hole_volume(DEFAULTS))
    _check_design(body, p, volume)


def _hole_volume(p: dict[str, float]) -> float:
    """Calculate material removed by a straight bore and two 90-degree entries."""
    r = p["hole_diameter_mm"] / 2
    f = p["front_hole_chamfer_mm"]
    b = p["rear_hole_relief_mm"]
    return pi * (p["rib_mm"] * r**2 + r * (f**2 + b**2) + (f**3 + b**3) / 3)


def _check_design(body: Body, p: dict[str, float], volume: float) -> None:
    """Check WH-01–02 and color at the specified independent volume state."""
    thickness = p["thickness_mm"]
    height = p["overall_height_mm"]
    rib = p["rib_mm"]
    assert all(isclose(a, b, rel_tol=0, abs_tol=0.0001)
               for actual, expected in (
                   (body.minimum, (0, -thickness / 2, 0)),
                   (body.maximum, (2 * rib + p["opening_width_mm"], thickness / 2, height)),
               )
               for a, b in zip(actual, expected, strict=True))
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=0.05)
    body.require_cylindrical_walls([
        {"axis": "x", "center_mm": [0, z],
         "radius_mm": p["hole_diameter_mm"] / 2,
         "axial_interval_mm": [p["rear_hole_relief_mm"], rib - p["front_hole_chamfer_mm"]],
         "sweep_deg": 360, "through": True, "axial_centroid_tolerance_mm": 0.01}
        for z in (height - p["upper_hole_from_top_mm"], p["lower_hole_from_bottom_mm"])
    ])
    body.require_appearance({"color": "#FFD21A"})

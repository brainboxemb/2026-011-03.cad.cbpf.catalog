"""Check the Wall Hook after screw-hole parameter changes.

The nominal volume comes from the retained production STEP reference.
See verification.md for the design and test cases.
"""

from __future__ import annotations

from math import isclose, pi, sqrt
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

# Independent volumes for the three geometry-changing edits.
# Moving the upper screw hole retains the nominal volume.
CHANGES = (
    ("hole_diameter_mm", 4.4, 10125.367003349547),
    ("front_hole_chamfer_mm", 0.8, 10148.034641542748),
    ("rear_hole_relief_mm", 0.4, 10141.26136778161),
    ("upper_hole_from_top_mm", 11, None),
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check four screw-hole edit/restore pairs against the independent reference."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    nominal_volume = model.contract["bodies"][0]["volume_mm3"]
    p = nominal.copy()
    cases = tuple(row for name, value, volume in CHANGES for row in (
        (name, value, nominal_volume if volume is None else volume),
        (name, nominal[name], nominal_volume),
    ))
    changes = tuple((name, value) for name, value, _ in cases)
    for (name, value, volume), body in zip(cases, model.edit_sequence(changes), strict=True):
        p[name] = value
        _check_design(model, body, p, volume)


def test_combined_parameters(model: NativeModelProbe) -> None:
    """TC-03: Change the four tested screw-hole inputs together."""
    changes = {
        "hole_diameter_mm": 4.4,
        "front_hole_chamfer_mm": 0.8,
        "rear_hole_relief_mm": 0.4,
        "upper_hole_from_top_mm": 11,
    }
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    p = {**nominal, **changes}
    body = next(model.edit_sequence((changes,)))
    volume = model.contract["bodies"][0]["volume_mm3"] - 2 * (_hole_volume(p) - _hole_volume(nominal))
    _check_design(model, body, p, volume)


def test_window_radius(model: NativeModelProbe) -> None:
    """Check the two uninterrupted upper window arcs after a radius edit and restore."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    top = nominal["overall_height_mm"] - nominal["opening_depth_mm"] - nominal["rib_mm"]
    rib = nominal["rib_mm"]
    right = top - rib * sqrt(2) + rib
    half_straight = nominal["thickness_mm"] / 2 - nominal["face_chamfer_mm"]
    changes = (("window_fillet_mm", 1.8), ("window_fillet_mm", nominal["window_fillet_mm"]))
    for (name, radius), body in zip(changes, model.edit_sequence(changes), strict=True):
        # The right triangle has a 90° upper-left and a 45° upper-right
        # interior angle; arc sweeps are 90° and 135°. The 45° tangent
        # distance is radius * cot(22.5°) = radius * (1 + sqrt(2)).
        body.require_cylindrical_walls([
            {"axis": "y", "center_mm": [rib + radius, top - radius],
             "radius_mm": radius, "axial_interval_mm": [-half_straight, half_straight],
             "sweep_deg": 90, "through": False},
            {"axis": "y", "center_mm": [right - radius * (1 + sqrt(2)), top - radius],
             "radius_mm": radius, "axial_interval_mm": [-half_straight, half_straight],
             "sweep_deg": 135, "through": False},
        ])
        if radius == nominal[name]:
            _check_design(model, body, nominal, model.contract["bodies"][0]["volume_mm3"])


def _hole_volume(p: dict[str, float]) -> float:
    """Calculate material removed by a straight bore and two 90-degree entries."""
    r = p["hole_diameter_mm"] / 2
    f = p["front_hole_chamfer_mm"]
    b = p["rear_hole_relief_mm"]
    return pi * (p["rib_mm"] * r**2 + r * (f**2 + b**2) + (f**3 + b**3) / 3)


def _check_design(model: NativeModelProbe, body: Body, p: dict[str, float], volume: float) -> None:
    """Check WH-01–02 and color at the specified independent volume state."""
    thickness = p["thickness_mm"]
    height = p["overall_height_mm"]
    rib = p["rib_mm"]
    assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
               for actual, expected in (
                   (body.minimum, (0, -thickness / 2, 0)),
                   (body.maximum, (2 * rib + p["opening_width_mm"], thickness / 2, height)),
               )
               for a, b in zip(actual, expected, strict=True))
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=model.contract["tolerance_mm3"])
    body.require_cylindrical_walls([
        {"axis": "x", "center_mm": [0, z],
         "radius_mm": p["hole_diameter_mm"] / 2,
         "axial_interval_mm": [p["rear_hole_relief_mm"], rib - p["front_hole_chamfer_mm"]],
         "sweep_deg": 360, "through": True, "axial_centroid_tolerance_mm": 0.01}
        for z in (height - p["upper_hole_from_top_mm"], p["lower_hole_from_bottom_mm"])
    ])
    body.require_appearance(model.contract["appearance"])

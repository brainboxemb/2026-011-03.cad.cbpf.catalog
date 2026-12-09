"""L bracket: analytic profile area, fillet and two through holes."""

from __future__ import annotations

from math import isclose, pi
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

CHANGES = (
    ("length_mm", 45),
    ("width_mm", 70),
    ("thickness_mm", 8),
    ("hole_diameter_mm", 10),
    ("hole_offset_mm", 20),
    ("hole_x_mm", 28),
    ("fillet_mm", 3),
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check the seven cumulative geometry edits against the independent L-section."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    p = nominal.copy()
    changes = tuple((row[0], row[1]) for row in CHANGES)
    for row, body in zip(CHANGES, model.edit_sequence(changes), strict=True):
        p[row[0]] = row[1]
        _check_design(body, p, model.contract["tolerance_mm3"])


def test_height(model: NativeModelProbe) -> None:
    """Check the vertical leg independently of the seven cumulative edits."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    _check_design(model.edit("height_mm", 35), {**nominal, "height_mm": 35}, model.contract["tolerance_mm3"])


def test_combined_parameters(model: NativeModelProbe) -> None:
    """Change all eight inputs together for the regression test."""
    changes = {**dict(CHANGES), "height_mm": 35}
    body = next(model.edit_sequence((changes,)))
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    _check_design(body, {**nominal, **changes}, model.contract["tolerance_mm3"])


def _check_design(body: Body, p: dict[str, float], volume_tolerance: float) -> None:
    """Check LB-01–03 against the independent dimensions and section formula."""
    length = p["length_mm"]
    height = p["height_mm"]
    width = p["width_mm"]
    thickness = p["thickness_mm"]
    fillet = p["fillet_mm"]
    radius = p["hole_diameter_mm"] / 2
    offset = width / 2 - p["hole_offset_mm"]
    assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
               for actual, expected in ((body.minimum, (0, -width / 2, -height)),
                                        (body.maximum, (length, width / 2, 0)))
               for a, b in zip(actual, expected, strict=True))
    section = thickness * (length + height - thickness) - (1 - pi / 4) * fillet**2
    volume = width * section - 2 * pi * radius**2 * thickness
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=volume_tolerance)
    centers = [[p["hole_x_mm"], y] for y in (offset, -offset)]
    body.require_cylindrical_walls([
        {"axis": "z", "center_mm": center, "radius_mm": radius,
         "axial_interval_mm": [-thickness, 0], "through": True}
        for center in centers
    ], holes={"radius_mm": radius, "centers": centers})

"""Independent design checks for the rounded plate and four through bores."""

from __future__ import annotations

from math import isclose, pi, sqrt
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

CHANGES = (
    ("thickness_mm", 12),
    ("hole_spacing_x_mm", 60),
    ("hole_spacing_y_mm", 40),
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check the cumulative thickness and spacing changes."""
    changed = {}
    for (name, value), body in zip(CHANGES, model.edit_sequence(CHANGES), strict=True):
        changed[name] = value
        _check_plate(body, **changed)


def test_length(model: NativeModelProbe) -> None:
    """Check an independent length edit."""
    _check_plate(model.edit("length_mm", 110), length_mm=110)


def test_width(model: NativeModelProbe) -> None:
    """Check an independent width edit."""
    _check_plate(model.edit("width_mm", 70), width_mm=70)


def test_fillet(model: NativeModelProbe) -> None:
    """Check an independent corner radius edit."""
    _check_plate(model.edit("fillet_mm", 3), fillet_mm=3)


def test_hole_diameter(model: NativeModelProbe) -> None:
    """Check an independent hole diameter edit."""
    _check_plate(model.edit("hole_diameter_mm", 10), hole_diameter_mm=10)


def test_hole_spacing_x(model: NativeModelProbe) -> None:
    """Check an independent X spacing edit."""
    _check_plate(model.edit("hole_spacing_x_mm", 60), hole_spacing_x_mm=60)


def test_hole_spacing_y(model: NativeModelProbe) -> None:
    """Check an independent Y spacing edit."""
    _check_plate(model.edit("hole_spacing_y_mm", 40), hole_spacing_y_mm=40)


def test_combined_parameters(model: NativeModelProbe) -> None:
    """Change all seven inputs together for the regression test."""
    changes = {
        "length_mm": 110,
        "width_mm": 70,
        "thickness_mm": 12,
        "fillet_mm": 3,
        "hole_diameter_mm": 10,
        "hole_spacing_x_mm": 60,
        "hole_spacing_y_mm": 40,
    }
    _check_plate(next(model.edit_sequence((changes,))), **changes)


def _check_plate(body: Body, *, length_mm: float=100, width_mm: float=60, thickness_mm: float=10, fillet_mm: float=2, hole_diameter_mm: float=8, hole_spacing_x_mm: float=70, hole_spacing_y_mm: float=30) -> None:
    """Check PL-01–03 using the independent rounded-rectangle and bore geometry."""
    for actual, expected in (
        (body.minimum, (-length_mm / 2, -width_mm / 2, 0)),
        (body.maximum, (length_mm / 2, width_mm / 2, thickness_mm)),
    ):
        assert all(isclose(a, b, rel_tol=0, abs_tol=0.0001)
                   for a, b in zip(actual, expected, strict=True))
    area = length_mm * width_mm - (4 - pi) * fillet_mm**2 - pi * hole_diameter_mm**2
    assert isclose(body.volume, area * thickness_mm, rel_tol=0, abs_tol=0.01)
    centers = [[x, y] for x in (-hole_spacing_x_mm / 2, hole_spacing_x_mm / 2)
               for y in (-hole_spacing_y_mm / 2, hole_spacing_y_mm / 2)]
    radius = hole_diameter_mm / 2
    walls = [
        {"center_mm": center, "radius_mm": radius,
         "z_interval_mm": [0, thickness_mm], "through": True}
        for center in centers
    ]
    # The four rounded outer corners are quarter-cylinders, not bores.
    walls.extend(
        {
            "center_mm": [sx * (length_mm / 2 - fillet_mm),
                          sy * (width_mm / 2 - fillet_mm)],
            "radius_mm": fillet_mm,
            "z_interval_mm": [0, thickness_mm],
            "sweep_deg": 90,
            "radial_direction": [sx / sqrt(2), sy / sqrt(2)],
        }
        for sx in (-1, 1) for sy in (-1, 1)
    )
    body.require_cylindrical_walls(
        walls, holes={"radius_mm": radius, "centers": centers}
    )

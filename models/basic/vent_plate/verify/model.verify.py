"""Independent rectangular-slot grid checks, including cumulative edits."""

from __future__ import annotations

from math import isclose, pi, sqrt
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

CHANGES = (
    ("columns_count", 5),
    ("pitch_x_mm", 18),
    ("rows_count", 2),
    ("thickness_mm", 6),
    ("vent_length_mm", 8),
    ("vent_width_mm", 12),
    ("offset_x_mm", 23),
    ("offset_y_mm", 21),
    ("pitch_y_mm", 24),
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check the nine cumulative changes to the grid and plate."""
    changed = {}
    for (name, value), body in zip(CHANGES, model.edit_sequence(CHANGES), strict=True):
        changed[name] = value
        _check_grid(model, body, **changed)


def test_row_count(model: NativeModelProbe) -> None:
    """Check the independent row-count edit."""
    _check_grid(model, model.edit("rows_count", 2), rows_count=2)


def test_pitch(model: NativeModelProbe) -> None:
    """Check the independent X pitch edit."""
    _check_grid(model, model.edit("pitch_x_mm", 18), pitch_x_mm=18)


def test_thickness(model: NativeModelProbe) -> None:
    """Check the independent thickness edit."""
    _check_grid(model, model.edit("thickness_mm", 6), thickness_mm=6)


def test_length(model: NativeModelProbe) -> None:
    """Check length and the resulting left-edge-based vent locations."""
    _check_grid(model, model.edit("length_mm", 130), length_mm=130)


def test_width(model: NativeModelProbe) -> None:
    """Check width and the resulting front-edge-based vent locations."""
    _check_grid(model, model.edit("width_mm", 90), width_mm=90)


def test_fillet(model: NativeModelProbe) -> None:
    """Check the four outer corner radii independently."""
    _check_grid(model, model.edit("fillet_mm", 10), fillet_mm=10)


def test_combined_parameters(model: NativeModelProbe) -> None:
    """Change all twelve inputs together for the regression test."""
    changes = {**dict(CHANGES), "length_mm": 130, "width_mm": 90, "fillet_mm": 10}
    _check_grid(model, next(model.edit_sequence((changes,))), **changes)


def _check_grid(model: NativeModelProbe, body: Body, **changes: float) -> None:
    """Calculate expected geometry from independent YAML inputs and requested changes."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    p = {**nominal, **changes}
    length_mm = p["length_mm"]
    width_mm = p["width_mm"]
    thickness_mm = p["thickness_mm"]
    fillet_mm = p["fillet_mm"]
    vent_length_mm = p["vent_length_mm"]
    vent_width_mm = p["vent_width_mm"]
    offset_x_mm = p["offset_x_mm"]
    offset_y_mm = p["offset_y_mm"]
    columns_count = p["columns_count"]
    rows_count = p["rows_count"]
    pitch_x_mm = p["pitch_x_mm"]
    pitch_y_mm = p["pitch_y_mm"]
    for actual, expected in (
        (body.minimum, (-length_mm / 2, -width_mm / 2, 0)),
        (body.maximum, (length_mm / 2, width_mm / 2, thickness_mm)),
    ):
        assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                   for a, b in zip(actual, expected, strict=True))
    area = (length_mm * width_mm - (4 - pi) * fillet_mm**2
            - columns_count * rows_count * vent_length_mm * vent_width_mm)
    assert isclose(body.volume, area * thickness_mm, rel_tol=0, abs_tol=model.contract["tolerance_mm3"])
    body.require_cylindrical_walls([
        {
            "center_mm": [sx * (length_mm / 2 - fillet_mm),
                          sy * (width_mm / 2 - fillet_mm)],
            "radius_mm": fillet_mm,
            "z_interval_mm": [0, thickness_mm],
            "sweep_deg": 90,
            "radial_direction": [sx / sqrt(2), sy / sqrt(2)],
        }
        for sx in (-1, 1) for sy in (-1, 1)
    ])
    x_faces = [offset_x_mm - length_mm / 2 + col * pitch_x_mm + side
               for col in range(columns_count)
               for side in (-vent_length_mm / 2, vent_length_mm / 2)
               for _ in range(rows_count)]
    y_faces = [offset_y_mm - width_mm / 2 + row * pitch_y_mm + side
               for row in range(rows_count)
               for side in (-vent_width_mm / 2, vent_width_mm / 2)
               for _ in range(columns_count)]
    body.require_planar_faces([
        {"axis": "x", "interval_mm": [-length_mm / 2 + 1, length_mm / 2 - 1],
         "coordinates_mm": x_faces},
        {"axis": "y", "interval_mm": [-width_mm / 2 + 1, width_mm / 2 - 1],
         "coordinates_mm": y_faces},
    ])

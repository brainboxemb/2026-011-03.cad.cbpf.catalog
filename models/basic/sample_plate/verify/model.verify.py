"""Check Sample Plate dimensions, bores, boss and rounded corners."""

from __future__ import annotations

from math import isclose, pi, sqrt
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

DEFAULTS = {"width_mm": 80, "depth_mm": 50, "thickness_mm": 8}
CHANGED = {"width_mm": 90, "depth_mm": 60, "thickness_mm": 10}


def test_plate_dimensions(model: NativeModelProbe) -> None:
    """Check three cumulative changes and the original atomic restore."""
    changes = (*CHANGED.items(), DEFAULTS.copy())
    p = DEFAULTS.copy()
    for change, body in zip(changes, model.edit_sequence(changes), strict=True):
        p.update(change if isinstance(change, dict) else (change,))
        _check_plate(body, **p)


def test_combined_parameters(model: NativeModelProbe) -> None:
    """Change all three inputs together for the regression test."""
    _check_plate(next(model.edit_sequence((CHANGED,))), **CHANGED)


def _check_plate(body: Body, *, width_mm: float, depth_mm: float,
                 thickness_mm: float) -> None:
    """Compare measured geometry with the independent plate design."""
    w, d, t = width_mm, depth_mm, thickness_mm
    for actual, expected in (
        (body.minimum, (-w / 2, -d / 2, 0)),
        (body.maximum, (w / 2, d / 2, t + 14)),
    ):
        assert all(isclose(a, b, abs_tol=0.0001, rel_tol=0)
                   for a, b in zip(actual, expected, strict=True))
    volume = (w * d - (4 - pi) * 36 - 2 * pi * 16 - pi * 36) * t
    volume += 14 * pi * (144 - 36)
    assert isclose(body.volume, volume, abs_tol=0.05, rel_tol=0)
    walls = [
        {"center_mm": [x, 0], "radius_mm": 4,
         "z_interval_mm": [0, t], "through": True}
        for x in (-(w - 24) / 2, (w - 24) / 2)
    ]
    walls += [
        {"center_mm": [0, 0], "radius_mm": 6,
         "z_interval_mm": [0, t + 14], "through": True},
        {"center_mm": [0, 0], "radius_mm": 12,
         "z_interval_mm": [t, t + 14]},
    ]
    walls.extend(
        {"center_mm": [sx * (w / 2 - 6), sy * (d / 2 - 6)],
         "radius_mm": 6, "z_interval_mm": [0, t], "sweep_deg": 90,
         "radial_direction": [sx / sqrt(2), sy / sqrt(2)]}
        for sx in (-1, 1) for sy in (-1, 1)
    )
    body.require_cylindrical_walls(walls)

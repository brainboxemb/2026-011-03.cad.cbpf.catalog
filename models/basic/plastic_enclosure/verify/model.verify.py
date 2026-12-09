"""Check the accepted enclosure with fixed XY feature positions."""

from __future__ import annotations

from math import isclose, pi
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

DEFAULTS = {
    "length_mm": 80, "width_mm": 50, "height_mm": 30, "wall_mm": 2,
}
CHANGES = (
    ("height_mm", 32), ("height_mm", 30),
    ("wall_mm", 3), ("wall_mm", 2),
    ("length_mm", 84), ("length_mm", 80),
    ("width_mm", 54), ("width_mm", 50),
)
COMBINED = {
    "length_mm": 84, "width_mm": 54, "height_mm": 32, "wall_mm": 3,
}


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Retain the eight original edit and restore states."""
    p = DEFAULTS.copy()
    for (name, value), body in zip(CHANGES, model.edit_sequence(CHANGES), strict=True):
        p[name] = value
        _check_enclosure(body, **p)


def test_combined_parameters(model: NativeModelProbe) -> None:
    """Change all four enclosure dimensions together for regression."""
    _check_enclosure(next(model.edit_sequence((COMBINED,))), **COMBINED)


def _check_enclosure(body: Body, *, length_mm: float, width_mm: float,
                     height_mm: float, wall_mm: float) -> None:
    """Check independent shell/feature geometry and fixed XY locations."""
    l, w, h, t = length_mm, width_mm, height_mm, wall_mm
    for actual, expected in (
        (body.minimum, (-l / 2, -w / 2, 0)),
        (body.maximum, (l / 2, w / 2, h + 2)),
    ):
        assert all(isclose(a, b, rel_tol=0, abs_tol=0.0001)
                   for a, b in zip(actual, expected, strict=True))
    shell = l * w * h - (l - 2 * t) * (w - 2 * t) * (h - t)
    lip = 2 * ((l - 2 * t + 2) * (w - 2 * t + 2)
               - (l - 2 * t) * (w - 2 * t))
    snap = 14 * 1.5 * 6 + 2 * 1 * 6 / 2
    bosses = 2 * pi * (3.5**2 - 1.25**2) * 12
    rest = 16 * 24 * 3
    assert isclose(body.volume, shell + lip + snap + bosses + rest,
                   rel_tol=0, abs_tol=0.05)
    centers = [[-30, -15], [30, 15]]
    body.require_cylindrical_walls(
        [{"center_mm": center, "radius_mm": radius,
          "z_interval_mm": [t, t + 12]}
         for center in centers for radius in (1.25, 3.5)],
        holes={"radius_mm": 1.25, "centers": centers},
    )
    body.require_planar_faces([
        {"axis": "y", "interval_mm": [17.5, min(22.9, w / 2 - t - 0.1)],
         "coordinates_mm": [19, 20.5]},
    ])

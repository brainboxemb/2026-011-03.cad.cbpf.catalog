"""Independent dimensional checks of the turned blank after parameter edits."""
from __future__ import annotations

from math import isclose, pi, sqrt
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe


def test_crown_and_diameter_edits(model: NativeModelProbe) -> None:
    """Check the linked crown and shoulder after each cumulative edit."""
    dimensions = {name: row["value"] for name, row in model.contract["parameters"].items()}
    edits = (("head_diameter_mm", 58), ("crown_radius_mm", 110))
    for (name, value), body in zip(edits, model.edit_sequence(edits), strict=True):
        dimensions[name] = value
        _check_blank(model, body, dimensions)


def _check_blank(model: NativeModelProbe, body: Body, dimensions: dict) -> None:
    r = dimensions["head_diameter_mm"] / 2
    stem = dimensions["stem_diameter_mm"] / 2
    height = dimensions["overall_height_mm"]
    rim = dimensions["head_rim_height_mm"]
    radius = dimensions["crown_radius_mm"]

    cap_height = radius - sqrt(radius**2 - r**2)
    shoulder = height - cap_height - rim
    volume = pi * (stem**2 * shoulder + r**2 * rim
                   + cap_height**2 * (radius - cap_height / 3))

    for observed, expected in ((body.minimum, (-r, -r, 0)),
                               (body.maximum, (r, r, height))):
        assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                   for a, b in zip(observed, expected, strict=True))
    assert isclose(body.volume, volume, rel_tol=0,
                   abs_tol=model.contract["tolerance_mm3"])
    body.require_cylindrical_walls([
        {"center_mm": [0, 0], "radius_mm": stem,
         "z_interval_mm": [0, shoulder]},
        {"center_mm": [0, 0], "radius_mm": r,
         "z_interval_mm": [shoulder, height - cap_height]},
    ])

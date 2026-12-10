"""Check that the annular cross section stays constant during length edits."""

from __future__ import annotations

from math import isclose, pi
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_tube_length(model: NativeModelProbe) -> None:
    """Check length changes, bore geometry and restoration."""
    nominal = model.contract["parameters"]["length_mm"]["value"]
    reference = model.contract["bodies"][0]
    nominal_walls = model.contract["cylindrical_walls"]
    outer, inner = sorted((wall["radius_mm"] for wall in nominal_walls), reverse=True)
    area = pi * (outer**2 - inner**2)
    lengths = (300, 500, nominal)
    changes = tuple(("length_mm", length) for length in lengths)
    for length, body in zip(lengths, model.edit_sequence(changes), strict=True):
        minimum = [-length / 2, *reference["minimum"][1:]]
        maximum = [length / 2, *reference["maximum"][1:]]
        assert all(isclose(a, b, abs_tol=body.tolerance, rel_tol=0)
                   for a, b in zip(body.minimum + body.maximum, minimum + maximum, strict=True))
        assert isclose(body.volume, area * length,
                       abs_tol=model.contract["tolerance_mm3"], rel_tol=0)
        walls = [{**wall, "axial_interval_mm": [-length / 2, length / 2]}
                 for wall in nominal_walls]
        body.require_cylindrical_walls(walls)
        body.require_presentation(model.contract["presentation"])

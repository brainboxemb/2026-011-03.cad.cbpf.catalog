"""Shared length checks for the two fixed guide rail cross sections."""

from __future__ import annotations

from math import isclose
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def verify_length(model: NativeModelProbe) -> None:
    """Check length changes against the independent nominal YAML geometry."""
    nominal = model.contract["parameters"]["length_mm"]["value"]
    reference = model.contract["bodies"][0]
    area = reference["volume_mm3"] / nominal
    lengths = (400, 1000, nominal)
    changes = tuple(("length_mm", length) for length in lengths)
    for length, body in zip(lengths, model.edit_sequence(changes), strict=True):
        minimum = [reference["minimum"][0], -length / 2, reference["minimum"][2]]
        maximum = [reference["maximum"][0], length / 2, reference["maximum"][2]]
        assert all(isclose(a, b, abs_tol=body.tolerance, rel_tol=0)
                   for a, b in zip(body.minimum + body.maximum, minimum + maximum, strict=True))
        assert isclose(body.volume, area * length,
                       abs_tol=model.contract["tolerance_mm3"], rel_tol=0)
        body.require_presentation(model.contract["presentation"])

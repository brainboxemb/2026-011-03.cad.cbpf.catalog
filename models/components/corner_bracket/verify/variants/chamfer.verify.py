"""Experimental grouped edit checks; do not merge."""
from __future__ import annotations

from typing import TYPE_CHECKING

from models.components.corner_bracket.verify.verification import check_grouped_sequence

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Measure grouped parameter changes for the performance investigation."""
    check_grouped_sequence(model, "chamfer")

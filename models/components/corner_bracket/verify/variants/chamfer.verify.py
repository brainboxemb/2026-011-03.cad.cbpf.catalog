"""Native chamfer corner bracket regression."""
from __future__ import annotations

from typing import TYPE_CHECKING

from models.components.corner_bracket.verify.verification import check_sequence

if TYPE_CHECKING:
    from cad_model_build.verification import NativeModelProbe


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Verify the qualified chamfer variant through its full edit sequence."""
    check_sequence(model, "chamfer")

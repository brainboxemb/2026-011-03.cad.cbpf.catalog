"""Independent retained cross-sectional area and profile envelope."""

from __future__ import annotations

from models.components.guide_rail.verify.verification import verify_length

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_rail_length(model: NativeModelProbe) -> None:
    """Check Makita length changes against the retained independent profile area."""
    verify_length(model, width=182.5, height=10.28, area=461.28179549999993)

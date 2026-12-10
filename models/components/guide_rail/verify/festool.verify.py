"""Independent retained cross-sectional area and profile envelope."""

from __future__ import annotations

from typing import TYPE_CHECKING

from models.components.guide_rail.verify.verification import verify_length

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_rail_length(model: NativeModelProbe) -> None:
    """Check Festool length changes against the retained independent profile area."""
    verify_length(model, "festool")

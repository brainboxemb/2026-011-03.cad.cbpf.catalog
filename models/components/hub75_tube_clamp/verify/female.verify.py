"""Retained independent volumes for this Free dovetail interface."""

from __future__ import annotations

from models.components.hub75_tube_clamp.verify.verification import verify_clamp

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_clamp_bore(model: NativeModelProbe) -> None:
    """Verify the female Free seat through all four retained edit states."""
    verify_clamp(model, [1074.6992947060894,1053.8052958359685,1118.179541489648,1064.3148626078569])

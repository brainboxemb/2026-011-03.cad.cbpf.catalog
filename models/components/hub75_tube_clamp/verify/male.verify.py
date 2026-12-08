"""Retained independent volumes for this Free dovetail interface."""

from __future__ import annotations

from models.components.hub75_tube_clamp.verify.verification import verify_clamp

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_clamp_bore(model: NativeModelProbe) -> None:
    """Verify the male Free seat through all four retained edit states."""
    verify_clamp(model, [1227.7084876808228,1206.8287750864758,1271.184673020642,1217.3311350184908])

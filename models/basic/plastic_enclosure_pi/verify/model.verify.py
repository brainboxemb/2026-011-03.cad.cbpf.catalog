"""Check enclosure envelope, independent replay volumes and material."""

from __future__ import annotations

from math import isclose
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

CHANGED = {
    "board_width_mm": 87, "board_depth_mm": 58, "height_mm": 26,
    "wall_mm": 2.2, "corner_radius_mm": 6,
}
# Independently established by the corrected source replay, not by CBPF.
VOLUMES = (
    24283.313614683684,
    24846.455207337298,
    26106.986172252247,
    28518.17412900899,
    28407.87668549596,
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check all five cumulative edits and the original atomic restore."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    changes = (*({name: value} for name, value in CHANGED.items()), nominal.copy())
    p = nominal.copy()
    for change, volume, body in zip(changes, (*VOLUMES, model.contract["bodies"][0]["volume_mm3"]), model.edit_sequence(changes),
                                    strict=True):
        p.update(change)
        _check_enclosure(model, body, p, volume)


def test_combined_parameters(model: NativeModelProbe) -> None:
    """Reach the fifth cumulative state with one combined edit."""
    _check_enclosure(model, next(model.edit_sequence((CHANGED,))), CHANGED, VOLUMES[4])


def _check_enclosure(model: NativeModelProbe, body: Body, parameters: dict, volume: float) -> None:
    """Check the envelope, source-replay volume and final-body presentation."""
    w = (parameters["board_width_mm"] + 10) / 2
    d = (parameters["board_depth_mm"] + 10) / 2
    for actual, expected in (
        (body.minimum, (-w, -d, 0)),
        (body.maximum, (w, d, parameters["height_mm"])),
    ):
        assert all(isclose(a, b, abs_tol=body.tolerance, rel_tol=0)
                   for a, b in zip(actual, expected, strict=True))
    assert isclose(body.volume, volume, abs_tol=model.contract["tolerance_mm3"], rel_tol=0)
    body.require_presentation(model.contract["presentation"])

"""Check uniform CSG scaling from the independent 50 mm volume oracle."""

from __future__ import annotations

from math import isclose
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe


def test_scale_up(model: NativeModelProbe) -> None:
    """Check the 60 mm scale-up from nominal."""
    _check_scale(model.edit("size_mm", 60), 60)


def test_scale_down(model: NativeModelProbe) -> None:
    """Check the 40 mm scale-down from nominal."""
    _check_scale(model.edit("size_mm", 40), 40)


def _check_scale(body: Body, size: float) -> None:
    """Check CSG-01–02 using the independent cubic scaling law."""
    half = size / 2
    for actual, expected in ((body.minimum, -half), (body.maximum, half)):
        assert all(isclose(v, expected, rel_tol=0, abs_tol=0.0001)
                   for v in actual)
    expected_volume = 36621.8354519 * (size / 50) ** 3
    assert isclose(body.volume, expected_volume, rel_tol=0, abs_tol=1)

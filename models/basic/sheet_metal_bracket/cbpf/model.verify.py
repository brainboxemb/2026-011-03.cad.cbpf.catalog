"""First independent saved-native edit checks for the sheet-metal bracket.

The original STEP owns the default envelope and volume. Extension of one
straight dimension must move only the corresponding outer bound. These
checks do not qualify all sheet rules, flange angles or flat pattern yet.
"""
from math import isclose

MINIMUM = (-2.005, 0, -2.01)
MAXIMUM = (133.378113837, 60, 30)
REFERENCE_VOLUME_MM3 = 30855.259738561967


def check_bounds(body, maximum):
    for actual, expected in ((body.minimum, MINIMUM), (body.maximum, maximum)):
        assert all(isclose(a, b, rel_tol=0, abs_tol=0.0001)
                   for a, b in zip(actual, expected, strict=True)), (actual, expected)


def check_extension(model, name, original, increased, axis):
    extended, restored = model.edit_sequence(((name, increased), (name, original)))
    maximum = list(MAXIMUM)
    maximum[axis] += increased - original
    print(f"Native bracket edit {name}={increased}: min={extended.minimum}, max={extended.maximum}, volume={extended.volume}", flush=True)
    check_bounds(extended, maximum)
    assert extended.volume > REFERENCE_VOLUME_MM3
    check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def test_blank_width(model):
    check_extension(model, "width_mm", 120, 125, 0)


def test_blank_depth(model):
    check_extension(model, "depth_mm", 60, 65, 1)


def test_long_flange_height(model):
    check_extension(model, "long_flange_height_mm", 30, 35, 2)

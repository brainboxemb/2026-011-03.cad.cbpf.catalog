"""First independent saved-native edit checks for the sheet-metal bracket.

The original STEP owns the default envelope and volume. Straight blank extensions retain the other outer bounds. The long flange
edit tests a separate corner-intersection hypothesis; it is diagnostic
until independently reconciled with the retained native source. These
checks do not qualify all sheet rules, flange angles or flat pattern yet.
"""
from math import isclose, radians, tan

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
    # Diagnostic hypothesis: the adjoining 60-degree flange is trimmed by
    # the long flange corner. A 5 mm vertical increase moves the intersection
    # horizontally by 5 / tan(60 degrees). Check this explicitly, not via a
    # looser tolerance or a replacement reference STEP.
    extended, restored = model.edit_sequence((
        ("long_flange_height_mm", 35), ("long_flange_height_mm", 30),
    ))
    expected = (MAXIMUM[0] + 5 / tan(radians(60)), MAXIMUM[1], 35)
    print(f"Native bracket long flange edit: min={extended.minimum}, "
          f"max={extended.maximum}, volume={extended.volume}; "
          f"restored max={restored.maximum}, volume={restored.volume}", flush=True)
    check_bounds(extended, expected)
    assert extended.volume > REFERENCE_VOLUME_MM3
    check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)



def test_hem_length(model):
    # An inward return grows in material, without moving the external bend
    # or the other flanges. It must restore the original envelope and mass.
    extended, restored = model.edit_sequence((
        ("hem_length_mm", 10), ("hem_length_mm", 8),
    ))
    print(f"Native bracket hem edit: min={extended.minimum}, "
          f"max={extended.maximum}, volume={extended.volume}", flush=True)
    check_bounds(extended, MAXIMUM)
    # Entire 60 mm hem span, 2 mm material, 2 mm longer return.
    assert isclose(extended.volume, REFERENCE_VOLUME_MM3 + 60 * 2 * 2,
                   rel_tol=0, abs_tol=0.05)
    check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def test_end_flange_height(model):
    # The third flange has its own native height, independent of the two
    # long flanges. A longer end flange must add material; the long-side
    # blank extent and the hem's outside bend remain fixed.
    extended, restored = model.edit_sequence((
        ("end_flange_height_mm", 22), ("end_flange_height_mm", 20),
    ))
    print(f"Native bracket end flange edit: min={extended.minimum}, "
          f"max={extended.maximum}, volume={extended.volume}", flush=True)
    for a, b in zip(extended.minimum, MINIMUM, strict=True):
        assert isclose(a, b, rel_tol=0, abs_tol=0.0001)
    assert isclose(extended.maximum[1], MAXIMUM[1], rel_tol=0, abs_tol=0.0001)
    assert extended.volume > REFERENCE_VOLUME_MM3
    check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def test_thickness(model):
    # A change in sheet rule thickness must propagate through all existing
    # edge flange/hem references. Do not prescribe an unverified corner trim.
    thicker, restored = model.edit_sequence((
        ("thickness_mm", 2.5), ("thickness_mm", 2),
    ))
    print(f"Native bracket thickness edit: min={thicker.minimum}, "
          f"max={thicker.maximum}, volume={thicker.volume}", flush=True)
    assert thicker.volume > REFERENCE_VOLUME_MM3
    assert thicker.minimum[2] < MINIMUM[2]
    check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)

"""Independent plate/cylinder union volumes at the original design dimensions."""
from math import asin, isclose, pi, sqrt

DEFAULTS = {
    "length_mm": 40, "width_mm": 30, "thickness_mm": 3,
    "knuckle_diameter_mm": 8, "knuckle_length_mm": 40,
    "knuckle_y_mm": 33, "knuckle_z_mm": 4,
}


def check_leaf(body, p):
    length, width, thickness, diameter, knuckle_length, y, z = (
        p[key] for key in DEFAULTS
    )
    radius = diameter / 2
    # In these small, source-near edits, the plate top crosses the lower
    # half of the circle, and the cylinder never extends below Z=0.
    a = z - thickness
    start = -sqrt(radius**2 - a**2)
    end = width - y
    assert 0 <= a < radius and z >= radius and start < end <= 0

    def integral(u):
        return (u * sqrt(radius**2 - u**2) + radius**2 * asin(u / radius)) / 2 - a*u

    overlap_area = integral(end) - integral(start)
    volume = length * width * thickness + pi * radius**2 * knuckle_length
    volume -= min(length, knuckle_length) * overlap_area
    bounds = (0, 0, 0, max(length, knuckle_length),
              max(width, y + radius), max(thickness, z + radius))
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=0.01)
    assert all(isclose(v, e, rel_tol=0, abs_tol=0.0001)
               for v, e in zip(body.minimum + body.maximum, bounds, strict=True))


def test_source_dimension_edits(model):
    # Independent edit/restore of each source dimension, using the
    # existing saved native document rather than recompiling CBPF.
    edits = (("length_mm", 42), ("width_mm", 31), ("thickness_mm", 3.5),
             ("knuckle_diameter_mm", 7.8), ("knuckle_length_mm", 42),
             ("knuckle_y_mm", 32.8), ("knuckle_z_mm", 4.1))
    changes = tuple(pair for k, v in edits for pair in ((k, v), (k, DEFAULTS[k])))
    p = DEFAULTS.copy()
    for (name, value), body in zip(changes, model.edit_sequence(changes), strict=True):
        p[name] = value
        check_leaf(body, p)

"""Tests for parameter changes in the Bolted Flange.

The test runner passes a NativeModelProbe object to each test.
It opens the saved SolidCraft model, changes parameters and returns
the measured geometry.

Each test starts with the nominal model. The sequence test keeps
earlier changes, the individual tests change one parameter at a time,
and the regression test changes all eight parameters together.
Expected dimensions and volume are calculated from the requested
parameter values, not from the measured model.

See verification.md for the test plan.
"""

from __future__ import annotations

from math import cos, isclose, pi, sin
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

CHANGES = (
    ("flange_thickness_mm", 12),
    ("hub_height_mm", 20),
    ("bolt_circle_mm", 76),
    ("bolt_count", 8),
    ("bolt_diameter_mm", 10),
    ("bore_diameter_mm", 26),
    ("hub_diameter_mm", 48),
    ("flange_diameter_mm", 110),
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """TC-02: Change eight parameters in order, keeping the earlier changes."""
    changed = {}
    for (name, value), body in zip(CHANGES, model.edit_sequence(CHANGES), strict=True):
        changed[name] = value
        _check_flange(model, body, **changed)


def test_flange_diameter(model: NativeModelProbe) -> None:
    """TC-03.07: Change only the flange diameter."""
    _check_flange(model, model.edit("flange_diameter_mm", 110), flange_diameter_mm=110)


def test_hub_diameter(model: NativeModelProbe) -> None:
    """TC-03.06: Change only the hub diameter."""
    _check_flange(model, model.edit("hub_diameter_mm", 48), hub_diameter_mm=48)


def test_hub_height(model: NativeModelProbe) -> None:
    """TC-03.01: Change only the hub height."""
    _check_flange(model, model.edit("hub_height_mm", 20), hub_height_mm=20)


def test_bolt_circle(model: NativeModelProbe) -> None:
    """TC-03.02: Change only the bolt circle diameter."""
    _check_flange(model, model.edit("bolt_circle_mm", 76), bolt_circle_mm=76)


def test_bolt_count(model: NativeModelProbe) -> None:
    """TC-03.03: Change only the number of mounting holes."""
    _check_flange(model, model.edit("bolt_count", 8), bolt_count=8)


def test_bolt_diameter(model: NativeModelProbe) -> None:
    """TC-03.04: Change only the mounting hole diameter."""
    _check_flange(model, model.edit("bolt_diameter_mm", 10), bolt_diameter_mm=10)


def test_bore_diameter(model: NativeModelProbe) -> None:
    """TC-03.05: Change only the central bore diameter."""
    _check_flange(model, model.edit("bore_diameter_mm", 26), bore_diameter_mm=26)


def test_combined_parameters(model: NativeModelProbe) -> None:
    """TC-04: Change all eight parameters in one transaction."""
    changes = dict(CHANGES)
    body = next(model.edit_sequence((changes,)))
    _check_flange(model, body, **changes)


def _check_flange(model: NativeModelProbe, body: Body, **changes: float) -> None:
    """Calculate expected geometry from independent YAML inputs and requested changes."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    p = {**nominal, **changes}
    flange_diameter_mm = p["flange_diameter_mm"]
    flange_thickness_mm = p["flange_thickness_mm"]
    hub_diameter_mm = p["hub_diameter_mm"]
    hub_height_mm = p["hub_height_mm"]
    bore_diameter_mm = p["bore_diameter_mm"]
    bolt_diameter_mm = p["bolt_diameter_mm"]
    bolt_circle_mm = p["bolt_circle_mm"]
    bolt_count = p["bolt_count"]
    flange_r, hub_r, bore_r, bolt_r = (
        flange_diameter_mm / 2, hub_diameter_mm / 2,
        bore_diameter_mm / 2, bolt_diameter_mm / 2
    )
    top = flange_thickness_mm + hub_height_mm
    # Check the overall bounds of the flange and hub (BF-05).
    for actual, expected in ((body.minimum, (-flange_r, -flange_r, 0)),
                             (body.maximum, (flange_r, flange_r, top))):
        assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                   for a, b in zip(actual, expected, strict=True)), (
            f"BF-05 bounds: expected {expected}, observed {actual}"
        )
    # Subtract the central bore and mounting holes from the two cylinders (BF-05).
    volume = pi * ((flange_r**2 - bore_r**2 - bolt_count * bolt_r**2)
                   * flange_thickness_mm + (hub_r**2 - bore_r**2) * hub_height_mm)
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=model.contract["tolerance_mm3"]), (
        f"BF-05 volume: expected {volume} mm³, observed {body.volume} mm³"
    )
    # Check the flange, hub and central bore (BF-01–03).
    walls = [
        {"center_mm": [0, 0], "radius_mm": bore_r,
         "z_interval_mm": [0, top], "through": True},
        {"center_mm": [0, 0], "radius_mm": hub_r,
         "z_interval_mm": [flange_thickness_mm, top]},
        {"center_mm": [0, 0], "radius_mm": flange_r,
         "z_interval_mm": [0, flange_thickness_mm]},
    ]
    # Calculate the mounting hole centres, starting at +X (BF-04).
    centers = []
    for i in range(bolt_count):
        angle = 2 * pi * i / bolt_count
        center = [bolt_circle_mm / 2 * cos(angle), bolt_circle_mm / 2 * sin(angle)]
        centers.append(center)
        walls.append({"center_mm": center, "radius_mm": bolt_r,
                      "z_interval_mm": [0, flange_thickness_mm], "through": True})
    body.require_cylindrical_walls(walls, holes={"radius_mm": bolt_r, "centers": centers})

"""Reusable bought-in latch: three functional groups, eight physical bodies."""
from cbpf import assembly, component

from LatchParts import (
    bail_rivet_left, bail_rivet_right, handle, hinge_pin, locking_rivet,
    locking_spring, mounting_foot, pull_bail,
)


def _material(body, material):
    if material is not None:
        name, density, color = material
        return body.with_material(name, density_g_cm3=density, color=color)
    return body


@component
class _LatchBase:
    steel = None
    spring_steel = None

    def build(self):
        # Base-local datum is the original mounting-foot datum.
        _material(mounting_foot(), self.steel)
        _material(locking_spring().rotate(x=180).move(y=-4.2),
                  self.spring_steel)
        _material(locking_rivet().move(x=45.5), self.steel)


@component
class _LatchHandle:
    steel = None

    def build(self):
        _material(handle(), self.steel)
        # Inverse of the original handle pose: hinge centre at (20.5, 0, 7.2).
        _material(hinge_pin().move(x=20.5, z=7.2), self.steel)


@component
class _LatchBail:
    steel = None

    def build(self):
        _material(pull_bail(), self.steel)
        # Original bail frame maps local X/Y/Z to world Y/Z/X.
        # Invert that rotation for hardware and keep the original world pose.
        _material(bail_rivet_left().rotate(z=-90).rotate(x=-90)
                  .move(y=6, z=33.5), self.steel)
        _material(bail_rivet_right().rotate(z=-90).rotate(x=-90)
                  .move(y=6, z=33.5), self.steel)


@assembly
class Latch:
    """One reusable product, with only three functional children."""

    steel = None
    spring_steel = None

    def build(self):
        _LatchBase.instance(
            name="Base", steel=self.steel, spring_steel=self.spring_steel,
        ).at(x=-36.5)
        _LatchHandle.instance(name="Handle", steel=self.steel).at(
            x=-36.5, z=14.5, rotation=(180, 0, 0),
        )
        _LatchBail.instance(name="Bail", steel=self.steel).at(
            x=-36.5, rotation=(90, 0, 90),
        )

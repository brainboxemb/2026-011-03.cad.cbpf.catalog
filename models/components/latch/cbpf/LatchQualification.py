"""Private native part qualification adapters; all geometry belongs to Latch."""
from cbpf import component
from Latch import (
    bail_rivet_left, bail_rivet_right, handle, hinge_pin, locking_rivet,
    locking_spring, mounting_foot, pull_bail,
)

@component
class LatchPullBail:
    pin_hole_diameter_mm = 4.1

    def build(self):
        return pull_bail(self.pin_hole_diameter_mm)


@component
class LatchHandle:
    k_factor = 0.40

    def build(self):
        return handle(self.k_factor)


@component
class LatchHingePin:
    diameter_mm = 3.8
    length_mm = 16.9

    def build(self):
        return hinge_pin(self.diameter_mm, self.length_mm)


@component
class LatchBailRivetLeft:
    shank_diameter_mm = 4

    def build(self):
        return bail_rivet_left(self.shank_diameter_mm)


@component
class LatchBailRivetRight:
    shank_diameter_mm = 4

    def build(self):
        return bail_rivet_right(self.shank_diameter_mm)


@component
class LatchLockingRivet:
    shank_diameter_mm = 3.1

    def build(self):
        return locking_rivet(self.shank_diameter_mm)


@component
class LatchMountingFoot:
    mounting_hole_diameter_mm = 4.2

    def build(self):
        return mounting_foot(self.mounting_hole_diameter_mm)


@component
class LatchLockingSpring:
    width_mm = 8.4

    def build(self):
        return locking_spring(self.width_mm)


"""Source-faithful native eight-part latch; geometry and presentation are separate."""
from cbpf import Material, assembly

from LatchParts import (
    LatchBailRivetLeft, LatchBailRivetRight, LatchHandle, LatchHingePin,
    LatchLockingRivet, LatchLockingSpring, LatchMountingFoot, LatchPullBail,
)

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")
SPRING_STEEL = Material("Spring steel", density_g_cm3=7.85, color="#9EA5AB")


@assembly
class Latch:
    def build(self):
        # Original local part datums, mapped into the native latch frame.
        LatchMountingFoot.with_material(STEEL).instance(
            name="MountingFoot",
        ).at(x=-36.5)
        LatchHandle.with_material(STEEL).instance(
            name="Handle",
        ).at(x=-36.5, z=14.5, rotation=(180, 0, 0))
        LatchPullBail.with_material(STEEL).instance(
            name="PullBail",
        ).at(x=-36.5, rotation=(90, 0, 90))
        LatchBailRivetLeft.with_material(STEEL).instance(
            name="BailRivetLeft",
        ).at(x=-3, z=6)
        LatchBailRivetRight.with_material(STEEL).instance(
            name="BailRivetRight",
        ).at(x=-3, z=6)
        LatchHingePin.with_material(STEEL).instance(
            name="HingePin",
        ).at(x=-16, z=7.3)
        LatchLockingSpring.with_material(SPRING_STEEL).instance(
            name="LockingSpring",
        ).at(x=-36.5, y=-4.2, rotation=(180, 0, 0))
        LatchLockingRivet.with_material(STEEL).instance(
            name="LockingRivet",
        ).at(x=9)


model = Latch()

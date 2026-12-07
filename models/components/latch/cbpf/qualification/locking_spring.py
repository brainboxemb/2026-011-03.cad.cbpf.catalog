"""Qualification entrypoint for LatchLockingSpring; material is not part geometry."""
from cbpf import Material
from LatchQualification import LatchLockingSpring

material = Material("Spring steel", density_g_cm3=7.85, color="#9EA5AB")
model = LatchLockingSpring().with_material(material)

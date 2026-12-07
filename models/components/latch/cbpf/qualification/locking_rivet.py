"""Qualification entrypoint for LatchLockingRivet; material is not part geometry."""
from cbpf import Material
from LatchQualification import LatchLockingRivet

material = Material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")
model = LatchLockingRivet().with_material(material)

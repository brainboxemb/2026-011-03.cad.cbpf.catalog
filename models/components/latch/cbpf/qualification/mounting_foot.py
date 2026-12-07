"""Qualification entrypoint for LatchMountingFoot; material is not part geometry."""
from cbpf import Material
from LatchQualification import LatchMountingFoot

material = Material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")
model = LatchMountingFoot().with_material(material)

"""Qualification entrypoint for LatchHandle; material is not part geometry."""
from cbpf import Material
from LatchQualification import LatchHandle

material = Material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")
model = LatchHandle().with_material(material)

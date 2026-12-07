"""Qualification entrypoint for LatchHingePin; material is not part geometry."""
from cbpf import Material
from LatchQualification import LatchHingePin

material = Material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")
model = LatchHingePin().with_material(material)

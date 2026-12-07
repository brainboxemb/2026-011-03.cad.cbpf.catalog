"""Qualification entrypoint for LatchPullBail; material is not part geometry."""
from cbpf import Material
from LatchQualification import LatchPullBail

material = Material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")
model = LatchPullBail().with_material(material)

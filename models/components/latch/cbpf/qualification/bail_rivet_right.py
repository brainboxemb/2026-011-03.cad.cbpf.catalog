"""Qualification entrypoint for LatchBailRivetRight; material is not part geometry."""
from cbpf import Material
from LatchQualification import LatchBailRivetRight

material = Material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")
model = LatchBailRivetRight().with_material(material)

"""Qualification entrypoint for LatchBailRivetLeft; material is not part geometry."""
from cbpf import Material
from LatchQualification import LatchBailRivetLeft

material = Material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")
model = LatchBailRivetLeft().with_material(material)

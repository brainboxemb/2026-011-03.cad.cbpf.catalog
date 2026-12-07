"""Standalone presentation of the length-driven reusable M8 mounting rail."""
from cbpf import Material
from MountingRailLengthDriven import MountingRailLengthDriven

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")

model = MountingRailLengthDriven().with_material(STEEL)

"""Standalone presentation of the reusable M8 mounting rail."""
from cbpf import Material
from MountingRailM8 import MountingRailM8

GALVANIZED_STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")

model = MountingRailM8().with_material(GALVANIZED_STEEL)

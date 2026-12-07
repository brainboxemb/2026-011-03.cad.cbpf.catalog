"""Internal qualification: create a 100 mm rail directly, with one full repeat."""
from cbpf import Material
from MountingRailM8 import MountingRailM8

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")

model = MountingRailM8(length_mm=100, repeat_count=1).with_material(STEEL)

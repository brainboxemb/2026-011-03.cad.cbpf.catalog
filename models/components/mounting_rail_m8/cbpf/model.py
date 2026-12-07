"""Internal S116 diagnostic at the original 250 mm nominal length."""
from cbpf import Material
from MountingRailLengthDriven import MountingRailLengthDriven

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")

model = MountingRailLengthDriven().with_material(STEEL)

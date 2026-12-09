"""Actual 50 mm short-stock rail, constructed with the transverse slot absent."""
from cbpf import Material, Parameter
from MountingRailM8 import MountingRailM8

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")
length_mm = Parameter("length_mm", 50)
model = MountingRailM8(length_mm=length_mm).with_material(STEEL)

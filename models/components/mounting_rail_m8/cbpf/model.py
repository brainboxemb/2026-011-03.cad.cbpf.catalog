"""Standalone diagnostic; native sheet component ownership is not supported on S110."""
from MountingRailM8 import build_rail

length_mm = 250
repeat_count = 2
repeat_pitch_mm = 100

model = build_rail(length_mm, repeat_count, repeat_pitch_mm).with_material(
    "Galvanized steel", density_g_cm3=7.85, color="#9EA6AA",
)

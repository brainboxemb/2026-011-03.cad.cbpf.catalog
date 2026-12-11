"""Qualification-only countersink bore construction; do not publish as a product."""
from cbpf import Material
from simple_mft_pattern_probe import PatternMethod, SimpleMFTPatternProbe

MDF = Material("MDF", density_g_cm3=0.70, color="#C8A46A")
model = SimpleMFTPatternProbe.with_material(MDF)(method=PatternMethod.COUNTERSINK)

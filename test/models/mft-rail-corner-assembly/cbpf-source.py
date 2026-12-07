"""Native two-rail MFT corner, with one shared rail definition."""
from cbpf import Material, assembly

from MountingRailM8 import MountingRailM8
from mft_rail_corner_bracket import MFTRailCornerBracket
from mft_rail_corner_insert import MFTRailCornerInsert

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")
PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
RAIL_CENTER_Z_MM = -13.5


@assembly
class MFTRailCornerAssembly:
    rail_length_mm = 150
    rail_repeat_count = 1
    rail_repeat_pitch_mm = 100

    def build(self):
        rail = MountingRailM8.with_material(STEEL)
        # Local +Y is the pattern direction; +Z is the C-opening.
        # Both rail starts lie at the common inside corner.
        rail.instance(
            name="X rail", length_mm=self.rail_length_mm,
            repeat_count=self.rail_repeat_count,
            repeat_pitch_mm=self.rail_repeat_pitch_mm,
        ).at(z=RAIL_CENTER_Z_MM, rotation=(0, 90, -90))
        rail.instance(
            name="Y rail", length_mm=self.rail_length_mm,
            repeat_count=self.rail_repeat_count,
            repeat_pitch_mm=self.rail_repeat_pitch_mm,
        ).at(z=RAIL_CENTER_Z_MM, rotation=(0, -90, 0))

        # Accepted CBPF bracket/insert use local bottom Z=0.
        MFTRailCornerBracket.with_material(PETG).instance(
            name="Corner bracket"
        ).at(z=-33)
        MFTRailCornerInsert.with_material(PETG).instance(
            name="Corner insert"
        ).at(z=-26.8)


model = MFTRailCornerAssembly()

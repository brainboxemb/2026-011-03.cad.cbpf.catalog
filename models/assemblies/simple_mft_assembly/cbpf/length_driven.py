"""Simple MFT with reusable rails and two installed left corner sets."""
from cbpf import BOTTOM, Box, Material, assembly, component

from SimpleMFT import SimpleMFT
from FlexBenchDog import FlexBenchDog
from MountingRailLengthDriven import MountingRailLengthDriven
from mft_rail_corner_bracket import MFTRailCornerBracket
from mft_rail_corner_insert import MFTRailCornerInsert
from models.components.guide_rail.cbpf.component import GuideRail, GuideRailProfile
from models.components.guide_rail.cbpf.materials import ALUMINIUM

MDF = Material("MDF", density_g_cm3=0.70, color="#C8A46A")
STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")
PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")

WORKTOP_WIDTH_MM = 805
WORKTOP_DEPTH_MM = 555
DOG_PITCH_MM = 76
SUPPORT_LENGTH_MM = 1000
PROFILE_DEPTH_MM = 18
PROFILE_WIDTH_MM = 27
GUIDE_WIDTH_MM = 184.2


@component
class SimpleMFTRightExtension:
    width_mm = 195
    depth_mm = 555
    thickness_mm = 18

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.thickness_mm, anchor=BOTTOM)


@assembly
class SimpleMFTLengthDrivenAssembly:
    worktop_thickness_mm = 18
    guide_rail_length_mm = 800
    # Diagnostic only: bind two distinct editable drivers to isolate switch scope.
    long_rail_length_mm = 1000
    cross_rail_length_mm = 519

    def build(self):
        SimpleMFT.with_material(MDF).instance(
            name="Worktop", thickness_mm=self.worktop_thickness_mm,
        ).at()

        extension_width_mm = SUPPORT_LENGTH_MM - WORKTOP_WIDTH_MM
        SimpleMFTRightExtension.with_material(MDF).instance(
            name="Right extension", width_mm=extension_width_mm,
            depth_mm=WORKTOP_DEPTH_MM, thickness_mm=self.worktop_thickness_mm,
        ).at(x=WORKTOP_WIDTH_MM / 2 + extension_width_mm / 2)

        GuideRail.with_material(ALUMINIUM).instance(
            name="Guide rail", profile=GuideRailProfile.FESTOOL,
            length_mm=self.guide_rail_length_mm,
        ).at(x=414 - GUIDE_WIDTH_MM / 2, z=self.worktop_thickness_mm)

        rail_x_mm = -WORKTOP_WIDTH_MM / 2 + PROFILE_DEPTH_MM
        rail_y_mm = WORKTOP_DEPTH_MM / 2 - PROFILE_DEPTH_MM
        rail_z_mm = -PROFILE_WIDTH_MM / 2

        # Both long rails share one definition; local +Y maps to world +X.
        # Each independent definition derives its complete openings from length.
        rail = MountingRailLengthDriven.with_material(STEEL)
        rail.instance(
            name="Upper rail", length_mm=self.long_rail_length_mm,
        ).at(x=rail_x_mm, y=rail_y_mm, z=rail_z_mm, rotation=(0, -90, -90))
        rail.instance(
            name="Lower rail", length_mm=self.long_rail_length_mm,
        ).at(x=rail_x_mm, y=-rail_y_mm, z=rail_z_mm, rotation=(0, 90, -90))
        rail.instance(
            name="Left rail", length_mm=self.cross_rail_length_mm,
        ).at(x=rail_x_mm, y=-rail_y_mm, z=rail_z_mm, rotation=(0, -90, 0))

        # Reuse the qualified two-rail corner interface, not the short test rails.
        bracket = MFTRailCornerBracket.with_material(PETG)
        insert = MFTRailCornerInsert.with_material(PETG)
        bracket.instance(name="Lower left bracket").at(
            x=rail_x_mm, y=-rail_y_mm, z=-33,
        )
        insert.instance(name="Lower left insert").at(
            x=rail_x_mm, y=-rail_y_mm, z=-26.8,
        )

        # At the opposite end of the cross rail the pattern phase differs.
        # The upper X arm faces -Y, using a transverse slot and round hole
        # at 31.5 and 56.5 mm from that end. Its long-rail arm stays standard.
        cross_length_mm = WORKTOP_DEPTH_MM - 2 * PROFILE_DEPTH_MM
        bracket.instance(
            name="Upper left bracket",
            rail_hole_first_x_mm=cross_length_mm - 487.5,
            rail_hole_second_x_mm=cross_length_mm - 462.5,
        ).at(x=rail_x_mm, y=rail_y_mm, z=-33, rotation=(0, 0, -90))
        insert.instance(name="Upper left insert").at(
            x=rail_x_mm, y=rail_y_mm, z=-26.8, rotation=(0, 0, -90),
        )

        # The installed representation is the accepted nominal fit geometry,
        # not a simulation of the free stem's elastic deformation.
        FlexBenchDog.instance(name="Bench dog", installed=1).at(
            x=4 * DOG_PITCH_MM, y=-3 * DOG_PITCH_MM,
            z=self.worktop_thickness_mm,
        )


model = SimpleMFTLengthDrivenAssembly()

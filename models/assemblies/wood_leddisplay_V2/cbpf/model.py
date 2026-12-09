"""Second-generation five-panel cabinet with a lower storage compartment."""
from cbpf import assembly

import WoodDisplayV2Assemblies
import WoodDisplayV2Materials
import WoodDisplayV2Parts

GLASS_WIDTH_MM = 840.0
GLASS_HEIGHT_MM = 360.0
GLASS_THICKNESS_MM = 4.0


@assembly
class Hub75DisplayCaseV2:
    """Complete V2 cabinet with its panels, wood frame, brackets and glazing."""

    opening_width_mm = 844.0
    opening_height_mm = 362.0
    panel_recess_depth_mm = 25.0
    lower_compartment_height_mm = 70.0
    frame_wood_thickness_mm = 12.0
    panel_wood_thickness_mm = 9.0
    cabinet_depth_mm = 120.0
    side_panel_depth_mm = 120.0
    roof_front_overhang_mm = 10.0
    roof_rear_overhang_mm = 1.0
    corner_radius_mm = 4.0
    bracket_width_mm = 24.0
    glazing_wood_width_mm = 12.0
    glazing_wood_depth_mm = 12.0

    def build(self):
        opening_bottom = 2 * self.frame_wood_thickness_mm + self.lower_compartment_height_mm
        WoodDisplayV2Assemblies.HUB75Panels.instance(
            opening_height_mm=self.opening_height_mm, opening_bottom_z_mm=opening_bottom,
            panel_recess_depth_mm=self.panel_recess_depth_mm,
        )
        WoodDisplayV2Assemblies.WoodFrameV2.instance(
            opening_width_mm=self.opening_width_mm, opening_height_mm=self.opening_height_mm,
            lower_compartment_height_mm=self.lower_compartment_height_mm,
            frame_wood_thickness_mm=self.frame_wood_thickness_mm,
            panel_wood_thickness_mm=self.panel_wood_thickness_mm,
            cabinet_depth_mm=self.cabinet_depth_mm, side_panel_depth_mm=self.side_panel_depth_mm,
            roof_front_overhang_mm=self.roof_front_overhang_mm,
            roof_rear_overhang_mm=self.roof_rear_overhang_mm, corner_radius_mm=self.corner_radius_mm,
        )
        WoodDisplayV2Assemblies.CornerBrackets.instance(
            opening_width_mm=self.opening_width_mm, opening_height_mm=self.opening_height_mm,
            frame_wood_thickness_mm=self.frame_wood_thickness_mm,
            cabinet_depth_mm=self.cabinet_depth_mm, bracket_width_mm=self.bracket_width_mm,
            corner_radius_mm=self.corner_radius_mm,
            lower_compartment_height_mm=self.lower_compartment_height_mm,
        )
        WoodDisplayV2Assemblies.GlassFrame.instance(
            opening_width_mm=self.opening_width_mm, opening_height_mm=self.opening_height_mm,
            opening_bottom_z_mm=opening_bottom, glazing_wood_width_mm=self.glazing_wood_width_mm,
            glazing_wood_depth_mm=self.glazing_wood_depth_mm,
        )
        WoodDisplayV2Parts.Board.with_material(WoodDisplayV2Materials.PLEXIGLASS).instance(
            name="Window", width_mm=GLASS_WIDTH_MM,
            depth_mm=GLASS_THICKNESS_MM, height_mm=GLASS_HEIGHT_MM,
        ).at(y=self.glazing_wood_depth_mm,
             z=opening_bottom + (self.opening_height_mm - GLASS_HEIGHT_MM) / 2)


model = Hub75DisplayCaseV2()

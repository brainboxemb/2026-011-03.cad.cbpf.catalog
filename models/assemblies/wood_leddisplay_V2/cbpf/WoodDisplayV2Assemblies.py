"""Local subassemblies of Wood LED Display V2."""
from cbpf import assembly

import WoodDisplayV2Parts
import WoodDisplayV2Materials
import CornerBracket
import HubPanel

PANEL_COUNT = 5
PANEL_PITCH_MM = 160.0
PANEL_DEPTH_MM = 14.5


@assembly
class HUB75Panels:
    opening_height_mm = 362.0
    opening_bottom_z_mm = 12.0
    panel_recess_depth_mm = 25.0

    def build(self):
        panel_front_y = self.panel_recess_depth_mm + PANEL_DEPTH_MM
        panel_center_z = self.opening_bottom_z_mm + self.opening_height_mm / 2
        panel = HubPanel.Hub75Panel.with_material(WoodDisplayV2Materials.PANEL_ENVELOPE)
        for column in range(PANEL_COUNT):
            panel.instance(
                name=f"Panel-{column + 1}", render_detail=HubPanel.RenderDetail.BASIC
            ).at(
                x=(column - PANEL_COUNT // 2) * PANEL_PITCH_MM,
                y=panel_front_y, z=panel_center_z, rotation=(90, 0, 0),
            )


@assembly
class CornerBrackets:
    opening_width_mm = 844.0
    opening_height_mm = 362.0
    frame_wood_thickness_mm = 12.0
    cabinet_depth_mm = 100.0
    bracket_width_mm = 24.0
    corner_radius_mm = 4.0
    lower_compartment_height_mm = 70.0

    def build(self):
        outer_half = self.opening_width_mm / 2 + self.frame_wood_thickness_mm
        top_z = self.opening_height_mm + 2 * self.frame_wood_thickness_mm
        top_z = top_z + self.lower_compartment_height_mm + self.frame_wood_thickness_mm
        front_y = self.bracket_width_mm / 2
        rear_y = self.cabinet_depth_mm - self.bracket_width_mm / 2
        for corner, x, z, angle in (
            ("TopLeft", -outer_half, top_z, 0),
            ("TopRight", outer_half, top_z, 90),
            ("BottomRight", outer_half, 0, 180),
            ("BottomLeft", -outer_half, 0, 270),
        ):
            for side, y in (("Front", front_y), ("Rear", rear_y)):
                CornerBracket.CornerBracket.instance(
                    name=f"{corner}-{side}",
                    arm_width_mm=self.bracket_width_mm,
                    inner_corner_size_mm=self.corner_radius_mm,
                    material_thickness_mm=self.frame_wood_thickness_mm,
                ).at(x=x, y=y, z=z, rotation=(0, angle, 0))


@assembly
class GlassFrame:
    opening_width_mm = 844.0
    opening_height_mm = 362.0
    opening_bottom_z_mm = 12.0
    glazing_wood_width_mm = 12.0
    glazing_wood_depth_mm = 12.0

    def build(self):
        bottom = self.opening_bottom_z_mm
        top = bottom + self.opening_height_mm
        center = bottom + self.opening_height_mm / 2
        horizontal = WoodDisplayV2Parts.GlassStrip.with_material(WoodDisplayV2Materials.GLAZING_HORIZONTAL)
        vertical = WoodDisplayV2Parts.GlassStrip.with_material(WoodDisplayV2Materials.GLAZING_VERTICAL)
        for name, y, z, angle in (
            ("Bottom", 0, bottom, 0),
            ("Top", self.glazing_wood_depth_mm, top, 180),
        ):
            horizontal.instance(
                name=name, length_mm=self.opening_width_mm,
                width_mm=self.glazing_wood_width_mm, depth_mm=self.glazing_wood_depth_mm,
            ).at(y=y, z=z, rotation=(angle, 0, 0))
        for name, x, angle in (
            ("Left", -self.opening_width_mm / 2, 90),
            ("Right", self.opening_width_mm / 2, -90),
        ):
            vertical.instance(
                name=name, length_mm=self.opening_height_mm,
                width_mm=self.glazing_wood_width_mm, depth_mm=self.glazing_wood_depth_mm,
            ).at(x=x, z=center, rotation=(0, angle, 0))


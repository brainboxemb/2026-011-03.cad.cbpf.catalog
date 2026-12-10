"""Local subassemblies of Wood LED Display V2."""
from cbpf import assembly

import wood_display_v2_parts
import wood_display_v2_materials
import corner_bracket
import hub75_panel

PANEL_COUNT = 5
PANEL_PITCH_MM = 160.0


LOWER_SIDE_BAY_FRACTION = 0.30
REAR_BOARD_ZONE_DEPTH_MM = 10.0


@assembly
class WoodFrameV2:
    """Plywood cabinet frame with a lower storage compartment."""

    opening_width_mm = 844.0
    opening_height_mm = 362.0
    lower_compartment_height_mm = 70.0
    frame_wood_thickness_mm = 12.0
    panel_wood_thickness_mm = 9.0
    cabinet_depth_mm = 120.0
    side_panel_depth_mm = 120.0
    roof_front_overhang_mm = 10.0
    roof_rear_overhang_mm = 1.0
    corner_radius_mm = 4.0

    def build(self):
        """Build the frame from its fixed bottom datum upward."""
        # Front view in XZ, nominal heights in mm:
        #
        # Z=468  +==========================+  roof
        #   456  |                          |  opening top
        #        |    five-panel display    |  opening_height_mm=362
        #    94  +==========================+  shelf top
        #    82  |        |        |        |  shelf bottom
        #        |        |        |        |  lower compartment=70
        #    12  +==========================+  bottom top
        #     0  +==========================+  fixed outside datum
        #
        # The shelf fits between the walls; bottom and roof span them.
        wood_thickness_mm = self.frame_wood_thickness_mm
        outer_width_mm = self.opening_width_mm + 2 * wood_thickness_mm
        shelf_bottom_mm = wood_thickness_mm + self.lower_compartment_height_mm
        opening_bottom_mm = shelf_bottom_mm + wood_thickness_mm
        opening_top_mm = opening_bottom_mm + self.opening_height_mm
        self._install_sides_and_bottom(outer_width_mm, opening_top_mm)
        self._install_lower_compartment(shelf_bottom_mm)
        self._install_roof_and_rear(outer_width_mm, shelf_bottom_mm, opening_top_mm)

    def _install_sides_and_bottom(self, outer_width_mm, opening_top_mm):
        """Stand the side walls on the full-width bottom panel."""
        wood_thickness_mm = self.frame_wood_thickness_mm
        side_height_mm = opening_top_mm - wood_thickness_mm
        side_center_mm = (self.opening_width_mm + wood_thickness_mm) / 2
        side = wood_display_v2_parts.SideBoard.with_material(wood_display_v2_materials.SIDE_PLY)
        for name, x in (("Left", -side_center_mm), ("Right", side_center_mm)):
            side.instance(name=name, thickness_mm=wood_thickness_mm, depth_mm=self.side_panel_depth_mm,
                          height_mm=side_height_mm).at(x=x, z=wood_thickness_mm)
        wood_display_v2_parts.Board.with_material(wood_display_v2_materials.BOTTOM_PLY).instance(
            name="Bottom", width_mm=outer_width_mm, depth_mm=self.side_panel_depth_mm,
            height_mm=wood_thickness_mm, corner_radius_mm=self.corner_radius_mm, _rounded_edge="bottom",
        )

    def _install_lower_compartment(self, shelf_bottom_mm):
        """Fit the intermediate shelf and two dividers between the side walls."""
        wood_thickness_mm = self.frame_wood_thickness_mm
        # Clear bays, excluding both divider thicknesses:
        #
        # |<--- 30% --->|#|<----- 40% ----->|#|<--- 30% --->|
        #      246 mm         328 mm          246 mm
        #
        # # = 12 mm divider at the nominal width/thickness.
        internal_depth_mm = self.cabinet_depth_mm - REAR_BOARD_ZONE_DEPTH_MM
        divider_offset_mm = (self.opening_width_mm / 2
                          - (self.opening_width_mm - 2 * wood_thickness_mm) * LOWER_SIDE_BAY_FRACTION
                          - wood_thickness_mm / 2)

        wood_display_v2_parts.Board.with_material(wood_display_v2_materials.SHELF_PLY).instance(
            name="Shelf", width_mm=self.opening_width_mm, depth_mm=internal_depth_mm,
            height_mm=wood_thickness_mm,
        ).at(z=shelf_bottom_mm)
        divider = wood_display_v2_parts.Board.with_material(wood_display_v2_materials.DIVIDER_PLY)
        for name, x in (("DividerLeft", -divider_offset_mm), ("DividerRight", divider_offset_mm)):
            divider.instance(name=name, width_mm=wood_thickness_mm, depth_mm=internal_depth_mm,
                             height_mm=self.lower_compartment_height_mm).at(x=x, z=wood_thickness_mm)

    def _install_roof_and_rear(self, outer_width_mm, shelf_bottom_mm, opening_top_mm):
        """Close the upper display cavity, leaving the rear board inset."""
        wood_thickness_mm = self.frame_wood_thickness_mm
        # Nominal Y datums: front 0; shelf/dividers end 110; rear panel
        # starts 111 and ends 120. Keep the 1 mm clearance. Roof follows
        # the separate side_panel_depth_mm, not the rear-panel datum.
        wood_display_v2_parts.Board.with_material(wood_display_v2_materials.ROOF_PLY).instance(
            name="Roof", width_mm=outer_width_mm,
            depth_mm=self.side_panel_depth_mm + self.roof_front_overhang_mm + self.roof_rear_overhang_mm,
            height_mm=wood_thickness_mm, corner_radius_mm=self.corner_radius_mm, _rounded_edge="top",
        ).at(y=-self.roof_front_overhang_mm, z=opening_top_mm)
        wood_display_v2_parts.RearBoard.with_material(wood_display_v2_materials.REAR_PLY).instance(
            name="Rear", width_mm=self.opening_width_mm, depth_mm=self.panel_wood_thickness_mm,
            height_mm=opening_top_mm - shelf_bottom_mm,
            opening_bottom_mm=wood_thickness_mm + wood_display_v2_parts.HANDLE_SLOT_BOTTOM_MM - shelf_bottom_mm,
        ).at(y=self.cabinet_depth_mm - self.panel_wood_thickness_mm, z=shelf_bottom_mm)


@assembly
class HUB75Panels:
    """Five purchased panels centered in the display opening."""

    render_detail = hub75_panel.RenderDetail.BASIC

    opening_height_mm = 362.0
    opening_bottom_z_mm = 12.0
    panel_recess_depth_mm = 25.0

    def build(self):
        # The LED face (local Z=0) faces the cabinet front (Y=0).
        # Panel depth (+local Z) points into the cabinet (+world Y).
        # Alternate upright/inverted panels as in the five-panel screen:
        # front elevation, world X increasing:
        #       [up] [down] [up] [down] [up]
        panel_center_z = self.opening_bottom_z_mm + self.opening_height_mm / 2
        panel = hub75_panel.Hub75Panel
        if self.render_detail == hub75_panel.RenderDetail.BASIC:
            panel = panel.with_material(wood_display_v2_materials.PANEL_ENVELOPE)
        for column in range(PANEL_COUNT):
            rotation = (90, 0, 180) if column % 2 == 0 else (-90, 0, 0)
            panel.instance(
                name=f"Panel-{column + 1}", render_detail=self.render_detail
            ).at(
                x=(column - PANEL_COUNT // 2) * PANEL_PITCH_MM,
                y=self.panel_recess_depth_mm, z=panel_center_z, rotation=rotation,
            )


@assembly
class CornerBrackets:
    """Eight corner brackets: one front and one rear at each corner."""

    opening_width_mm = 844.0
    opening_height_mm = 362.0
    frame_wood_thickness_mm = 12.0
    cabinet_depth_mm = 100.0
    bracket_width_mm = 24.0
    corner_radius_mm = 4.0
    lower_compartment_height_mm = 70.0

    def build(self):
        # XZ front view; each corner has two Y stations.
        #      0 deg  +---------+  90 deg
        #             |         |
        #    270 deg  +---------+ 180 deg
        # Rotate about Y and keep the front/rear seats at half bracket width.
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
                corner_bracket.CornerBracket.instance(
                    name=f"{corner}-{side}",
                    arm_width_mm=self.bracket_width_mm,
                    inner_corner_size_mm=self.corner_radius_mm,
                    material_thickness_mm=self.frame_wood_thickness_mm,
                ).at(x=x, y=y, z=z, rotation=(0, angle, 0))


@assembly
class GlassFrame:
    """Four mitred glazing strips following the clear display opening."""

    opening_width_mm = 844.0
    opening_height_mm = 362.0
    opening_bottom_z_mm = 12.0
    glazing_wood_width_mm = 12.0
    glazing_wood_depth_mm = 12.0

    def build(self):
        bottom = self.opening_bottom_z_mm
        top = bottom + self.opening_height_mm
        center = bottom + self.opening_height_mm / 2
        horizontal = wood_display_v2_parts.GlassStrip.with_material(wood_display_v2_materials.GLAZING_HORIZONTAL)
        vertical = wood_display_v2_parts.GlassStrip.with_material(wood_display_v2_materials.GLAZING_VERTICAL)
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


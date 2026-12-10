"""Local part geometry of Wood LED Display V2; no presentation policy."""
from cbpf import (
    Anchor, Box, Direction, Edges, Plane, Polygon2D, RoundedRectangle2D,
    Sketch, SlotCenterToCenter2D, component,
)

# Fixed hand-access dimensions shared by the side and rear boards.
HANDLE_SLOT_WIDTH_MM = 30.0
HANDLE_SLOT_BOTTOM_MM = 162.0
HANDLE_SLOT_TOP_MM = 364.0
SIDE_PANEL_NOMINAL_DEPTH_MM = 120.0
HANDLE_SLOT_REAR_CLEARANCE_MM = 20.0
HANDLE_SLOT_CENTER_Y_MM = (
    SIDE_PANEL_NOMINAL_DEPTH_MM - HANDLE_SLOT_REAR_CLEARANCE_MM - HANDLE_SLOT_WIDTH_MM / 2
)
REAR_OPENING_DEPTH_MM = 50.0
REAR_OPENING_RADIUS_MM = 20.0


@component
class Board:
    """Rectangular panel with optional rounding of its two outer corners."""

    width_mm = 100.0
    depth_mm = 100.0
    height_mm = 100.0
    corner_radius_mm = 0.0
    _rounded_edge = None

    def build(self):
        board = Box(self.width_mm, self.depth_mm, self.height_mm,
                    anchor=Anchor.FRONT_BOTTOM)
        if self._rounded_edge == "bottom":
            return board.fillet(
                self.corner_radius_mm,
                edges=Edges.from_anchor(Anchor.BOTTOM_LEFT)
                + Edges.from_anchor(Anchor.BOTTOM_RIGHT),
            )
        if self._rounded_edge == "top":
            return board.fillet(
                self.corner_radius_mm,
                edges=Edges.from_anchor(Anchor.TOP_LEFT)
                + Edges.from_anchor(Anchor.TOP_RIGHT),
            )
        return board


@component
class SideBoard:
    """Side wall with an editable envelope and a fixed hand opening."""

    thickness_mm = 12.0
    depth_mm = 120.0
    height_mm = 444.0

    def build(self):
        board = Box(self.thickness_mm, self.depth_mm, self.height_mm,
                    anchor=Anchor.FRONT_BOTTOM)
        # Fixed hand-slot outline in the side board's YZ plane:
        #
        #      Z=364    /----\
        #               |    |
        #               |    |  straight sides
        #      Z=162    \----/
        #              Y=70  100
        #
        # R15 ends; centers at Z=177 and 349. The opening stays at
        # these source datums when the board envelope is edited.
        radius_mm = HANDLE_SLOT_WIDTH_MM / 2
        center_y_mm = HANDLE_SLOT_CENTER_Y_MM
        bottom_mm = HANDLE_SLOT_BOTTOM_MM
        top_mm = HANDLE_SLOT_TOP_MM
        with Sketch("Side hand slot", plane=Plane.YZ) as slot:
            SlotCenterToCenter2D(
                (center_y_mm, bottom_mm + radius_mm),
                (center_y_mm, top_mm - radius_mm),
                HANDLE_SLOT_WIDTH_MM,
            )
        # The YZ plane bisects this centered-thickness board.
        return board - slot.extrude(self.thickness_mm + 2, dir=Direction.BOTH)


@component
class RearBoard:
    """Inset display-only rear wall with two open side recesses."""

    width_mm = 844.0
    depth_mm = 9.0
    height_mm = 374.0
    opening_bottom_mm = 92.0

    def build(self):
        board = Box(self.width_mm, self.depth_mm, self.height_mm,
                    anchor=Anchor.FRONT_BOTTOM)
        # The recess cutter extends beyond each X edge, so it leaves an
        # open notch rather than a closed hole. The assembly supplies
        # opening_bottom_mm to align the notch with the side hand slot.
        opening_height = HANDLE_SLOT_TOP_MM - HANDLE_SLOT_BOTTOM_MM
        cut_width = REAR_OPENING_DEPTH_MM + REAR_OPENING_RADIUS_MM
        center_x = self.width_mm / 2 - REAR_OPENING_DEPTH_MM + cut_width / 2
        center_z = self.opening_bottom_mm + opening_height / 2
        with Sketch("Rear side openings", plane=Plane.XZ) as openings:
            for x in (-center_x, center_x):
                RoundedRectangle2D(
                    cut_width, opening_height, radius=REAR_OPENING_RADIUS_MM,
                ).move(x=x, y=center_z)
        # XZ normal is -Y; the rear board occupies positive local Y.
        return board - openings.extrude(self.depth_mm + 1, dir=Direction.NEGATIVE)


@component
class GlassStrip:
    """Mitred glazing strip, extruded in the cabinet depth direction."""

    length_mm = 844.0
    width_mm = 12.0
    depth_mm = 12.0

    def build(self):
        # XZ profile: two 45-degree mitres; extrude along +Y.
        #
        #          +----------------+
        #         /                  \
        #        +--------------------+
        #        |<--- length_mm ---->|
        # Vertical section width is width_mm.
        half_length = self.length_mm / 2
        with Sketch("Profile", plane=Plane.XZ) as profile:
            Polygon2D([
                (-half_length, 0), (half_length, 0),
                (half_length - self.width_mm, self.width_mm),
                (-half_length + self.width_mm, self.width_mm),
            ])
        # Forge XZ normal is -Y; the source strip occupies +Y.
        return profile.extrude(self.depth_mm, dir=Direction.NEGATIVE)

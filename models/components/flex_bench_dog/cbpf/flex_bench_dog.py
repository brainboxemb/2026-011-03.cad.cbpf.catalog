"""Flex bench dog — free (manufacturing) geometry.

Side view, not to scale:

         +-------+   Z = above_worktop_mm, working head
         |       |
       +-+       +-+ stop collar
-------+-----------+------- Z = 0, worktop datum
        /         \\
       /     |     \\  tapered insertion stem
      /      |      \\ four flexible legs
      +------+------+ Z = -insertion_length_mm

The slots stop 4 mm below the worktop. The free stem has diametral
interference at its lower end; the Installed representation uses the nominal bore diameter.
It is a geometric fit representation, not a mechanical simulation.
"""

from math import sqrt

from cbpf import *


@component
class FlexBenchDog:
    # Editable dimensions (mm). Interference is diametral, not radial.
    hole_diameter_mm = 20.0
    interference_mm = 0.20
    rim_diameter_mm = 22.0
    above_worktop_mm = 20.0
    insertion_length_mm = 20.0
    slot_width_mm = 1.5
    slot_corner_radius_mm = 0.5
    installed = 0  # 0 = Free, 1 = Installed

    # Fixed design dimensions (mm).
    RIM_THICKNESS_MM = 1.5
    RIM_SEAT_CHAMFER_MM = 1.0
    SLOT_ROOT_THICKNESS_MM = 4.0
    TOP_CHAMFER_MM = 0.6
    BOTTOM_CHAMFER_MM = 1.0
    LOGO_RADIUS_MM = 4.0
    LOGO_LINE_WIDTH_MM = 0.6
    LOGO_DEPTH_MM = 0.6

    def build(self):
        dog = self._build_head()
        dog = self._add_insertion_stem(dog)
        dog = self._cut_flex_slots(dog)
        return self._engrave_logo(dog)

    def _build_head(self):
        """Join the working head to the worktop stop collar."""
        # Stop collar: 45 degree lower seat.
        rim = Cylinder(d=self.rim_diameter_mm, h=self.RIM_THICKNESS_MM,
                       anchor=Anchor.BOTTOM, name="FlexBenchDog")
        rim = rim.chamfer(self.RIM_SEAT_CHAMFER_MM,
                          edges=Edges.from_faces(Faces.BOTTOM))

        upper = Cylinder(d=self.hole_diameter_mm,
                         h=self.above_worktop_mm - self.RIM_THICKNESS_MM,
                         anchor=Anchor.BOTTOM).at(z=self.RIM_THICKNESS_MM)
        upper = upper.chamfer(self.TOP_CHAMFER_MM,
                              edges=Edges.from_faces(Faces.TOP))
        return rim + upper

    def _add_insertion_stem(self, dog):
        """Join the tapered stem and chamfer its insertion end."""
        # Free: tapered stem with diametral interference.
        # Installed: nominal cylindrical envelope for assembly fit.
        # The same feature history is used in both representations.
        stem_diameter_mm = (self.hole_diameter_mm
                            + self.interference_mm * (1 - self.installed))
        insert = Cone(d=stem_diameter_mm,
                      top_d=self.hole_diameter_mm, h=self.insertion_length_mm,
                      anchor=Anchor.BOTTOM).at(z=-self.insertion_length_mm)
        dog = dog + insert
        return dog.chamfer(self.BOTTOM_CHAMFER_MM,
                           edges=Edges.from_faces(Faces.BOTTOM))

    def _cut_flex_slots(self, dog):
        """Cut the four flexible legs with one rounded cross profile."""
        # Cross-slot profile viewed in XY; four material quadrants.
        #
        #                 +Y
        #             .---|---.
        #            / 2  |  1 \
        #      -X   |-----+-----|   +X
        #            \ 3  |  4 /
        #             '---|---'
        #                 -Y
        #
        # One closed cross contour avoids intersecting sketch loops.
        # Cut upward from the free end, leaving a 4 mm solid root.
        slot_span_mm = self.hole_diameter_mm + self.interference_mm + 2.0
        slot_width_mm = self.slot_width_mm
        arm_length_mm = (slot_span_mm - slot_width_mm) / 2
        corner_radius_mm = self.slot_corner_radius_mm
        with Sketch("Flex cross", plane=Plane.XY,
                    offset=-self.insertion_length_mm) as slots:
            Path2D([
                Start(-slot_span_mm / 2, -slot_width_mm / 2),
                Right(arm_length_mm),
                Down(arm_length_mm, radius=corner_radius_mm),
                Right(slot_width_mm),
                Up(arm_length_mm),
                Right(arm_length_mm, radius=corner_radius_mm),
                Up(slot_width_mm),
                Left(arm_length_mm),
                Up(arm_length_mm, radius=corner_radius_mm),
                Left(slot_width_mm),
                Down(arm_length_mm),
                Left(arm_length_mm, radius=corner_radius_mm),
                Close(),
            ])
        # The roof remains flat at Z=-4.
        slot_length_mm = self.insertion_length_mm - self.SLOT_ROOT_THICKNESS_MM
        return dog - slots.extrude(slot_length_mm)

    def _engrave_logo(self, dog):
        """Engrave the three-face BrainBox cube in the working head."""
        # BrainBox isometric cube: one hexagonal outline, three uncut
        # rhombus faces. The 90 degree frame matches the supplied logo
        # (two upper spokes and one downward spoke).
        #
        #              o
        #            /   \
        #           o     o
        #           |\   /|
        #           | \ / |
        #           |  o  |
        #           |  |  |
        #           o  |  o
        #            \ | /
        #              o
        #
        # Work in the regular polygon's native flat-top XY frame.
        radius_mm = self.LOGO_RADIUS_MM
        width_mm = self.LOGO_LINE_WIDTH_MM
        apothem_mm = radius_mm * sqrt(3) / 2
        inset_mm = width_mm / sqrt(3)
        with Sketch("BrainBox logo", plane=Plane.XY,
                    origin=(0, 0, self.above_worktop_mm),
                    rotation=(0, 0, 90)) as logo:
            RegularPolygon2D(sides=6, across_flats=2 * apothem_mm + width_mm)
            # Right diamond, offset inwards by half the stroke width.
            Polygon2D((
                (inset_mm, 0), (radius_mm / 2, apothem_mm - width_mm),
                (radius_mm - inset_mm, 0), (radius_mm / 2, -apothem_mm + width_mm),
            ))
            # Upper-left and lower-left diamonds are mirrored faces.
            for sign in (1, -1):
                Polygon2D((
                    (-inset_mm / 2, sign * width_mm / 2),
                    (radius_mm / 2 - 3 * inset_mm / 2, sign * (apothem_mm - width_mm / 2)),
                    (-radius_mm / 2 + inset_mm / 2, sign * (apothem_mm - width_mm / 2)),
                    (-radius_mm + 3 * inset_mm / 2, sign * width_mm / 2),
                ))
        return dog - logo.extrude(-self.LOGO_DEPTH_MM, profiles=[(0, 0)])

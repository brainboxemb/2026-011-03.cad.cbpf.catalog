"""Flex bench dog — free (manufacturing) geometry.

Side view, not to scale:

         +-------+   Z = +20 mm, working head
         |       |
       +-+       +-+ stop collar
-------+-----------+------- Z = 0, worktop datum
        /         \\
       /     |     \\  tapered insertion stem
      /      |      \\ four flexible legs
      +------+------+ Z = -20 mm

The slots stop 4 mm below the worktop. The free stem has diametral
interference at its lower end; installed elastic deflection is a separate
representation, not a smaller manufacturing cone.
"""

from cbpf import (
    Anchor, Cone, Cylinder, Edges, Faces, Plane, Polygon2D, Rectangle2D,
    Sketch, component, num,
)


@component
class FlexBenchDog:
    # Editable dimensions (mm). Interference is diametral, not radial.
    hole_diameter_mm = 20.0
    interference_mm = 0.20
    rim_diameter_mm = 22.0
    slot_width_mm = 1.5
    slot_corner_radius_mm = 0.5

    # Fixed design dimensions (mm).
    ABOVE_WORKTOP_MM = 20.0
    RIM_THICKNESS_MM = 1.5
    RIM_SEAT_CHAMFER_MM = 1.0
    INSERTION_LENGTH_MM = 20.0
    SLOT_LENGTH_MM = 16.0
    TOP_CHAMFER_MM = 0.6
    BOTTOM_CHAMFER_MM = 1.0
    LOGO_LINE_WIDTH_MM = 0.6
    LOGO_DEPTH_MM = 0.6

    def build(self):
        # Stop collar: 45 degree lower seat.
        rim = Cylinder(d=self.rim_diameter_mm, h=self.RIM_THICKNESS_MM,
                       anchor=Anchor.BOTTOM, name="FlexBenchDog")
        rim = rim.chamfer(self.RIM_SEAT_CHAMFER_MM,
                          edges=Edges.from_faces(Faces.BOTTOM))

        upper = Cylinder(d=self.hole_diameter_mm,
                         h=self.ABOVE_WORKTOP_MM - self.RIM_THICKNESS_MM,
                         anchor=Anchor.BOTTOM).at(z=self.RIM_THICKNESS_MM)
        dog = rim + upper

        # One continuous native taper, not a series of steps.
        insert = Cone(d=self.hole_diameter_mm + self.interference_mm,
                      top_d=self.hole_diameter_mm, h=self.INSERTION_LENGTH_MM,
                      anchor=Anchor.BOTTOM).at(z=-self.INSERTION_LENGTH_MM)
        dog = dog + insert
        dog = dog.chamfer(self.BOTTOM_CHAMFER_MM,
                          edges=Edges.from_faces(Faces.BOTTOM))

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
        half_span_mm = slot_span_mm / 2
        half_width_mm = self.slot_width_mm / 2
        with Sketch("Flex cross", plane=Plane.XY,
                    offset=-self.INSERTION_LENGTH_MM) as slots:
            Polygon2D((
                (-half_span_mm, -half_width_mm),
                (-half_width_mm, -half_width_mm),
                (-half_width_mm, -half_span_mm),
                (half_width_mm, -half_span_mm),
                (half_width_mm, -half_width_mm),
                (half_span_mm, -half_width_mm),
                (half_span_mm, half_width_mm),
                (half_width_mm, half_width_mm),
                (half_width_mm, half_span_mm),
                (-half_width_mm, half_span_mm),
                (-half_width_mm, half_width_mm),
                (-half_span_mm, half_width_mm),
            ))
        dog = dog - slots.extrude(self.SLOT_LENGTH_MM)

        # The four intersection edges are cut-created. Numeric initial
        # picks are limited to edge selection; saved edit persistence is
        # still an explicit qualification requirement.
        slot_half_mm = num(self.slot_width_mm / 2)
        slot_edge_z_mm = -self.INSERTION_LENGTH_MM + self.SLOT_LENGTH_MM / 2
        dog = dog.fillet(self.slot_corner_radius_mm, edges=[
            (slot_half_mm, slot_half_mm, slot_edge_z_mm),
            (-slot_half_mm, slot_half_mm, slot_edge_z_mm),
            (-slot_half_mm, -slot_half_mm, slot_edge_z_mm),
            (slot_half_mm, -slot_half_mm, slot_edge_z_mm),
        ])
        dog = dog.chamfer(self.TOP_CHAMFER_MM,
                          edges=[(num(self.hole_diameter_mm / 2), 0,
                                  self.ABOVE_WORKTOP_MM)])

        # Engrave the BrainBox wireframe on the top face (XY).
        #
        #                 A (0, 4)
        #               / | \
        #              F  |  B
        #              |  G  |
        #              | / \ |
        #              E     C
        #               \   /
        #                 D (0, -4)
        #
        # Six outer strokes and three spokes, each 0.6 mm wide, with
        # square ends extending 0.3 mm past its centreline endpoints.
        # Separate cuts preserve the historical overlapping strokes;
        # general nested polygon regions are not qualified at S108.
        half_stroke_mm = self.LOGO_LINE_WIDTH_MM / 2
        # A diagonal stroke runs 3.5 mm in X and 2 mm in Y.
        diagonal_length_mm = (3.5 ** 2 + 2.0 ** 2) ** 0.5
        # The sum/difference of the two half-width projections gives the
        # long/short coordinate extension at each square-ended corner.
        diagonal_long_mm = half_stroke_mm * 5.5 / diagonal_length_mm
        diagonal_short_mm = half_stroke_mm * 1.5 / diagonal_length_mm

        with Sketch("Logo Upper right", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as rib:
            Polygon2D((
                (-diagonal_short_mm, 4.0 + diagonal_long_mm),
                (3.5 + diagonal_long_mm, 2.0 + diagonal_short_mm),
                (3.5 + diagonal_short_mm, 2.0 - diagonal_long_mm),
                (-diagonal_long_mm, 4.0 - diagonal_short_mm),
            ))
        dog = dog - rib.extrude(-self.LOGO_DEPTH_MM)

        with Sketch("Logo Right side", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as rib:
            Rectangle2D(self.LOGO_LINE_WIDTH_MM,
                        4.0 + self.LOGO_LINE_WIDTH_MM).move(x=3.5, y=0)
        dog = dog - rib.extrude(-self.LOGO_DEPTH_MM)

        with Sketch("Logo Lower right", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as rib:
            Polygon2D((
                (3.5 + diagonal_long_mm, -2.0 - diagonal_short_mm),
                (-diagonal_short_mm, -4.0 - diagonal_long_mm),
                (-diagonal_long_mm, -4.0 + diagonal_short_mm),
                (3.5 + diagonal_short_mm, -2.0 + diagonal_long_mm),
            ))
        dog = dog - rib.extrude(-self.LOGO_DEPTH_MM)

        with Sketch("Logo Lower left", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as rib:
            Polygon2D((
                (diagonal_short_mm, -4.0 - diagonal_long_mm),
                (-3.5 - diagonal_long_mm, -2.0 - diagonal_short_mm),
                (-3.5 - diagonal_short_mm, -2.0 + diagonal_long_mm),
                (diagonal_long_mm, -4.0 + diagonal_short_mm),
            ))
        dog = dog - rib.extrude(-self.LOGO_DEPTH_MM)

        with Sketch("Logo Left side", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as rib:
            Rectangle2D(self.LOGO_LINE_WIDTH_MM,
                        4.0 + self.LOGO_LINE_WIDTH_MM).move(x=-3.5, y=0)
        dog = dog - rib.extrude(-self.LOGO_DEPTH_MM)

        with Sketch("Logo Upper left", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as rib:
            Polygon2D((
                (-3.5 - diagonal_long_mm, 2.0 + diagonal_short_mm),
                (diagonal_short_mm, 4.0 + diagonal_long_mm),
                (diagonal_long_mm, 4.0 - diagonal_short_mm),
                (-3.5 - diagonal_short_mm, 2.0 - diagonal_long_mm),
            ))
        dog = dog - rib.extrude(-self.LOGO_DEPTH_MM)

        with Sketch("Logo Center top", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as rib:
            Rectangle2D(self.LOGO_LINE_WIDTH_MM,
                        4.0 + self.LOGO_LINE_WIDTH_MM).move(x=0, y=2)
        dog = dog - rib.extrude(-self.LOGO_DEPTH_MM)

        with Sketch("Logo Center right", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as rib:
            Polygon2D((
                (-diagonal_short_mm, diagonal_long_mm),
                (3.5 + diagonal_long_mm, -2.0 + diagonal_short_mm),
                (3.5 + diagonal_short_mm, -2.0 - diagonal_long_mm),
                (-diagonal_long_mm, -diagonal_short_mm),
            ))
        dog = dog - rib.extrude(-self.LOGO_DEPTH_MM)

        with Sketch("Logo Center left", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as rib:
            Polygon2D((
                (diagonal_long_mm, -diagonal_short_mm),
                (-3.5 - diagonal_short_mm, -2.0 - diagonal_long_mm),
                (-3.5 - diagonal_long_mm, -2.0 + diagonal_short_mm),
                (diagonal_short_mm, diagonal_long_mm),
            ))
        dog = dog - rib.extrude(-self.LOGO_DEPTH_MM)

        return dog


model = FlexBenchDog.instance()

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
interference at its lower end; the Installed representation uses the nominal bore diameter.
It is a geometric fit representation, not a mechanical simulation.
"""

from cbpf import (
    Anchor, Cone, Cylinder, Edges, Faces, Parameter, Plane, Polygon2D,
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
    installed = 0  # 0 = Free, 1 = Installed

    # Fixed design dimensions (mm).
    ABOVE_WORKTOP_MM = 20.0
    RIM_THICKNESS_MM = 1.5
    RIM_SEAT_CHAMFER_MM = 1.0
    INSERTION_LENGTH_MM = 20.0
    SLOT_LENGTH_MM = 16.0
    TOP_CHAMFER_MM = 0.6
    BOTTOM_CHAMFER_MM = 1.0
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

        # Free: tapered stem with diametral interference.
        # Installed: nominal cylindrical envelope for assembly fit.
        # The same feature history is used in both representations.
        stem_diameter_mm = (self.hole_diameter_mm
                            + self.interference_mm * (1 - self.installed))
        insert = Cone(d=stem_diameter_mm,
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

        # BrainBox cube wireframe: one sketch, one engraved region.
        #
        #                 A
        #               / | \
        #              F  |  B
        #              |  G  |
        #              | / \ |
        #              E     C
        #               \   /
        #                 D
        #
        # Four closed boundaries: the outer silhouette and three islands.
        # The small outer notches preserve the original square-ended
        # 0.6 mm strokes. Coordinates are fixed artwork in mm (XY),
        # not adjustable mechanical dimensions or procedural geometry.
        with Sketch("BrainBox logo", plane=Plane.XY,
                    offset=self.ABOVE_WORKTOP_MM) as logo:
            # Outer silhouette, starting at the right lower corner.
            Polygon2D((
                (3.909314624, -1.888368739), (3.845525332, -2.0),
                (3.909314624, -2.111631261), (3.8, -2.174096761),
                (3.8, -2.3), (3.674096761, -2.3),
                (3.611631261, -2.409314624), (3.5, -2.345525332),
                (0.219879757, -4.219879757), (0.111631261, -4.409314624),
                (0.0, -4.345525332),
                (-0.111631261, -4.409314624), (-0.219879757, -4.219879757),
                (-3.5, -2.345525332), (-3.611631261, -2.409314624),
                (-3.674096761, -2.3), (-3.8, -2.3),
                (-3.8, -2.174096761), (-3.909314624, -2.111631261),
                (-3.845525332, -2.0), (-3.909314624, -1.888368739),
                (-3.8, -1.825903239), (-3.8, 1.920330669),
                (-3.909314624, 2.111631261), (-3.8, 2.174096761),
                (-3.8, 2.3), (-3.579669331, 2.3),
                (-0.3, 4.174096761), (-0.3, 4.3),
                (-0.174096761, 4.3), (-0.111631261, 4.409314624),
                (0.0, 4.345525332),
                (0.111631261, 4.409314624), (0.174096761, 4.3),
                (0.3, 4.3), (0.3, 4.174096761),
                (3.579669331, 2.3), (3.8, 2.3),
                (3.8, 2.174096761), (3.909314624, 2.111631261),
                (3.8, 1.920330669), (3.8, -1.825903239),
            ))

            # Left, right and lower cube faces remain unengraved.
            Polygon2D((
                (-0.3, 0.174096761), (-0.3, 3.483046097),
                (-3.2, 1.825903239), (-3.2, -1.483046097),
            ))
            Polygon2D((
                (0.3, 0.174096761), (3.2, -1.483046097),
                (3.2, 1.825903239), (0.3, 3.483046097),
            ))
            Polygon2D((
                (0.0, -0.345525332), (2.895330669, -2.0),
                (0.0, -3.654474668), (-2.895330669, -2.0),
            ))

        # Pick the connected wireframe at the centre of its vertical spoke.
        dog = dog - logo.extrude(-self.LOGO_DEPTH_MM, profiles=[(0, 2)])

        return dog


# Native document representations; manufacturing output defaults to Free.
installed = Parameter("installed", 0, unit="")
model = FlexBenchDog.instance(installed=installed)
model.configure(
    active="Free",
    columns=(installed,),
    rows={
        "Free": (0,),
        "Installed": (1,),
    },
)

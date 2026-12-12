"""Simple MFT worktop; centered XY, underside at local Z=0.

Retain the existing photo-derived layout. Underside fixing holes are
intentionally deferred until the actual worktop has been measured.
"""

from math import sqrt

from cbpf import (
    BOTTOM, Axis, Box, Close, Edges, Faces, Left, LineBy, Path2D, Plane,
    Right, Sketch, SlotCenterToCenter2D, Start, Up, Vector, component, feature,
)


@component
class SimpleMFT:
    """Photo-derived worktop geometry, without consumer presentation."""

    width_mm = 805
    depth_mm = 555
    thickness_mm = 18
    hole_diameter_mm = 20
    hole_pitch_mm = 76
    corner_chamfer_mm = 20
    hole_chamfer_mm = 1  # Shared upper lead-in for dog holes and clamp slots.

    COLUMNS = 9
    ROWS = 7
    SLOT_WIDTH_MM = 24
    SLOT_CENTER_DISTANCE_MM = 80

    def build(self):
        board = Box(
            self.width_mm,
            self.depth_mm,
            self.thickness_mm,
            anchor=BOTTOM,
        )

        # Bevel only the four stock corners, before introducing cut edges.
        board = board.chamfer(self.corner_chamfer_mm, edges=Edges.VERTICAL)
        board = self._dog_holes(board)
        return self._clamp_slots(board)

    def _dog_holes(self, board):
        """Cut one lead-in bore, then repeat the 46 finished dog holes."""
        radius_mm = self.hole_diameter_mm / 2
        chamfer_mm = self.hole_chamfer_mm

        # XZ radial section; the axis is local Z and the stock starts at Z=0.
        #   top Z=h     |-----------+  mouth radius r+c
        #               |          /   45 degree entry
        #               |         |    bore radius r
        #   bottom Z=0  |---------+
        # The lower-left grid station remains present; the center does not.
        plane = Plane.XZ.move(
            x=-(self.COLUMNS - 1) / 2 * self.hole_pitch_mm,
            y=-(self.ROWS - 1) / 2 * self.hole_pitch_mm,
        )
        with Sketch("Dog hole section", plane=plane) as profile:
            Path2D([
                Start(0, 0),
                Right(radius_mm),
                Up(self.thickness_mm - chamfer_mm),
                LineBy(chamfer_mm, chamfer_mm),
                Left(radius_mm + chamfer_mm),
                Close(),
            ])

        bore = profile.revolve(axis=Axis.Z)
        board = board - bore

        # Reserve three diagonal stations per quadrant for the slots and
        # omit the five central cross stations to leave a solid center.
        return board.rectangular_pattern(
            bore,
            count=(self.COLUMNS, self.ROWS),
            spacing=self.hole_pitch_mm,
            alignment="start",
            suppress=[
                (1, 0), (1, 6), (7, 0), (7, 6),
                (2, 1), (2, 5), (6, 1), (6, 5),
                (3, 2), (3, 4), (5, 2), (5, 4),
                # Central cross.
                (4, 2), (3, 3), (4, 3), (5, 3), (4, 4),
            ],
        )

    def _clamp_slots(self, board):
        """Cut eight slots at the reserved diagonal positions."""
        pitch_mm = self.hole_pitch_mm
        # Inner slot begins at grid ring 1. Outer slot ends at ring 3.
        # One native seed, one diagonal linear pattern, three mirrors.
        along_axis = self.SLOT_CENTER_DISTANCE_MM / sqrt(2)
        slot_spacing_mm = 2 * sqrt(2) * pitch_mm - self.SLOT_CENTER_DISTANCE_MM

        with Sketch("Clamp slots", plane=board.face(Faces.TOP)) as slots:
            master_slot = SlotCenterToCenter2D(
                (0, 0),
                (along_axis, along_axis),
                self.SLOT_WIDTH_MM,
            ).move(x=pitch_mm, y=pitch_mm)

            upper_right = slots.linear_pattern(
                master_slot,
                count=2,
                spacing=slot_spacing_mm,
                direction=Vector(1, 1, 0),
            )
            upper_left = slots.mirror(upper_right, Axis.Y)
            slots.mirror(upper_right, Axis.X)
            slots.mirror(upper_left, Axis.X)

        slot_cut = slots.extrude(through_all=True)
        with feature("Clamp slots"):
            board = board - slot_cut

        # Select only the top rims created by the slot cut.
        return board.chamfer(
            self.hole_chamfer_mm,
            edges=Edges.from_operation("Clamp slots", faces=(Faces.TOP,)),
        )

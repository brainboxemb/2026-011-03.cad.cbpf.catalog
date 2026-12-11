"""Non-public S139 worktop comparison; trial bevel, not accepted product geometry."""
from enum import Enum
from math import sqrt

from cbpf import (
    BOTTOM, Axis, Box, Close, CountersinkHole, Edges, Faces, Hole, Left,
    LineBy, Path2D, Plane, Right, Sketch, SlotCenterToCenter2D, Start,
    Up, Vector, component, feature,
)


class PatternMethod(Enum):
    """Select the CAD construction without changing physical dimensions."""

    GROUPED = "grouped"
    COUNTERSINK = "countersink"
    REVOLVE = "revolve"


@component
class SimpleMFTPatternProbe:
    """Compare equivalent lead-in bores on the existing Simple MFT layout."""

    width_mm = 805
    depth_mm = 555
    thickness_mm = 18
    hole_diameter_mm = 20
    hole_pitch_mm = 76
    corner_chamfer_mm = 20
    hole_chamfer_mm = 0.5
    method = PatternMethod.GROUPED

    COLUMNS = 9
    ROWS = 7
    SLOT_WIDTH_MM = 24
    SLOT_CENTER_DISTANCE_MM = 80

    def build(self):
        board = Box(
            self.width_mm, self.depth_mm, self.thickness_mm, anchor=BOTTOM,
        )
        board = self._dog_holes(board)
        board = self._clamp_slots(board)
        return board.chamfer(self.corner_chamfer_mm, edges=Edges.VERTICAL)

    def _dog_holes(self, board):
        """Repeat one complete lead-in bore, reserving twelve slot positions."""
        if self.method == PatternMethod.GROUPED:
            hole = Hole(d=self.hole_diameter_mm, through_all=True).on(board.top)
            with feature("DogHole"):
                board = board + hole
            board = board.chamfer(
                self.hole_chamfer_mm,
                edges=Edges.from_operation("DogHole", faces=(Faces.TOP,)),
            )
            source = [hole, board]
        elif self.method == PatternMethod.COUNTERSINK:
            source = CountersinkHole(
                d=self.hole_diameter_mm,
                countersink_d=self.hole_diameter_mm + 2 * self.hole_chamfer_mm,
                countersink_angle=90, through_all=True,
            ).on(board.top)
            board = board + source
        elif self.method == PatternMethod.REVOLVE:
            source = self._revolved_bore()
            board = board - source
        else:
            raise ValueError("Unknown bore construction")

        # Grid indices increase in X and Y. The seed is (4, 3).
        # Omit the three diagonal positions in each quadrant; the
        # unchanged clamp-slot operation supplies the eight openings.
        return board.rectangular_pattern(
            source,
            count=(self.COLUMNS, self.ROWS),
            spacing=self.hole_pitch_mm,
            alignment="center",
            suppress=[
                (1, 0), (1, 6), (7, 0), (7, 6),
                (2, 1), (2, 5), (6, 1), (6, 5),
                (3, 2), (3, 4), (5, 2), (5, 4),
            ],
        )

    def _revolved_bore(self):
        """One radial section: full bore, then the 45 degree top lead-in."""
        radius = self.hole_diameter_mm / 2
        chamfer = self.hole_chamfer_mm
        with Sketch("Dog hole section", plane=Plane.XZ) as profile:
            Path2D([
                Start(0, 0),
                Right(radius),
                Up(self.thickness_mm - chamfer),
                LineBy(chamfer, chamfer),
                Left(radius + chamfer),
                Close(),
            ])
        return profile.revolve(axis=Axis.Z)

    def _clamp_slots(self, board):
        """Cut eight slots; eight initial circles disappear into their ends."""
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

        return board - slots.extrude(through_all=True)

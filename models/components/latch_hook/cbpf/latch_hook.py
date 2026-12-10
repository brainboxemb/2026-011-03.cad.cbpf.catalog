"""Fixed sheet-metal keeper for an over-centre latch."""
from math import cos, radians, sin, sqrt

from cbpf import *

THICKNESS_MM = 2.0
BEND_RADIUS_MM = 2.1
K_FACTOR = 0.44
FORMED_LENGTH_MM = 20
FORMED_HEIGHT_MM = 10.5
# Retain the original fold angle from hook.json.
BEND_ANGLE_DEG = 138.7667505744678
NECK_WIDTH_MM = 15
NECK_START_X_MM = 15.3
MOUNT_HOLE_D_MM = 4.3
MOUNT_HOLE_PITCH_MM = 14
MOUNT_HOLE_X_MM = 5
LOBE_RADIUS_MM = 5


@component
class LatchHook:
    """Cut the mounting blank and form the single return bend."""

    def build(self):
        hook = self._blank()
        hook = self._cut_mounting_holes(hook)
        return self._form_hook(hook)

    def _blank(self):
        """Draw the flat profile using the mounting and formed dimensions."""
        neck_half = NECK_WIDTH_MM / 2
        hole_half_pitch = MOUNT_HOLE_PITCH_MM / 2

        # Flat XY view (not to scale):
        #       R5   o--------\\
        #       /               +-----------------+
        # X=0  |          fixed | fold            | tip
        #      |                |                 |  -> +X
        #       \\               +-----------------+
        #       R5   o--------/
        # The lobes share their centers with the mounting holes.
        # Locate the theoretical sharp corners so rounding them by R5
        # creates straight transitions tangent to the mounting lobes.
        dx = NECK_START_X_MM - MOUNT_HOLE_X_MM
        dy = neck_half - hole_half_pitch
        tangent_slope = (
            LOBE_RADIUS_MM * sqrt(dx**2 + dy**2 - LOBE_RADIUS_MM**2) - dx * dy
        ) / (dx**2 - LOBE_RADIUS_MM**2)
        sharp_corner_y = neck_half + NECK_START_X_MM * tangent_slope

        # Formed XZ section:
        #          tip
        #            \\__
        #               )  outer bend radius = R + t
        # ______________/                  -> +X
        #          fold X      maximum X = FORMED_LENGTH_MM
        outer_radius = BEND_RADIUS_MM + THICKNESS_MM
        fold_x = FORMED_LENGTH_MM - outer_radius
        angle_rad = radians(BEND_ANGLE_DEG)
        bend_allowance = angle_rad * (BEND_RADIUS_MM + K_FACTOR * THICKNESS_MM)
        tip_straight_length = (
            FORMED_HEIGHT_MM - outer_radius * (1 - cos(angle_rad))
        ) / sin(angle_rad)
        flat_end_x = fold_x + bend_allowance + tip_straight_length
        neck_length = flat_end_x - NECK_START_X_MM

        with Sketch("Hook blank", plane=Plane.XY) as blank:
            Path2D([
                Start(0, sharp_corner_y, radius=LOBE_RADIUS_MM),
                Down(2 * sharp_corner_y),
                LineTo(NECK_START_X_MM, -neck_half, radius=LOBE_RADIUS_MM),
                Right(neck_length),
                Up(NECK_WIDTH_MM),
                Left(neck_length),
                Close(),
            ])

        return blank.sheet_metal(
            thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM,
            k_factor=K_FACTOR, rule_name="Haak 2 mm",
        )

    def _cut_mounting_holes(self, hook):
        """Cut the two mounting holes in the flat stock."""
        with Sketch("Mounting holes", plane=Plane.XY, offset=THICKNESS_MM) as holes:
            Circle2D(d=MOUNT_HOLE_D_MM).move(x=MOUNT_HOLE_X_MM, y=-MOUNT_HOLE_PITCH_MM / 2)
            Circle2D(d=MOUNT_HOLE_D_MM).move(x=MOUNT_HOLE_X_MM, y=MOUNT_HOLE_PITCH_MM / 2)
        return hook - holes.extrude(-2 * THICKNESS_MM)

    def _form_hook(self, hook):
        """Hold the mounting foot fixed and bend the neck back."""
        fold_x = FORMED_LENGTH_MM - BEND_RADIUS_MM - THICKNESS_MM
        neck_half = NECK_WIDTH_MM / 2
        return hook.fold(
            line=((fold_x, -neck_half), (fold_x, neck_half)),
            angle=BEND_ANGLE_DEG, fixed=(MOUNT_HOLE_X_MM, 0, 0), position="start",
        )

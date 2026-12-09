"""Printable MFT rail corner bracket; support-foot underside at local Z=0."""

from cbpf import (
    FRONT, LEFT, Axis, Close, CountersinkHole, Down, Hole, Left, LineTo,
    Path2D, Plane, Right, Sketch, Start, Up, Vector, component, half,
)

# The rail's local X becomes vertical in the installed corner; its local
# Z becomes the horizontal depth. Reuse its fixed section interface.
from MountingRailLengthDriven import (
    PROFILE_WIDTH_MM as RAIL_HEIGHT_MM,
    PROFILE_HEIGHT_MM as RAIL_DEPTH_MM,
)


@component
class MFTRailCornerBracket:
    """Support and fasten two perpendicular M8 rails beneath a worktop."""

    arm_length_mm = 75
    wall_thickness_mm = 5

    top_gusset_leg_mm = 55
    top_gusset_thickness_mm = 5
    bottom_gusset_leg_mm = 55
    bottom_gusset_thickness_mm = 5

    foot_thickness_mm = 6

    rail_bolt_diameter_mm = 8.5
    rail_hole_first_mm = 12.5
    rail_hole_second_mm = 62.5

    # Optional independent X-arm centres for a cut-to-length rail end.
    # None preserves the standard symmetric hole layout.
    rail_hole_first_x_mm = None
    rail_hole_second_x_mm = None

    mft_screw_diameter_mm = 5.5
    mft_screw_head_diameter_mm = 10.5
    screwdriver_clearance_diameter_mm = 14
    mft_screw_x_mm = 20
    mft_screw_y_mm = 20

    def build(self):
        """Join the machined plates, then drill the two rail fixing patterns."""
        arm_height_mm = RAIL_HEIGHT_MM + self.foot_thickness_mm
        walls = self._walls(arm_height_mm)
        top_gusset = self._top_gusset()
        bottom_gusset = self._bottom_gusset()
        foot = self._support_foot()

        # The local origin is the underside of the foot. The upper gusset
        # reaches the worktop; the lower gusset starts at the rail underside.
        body = walls + top_gusset.move(
            z=arm_height_mm - self.top_gusset_thickness_mm,
        )
        body = body + bottom_gusset.move(z=self.foot_thickness_mm)
        body = body + foot
        return self._rail_holes(body)

    def _walls(self, arm_height_mm):
        """Extrude the continuous L-shaped rail fixing walls from Z=0."""
        arm_length_mm = self.arm_length_mm
        wall_mm = self.wall_thickness_mm

        # Vertical walls, XY profile, extruded up from the support-foot underside.
        # F <--- E
        # |      ^
        # |      |
        # |      D <---------------- C
        # |                          ^
        # A -----------------------> B
        # (0,0)
        with Sketch("Walls", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(arm_length_mm),
                Up(wall_mm),
                Left(arm_length_mm - wall_mm),
                Up(arm_length_mm - wall_mm),
                Left(wall_mm),
                Close(),
            ])

        return sketch.extrude(arm_height_mm)

    def _top_gusset(self):
        """Make the upper gusset with its underside countersunk screw seat."""
        gusset = self._triangular_gusset(
            "Top gusset", self.top_gusset_leg_mm, self.top_gusset_thickness_mm,
        )
        # The bottom face reverses its local Y axis; the screw enters +Z.
        return gusset + CountersinkHole(
            d=self.mft_screw_diameter_mm,
            countersink_d=self.mft_screw_head_diameter_mm,
            countersink_angle=90,
            through_all=True,
        ).on(
            gusset.bottom,
            x=self.mft_screw_x_mm,
            y=-self.mft_screw_y_mm,
        )

    def _bottom_gusset(self):
        """Make the lower gusset with coaxial screwdriver access."""
        gusset = self._triangular_gusset(
            "Bottom gusset", self.bottom_gusset_leg_mm,
            self.bottom_gusset_thickness_mm,
        )
        return gusset + Hole(
            d=self.screwdriver_clearance_diameter_mm,
            through_all=True,
        ).on(
            gusset.top,
            x=self.mft_screw_x_mm,
            y=self.mft_screw_y_mm,
        )

    def _support_foot(self):
        """Make the continuous rail seat with an R18 outside corner."""
        arm_length_mm = self.arm_length_mm

        # Continuous support foot; round only the outside corner D.
        # E -----> F
        # ^        |
        # |        |
        # |        A ---------------------> B
        # |      (0,0)                       |
        # D <------------------------------ C
        # R18 at D, tangent to both outer edges.
        with Sketch("Support feet", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(arm_length_mm),
                Down(RAIL_DEPTH_MM),
                Left(arm_length_mm + RAIL_DEPTH_MM),
                Up(arm_length_mm + RAIL_DEPTH_MM),
                Right(RAIL_DEPTH_MM),
                Close(),
            ])

        foot = sketch.extrude(self.foot_thickness_mm)
        return foot.fillet(
            RAIL_DEPTH_MM,
            edges=FRONT + LEFT,
        )

    def _rail_holes(self, body):
        """Drill the perpendicular walls at the rail's center height."""
        wall_mm = self.wall_thickness_mm
        # Place the first bore, then pattern to the second station on each arm.
        # X-arm station overrides are used at the opposite end of a cut rail.
        hole_z_mm = self.foot_thickness_mm + half(RAIL_HEIGHT_MM)
        hole_spacing_mm = self.rail_hole_second_mm - self.rail_hole_first_mm
        first_x_mm = (
            self.rail_hole_first_mm
            if self.rail_hole_first_x_mm is None
            else self.rail_hole_first_x_mm
        )
        second_x_mm = (
            self.rail_hole_second_mm
            if self.rail_hole_second_x_mm is None
            else self.rail_hole_second_x_mm
        )

        hole = Hole(
            d=self.rail_bolt_diameter_mm,
            depth=wall_mm,
            direction=Vector(0, -1, 0),
        ).at(first_x_mm, wall_mm, hole_z_mm)
        body = body + hole
        body = body.linear_pattern(
            hole, count=2, spacing=second_x_mm - first_x_mm, direction=Axis.X
        )

        hole = Hole(
            d=self.rail_bolt_diameter_mm,
            depth=wall_mm,
            direction=Vector(-1, 0, 0),
        ).at(wall_mm, self.rail_hole_first_mm, hole_z_mm)
        body = body + hole
        body = body.linear_pattern(
            hole, count=2, spacing=hole_spacing_mm, direction=Axis.Y
        )

        return body

    def _triangular_gusset(self, name, leg_mm, thickness_mm):
        """Extrude a right isosceles triangular plate from its local XY plane."""
        with Sketch(name, plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(leg_mm),
                LineTo(0, leg_mm),
                Close(),
            ])

        return sketch.extrude(thickness_mm)

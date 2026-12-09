"""Reusable fixed-pose over-centre latch reconstructed from the supplied design.

The three rigid groups contain eight physical bodies. Each group owns its
body construction in its local frame; Latch places the groups in the
original assembled pose. Dimensions are fixed, not editable inputs.
"""
from math import cos, pi, radians, sin, sqrt

from cbpf import *

# Fixed assembled dimensions from reference/latch.json. X is measured from
# the source end of the latch; Z is measured from the mounting surface.
_LENGTH_MM = 73
_HEIGHT_MM = 14.5
_FRONT_HINGE_X_MM = 20.5
_FRONT_HINGE_Z_MM = 7.3
_REAR_HINGE_X_MM = 45.5
_REAR_HINGE_Z_MM = 7.45
_BAIL_PIN_X_MM = 33.5
_BAIL_PIN_Z_MM = 6.0
_FRONT_PIN_D_MM = 3.8
_BAIL_PIN_D_MM = 4.0
_PIN_CLEARANCE_MM = 0.1
_LOCKING_RIVET_X_MM = 45.5
_LOCKING_RIVET_BORE_D_MM = 3.2


@assembly
class Latch:
    """Place the base, operating handle and pull bail in the original assembled pose."""

    steel = None
    spring_steel = None

    def build(self):
        """Center the 73 mm latch and orient the three rigid local frames."""
        # The source X datum starts at the end of the latch; center it at X=0.
        half_length_mm = _LENGTH_MM / 2
        _LatchBase.instance(
            name="Base", steel=self.steel, spring_steel=self.spring_steel,
        ).at(x=-half_length_mm)
        # Handle cheeks face down toward the base.
        _LatchHandle.instance(name="Handle", steel=self.steel).at(
            x=-half_length_mm, z=_HEIGHT_MM, rotation=(180, 0, 0),
        )
        # Bail-local X/Y/Z become assembly Y/Z/X.
        _LatchBail.instance(name="Bail", steel=self.steel).at(
            x=-half_length_mm, rotation=(90, 0, 90),
        )


@component
class _LatchBase:
    """Mounting foot, locking spring and its retaining rivet."""

    steel = None
    spring_steel = None

    def build(self):
        """Place all three bodies relative to the mounting-foot datum."""
        _material(self._mounting_foot(), self.steel)
        _material(
            self._locking_spring().rotate(x=180).move(y=-4.2),
            self.spring_steel,
        )
        _material(self._locking_rivet().move(x=_LOCKING_RIVET_X_MM), self.steel)

    def _mounting_foot(self):
        """Cut the flat mounting foot and fold its four hinge tabs."""
        THICKNESS_MM = 2.0
        BEND_RADIUS_MM = 0.6
        K_FACTOR = 0.40
        FOOT_START_X_MM = 15.5
        FOOT_LENGTH_MM = 43
        FOOT_WIDTH_MM = 16.5
        FRONT_WEB_WIDTH_MM = 7.6
        FRONT_FOLD_LENGTH_MM = 10
        FRONT_TAB_LENGTH_MM = 11
        FRONT_LOBE_RADIUS_MM = 3.5
        REAR_TAB_LENGTH_MM = 11
        REAR_LOBE_RADIUS_MM = 3.75
        REAR_CORNER_RADIUS_MM = 3
        NECK_RELIEF_DEPTH_MM = 1
        NECK_RELIEF_LENGTH_MM = 2
        FRONT_TIP_LEG_LENGTH_MM = 8.9
        FRONT_TAPER_RUN_MM = 3
        MOUNT_HOLE_OFFSET_MM = 23
        MOUNT_HOLE_PITCH_MM = 14
        MOUNT_HOLE_D_MM = 4.2

        # Flat XY blank, symmetric about Y=0 (not to scale):
        #       front tab          rear tab
        #           o                 o
        #     ------fold----    ------fold------  +Y
        #     ============= fixed web ==========  Y=0 -> X
        #     ------fold----    ------fold------  -Y
        #           o                 o
        FRONT_WEB_HALF_WIDTH_MM = FRONT_WEB_WIDTH_MM / 2
        REAR_WEB_HALF_WIDTH_MM = FOOT_WIDTH_MM / 2
        FOOT_END_X_MM = FOOT_START_X_MM + FOOT_LENGTH_MM
        FRONT_FOLD_END_X_MM = FOOT_START_X_MM + FRONT_FOLD_LENGTH_MM
        FRONT_TAB_END_X_MM = FOOT_START_X_MM + FRONT_TAB_LENGTH_MM
        NECK_END_X_MM = FRONT_FOLD_END_X_MM + NECK_RELIEF_LENGTH_MM
        NECK_HALF_WIDTH_MM = FRONT_WEB_HALF_WIDTH_MM - NECK_RELIEF_DEPTH_MM
        REAR_TAB_START_X_MM = _REAR_HINGE_X_MM - REAR_TAB_LENGTH_MM / 2
        REAR_TAB_END_X_MM = _REAR_HINGE_X_MM + REAR_TAB_LENGTH_MM / 2
        REAR_CORNER_X_MM = FOOT_END_X_MM - REAR_CORNER_RADIUS_MM
        REAR_CORNER_Y_MM = REAR_WEB_HALF_WIDTH_MM - REAR_CORNER_RADIUS_MM

        # Develop each 90-degree bend, then locate the pivot from its
        # height in the formed tab and the outside bend radius.
        BEND_ALLOWANCE_MM = pi / 2 * (BEND_RADIUS_MM + K_FACTOR * THICKNESS_MM)
        OUTER_BEND_RADIUS_MM = BEND_RADIUS_MM + THICKNESS_MM
        FRONT_BEND_END_MM = FRONT_WEB_HALF_WIDTH_MM + BEND_ALLOWANCE_MM
        REAR_BEND_END_MM = REAR_WEB_HALF_WIDTH_MM + BEND_ALLOWANCE_MM
        FRONT_PIN_Y_MM = FRONT_BEND_END_MM + _FRONT_HINGE_Z_MM - OUTER_BEND_RADIUS_MM
        REAR_PIN_Y_MM = REAR_BEND_END_MM + _REAR_HINGE_Z_MM - OUTER_BEND_RADIUS_MM
        FRONT_TIP_Y_MM = FRONT_BEND_END_MM + FRONT_TIP_LEG_LENGTH_MM
        # Retain this measured intersection; no independent formed taper
        # dimension is available from the source.
        FRONT_TAPER_BEND_X_MM = 25.90449438202247
        FRONT_TAPER_TIP_X_MM = FRONT_TAPER_BEND_X_MM + FRONT_TAPER_RUN_MM
        CORNER_MID_MM = REAR_CORNER_RADIUS_MM / sqrt(2)

        with Sketch("Mounting foot developed outline", plane=Plane.XY) as blank:
            Path2D([
                Start(FOOT_START_X_MM, FRONT_PIN_Y_MM),
                Down(2 * FRONT_PIN_Y_MM),
                LineTo(_FRONT_HINGE_X_MM - FRONT_LOBE_RADIUS_MM, -FRONT_PIN_Y_MM),
                ArcTo(
                    through=(_FRONT_HINGE_X_MM, -FRONT_PIN_Y_MM - FRONT_LOBE_RADIUS_MM),
                    end=(_FRONT_HINGE_X_MM + FRONT_LOBE_RADIUS_MM, -FRONT_PIN_Y_MM),
                ),
                LineTo(FRONT_TAB_END_X_MM, -FRONT_PIN_Y_MM),
                LineTo(FRONT_TAB_END_X_MM, -FRONT_TIP_Y_MM),
                LineTo(FRONT_TAPER_TIP_X_MM, -FRONT_TIP_Y_MM),
                LineTo(FRONT_TAPER_BEND_X_MM, -FRONT_BEND_END_MM),
                LineTo(FRONT_FOLD_END_X_MM, -FRONT_WEB_HALF_WIDTH_MM),
                LineTo(FRONT_FOLD_END_X_MM, -NECK_HALF_WIDTH_MM),
                LineTo(NECK_END_X_MM, -NECK_HALF_WIDTH_MM),
                LineTo(NECK_END_X_MM, -REAR_WEB_HALF_WIDTH_MM),
                LineTo(REAR_TAB_START_X_MM, -REAR_WEB_HALF_WIDTH_MM),
                LineTo(REAR_TAB_START_X_MM, -REAR_BEND_END_MM),
                LineTo(_REAR_HINGE_X_MM - REAR_LOBE_RADIUS_MM, -REAR_PIN_Y_MM),
                ArcTo(
                    through=(_REAR_HINGE_X_MM, -REAR_PIN_Y_MM - REAR_LOBE_RADIUS_MM),
                    end=(_REAR_HINGE_X_MM + REAR_LOBE_RADIUS_MM, -REAR_PIN_Y_MM),
                ),
                LineTo(REAR_TAB_END_X_MM, -REAR_BEND_END_MM),
                LineTo(REAR_TAB_END_X_MM, -REAR_WEB_HALF_WIDTH_MM),
                LineTo(REAR_CORNER_X_MM, -REAR_WEB_HALF_WIDTH_MM),
                ArcTo(
                    through=(REAR_CORNER_X_MM + CORNER_MID_MM,
                             -REAR_CORNER_Y_MM - CORNER_MID_MM),
                    end=(FOOT_END_X_MM, -REAR_CORNER_Y_MM),
                ),
                Up(2 * REAR_CORNER_Y_MM),
                ArcTo(
                    through=(REAR_CORNER_X_MM + CORNER_MID_MM,
                             REAR_CORNER_Y_MM + CORNER_MID_MM),
                    end=(REAR_CORNER_X_MM, REAR_WEB_HALF_WIDTH_MM),
                ),
                LineTo(REAR_TAB_END_X_MM, REAR_WEB_HALF_WIDTH_MM),
                LineTo(REAR_TAB_END_X_MM, REAR_BEND_END_MM),
                LineTo(_REAR_HINGE_X_MM + REAR_LOBE_RADIUS_MM, REAR_PIN_Y_MM),
                ArcTo(
                    through=(_REAR_HINGE_X_MM, REAR_PIN_Y_MM + REAR_LOBE_RADIUS_MM),
                    end=(_REAR_HINGE_X_MM - REAR_LOBE_RADIUS_MM, REAR_PIN_Y_MM),
                ),
                LineTo(REAR_TAB_START_X_MM, REAR_BEND_END_MM),
                LineTo(REAR_TAB_START_X_MM, REAR_WEB_HALF_WIDTH_MM),
                LineTo(NECK_END_X_MM, REAR_WEB_HALF_WIDTH_MM),
                LineTo(NECK_END_X_MM, NECK_HALF_WIDTH_MM),
                LineTo(FRONT_FOLD_END_X_MM, NECK_HALF_WIDTH_MM),
                LineTo(FRONT_FOLD_END_X_MM, FRONT_WEB_HALF_WIDTH_MM),
                LineTo(FRONT_TAPER_BEND_X_MM, FRONT_BEND_END_MM),
                LineTo(FRONT_TAPER_TIP_X_MM, FRONT_TIP_Y_MM),
                LineTo(FRONT_TAB_END_X_MM, FRONT_TIP_Y_MM),
                LineTo(FRONT_TAB_END_X_MM, FRONT_PIN_Y_MM),
                LineTo(_FRONT_HINGE_X_MM + FRONT_LOBE_RADIUS_MM, FRONT_PIN_Y_MM),
                ArcTo(
                    through=(_FRONT_HINGE_X_MM, FRONT_PIN_Y_MM + FRONT_LOBE_RADIUS_MM),
                    end=(_FRONT_HINGE_X_MM - FRONT_LOBE_RADIUS_MM, FRONT_PIN_Y_MM),
                ),
                Close(),
            ])

        foot = blank.sheet_metal(
            thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM,
            k_factor=K_FACTOR, rule_name="Mounting foot 2 mm",
        )

        first_mount_x = FOOT_START_X_MM + MOUNT_HOLE_OFFSET_MM
        with Sketch("Mounting foot through-holes", plane=Plane.XY, offset=THICKNESS_MM) as holes:
            Circle2D(d=MOUNT_HOLE_D_MM).move(x=first_mount_x)
            Circle2D(d=MOUNT_HOLE_D_MM).move(x=first_mount_x + MOUNT_HOLE_PITCH_MM)
            for side in (-1, 1):
                Circle2D(d=_BAIL_PIN_D_MM + _PIN_CLEARANCE_MM).move(
                    x=_REAR_HINGE_X_MM, y=side * REAR_PIN_Y_MM,
                )
                Circle2D(d=_FRONT_PIN_D_MM + _PIN_CLEARANCE_MM).move(
                    x=_FRONT_HINGE_X_MM, y=side * FRONT_PIN_Y_MM,
                )
        foot = foot - holes.extrude(-2 * THICKNESS_MM)

        # Drill the locking rivet bore and its shallow underside seat in flat stock.
        foot = foot + CounterboreHole(
            d=_LOCKING_RIVET_BORE_D_MM, counterbore_d=4.0, counterbore_depth=0.4,
            through_all=True, direction=Axis.Z,
        ).at(_LOCKING_RIVET_X_MM, 0, 0)

        # Form the rear tabs first, then the front tabs. Reverse the line
        # directions across the fixed web so the tabs rise together.
        fixed_web = (29.5, 0, 0)
        foot = foot.fold(
            line=((REAR_TAB_START_X_MM, REAR_WEB_HALF_WIDTH_MM),
                  (REAR_TAB_END_X_MM, REAR_WEB_HALF_WIDTH_MM)),
            angle=90, fixed=fixed_web, position="start",
        )
        foot = foot.fold(
            line=((REAR_TAB_END_X_MM, -REAR_WEB_HALF_WIDTH_MM),
                  (REAR_TAB_START_X_MM, -REAR_WEB_HALF_WIDTH_MM)),
            angle=90, fixed=fixed_web, position="start",
        )
        foot = foot.fold(
            line=((FOOT_START_X_MM, FRONT_WEB_HALF_WIDTH_MM),
                  (FRONT_FOLD_END_X_MM, FRONT_WEB_HALF_WIDTH_MM)),
            angle=90, fixed=fixed_web, position="start",
        )
        foot = foot.fold(
            line=((FRONT_FOLD_END_X_MM, -FRONT_WEB_HALF_WIDTH_MM),
                  (FOOT_START_X_MM, -FRONT_WEB_HALF_WIDTH_MM)),
            angle=90, fixed=fixed_web, position="start",
        )

        return foot

    def _locking_spring(self):
        """Form the curled spring and drill its mounting leg."""
        WIDTH_MM = 8.4
        THICKNESS_MM = 0.7
        BEND_RADIUS_MM = 0.8
        K_FACTOR = 0.42

        # XZ section: straight mounting leg, R0.8 90-degree roll, straight
        # locking leg and R1.0 262-degree return curl. The final arc endpoint
        # is the exact retained source coordinate. The base build turns this
        # local contour over to place the spring above the mounting foot.
        with Sketch("Locking spring contour", plane=Plane.XZ) as contour:
            chain = (
                contour.chain(start=(43, -2))
                .line_to((56.85, -2))
                .tangent_arc_to((58.35, -3.5))
                .line_to((58.35, -16.3))
                .tangent_arc_to((56.41340572836789, -14.61654428313933))
                .finish()
            )

        spring = chain.contour_flange(
            distance=WIDTH_MM, thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM,
            k_factor=K_FACTOR, rule_name="Locking spring 0.7 mm",
        )

        # The contour operation creates the native rolls first; drill the straight
        # mounting leg at the equivalent developed pre-punch location.
        spring = spring + Hole(d=_LOCKING_RIVET_BORE_D_MM, through_all=True).at(
            _LOCKING_RIVET_X_MM, -WIDTH_MM / 2, -2,
        )

        return spring

    def _locking_rivet(self):
        """Turn the stepped locking-spring rivet about its Z axis."""
        MOUNTING_HEAD_D_MM = 3.9
        MOUNTING_HEAD_LENGTH_MM = 0.37
        SHANK_D_MM = 3.1
        SHANK_LENGTH_MM = 2.35
        RETAINING_HEAD_D_MM = 4.3
        RETAINING_HEAD_LENGTH_MM = 0.32
        END_FACE_D_MM = 3.7
        END_CHAMFER_LENGTH_MM = 0.2
        LENGTH_MM = (MOUNTING_HEAD_LENGTH_MM + SHANK_LENGTH_MM
                     + RETAINING_HEAD_LENGTH_MM + END_CHAMFER_LENGTH_MM)

        # Axial half-section, shown with the Z axis horizontal:
        # mounting head     shank      retaining head
        #  +---+                       +---\
        #  |   +-----------------------+    |
        #  +--------------------------------+ -> Z
        #  0                           LENGTH_MM
        with Sketch("Locking spring rivet profile", plane=Plane.XZ) as profile:
            Path2D([
                Start(0, 0),
                Right(MOUNTING_HEAD_D_MM / 2),
                Up(MOUNTING_HEAD_LENGTH_MM),
                Left((MOUNTING_HEAD_D_MM - SHANK_D_MM) / 2),
                Up(SHANK_LENGTH_MM),
                Right((RETAINING_HEAD_D_MM - SHANK_D_MM) / 2),
                Up(RETAINING_HEAD_LENGTH_MM),
                LineBy((END_FACE_D_MM - RETAINING_HEAD_D_MM) / 2,
                       END_CHAMFER_LENGTH_MM),
                LineTo(0, LENGTH_MM),
                Close(),
            ])

        return profile.revolve(axis=Axis.Z)


@component
class _LatchHandle:
    """Folded operating handle and its continuous hinge pin."""

    steel = None

    def build(self):
        """Place the pin across the front hinge in handle-local coordinates."""
        _material(self._handle(), self.steel)
        pin = self._hinge_pin().move(
            x=_FRONT_HINGE_X_MM, z=_HEIGHT_MM - _FRONT_HINGE_Z_MM,
        )
        _material(pin, self.steel)

    def _handle(self):
        """Cut the handle blank and form the two side cheeks."""
        THICKNESS_MM = 1.6
        BEND_RADIUS_MM = 0.9
        K_FACTOR = 0.40
        WIDTH_MM = 16.5
        WEB_FRONT_X_MM = 25.3
        CHEEK_FRONT_X_MM = 26.3
        CHEEK_REAR_X_MM = 57
        CHEEK_STRAIGHT_LENGTH_MM = 9.6
        LOCK_OPENING_LENGTH_MM = 3.8
        LOCK_OPENING_WIDTH_MM = 9.0
        LOCK_OPENING_X_MM = 58.45

        # The flat blank is symmetric about Y=0. The central 11.5 mm web
        # stays fixed while the side cheeks fold up in the local frame.
        # The assembly turns the handle over so the cheeks face the base.
        # Develop the bend and measure the pin centers down the cheeks.
        # XY blank, looking from above:
        #     front pivot    bail pivot   rear pivot
        #          o             o             o
        #      ----------- fold line -----------  +Y
        #      =========== fixed web ===========  Y=0 -> X
        #      ----------- fold line -----------  -Y
        #          o             o             o
        OUTER_BEND_RADIUS_MM = BEND_RADIUS_MM + THICKNESS_MM
        BEND_ALLOWANCE_MM = pi / 2 * (BEND_RADIUS_MM + K_FACTOR * THICKNESS_MM)
        WEB_HALF_WIDTH_MM = WIDTH_MM / 2 - OUTER_BEND_RADIUS_MM
        BEND_END_Y_MM = WEB_HALF_WIDTH_MM + BEND_ALLOWANCE_MM
        CHEEK_HALF_WIDTH_MM = BEND_END_Y_MM + CHEEK_STRAIGHT_LENGTH_MM
        FRONT_HINGE_Y_MM = (
            BEND_END_Y_MM + _HEIGHT_MM - _FRONT_HINGE_Z_MM - OUTER_BEND_RADIUS_MM
        )
        REAR_HINGE_Y_MM = (
            BEND_END_Y_MM + _HEIGHT_MM - _REAR_HINGE_Z_MM - OUTER_BEND_RADIUS_MM
        )
        BAIL_PIN_Y_MM = (
            BEND_END_Y_MM + _HEIGHT_MM - _BAIL_PIN_Z_MM - OUTER_BEND_RADIUS_MM
        )
        HINGE_LOBE_RADIUS_MM = 3.6
        HINGE_OUTER_Y_MM = FRONT_HINGE_Y_MM + HINGE_LOBE_RADIUS_MM
        HINGE_INNER_Y_MM = FRONT_HINGE_Y_MM - HINGE_LOBE_RADIUS_MM

        with Sketch("Operating handle blank", plane=Plane.XY) as blank:
            Path2D([
                Start(_LENGTH_MM, -BEND_END_Y_MM),
                LineTo(CHEEK_REAR_X_MM, -CHEEK_HALF_WIDTH_MM),
                LineTo(CHEEK_FRONT_X_MM, -CHEEK_HALF_WIDTH_MM),
                LineTo(_FRONT_HINGE_X_MM, -HINGE_OUTER_Y_MM),
                ArcTo(
                    through=(_FRONT_HINGE_X_MM - HINGE_LOBE_RADIUS_MM, -FRONT_HINGE_Y_MM),
                    end=(_FRONT_HINGE_X_MM, -HINGE_INNER_Y_MM),
                ),
                LineTo(WEB_FRONT_X_MM, -HINGE_INNER_Y_MM),
                LineTo(WEB_FRONT_X_MM, -WEB_HALF_WIDTH_MM),
                LineTo(WEB_FRONT_X_MM, WEB_HALF_WIDTH_MM),
                LineTo(WEB_FRONT_X_MM, HINGE_INNER_Y_MM),
                LineTo(_FRONT_HINGE_X_MM, HINGE_INNER_Y_MM),
                ArcTo(
                    through=(_FRONT_HINGE_X_MM - HINGE_LOBE_RADIUS_MM, FRONT_HINGE_Y_MM),
                    end=(_FRONT_HINGE_X_MM, HINGE_OUTER_Y_MM),
                ),
                LineTo(CHEEK_FRONT_X_MM, CHEEK_HALF_WIDTH_MM),
                LineTo(CHEEK_REAR_X_MM, CHEEK_HALF_WIDTH_MM),
                LineTo(_LENGTH_MM, BEND_END_Y_MM),
                Close(),
            ])

        handle = blank.sheet_metal(
            thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM, k_factor=K_FACTOR,
            rule_name="Operating handle 1.6 mm",
        )

        # Six physical pivot holes in the flat stock.
        with Sketch("Handle openings", offset=THICKNESS_MM) as holes:
            for side in (-1, 1):
                Circle2D(d=_BAIL_PIN_D_MM + _PIN_CLEARANCE_MM).move(
                    x=_BAIL_PIN_X_MM, y=side * BAIL_PIN_Y_MM,
                )
                Circle2D(d=_BAIL_PIN_D_MM + _PIN_CLEARANCE_MM).move(
                    x=_REAR_HINGE_X_MM, y=side * REAR_HINGE_Y_MM,
                )
                Circle2D(d=_FRONT_PIN_D_MM + _PIN_CLEARANCE_MM).move(
                    x=_FRONT_HINGE_X_MM, y=side * FRONT_HINGE_Y_MM,
                )
            # The locking opening is entirely within the fixed central web;
            # cut it in the flat stock, together with the six pivot holes.
            Rectangle2D(LOCK_OPENING_LENGTH_MM, LOCK_OPENING_WIDTH_MM).move(x=LOCK_OPENING_X_MM)
        handle = handle - holes.extrude(-2 * THICKNESS_MM)

        # Opposite line directions fold both cheeks toward the same side.
        fixed_web = (_LENGTH_MM / 2, 0, 0)
        handle = handle.fold(
            line=((WEB_FRONT_X_MM, -WEB_HALF_WIDTH_MM), (_LENGTH_MM, -WEB_HALF_WIDTH_MM)),
            angle=90, fixed=fixed_web, position="start",
        )
        handle = handle.fold(
            line=((_LENGTH_MM, WEB_HALF_WIDTH_MM), (WEB_FRONT_X_MM, WEB_HALF_WIDTH_MM)),
            angle=90, fixed=fixed_web, position="start",
        )

        return handle

    def _hinge_pin(self):
        """Create the transverse 3.8 mm hinge pin."""
        return Cylinder(d=_FRONT_PIN_D_MM, h=16.9, axis=Axis.Y)


@component
class _LatchBail:
    """Folded pull bail and the two rivets that connect it to the handle."""

    steel = None

    def build(self):
        """Place both pivot rivets in the bail's local frame."""
        _material(self._pull_bail(), self.steel)
        # Both rivets face outwards along the bail-local X pivot axis.
        INNER_FACE_X_MM = 6.25
        right_rivet = self._bail_rivet()
        left_rivet = right_rivet.copy(name="Left bail rivet").rotate(z=180)
        _material(
            right_rivet.move(x=INNER_FACE_X_MM, y=_BAIL_PIN_Z_MM, z=_BAIL_PIN_X_MM),
            self.steel,
        )
        _material(
            left_rivet.move(x=-INNER_FACE_X_MM, y=_BAIL_PIN_Z_MM, z=_BAIL_PIN_X_MM),
            self.steel,
        )

    def _pull_bail(self):
        """Cut the symmetric blank and form its stepped pivot ears."""
        THICKNESS_MM = 2
        BEND_RADIUS_MM = 1
        K_FACTOR = 0.40
        WIDTH_MM = 23.5
        LOWER_EDGE_Y_MM = 2.2
        EAR_WIDTH_MM = 9.3
        WEB_WIDTH_MM = 4.9
        SHOULDER_LENGTH_MM = 16.5
        STRAIGHT_TO_STEP_MM = 6.3
        STEP_ANGLE_DEG = 25
        STEP_OFFSET_MM = 1.3

        EAR_UPPER_Y_MM = LOWER_EDGE_Y_MM + EAR_WIDTH_MM
        WEB_UPPER_Y_MM = LOWER_EDGE_Y_MM + WEB_WIDTH_MM
        LOBE_RADIUS_MM = EAR_WIDTH_MM / 2
        LOBE_CENTER_Y_MM = LOWER_EDGE_Y_MM + LOBE_RADIUS_MM

        # Developed blank (XY), symmetric about X=0:
        # pin  outer inner   web         web   inner outer  pin
        #  o-----|-----|------|-----------|------|-----|-----o
        #       25°   25°    90°         90°    25°   25°
        #                     fixed web
        OUTER_BEND_RADIUS_MM = BEND_RADIUS_MM + THICKNESS_MM
        NEUTRAL_RADIUS_MM = BEND_RADIUS_MM + K_FACTOR * THICKNESS_MM
        WEB_BEND_ALLOWANCE_MM = pi / 2 * NEUTRAL_RADIUS_MM
        WEB_FOLD_X_MM = WIDTH_MM / 2 - OUTER_BEND_RADIUS_MM
        INNER_SHOULDER_X_MM = WEB_FOLD_X_MM + WEB_BEND_ALLOWANCE_MM
        OUTER_SHOULDER_X_MM = INNER_SHOULDER_X_MM + SHOULDER_LENGTH_MM

        # The two opposed 25-degree bends form a 1.3 mm offset between
        # parallel ear faces (reconstructed from the retained flat pattern).
        # Formed arm, seen along the sheet width:
        #                __________ outer ear -> pin
        #               /
        # _____________/             offset = STEP_OFFSET_MM
        # inner arm    two bends
        # Along one sheet face the bend pair uses one inner and one outer radius.
        STEP_ANGLE_RAD = radians(STEP_ANGLE_DEG)
        STEP_BEND_ALLOWANCE_MM = STEP_ANGLE_RAD * NEUTRAL_RADIUS_MM
        STEP_RADIUS_SUM_MM = BEND_RADIUS_MM + OUTER_BEND_RADIUS_MM
        STEP_STRAIGHT_MM = (
            STEP_OFFSET_MM - STEP_RADIUS_SUM_MM * (1 - cos(STEP_ANGLE_RAD))
        ) / sin(STEP_ANGLE_RAD)
        STEP_PROJECTED_LENGTH_MM = (
            STEP_RADIUS_SUM_MM * sin(STEP_ANGLE_RAD)
            + STEP_STRAIGHT_MM * cos(STEP_ANGLE_RAD)
        )

        EAR_INNER_FOLD_X_MM = OUTER_SHOULDER_X_MM + STRAIGHT_TO_STEP_MM
        EAR_OUTER_FOLD_X_MM = (
            EAR_INNER_FOLD_X_MM + STEP_BEND_ALLOWANCE_MM + STEP_STRAIGHT_MM
        )
        # The pin station is measured in the formed arm, along bail-local Z.
        # Subtract the 90-degree outer radius and the preceding straight
        # and stepped lengths, then add the developed outer bend allowance.
        PIN_STRAIGHT_LENGTH_MM = (
            _BAIL_PIN_X_MM - OUTER_BEND_RADIUS_MM - SHOULDER_LENGTH_MM
            - STRAIGHT_TO_STEP_MM - STEP_PROJECTED_LENGTH_MM
        )
        END_X_MM = (
            EAR_OUTER_FOLD_X_MM + STEP_BEND_ALLOWANCE_MM + PIN_STRAIGHT_LENGTH_MM
        )

        with Sketch("Pull bail blank", plane=Plane.XY) as blank:
            Path2D([
                Start(-END_X_MM, LOWER_EDGE_Y_MM),
                Right(2 * END_X_MM),
                ArcTo(through=(END_X_MM + LOBE_RADIUS_MM, LOBE_CENTER_Y_MM),
                      end=(END_X_MM, EAR_UPPER_Y_MM)),
                LineTo(OUTER_SHOULDER_X_MM, EAR_UPPER_Y_MM),
                LineTo(INNER_SHOULDER_X_MM, WEB_UPPER_Y_MM),
                Left(2 * INNER_SHOULDER_X_MM),
                LineTo(-OUTER_SHOULDER_X_MM, EAR_UPPER_Y_MM),
                LineTo(-END_X_MM, EAR_UPPER_Y_MM),
                ArcTo(through=(-END_X_MM - LOBE_RADIUS_MM, LOBE_CENTER_Y_MM),
                      end=(-END_X_MM, LOWER_EDGE_Y_MM)),
                Close(),
            ])

        bail = blank.sheet_metal(
            thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM, k_factor=K_FACTOR,
            rule_name="Pull bail 2 mm",
        )
        with Sketch("Bail pin holes", offset=THICKNESS_MM) as holes:
            for side in (-1, 1):
                Circle2D(d=_BAIL_PIN_D_MM + _PIN_CLEARANCE_MM).move(
                    x=side * END_X_MM, y=_BAIL_PIN_Z_MM,
                )
        bail = bail - holes.extrude(-2 * THICKNESS_MM)

        # Form each ear from its free end toward the web. Reverse the
        # fold-line direction on the opposite side to hold the same web.
        fixed_web = (0, 4, 0)
        for side in (1, -1):
            if side == 1:
                ear_start_y, ear_end_y = LOWER_EDGE_Y_MM, EAR_UPPER_Y_MM
                web_start_y, web_end_y = LOWER_EDGE_Y_MM, WEB_UPPER_Y_MM
            else:
                ear_start_y, ear_end_y = EAR_UPPER_Y_MM, LOWER_EDGE_Y_MM
                web_start_y, web_end_y = WEB_UPPER_Y_MM, LOWER_EDGE_Y_MM

            outer_fold_x = side * EAR_OUTER_FOLD_X_MM
            bail = bail.fold(
                line=((outer_fold_x, ear_start_y), (outer_fold_x, ear_end_y)),
                angle=STEP_ANGLE_DEG, fixed=fixed_web, position="start", flip=True,
            )

            inner_fold_x = side * EAR_INNER_FOLD_X_MM
            bail = bail.fold(
                line=((inner_fold_x, ear_start_y), (inner_fold_x, ear_end_y)),
                angle=STEP_ANGLE_DEG, fixed=fixed_web, position="start",
            )

            web_fold_x = side * WEB_FOLD_X_MM
            bail = bail.fold(
                line=((web_fold_x, web_start_y), (web_fold_x, web_end_y)),
                angle=90, fixed=fixed_web, position="start",
            )

        return bail

    def _bail_rivet(self):
        """Turn one bail rivet in its own frame, from inner to outer face."""
        INNER_FACE_D_MM = 4.4
        INNER_HEAD_D_MM = 4.9
        INNER_CHAMFER_LENGTH_MM = 0.2
        INNER_HEAD_LENGTH_MM = 0.18
        SHANK_D_MM = _BAIL_PIN_D_MM
        SHANK_LENGTH_MM = 3.84
        OUTER_HEAD_D_MM = 5.2
        OUTER_HEAD_LENGTH_MM = 0.45
        OUTER_FACE_D_MM = 4.5
        OUTER_CHAMFER_LENGTH_MM = 0.2
        LENGTH_MM = (INNER_CHAMFER_LENGTH_MM + INNER_HEAD_LENGTH_MM
                     + SHANK_LENGTH_MM + OUTER_HEAD_LENGTH_MM
                     + OUTER_CHAMFER_LENGTH_MM)

        # XZ half-section (X axial, Z radial):
        #    inner head      shank        outer head
        #     /---+                       +----\
        #    |    +-----------------------+     |
        #    +----------------------------------+ -> X
        #    0                         LENGTH_MM
        with Sketch("Bail rivet profile", plane=Plane.XZ) as profile:
            Path2D([
                Start(0, 0),
                Up(INNER_FACE_D_MM / 2),
                LineBy(INNER_CHAMFER_LENGTH_MM,
                       (INNER_HEAD_D_MM - INNER_FACE_D_MM) / 2),
                Right(INNER_HEAD_LENGTH_MM),
                Down((INNER_HEAD_D_MM - SHANK_D_MM) / 2),
                Right(SHANK_LENGTH_MM),
                Up((OUTER_HEAD_D_MM - SHANK_D_MM) / 2),
                Right(OUTER_HEAD_LENGTH_MM),
                LineBy(OUTER_CHAMFER_LENGTH_MM,
                       (OUTER_FACE_D_MM - OUTER_HEAD_D_MM) / 2),
                LineTo(LENGTH_MM, 0),
                Close(),
            ])

        return profile.revolve(axis=Axis.X, name="Right bail rivet")


def _material(body, material):
    """Apply the caller-selected material to one completed physical body."""
    if material is not None:
        name, density, color = material
        return body.with_material(name, density_g_cm3=density, color=color)
    return body

"""Reusable bought-in Latch: three functional components, eight bodies."""
from math import pi, sqrt

from cbpf import (
    ArcTo, Axis, Circle2D, Close, CounterboreHole, Cylinder, Hole, LineTo, Path2D, Plane,
    Polygon2D, Sketch, Start, Vector, assembly, component,
)



def _material(body, material):
    if material is not None:
        name, density, color = material
        return body.with_material(name, density_g_cm3=density, color=color)
    return body


@component
class _LatchBase:
    steel = None
    spring_steel = None

    def build(self):
        # Base-local datum is the original mounting-foot datum.
        _material(mounting_foot(), self.steel)
        _material(locking_spring().rotate(x=180).move(y=-4.2),
                  self.spring_steel)
        _material(locking_rivet().move(x=45.5), self.steel)


@component
class _LatchHandle:
    steel = None

    def build(self):
        _material(handle(), self.steel)
        # Inverse of the original handle pose: hinge centre at (20.5, 0, 7.2).
        _material(hinge_pin().move(x=20.5, z=7.2), self.steel)


@component
class _LatchBail:
    steel = None

    def build(self):
        _material(pull_bail(), self.steel)
        # Original bail frame maps local X/Y/Z to world Y/Z/X.
        # Invert that rotation for hardware and keep the original world pose.
        _material(bail_rivet_left().rotate(z=-90).rotate(x=-90)
                  .move(y=6, z=33.5), self.steel)
        _material(bail_rivet_right().rotate(z=-90).rotate(x=-90)
                  .move(y=6, z=33.5), self.steel)


@assembly
class Latch:
    """One reusable product, with only three functional children."""

    steel = None
    spring_steel = None

    def build(self):
        _LatchBase.instance(
            name="Base", steel=self.steel, spring_steel=self.spring_steel,
        ).at(x=-36.5)
        _LatchHandle.instance(name="Handle", steel=self.steel).at(
            x=-36.5, z=14.5, rotation=(180, 0, 0),
        )
        _LatchBail.instance(name="Bail", steel=self.steel).at(
            x=-36.5, rotation=(90, 0, 90),
        )


# Physical geometry.

def pull_bail(pin_hole_diameter_mm=4.1):
    THICKNESS_MM = 2
    BEND_RADIUS_MM = 1
    K_FACTOR = 0.40
    END_X_MM = 42.16287547531802
    LOBE_RADIUS_MM = 4.65

    # Local XY flat blank; the folded part's assembly pose is separate.
    with Sketch("Pull bail blank", plane=Plane.XY) as blank:
        Path2D([
            Start(-END_X_MM, 2.2),
            LineTo(END_X_MM, 2.2),
            ArcTo(through=(END_X_MM + LOBE_RADIUS_MM, 6.85), end=(END_X_MM, 11.5)),
            LineTo(28.077433388230816, 11.5),
            LineTo(11.577433388230814, 7.1),
            LineTo(-11.577433388230814, 7.1),
            LineTo(-28.077433388230816, 11.5),
            LineTo(-END_X_MM, 11.5),
            ArcTo(through=(-END_X_MM - LOBE_RADIUS_MM, 6.85), end=(-END_X_MM, 2.2)),
            Close(),
        ])

    bail = blank.sheet_metal(
        thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM, k_factor=K_FACTOR,
        rule_name="Pull bail 2 mm",
    )
    with Sketch("Bail pin holes", offset=THICKNESS_MM) as holes:
        Circle2D(d=pin_hole_diameter_mm).move(x=-END_X_MM, y=6)
        Circle2D(d=pin_hole_diameter_mm).move(x=END_X_MM, y=6)
    bail = bail - holes.extrude(-2 * THICKNESS_MM)

    # Original six fold lines and ordering, including opposite handed picks.
    for line, angle, flip in (
        (((37.35211495915475, 2.2), (37.35211495915475, 11.5)), 25, True),
        (((34.37743338823081, 2.2), (34.37743338823081, 11.5)), 25, False),
        (((8.75, 2.2), (8.75, 7.1)), 90, False),
        (((-37.35211495915475, 11.5), (-37.35211495915475, 2.2)), 25, True),
        (((-34.37743338823081, 11.5), (-34.37743338823081, 2.2)), 25, False),
        (((-8.75, 7.1), (-8.75, 2.2)), 90, False),
    ):
        bail = bail.fold(
            line=line, angle=angle, fixed=(0, 4, 0), position="start", flip=flip,
        )

    return bail



def handle(k_factor=0.40):
    THICKNESS_MM = 1.6
    BEND_RADIUS_MM = 0.9

    # The original sheet base is flipped; reflect the flat Y coordinates as
    # in the retained SCPF reconstruction. Its 180-degree occurrence rotation
    # is separate from the local native sheet geometry.
    with Sketch("Operating handle blank", plane=Plane.XY) as blank:
        Path2D([
            Start(73, -8.169026343264141),
            LineTo(57, -17.76902634326414),
            LineTo(26.3, -17.76902634326414),
            LineTo(20.5, -16.46902634326414),
            ArcTo(through=(16.9, -12.869026343264142), end=(20.5, -9.26902634326414)),
            LineTo(25.3, -9.26902634326414),
            LineTo(25.3, -5.75),
            LineTo(25.3, 5.75),
            LineTo(25.3, 9.26902634326414),
            LineTo(20.5, 9.26902634326414),
            ArcTo(through=(16.9, 12.869026343264142), end=(20.5, 16.46902634326414)),
            LineTo(26.3, 17.76902634326414),
            LineTo(57, 17.76902634326414),
            LineTo(73, 8.169026343264141),
            Close(),
        ])

    handle = blank.sheet_metal(
        thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM, k_factor=k_factor,
        rule_name="Operating handle 1.6 mm",
    )

    # Six physical pivot holes in the flat stock.
    with Sketch("Handle openings", offset=THICKNESS_MM) as holes:
        for side in (-1, 1):
            for x_mm, y_mm, diameter_mm in (
                (33.5, 14.169026343264141, 4.1),
                (45.5, 12.71902634326414, 4.1),
                (20.5, 12.869026343264142, 3.9),
            ):
                Circle2D(d=diameter_mm).move(x=x_mm, y=side * y_mm)
        # The locking opening is entirely within the fixed central web;
        # cut it in the flat stock, together with the six pivot holes.
        Polygon2D([(56.55, -4.5), (60.35, -4.5), (60.35, 4.5), (56.55, 4.5)])
    handle = handle - holes.extrude(-2 * THICKNESS_MM)

    for line in (
        ((25.3, -5.75), (73, -5.75)),
        ((73, 5.75), (25.3, 5.75)),
    ):
        handle = handle.fold(
            line=line, angle=90, fixed=(36.5, 0, 0), position="start",
        )

    return handle



def hinge_pin(diameter_mm=3.8, length_mm=16.9):
    return Cylinder(d=diameter_mm, h=length_mm, axis=Axis.Y)



def bail_rivet_left(shank_diameter_mm=4):
    with Sketch("left bail rivet profile", plane=Plane.XY) as profile:
        Polygon2D([
            (0, -6.25),
            (2.2, -6.25),
            (2.45, -6.45),
            (2.45, -6.63),
            (shank_diameter_mm / 2, -6.63),
            (shank_diameter_mm / 2, -10.47),
            (2.6, -10.47),
            (2.6, -10.92),
            (2.25, -11.12),
            (0, -11.12),
        ])

    return profile.revolve(axis=Axis.Y)



def bail_rivet_right(shank_diameter_mm=4):
    with Sketch("right bail rivet profile", plane=Plane.XY) as profile:
        Polygon2D([
            (0, 6.25),
            (2.2, 6.25),
            (2.45, 6.45),
            (2.45, 6.63),
            (shank_diameter_mm / 2, 6.63),
            (shank_diameter_mm / 2, 10.47),
            (2.6, 10.47),
            (2.6, 10.92),
            (2.25, 11.12),
            (0, 11.12),
        ])

    return profile.revolve(axis=Axis.Y)



def locking_rivet(shank_diameter_mm=3.1):
    with Sketch("locking spring rivet profile", plane=Plane.XZ) as profile:
        Polygon2D([
            (0, 0),
            (1.95, 0),
            (1.95, 0.37),
            (shank_diameter_mm / 2, 0.37),
            (shank_diameter_mm / 2, 2.72),
            (2.15, 2.72),
            (2.15, 3.04),
            (1.85, 3.24),
            (0, 3.24),
        ])

    return profile.revolve(axis=Axis.Z)



def mounting_foot(mounting_hole_diameter_mm=4.2):
    THICKNESS_MM = 2.0
    BEND_RADIUS_MM = 0.6
    K_FACTOR = 0.40

    # Developed geometry independently confirmed by the retained native latch.sc.
    # The seven through-holes and four hinge tabs are cut in one flat blank.
    BEND_ALLOWANCE_MM = pi / 2 * (BEND_RADIUS_MM + K_FACTOR * THICKNESS_MM)
    FRONT_BEND_END_MM = 3.8 + BEND_ALLOWANCE_MM
    REAR_BEND_END_MM = 8.25 + BEND_ALLOWANCE_MM
    FRONT_AXIS_MM = FRONT_BEND_END_MM + 4.7
    REAR_AXIS_MM = REAR_BEND_END_MM + 4.85
    FRONT_TIP_MM = FRONT_BEND_END_MM + 8.9
    FRONT_TAPER_END_MM = 25.90449438202247
    CORNER_MID_MM = 3 / sqrt(2)

    with Sketch("Mounting foot developed outline", plane=Plane.XY) as blank:
        Path2D([
            Start(15.5, FRONT_AXIS_MM),
            LineTo(15.5, -FRONT_AXIS_MM),
            LineTo(17, -FRONT_AXIS_MM),
            ArcTo(through=(20.5, -FRONT_AXIS_MM - 3.5), end=(24, -FRONT_AXIS_MM)),
            LineTo(26.5, -FRONT_AXIS_MM),
            LineTo(26.5, -FRONT_TIP_MM),
            LineTo(FRONT_TAPER_END_MM + 3, -FRONT_TIP_MM),
            LineTo(FRONT_TAPER_END_MM, -FRONT_BEND_END_MM),
            LineTo(25.5, -3.8),
            LineTo(25.5, -2.8),
            LineTo(27.5, -2.8),
            LineTo(27.5, -8.25),
            LineTo(40, -8.25),
            LineTo(40, -REAR_BEND_END_MM),
            LineTo(41.75, -REAR_AXIS_MM),
            ArcTo(through=(45.5, -REAR_AXIS_MM - 3.75), end=(49.25, -REAR_AXIS_MM)),
            LineTo(51, -REAR_BEND_END_MM),
            LineTo(51, -8.25),
            LineTo(55.5, -8.25),
            ArcTo(through=(55.5 + CORNER_MID_MM, -5.25 - CORNER_MID_MM), end=(58.5, -5.25)),
            LineTo(58.5, 5.25),
            ArcTo(through=(55.5 + CORNER_MID_MM, 5.25 + CORNER_MID_MM), end=(55.5, 8.25)),
            LineTo(51, 8.25),
            LineTo(51, REAR_BEND_END_MM),
            LineTo(49.25, REAR_AXIS_MM),
            ArcTo(through=(45.5, REAR_AXIS_MM + 3.75), end=(41.75, REAR_AXIS_MM)),
            LineTo(40, REAR_BEND_END_MM),
            LineTo(40, 8.25),
            LineTo(27.5, 8.25),
            LineTo(27.5, 2.8),
            LineTo(25.5, 2.8),
            LineTo(25.5, 3.8),
            LineTo(FRONT_TAPER_END_MM, FRONT_BEND_END_MM),
            LineTo(FRONT_TAPER_END_MM + 3, FRONT_TIP_MM),
            LineTo(26.5, FRONT_TIP_MM),
            LineTo(26.5, FRONT_AXIS_MM),
            LineTo(24, FRONT_AXIS_MM),
            ArcTo(through=(20.5, FRONT_AXIS_MM + 3.5), end=(17, FRONT_AXIS_MM)),
            Close(),
        ])

    foot = blank.sheet_metal(
        thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM,
        k_factor=K_FACTOR, rule_name="Mounting foot 2 mm",
    )

    with Sketch("Mounting foot through-holes", plane=Plane.XY, offset=THICKNESS_MM) as holes:
        for x_mm in (38.5, 52.5):
            Circle2D(d=mounting_hole_diameter_mm).move(x=x_mm)
        for side in (-1, 1):
            Circle2D(d=4.1).move(x=45.5, y=side * REAR_AXIS_MM)
            Circle2D(d=3.9).move(x=20.5, y=side * FRONT_AXIS_MM)
    foot = foot - holes.extrude(-2 * THICKNESS_MM)

    # Drill the locking rivet bore and its shallow underside seat in flat stock.
    foot = foot + CounterboreHole(
        d=3.2, counterbore_d=4.0, counterbore_depth=0.4,
        through_all=True, direction=Vector(0, 0, 1),
    ).at(45.5, 0, 0)

    # Form the four tabs after machining the blank.
    for line in (
        ((40, 8.25), (51, 8.25)),
        ((51, -8.25), (40, -8.25)),
        ((15.5, 3.8), (25.5, 3.8)),
        ((25.5, -3.8), (15.5, -3.8)),
    ):
        foot = foot.fold(line=line, angle=90, fixed=(29.5, 0, 0), position="start")

    return foot



def locking_spring(width_mm=8.4):
    THICKNESS_MM = 0.7
    BEND_RADIUS_MM = 0.8
    K_FACTOR = 0.42

    # Native XZ contour of the retained source: straight mounting leg, R0.8
    # 90-degree roll, straight leg, R1.0 262-degree return curl.
    # Retain the source chain coordinates in the CBPF right-handed XZ plane.
    # Relative to the historical occurrence this local body is rotated 180°
    # about X; the assembly placement, not the geometry, accounts for that.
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
        distance=width_mm, thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM,
        k_factor=K_FACTOR, rule_name="Locking spring 0.7 mm",
    )

    # The contour operation creates the native rolls first; drill the straight
    # mounting leg at the equivalent developed pre-punch location.
    spring = spring + Hole(d=3.2, through_all=True).at(
        45.5, -width_mm / 2, -2,
    )

    return spring

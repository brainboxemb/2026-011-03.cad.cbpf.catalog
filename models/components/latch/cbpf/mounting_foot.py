"""Mounting foot fabrication-first diagnostic; shallow seat still unsupported."""
from math import pi, sqrt

from cbpf import ArcTo, Circle2D, Close, LineTo, Path2D, Plane, Sketch, Start

mounting_hole_diameter_mm = 4.2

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
    Circle2D(d=3.2).move(x=45.5)
    for side in (-1, 1):
        Circle2D(d=4.1).move(x=45.5, y=side * REAR_AXIS_MM)
        Circle2D(d=3.9).move(x=20.5, y=side * FRONT_AXIS_MM)
foot = foot - holes.extrude(-2 * THICKNESS_MM)

# The original shallow underside seat must be machined in the flat stock.
# S110 only supports a full-thickness multi-profile cut; do not substitute
# a through-hole. The diagnostic remains parked until that pocket is native.
for line in (
    ((40, 8.25), (51, 8.25)),
    ((51, -8.25), (40, -8.25)),
    ((15.5, 3.8), (25.5, 3.8)),
    ((25.5, -3.8), (15.5, -3.8)),
):
    foot = foot.fold(line=line, angle=90, fixed=(29.5, 0, 0), position="start")

model = foot.with_material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")

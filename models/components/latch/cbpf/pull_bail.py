"""Standalone pull-bail diagnostic, native source features 33–41."""
from cbpf import ArcTo, Circle2D, Close, LineTo, Path2D, Plane, Sketch, Start

pin_hole_diameter_mm = 4.1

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
model = bail.with_material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")

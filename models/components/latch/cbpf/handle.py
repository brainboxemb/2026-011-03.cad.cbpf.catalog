"""Native operating-handle diagnostic, source features 52–56 and 75–76."""
from cbpf import ArcTo, Circle2D, Close, LineTo, Path2D, Plane, Polygon2D, Sketch, Start

k_factor = 0.40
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
with Sketch("Handle pivot holes", offset=THICKNESS_MM) as holes:
    for side in (-1, 1):
        for x_mm, y_mm, diameter_mm in (
            (33.5, 14.169026343264141, 4.1),
            (45.5, 12.71902634326414, 4.1),
            (20.5, 12.869026343264142, 3.9),
        ):
            Circle2D(d=diameter_mm).move(x=x_mm, y=side * y_mm)
handle = handle - holes.extrude(-2 * THICKNESS_MM)

for line in (
    ((25.3, -5.75), (73, -5.75)),
    ((73, 5.75), (25.3, 5.75)),
):
    handle = handle.fold(
        line=line, angle=90, fixed=(36.5, 0, 0), position="start",
    )

# Native late locking-spring opening, normal to the central web.
with Sketch("Locking lip opening", plane=Plane.XY) as opening:
    Polygon2D([(56.55, -4.5), (60.35, -4.5), (60.35, 4.5), (56.55, 4.5)])
handle = handle - opening.extrude(2)
model = handle.with_material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")

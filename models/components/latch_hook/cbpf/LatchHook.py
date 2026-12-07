"""Reusable native sheet-metal latch keeper."""
from cbpf import ArcTo, Circle2D, Close, LineTo, Path2D, Plane, Sketch, Start, component

THICKNESS_MM = 2.0
BEND_RADIUS_MM = 2.1
K_FACTOR = 0.44
BEND_ANGLE_DEG = 138.7667505744678

@component
class LatchHook:
    def build(self):
        # Retained source outline, including the exact R5 tangency points.
        with Sketch("Uitslag haak", plane=Plane.XY) as blank:
            Path2D([
                Start(0, 7),
                LineTo(0, -7),
                ArcTo(through=(2.3587167860202474, -11.245423769607552), end=(7.209449193419511, -11.485346615558026)),
                LineTo(15.3, -7.5),
                LineTo(28.14928735268115, -7.5),
                LineTo(28.14928735268115, 7.5),
                LineTo(15.3, 7.5),
                LineTo(7.209449193419511, 11.485346615558026),
                ArcTo(through=(2.3587167860202474, 11.245423769607552), end=(0, 7)),
                Close(),
            ])

        hook = blank.sheet_metal(
            thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM,
            k_factor=K_FACTOR, rule_name="Haak 2 mm",
        )

        # Physical holes in the flat mounting foot, before the hook fold.
        with Sketch("Mounting holes", plane=Plane.XY, offset=THICKNESS_MM) as holes:
            Circle2D(d=4.3).move(x=5, y=-7)
            Circle2D(d=4.3).move(x=5, y=7)
        hook = hook - holes.extrude(-2 * THICKNESS_MM)

        hook = hook.fold(
            line=((15.9, -7.5), (15.9, 7.5)),
            angle=BEND_ANGLE_DEG, fixed=(5, 0, 0), position="start",
        )
        return hook

"""Purchased aluminium frame tube, centered along local X."""

from cbpf import Axis, Tube, component

OUTER_DIAMETER_MM = 10
WALL_MM = 1


@component
class Hub75FrameTube10mm:
    """Fixed 10 × 1 mm round section with an editable stock length."""

    length_mm = 360

    def build(self):
        return Tube(d=OUTER_DIAMETER_MM, wall=WALL_MM,
                    h=self.length_mm, axis=Axis.X)

"""Source-faithful loose tube clamp, shared by both Free interfaces."""
from cbpf import Plane, Sketch, SlotArcCenter2D

CLAMP_WALL_MM = 2
CLAMP_WIDTH_MM = 12
DOVE_RUN_MM = 16
DOVE_HEAD_MM = 12
DOVE_DEPTH_MM = 2.05
DOVE_LAND_ROOT_MM = 0.65
DOVE_LAND_HEAD_MM = 0.8
DOVE_ROUND_MM = 0.2
DOVE_GROOVE_FLAT_MM = 0.4
# The source has a fixed 90-degree opening and 45-degree dovetail flanks.
CLAMP_SWEEP_DEG = 270
CLAMP_START_DEG = 45


class FreeClampGeometry:
    """Two public dimensions; the Free bore is derived, not independently edited."""

    tube_d_mm = 10
    clamp_interference_mm = 0.4

    def ring(self):
        """Extrude a native 270-degree slot, leaving the opening toward +X."""
        centerline_radius_mm = (
            self.tube_d_mm - self.clamp_interference_mm + CLAMP_WALL_MM
        ) / 2
        with Sketch("Open clamp ring", plane=Plane.XY,
                    offset=-CLAMP_WIDTH_MM / 2) as sketch:
            SlotArcCenter2D(
                (0, 0), (centerline_radius_mm, 0), CLAMP_WALL_MM,
                sweep=CLAMP_SWEEP_DEG,
            )
        return sketch.extrude(CLAMP_WIDTH_MM, name="Clamp ring").rotate(
            z=CLAMP_START_DEG,
        )

    def dovetail_datum(self):
        return self.tube_d_mm/2 + CLAMP_WALL_MM - self.clamp_interference_mm/2

    def web_front(self):
        return self.tube_d_mm/2 + 0.65

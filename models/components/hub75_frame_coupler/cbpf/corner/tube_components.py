"""Corner couplers with an integrated tube-clamp interface."""
from cbpf import Anchor, Axis, Cylinder, component
from models.components.hub75_frame_coupler.cbpf.corner.corner_geometry import CornerGeometry
from models.components.hub75_frame_coupler.cbpf.tube_interfaces import (
    FOOT_REAR_Y_MM, FOOT_START_Z_MM, FOOT_WIDTH_MM,
    TUBE_AXIS_Y_MM, TUBE_AXIS_Z_MM, TUBE_CLEARANCE_D_MM,
    add_dovetail_receivers, add_slide_rails, chamfer_rail_entries, cut_boxes,
)

# Left-corner local frame before CornerGeometry mirrors the right variant.
#
#     X=0       X=7
#       +--------|----------> +X (tube axis)
#                slide
#
# The single station sits in the corner arm. The clearance cylinder
# follows X at Y=8.5, Z=10; mirror the complete finished coupler.
CORNER_STATIONS_MM = (7,)
CORNER_FOOT_FRONT_Y_MM = 6.1


@component
class CornerCouplerTubeRail(CornerGeometry):
    """Complete corner coupler with a male slide for the female tube clamp."""

    def _tube_interface(self, body):
        body = _clear_tube_and_foot(body)
        body = add_slide_rails(body, CORNER_STATIONS_MM)
        return chamfer_rail_entries(body, CORNER_STATIONS_MM)


@component
class CornerCouplerTubeReceiver(CornerGeometry):
    """Complete corner coupler with a female groove for the male tube clamp."""

    dovetail_fit_mm = 0.2

    def _tube_interface(self, body):
        body = _clear_tube_and_foot(body)
        return add_dovetail_receivers(body, CORNER_STATIONS_MM, self.dovetail_fit_mm)


def _clear_tube_and_foot(body):
    """Remove the corner foot and clearance for the round tube."""
    body = cut_boxes(body, CORNER_STATIONS_MM, FOOT_WIDTH_MM, FOOT_REAR_Y_MM,
                     CORNER_FOOT_FRONT_Y_MM, FOOT_START_Z_MM, 18.2)
    return body - Cylinder(d=TUBE_CLEARANCE_D_MM, h=364, axis=Axis.X,
                           anchor=Anchor.CENTER).move(
        x=160, y=TUBE_AXIS_Y_MM, z=TUBE_AXIS_Z_MM,
    )

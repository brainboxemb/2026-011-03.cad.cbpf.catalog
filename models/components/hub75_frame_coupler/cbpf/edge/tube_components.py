"""Edge couplers with an integrated tube-clamp interface."""
from cbpf import component
from models.components.hub75_frame_coupler.cbpf.edge.edge_geometry import EdgeGeometry
from models.components.hub75_frame_coupler.cbpf.edge.tube_interfaces import (
    add_edge_receivers, add_edge_slide_rails,
)


@component
class EdgeCouplerTubeRail(EdgeGeometry):
    """Complete edge coupler with two male slides for female tube clamps."""

    def _tube_interface(self, body):
        return add_edge_slide_rails(
            body, base_depth_mm=self.base_depth_mm,
            reference_pattern=self.reference_pattern,
        )


@component
class EdgeCouplerTubeReceiver(EdgeGeometry):
    """Complete edge coupler with two female grooves for male tube clamps."""

    dovetail_fit_mm = 0.2

    def _tube_interface(self, body):
        return add_edge_receivers(
            body, fit_mm=self.dovetail_fit_mm,
            base_depth_mm=self.base_depth_mm,
            reference_pattern=self.reference_pattern,
        )

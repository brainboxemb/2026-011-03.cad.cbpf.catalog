"""Standalone tube-interface Corner Coupler."""
from models.components.hub75_frame_coupler.cbpf.appearance import SOURCE_RED
from models.components.hub75_frame_coupler.cbpf.corner.tube_components import CornerCouplerTubeReceiver

model = CornerCouplerTubeReceiver(right=False, reference_pattern=False).with_appearance(SOURCE_RED)

"""Standalone tube-interface Edge Coupler."""
from models.components.hub75_frame_coupler.cbpf.appearance import SOURCE_RED
from models.components.hub75_frame_coupler.cbpf.edge.tube_components import EdgeCouplerTubeReceiver

model = EdgeCouplerTubeReceiver(reference_pattern=False).with_appearance(SOURCE_RED)

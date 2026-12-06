"""Standalone Center Coupler."""
from models.components.hub75_frame_coupler.cbpf.center.component import CenterCoupler
from models.components.hub75_frame_coupler.cbpf.appearance import SOURCE_RED

model = CenterCoupler(reference_pattern=False).with_appearance(SOURCE_RED)

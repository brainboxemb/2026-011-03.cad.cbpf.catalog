"""Standalone Center Coupler."""
from hub75_center_coupler import CenterCoupler
from hub75_coupler_appearance import SOURCE_RED

model = CenterCoupler(reference_pattern=True).with_appearance(SOURCE_RED)

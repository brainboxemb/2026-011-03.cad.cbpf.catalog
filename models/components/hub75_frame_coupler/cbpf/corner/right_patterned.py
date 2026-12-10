"""right Corner with opt-in rear reference pattern."""
from hub75_coupler_appearance import SOURCE_RED
from hub75_corner_coupler import CornerCoupler

model = CornerCoupler(right=True, reference_pattern=True).with_appearance(SOURCE_RED)

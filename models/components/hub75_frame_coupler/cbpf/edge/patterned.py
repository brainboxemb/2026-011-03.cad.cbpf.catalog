"""Edge with opt-in rear reference pattern."""
from hub75_coupler_appearance import SOURCE_RED
from hub75_edge_coupler import EdgeCoupler

model = EdgeCoupler(reference_pattern=True).with_appearance(SOURCE_RED)

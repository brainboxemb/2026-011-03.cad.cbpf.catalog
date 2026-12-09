"""Edge with opt-in rear reference pattern."""
from Hub75CouplerAppearance import SOURCE_RED
from Hub75EdgeCoupler import EdgeCoupler

model = EdgeCoupler(reference_pattern=True).with_appearance(SOURCE_RED)

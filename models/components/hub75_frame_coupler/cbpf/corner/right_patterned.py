"""right Corner with opt-in rear reference pattern."""
from Hub75CouplerAppearance import SOURCE_RED
from Hub75CornerCoupler import CornerCoupler

model = CornerCoupler(right=True, reference_pattern=True).with_appearance(SOURCE_RED)

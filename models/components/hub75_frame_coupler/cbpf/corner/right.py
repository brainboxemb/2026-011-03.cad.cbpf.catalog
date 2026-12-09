"""Plain right Corner Coupler."""
from Hub75CouplerAppearance import SOURCE_RED
from Hub75CornerCoupler import CornerCoupler

model = CornerCoupler(right=True).with_appearance(SOURCE_RED)

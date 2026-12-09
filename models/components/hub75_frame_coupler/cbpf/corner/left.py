"""Plain left Corner Coupler."""
from Hub75CouplerAppearance import SOURCE_RED
from Hub75CornerCoupler import CornerCoupler

model = CornerCoupler(right=False).with_appearance(SOURCE_RED)

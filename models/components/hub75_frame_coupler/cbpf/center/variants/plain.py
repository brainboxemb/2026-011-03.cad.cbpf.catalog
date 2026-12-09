"""Standalone Center Coupler."""
from Hub75CenterCoupler import CenterCoupler
from Hub75CouplerAppearance import SOURCE_RED

model = CenterCoupler(reference_pattern=False).with_appearance(SOURCE_RED)

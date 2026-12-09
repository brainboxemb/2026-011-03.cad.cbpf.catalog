"""Standalone tube-interface Corner Coupler."""
from Hub75CouplerAppearance import SOURCE_RED
from Hub75CornerTubeComponents import CornerCouplerTubeRail

model = CornerCouplerTubeRail(right=True, reference_pattern=False).with_appearance(SOURCE_RED)

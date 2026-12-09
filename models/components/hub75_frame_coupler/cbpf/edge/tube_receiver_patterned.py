"""Standalone tube-interface Edge Coupler."""
from Hub75CouplerAppearance import SOURCE_RED
from Hub75EdgeTubeComponents import EdgeCouplerTubeReceiver

model = EdgeCouplerTubeReceiver(reference_pattern=True).with_appearance(SOURCE_RED)

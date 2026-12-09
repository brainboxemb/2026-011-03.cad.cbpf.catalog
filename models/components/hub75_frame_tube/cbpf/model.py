"""Standalone native tube with the selected aluminium material."""
from Hub75FrameTube10mm import Hub75FrameTube10mm
from Hub75FrameTubeMaterials import ALUMINIUM

model = Hub75FrameTube10mm().with_material(ALUMINIUM)

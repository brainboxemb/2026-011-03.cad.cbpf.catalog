"""Fixed-Medium rail frame with retained markings and Free clamps."""
from cbpf import *
from hub75_display_frame import DisplayFrameGeometry


@assembly
class Hub75TubeDisplay(DisplayFrameGeometry):
    _receiver = False
    _reference_pattern = True


model = Hub75TubeDisplay()

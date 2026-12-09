"""Fixed-Medium rail frame with plain couplers and Free clamps."""
from cbpf import *
from Hub75DisplayFrame import DisplayFrameGeometry


@assembly
class Hub75TubeDisplay(DisplayFrameGeometry):
    _receiver = False
    _reference_pattern = False


model = Hub75TubeDisplay()

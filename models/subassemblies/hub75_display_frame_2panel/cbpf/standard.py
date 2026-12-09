"""Original fixed-Medium two-panel display without tube hardware."""
from cbpf import *
from Hub75DisplayFrame import DisplayFrameGeometry


@assembly
class Hub75StandardDisplay(DisplayFrameGeometry):
    _tube_supported = False


model = Hub75StandardDisplay()

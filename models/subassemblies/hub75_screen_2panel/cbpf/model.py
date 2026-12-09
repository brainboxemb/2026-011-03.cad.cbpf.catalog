"""Two upright HUB75 panels on the retained 160 mm grid."""
from cbpf import *

import HubPanel

PANEL_PITCH_MM = 160
PANEL_CENTER_Z_MM = 160


@assembly
class BasicHub75Screen2Panel:
    def build(self):
        # Adjacent panel centers at ±half pitch, both centered vertically.
        # [↑] | [↓]    Front view (XZ); alternate panel orientation.
        HubPanel.Hub75Panel.instance(render_detail=HubPanel.RenderDetail.DETAILED).at(
            x=-PANEL_PITCH_MM / 2, z=PANEL_CENTER_Z_MM, rotation=(90, 0, 0))
        HubPanel.Hub75Panel.instance(render_detail=HubPanel.RenderDetail.DETAILED).at(
            x=PANEL_PITCH_MM / 2, z=PANEL_CENTER_Z_MM, rotation=(-90, 0, 180))


model = BasicHub75Screen2Panel()

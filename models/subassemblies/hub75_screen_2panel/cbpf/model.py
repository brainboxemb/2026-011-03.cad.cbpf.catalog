"""Two upright HUB75 panels on the retained 160 mm grid."""
from cbpf import assembly

import HubPanel


@assembly
class BasicHub75Screen2Panel:
    def build(self):
        HubPanel.Hub75Panel.instance(render_detail=HubPanel.RenderDetail.DETAILED).at(
            x=-80, z=160, rotation=(90, 0, 0))
        HubPanel.Hub75Panel.instance(render_detail=HubPanel.RenderDetail.DETAILED).at(
            x=80, z=160, rotation=(-90, 0, 180))


model = BasicHub75Screen2Panel()

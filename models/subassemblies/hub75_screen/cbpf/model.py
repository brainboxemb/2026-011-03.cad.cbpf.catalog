"""Five upright HUB75 panels on the retained 160 mm grid."""
from cbpf import assembly

import HubPanel


@assembly
class BasicHub75Screen:
    def build(self):
        for index in range(5):
            rotation = (90, 0, 0) if index % 2 == 0 else (-90, 0, 180)
            HubPanel.Hub75Panel.instance(render_detail=HubPanel.RenderDetail.DETAILED).at(
                x=(index - 2) * 160, z=160, rotation=rotation)


model = BasicHub75Screen()

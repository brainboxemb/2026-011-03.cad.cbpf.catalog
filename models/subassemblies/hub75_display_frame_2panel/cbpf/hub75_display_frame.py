"""Reusable fixed-Medium two-panel display layout."""
from hub75_mechanical_frame import MechanicalFrame
import hub75_panel


class DisplayFrameGeometry:
    _receiver = False
    _reference_pattern = False
    _tube_supported = True

    def build(self):
        MechanicalFrame.instance(name="Mechanical", receiver=self._receiver,
                        _reference_pattern=self._reference_pattern,
                        _tube_supported=self._tube_supported)
        hub75_panel.Hub75Panel.instance(render_detail=hub75_panel.RenderDetail.DETAILED, name="PanelLeft").at(
            x=-80, z=160, rotation=(90, 0, 0))
        hub75_panel.Hub75Panel.instance(render_detail=hub75_panel.RenderDetail.DETAILED, name="PanelRight").at(
            x=80, z=160, rotation=(-90, 0, 180))

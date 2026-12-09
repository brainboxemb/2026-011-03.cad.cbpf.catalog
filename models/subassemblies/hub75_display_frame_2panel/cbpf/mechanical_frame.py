"""Reusable fixed-Medium coupler frame and optional tube/Free-clamp hardware."""
from cbpf import assembly
from models.components.hub75_frame_coupler.cbpf.center.component import CenterCoupler
from models.components.hub75_frame_coupler.cbpf.appearance import SOURCE_RED
from models.components.hub75_frame_coupler.cbpf.edge.edge_geometry import EdgeCoupler
from models.components.hub75_frame_coupler.cbpf.corner.corner_geometry import CornerCoupler
from models.components.hub75_frame_coupler.cbpf.edge.tube_components import EdgeCouplerTubeRail, EdgeCouplerTubeReceiver
from models.components.hub75_frame_coupler.cbpf.corner.tube_components import CornerCouplerTubeRail, CornerCouplerTubeReceiver
from models.components.hub75_frame_tube.cbpf.component import Hub75FrameTube10mm
from models.components.hub75_frame_tube.cbpf.materials import ALUMINIUM
from models.components.hub75_tube_clamp.cbpf.female_component import Hub75TubeClampFree
from models.components.hub75_tube_clamp.cbpf.male_component import Hub75TubeClampMaleFree

# Fixed Medium source datum; no unsupported size/configuration claims.
# Frame viewed in XZ (tube axes along X, both at Y=-6):
#
# Z=330    o-----o---o-----o    top tube
# Z=320    C---------E---------C    upper couplers
#                    C              center coupler at Z=160
# Z=0      C---------E---------C    lower couplers
# Z=-10    o-----o---o-----o    bottom tube
#        X=-160      0       +160
#
# C = Corner (or Center at the middle); E = Edge.
# Clamp stations are X=-153,-20,+20,+153 (o); schematic not to scale.
PANEL_PITCH_MM = 160
FRAME_HEIGHT_MM = 320
COUPLER_Y_MM = -14.5
TUBE_Y_MM = -6
TUBE_TOP_Z_MM = 330
TUBE_BOTTOM_Z_MM = -10
CLAMP_STATIONS_MM = (-153,-20,20,153)
TOP_ROTATION = (90,0,90)
BOTTOM_ROTATION = (-90,0,90)


@assembly
class MechanicalFrame:
    receiver = False
    # Select optional rear markings here, not as separate catalog products.
    _reference_pattern = False
    _tube_supported = True

    def build(self):
        """Install the panel couplers, then the optional tubes and clamps."""
        self._install_couplers()
        if self._tube_supported:
            self._install_tubes_and_clamps()

    def _install_couplers(self):
        """Place all seven couplers in the common Medium frame."""
        # Presentation is attached to reusable definitions, not occurrences.
        center_coupler = CenterCoupler.with_appearance(SOURCE_RED)
        if not self._tube_supported:
            edge_coupler = EdgeCoupler.with_appearance(SOURCE_RED)
            corner_coupler = CornerCoupler.with_appearance(SOURCE_RED)
        elif self.receiver:
            edge_coupler = EdgeCouplerTubeReceiver.with_appearance(SOURCE_RED)
            corner_coupler = CornerCouplerTubeReceiver.with_appearance(SOURCE_RED)
        else:
            edge_coupler = EdgeCouplerTubeRail.with_appearance(SOURCE_RED)
            corner_coupler = CornerCouplerTubeRail.with_appearance(SOURCE_RED)

        center_coupler.instance(reference_pattern=self._reference_pattern,
                           name="Coupler-Center-Top").at(
            y=COUPLER_Y_MM, z=FRAME_HEIGHT_MM / 2)

        edge_coupler.instance(reference_pattern=self._reference_pattern,
                         name="Coupler-Edge-Top").at(
            y=COUPLER_Y_MM, z=FRAME_HEIGHT_MM)
        edge_coupler.instance(reference_pattern=self._reference_pattern,
                         name="Coupler-Edge-Bottom").at(
            y=COUPLER_Y_MM, rotation=(0, 180, 0))

        corner_coupler.instance(right=False, reference_pattern=self._reference_pattern,
                           name="Coupler-Left-Top").at(
            x=-PANEL_PITCH_MM, y=COUPLER_Y_MM, z=FRAME_HEIGHT_MM)
        corner_coupler.instance(right=False, reference_pattern=self._reference_pattern,
                           name="Coupler-Left-Bottom").at(
            x=PANEL_PITCH_MM, y=COUPLER_Y_MM, rotation=(0, 180, 0))
        corner_coupler.instance(right=True, reference_pattern=self._reference_pattern,
                           name="Coupler-Right-Top").at(
            x=PANEL_PITCH_MM, y=COUPLER_Y_MM, z=FRAME_HEIGHT_MM)
        corner_coupler.instance(right=True, reference_pattern=self._reference_pattern,
                           name="Coupler-Right-Bottom").at(
            x=-PANEL_PITCH_MM, y=COUPLER_Y_MM, rotation=(0, 180, 0))

    def _install_tubes_and_clamps(self):
        """Place two linked tubes and eight compatible clamp occurrences."""
        tube = Hub75FrameTube10mm.with_material(ALUMINIUM)
        tube.instance(name="Tube-Top").at(y=TUBE_Y_MM, z=TUBE_TOP_Z_MM)
        tube.instance(name="Tube-Bottom").at(y=TUBE_Y_MM, z=TUBE_BOTTOM_Z_MM)

        # Each explicit instance starts at identity and shares compatible geometry.
        clamp = Hub75TubeClampMaleFree if self.receiver else Hub75TubeClampFree
        for x in CLAMP_STATIONS_MM:
            clamp.instance(name=f"Clamp-Top-{x:+g}").at(
                x=x, y=TUBE_Y_MM, z=TUBE_TOP_Z_MM, rotation=TOP_ROTATION)
        for x in CLAMP_STATIONS_MM:
            clamp.instance(name=f"Clamp-Bottom-{x:+g}").at(
                x=x, y=TUBE_Y_MM, z=TUBE_BOTTOM_Z_MM, rotation=BOTTOM_ROTATION)

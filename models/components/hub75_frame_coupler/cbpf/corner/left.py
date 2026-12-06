"""Plain left Corner Coupler."""
from models.components.hub75_frame_coupler.cbpf.appearance import SOURCE_RED
from models.components.hub75_frame_coupler.cbpf.corner.corner_geometry import CornerCoupler

model = CornerCoupler(right=False).with_appearance(SOURCE_RED)

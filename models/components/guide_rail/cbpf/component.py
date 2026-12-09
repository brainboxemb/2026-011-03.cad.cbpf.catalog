"""One reusable guide rail; fixed source cross-section, editable length."""
from enum import Enum

from cbpf import Direction, Plane, Polygon2D, Sketch, component

from models.components.guide_rail.cbpf.profiles import FESTOOL_POINTS, MAKITA_POINTS


class GuideRailProfile(Enum):
    """Fixed measured section selected when the component is created."""

    FESTOOL = "festool"
    MAKITA = "makita"


@component
class GuideRail:
    """Extrude the selected XZ section symmetrically about Y=0."""

    length_mm = 600
    profile = GuideRailProfile.FESTOOL

    def build(self):
        """Keep the original section and vary only the stock length."""
        if self.profile == GuideRailProfile.FESTOOL:
            points = FESTOOL_POINTS
        elif self.profile == GuideRailProfile.MAKITA:
            points = MAKITA_POINTS
        else:
            raise ValueError("Unsupported guide rail profile")

        with Sketch("Guide rail cross-section", plane=Plane.XZ) as sketch:
            Polygon2D(points)

        return sketch.extrude(self.length_mm, dir=Direction.BOTH)

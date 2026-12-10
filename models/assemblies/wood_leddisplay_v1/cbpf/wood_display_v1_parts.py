"""Local part geometry of Wood LED Display V1; no presentation policy."""
from cbpf import *


@component
class Board:
    """Cabinet board, located at its front-bottom center datum."""

    width_mm = 100.0
    depth_mm = 100.0
    height_mm = 100.0
    corner_radius_mm = 0.0
    _rounded_edge = None

    def build(self):
        board = Box(self.width_mm, self.depth_mm, self.height_mm,
                    anchor=Anchor.FRONT_BOTTOM)
        if self._rounded_edge == "bottom":
            return board.fillet(
                self.corner_radius_mm,
                edges=Edges.from_anchor(Anchor.BOTTOM_LEFT)
                + Edges.from_anchor(Anchor.BOTTOM_RIGHT),
            )
        if self._rounded_edge == "top":
            return board.fillet(
                self.corner_radius_mm,
                edges=Edges.from_anchor(Anchor.TOP_LEFT)
                + Edges.from_anchor(Anchor.TOP_RIGHT),
            )
        return board


@component
class GlassStrip:
    """Glazing retainer with a 45-degree mitre at each end."""

    length_mm = 844.0
    width_mm = 12.0
    depth_mm = 12.0

    def build(self):
        half_length = self.length_mm / 2
        # Front elevation in XZ; the strip extends from Y=0 into +Y.
        #            <--- inner length --->
        #             +------------------+  Z=width_mm
        #            /                    \\
        #           +----------------------+  Z=0
        #           <----- length_mm ------>
        # Each mitre runs inward by exactly one strip width.
        with Sketch("Profile", plane=Plane.XZ) as profile:
            Path2D([
                Start(-half_length, 0),
                Right(self.length_mm),
                LineBy(-self.width_mm, self.width_mm),
                Left(self.length_mm - 2 * self.width_mm),
                Close(),
            ])
        # Forge XZ normal is -Y; the source strip occupies +Y.
        return profile.extrude(self.depth_mm, dir=Direction.NEGATIVE)

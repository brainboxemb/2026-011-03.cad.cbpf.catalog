"""Male dovetail clamp in its unstressed manufacturing state."""
from cbpf import *
import hub75_tube_clamp_geometry as clamp

FLANK_RUN_MM = clamp.DOVE_DEPTH_MM - clamp.DOVE_LAND_ROOT_MM - clamp.DOVE_LAND_HEAD_MM
DOVE_NECK_MM = clamp.DOVE_HEAD_MM - 2 * FLANK_RUN_MM
FLANK_CUT_CLEARANCE_MM = 0.1


@component
class Hub75TubeClampMale(clamp.Hub75TubeClampGeometry):
    """Tube clamp with a protruding male dovetail."""

    def build(self):
        """Form the ring and finish the two dovetail flanks."""
        body = self.ring()
        datum = self.dovetail_datum()
        body = self._add_dovetail(body, datum)
        return self._cut_flank_corrections(body, datum)

    def _add_dovetail(self, body, datum):
        """Join the male slide section to the ring web."""
        head_half = clamp.DOVE_HEAD_MM / 2
        # The source calls this dimension ROUND; the tip has straight bevels.
        tip_bevel = clamp.DOVE_ROUND_MM
        groove_flat = clamp.DOVE_GROOVE_FLAT_MM
        web_overlap = datum - self.web_front()
        transition_x = -clamp.DOVE_LAND_ROOT_MM + FLANK_RUN_MM

        # XZ section, viewed along the slide axis Y (not to scale).
        # +Z      head      neck          ring web
        #        /----+    +--+-----------+
        #        |     \\__/               |
        #        |                        |  Z=0
        #        |     /--\\               |
        #        \\----+    +--+-----------+
        # -Z     tip          X=0          -> +X
        # Tip bevels are straight. The two groove bottoms remain flat.
        with Sketch("Male dovetail with flat groove bottoms", plane=Plane.XZ,
                    offset=clamp.DOVE_RUN_MM / 2) as dovetail:
            Path2D([
                Start(-clamp.DOVE_DEPTH_MM + tip_bevel, head_half),
                Right(clamp.DOVE_LAND_HEAD_MM - tip_bevel),
                LineBy(FLANK_RUN_MM, -FLANK_RUN_MM),
                Right(groove_flat),
                LineBy(FLANK_RUN_MM - groove_flat, FLANK_RUN_MM),
                LineTo(web_overlap, head_half),
                Down(clamp.DOVE_HEAD_MM),
                LineTo(transition_x, -head_half),
                LineBy(groove_flat - FLANK_RUN_MM, FLANK_RUN_MM),
                Left(groove_flat),
                LineBy(-FLANK_RUN_MM, -FLANK_RUN_MM),
                Left(clamp.DOVE_LAND_HEAD_MM - tip_bevel),
                LineBy(-tip_bevel, tip_bevel),
                Up(clamp.DOVE_HEAD_MM - 2 * tip_bevel),
                Close(),
            ]).move(x=-datum)
        return body + dovetail.extrude(clamp.DOVE_RUN_MM, dir=Direction.NEGATIVE)

    def _cut_flank_corrections(self, body, datum):
        """Finish both 45-degree flanks with the same reflected profile."""
        neck_half = DOVE_NECK_MM / 2
        head_half = clamp.DOVE_HEAD_MM / 2
        groove_half = clamp.DOVE_GROOVE_FLAT_MM / 2
        groove_mid_x = -clamp.DOVE_LAND_ROOT_MM + groove_half
        clearance = FLANK_CUT_CLEARANCE_MM

        # The upper tool starts halfway across the flat groove bottom,
        # follows the 45-degree flank and extends above the head.
        # Reflect across the sketch's X axis for the lower tool.
        for side in ("Lower", "Upper"):
            with Sketch(f"{side} 45 degree flank correction", plane=Plane.XZ,
                        offset=clamp.DOVE_RUN_MM / 2 + clearance) as correction:
                flank = Path2D([
                    Start(groove_mid_x, neck_half + clearance / 2),
                    LineBy(groove_half, -clearance / 2),
                    LineBy(FLANK_RUN_MM + clearance, FLANK_RUN_MM + clearance),
                    LineTo(groove_mid_x, head_half + clearance),
                    Close(),
                ])
                if side == "Lower":
                    flank.mirror(Axis.X)
                flank.move(x=-datum)
            body = body - correction.extrude(
                clamp.DOVE_RUN_MM + 2 * clearance, dir=Direction.NEGATIVE,
            )
        return body

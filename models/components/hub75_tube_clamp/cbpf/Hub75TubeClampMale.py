"""Male dovetail clamp: final active Free source profile, not suppressed trials."""
from cbpf import *
import Hub75TubeClampGeometry as clamp

DOVE_NECK_MM = clamp.DOVE_HEAD_MM-2*(clamp.DOVE_DEPTH_MM-clamp.DOVE_LAND_ROOT_MM-clamp.DOVE_LAND_HEAD_MM)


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
        """Add the full-width dovetail with its flat groove bottoms."""
        root = -datum-clamp.DOVE_LAND_ROOT_MM
        groove = root+clamp.DOVE_GROOVE_FLAT_MM
        transition = root+(clamp.DOVE_HEAD_MM-DOVE_NECK_MM)/2
        outer = -datum-clamp.DOVE_DEPTH_MM
        web = -self.web_front()
        h, n = clamp.DOVE_HEAD_MM/2, DOVE_NECK_MM/2
        with Sketch("Male dovetail with flat groove bottoms", plane=Plane.XZ,
                    offset=clamp.DOVE_RUN_MM/2) as dovetail:
            Polygon2D([
                (outer+clamp.DOVE_ROUND_MM,h), (outer+clamp.DOVE_LAND_HEAD_MM,h),
                (root,n), (groove,n), (transition,h), (web,h),
                (web,-h), (transition,-h), (groove,-n), (root,-n),
                (outer+clamp.DOVE_LAND_HEAD_MM,-h), (outer+clamp.DOVE_ROUND_MM,-h),
                (outer,-h+clamp.DOVE_ROUND_MM), (outer,h-clamp.DOVE_ROUND_MM),
            ])
        return body + dovetail.extrude(clamp.DOVE_RUN_MM, dir=Direction.NEGATIVE)

    def _cut_flank_corrections(self, body, datum):
        """Cut the lower and upper 45-degree flank corrections."""
        root = -datum-clamp.DOVE_LAND_ROOT_MM
        groove = root+clamp.DOVE_GROOVE_FLAT_MM
        h, n = clamp.DOVE_HEAD_MM/2, DOVE_NECK_MM/2
        middle = root+clamp.DOVE_GROOVE_FLAT_MM/2
        limit = groove+(h-n+0.1)
        for sign, side in ((-1, "Lower"), (1, "Upper")):
            with Sketch(f"{side} 45 degree flank correction", plane=Plane.XZ,
                        offset=clamp.DOVE_RUN_MM/2+0.1) as correction:
                Polygon2D([(x,sign*z) for x,z in (
                    (middle,n+0.05), (groove,n), (limit,h+0.1), (middle,h+0.1),
                )])
            body = body - correction.extrude(clamp.DOVE_RUN_MM+0.2, dir=Direction.NEGATIVE)
        return body

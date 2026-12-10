"""Female-slot clamp: original Free/print geometry, including parent chamfer."""
from cbpf import *
import hub75_tube_clamp_geometry as clamp

SLOT_DEPTH_MM = 1.75
SLOT_LAND_MM = 0.5
SLOT_MOUTH_MM = 5.8
SLOT_FLOOR_MM = SLOT_MOUTH_MM + 2*(SLOT_DEPTH_MM-2*SLOT_LAND_MM)
SLOT_STOP_MM = 1
SLOT_ROUND_MM = 0.15
SLOT_BACK_ROUND_MM = 0.3
SLOT_ENTRY_EXTENSION_MM = 0.2
SLOT_ENTRY_CHAMFER_MM = 0.14


@component
class Hub75TubeClampFemale(clamp.Hub75TubeClampGeometry):
    """Tube clamp with a stopped female receiving slot."""

    def build(self):
        """Form the ring, add the slide back and finish the receiving slot."""
        body = self.ring()
        slot_back = self.dovetail_datum()+clamp.DOVE_DEPTH_MM
        body = self._add_slide_back(body, slot_back)
        body = self._cut_slide_slot(body, slot_back)
        return self._chamfer_slot_entry(body, slot_back)

    def _add_slide_back(self, body, slot_back):
        """Add the rounded web that supports the female slide."""
        web_front = self.web_front()
        # Forge XZ normal is -Y; reverse extrusion from Y=-8 to +8.
        with Sketch("Rounded slide back", plane=Plane.XZ, offset=clamp.DOVE_RUN_MM/2) as back:
            RoundedRectangle2D(slot_back-web_front, clamp.CLAMP_WIDTH_MM,
                               radius=SLOT_BACK_ROUND_MM).move(x=-(slot_back+web_front)/2)
        return body + back.extrude(clamp.DOVE_RUN_MM, dir=Direction.NEGATIVE)

    def _cut_slide_slot(self, body, slot_back):
        """Cut the rounded dovetail slot, leaving its closed stop."""
        mouth_half = SLOT_MOUTH_MM / 2
        flank_run = SLOT_DEPTH_MM - 2 * SLOT_LAND_MM
        mouth_land = SLOT_ENTRY_EXTENSION_MM + SLOT_LAND_MM
        # Local XZ section; X=0 is the mouth datum, +X enters the slot.
        # +Z                 +-----+  floor land
        #                   /      |
        # mouth  +---------+       |
        #        |                 |  SLOT_FLOOR_MM
        #        +---------+       |
        #                   \\      |
        # -Z                 +-----+  -> +X
        # The opposed 45-degree flanks widen the mouth to the floor.
        # All eight theoretical corners have SLOT_ROUND_MM.
        with Sketch("Rounded slide slot", plane=Plane.XZ, offset=clamp.DOVE_RUN_MM/2+0.05) as slot:
            Path2D([
                Start(-SLOT_ENTRY_EXTENSION_MM, -mouth_half, radius=SLOT_ROUND_MM),
                Right(mouth_land),
                LineBy(flank_run, -flank_run, radius=SLOT_ROUND_MM),
                Right(SLOT_LAND_MM, radius=SLOT_ROUND_MM),
                Up(SLOT_FLOOR_MM, radius=SLOT_ROUND_MM),
                Left(SLOT_LAND_MM, radius=SLOT_ROUND_MM),
                LineBy(-flank_run, -flank_run, radius=SLOT_ROUND_MM),
                Left(mouth_land, radius=SLOT_ROUND_MM),
                Close(radius=SLOT_ROUND_MM),
            ]).move(x=-slot_back)
        return body - slot.extrude(clamp.DOVE_RUN_MM-SLOT_STOP_MM+0.05, dir=Direction.NEGATIVE)

    def _chamfer_slot_entry(self, body, slot_back):
        """Bevel the three straight entry edges and their tangent chain."""
        mouth, floor = SLOT_MOUTH_MM/2, SLOT_FLOOR_MM/2
        a, b = SLOT_LAND_MM, SLOT_DEPTH_MM-SLOT_LAND_MM
        # The source amendment picks the three straight slot-entry edges.
        # Resolve at authoring; saved native topology must survive parameter edits.
        flank_x = num(-slot_back+(a+b)/2)
        end_x = num(-slot_back+SLOT_DEPTH_MM)
        z = (mouth+floor)/2
        return body.chamfer(SLOT_ENTRY_CHAMFER_MM, edges=[
            tuple(num(v) for v in point) for point in (
                (flank_x,-clamp.DOVE_RUN_MM/2,z), (end_x,-clamp.DOVE_RUN_MM/2,0),
                (flank_x,-clamp.DOVE_RUN_MM/2,-z),
            )
        ], tangent_chain=True, name="Slot entry chamfer")

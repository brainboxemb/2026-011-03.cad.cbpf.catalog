"""One purchased HUB75 panel with optional geometric detail.

Local XY is the panel face; Z is depth from the front face.
The Basic and Detailed representations use the same local datum.
"""
from enum import Enum
from math import sqrt
from cbpf import *

SIDE_SCALE = 0.998125
END_SCALE = 0.999094
Q = sqrt(0.5)
MOUNT_OUTER_MM = 8.5
MOUNT_PROUD_MM = 0.5
RELIEF_DIAMETER_MM = 10
RELIEF_DEPTH_MM = 0.8
BOSS_DIAMETER_MM = 14
RECESS_DIAMETER_MM = 10
RECESS_DEPTH_MM = 2.5
BOSS_BORE_DIAMETER_MM = 2.5
BOSS_BORE_DEPTH_MM = 10
BOSS_OFFSET_MM = 11
PIN_DIAMETER_MM = 3
PIN_HEIGHT_MM = 3


class RenderDetail(Enum):
    BASIC = "basic"
    DETAILED = "detailed"


@component
class Hub75Panel:
    render_detail = RenderDetail.DETAILED

    width_mm = 159.7
    height_mm = 319.71
    depth_mm = 14.5
    front_depth_mm = 2
    rear_inset_mm = 1.25
    rear_side_rail_mm = 12.5
    rear_crossbar_mm = 20
    rear_end_rail_mm = 10.75
    mount_x_mm = 72
    mount_y_mm = 152
    hole_diameter_mm = 3

    def build(self):
        # Local panel coordinates (front view):
        #
        #                 +Y
        #                  ^
        #       +-------------------+
        #       | o               o |  +mount_y_mm
        #       |                   |
        #       | o       +       o |  y=0
        #       |                   |
        #       | o               o |  -mount_y_mm
        #       +-------------------+ --> +X
        #          -mount_x_mm   +mount_x_mm
        #
        # The front surface is z=0. Electronics and supports are behind
        # it (+Z); the Basic envelope omits the protruding locator pins.
        if self.render_detail == RenderDetail.BASIC:
            return Box(self.width_mm, self.height_mm, self.depth_mm,
                       anchor=Anchor.BOTTOM).with_appearance("#242B32")
        if self.render_detail != RenderDetail.DETAILED:
            raise ValueError("Unsupported HUB75 panel render detail")

        # The panel owns its housing and every geometric detail directly.
        self._build_housing().with_appearance("#B8B8B8")
        self._add_data_connectors()
        self._add_power_connector()
        self._add_orientation_marks()

    def _add_data_connectors(self):
        """Two separate rear connector envelopes with a shallow socket recess."""
        data_z = self.front_depth_mm + 0.63
        for y in (-113.5, 113.5):
            data = Box(27.90, 9.50, 10.64, anchor=Anchor.BOTTOM).at(y=y, z=data_z)
            recess = Box(21.762, 5.89, 0.80, anchor=Anchor.BOTTOM).at(
                y=y, z=data_z + 10.24)
            data = data - recess

    def _add_power_connector(self):
        """Position the rear power connector from the panel dimensions."""
        Box(13, 20, 7, anchor=Anchor.BOTTOM).at(
            x=self.width_mm * (0.5 - 53 / 160),
            y=self.height_mm * (128 / 320 - 0.5),
            z=self.front_depth_mm + 1,
        )

    def _add_orientation_marks(self):
        """White printed arrows are bodies owned directly by the panel."""
        lower_y = (
            self.rear_end_rail_mm * END_SCALE + self.height_mm / 4
            - self.rear_crossbar_mm * END_SCALE / 2
        ) / 2 - self.height_mm / 2
        right_x = self.width_mm / 2 - self.rear_side_rail_mm * SIDE_SCALE - 21
        for label, y in (("Upper", 113.5), ("Lower", lower_y)):
            with Sketch(f"{label} down mark", plane=Plane.XY,
                        offset=self.front_depth_mm) as mark:
                Polygon2D([
                    (-1.68, 7.56), (1.68, 7.56), (1.68, -2.10),
                    (4.20, -2.10), (0, -7.56), (-4.20, -2.10), (-1.68, -2.10),
                ]).move(x=-38, y=y)
            mark.extrude(0.10).with_appearance("#FFFFFF")

        for label, y in (("Upper", self.height_mm / 8), ("Lower", lower_y)):
            with Sketch(f"{label} right mark", plane=Plane.XY,
                        offset=self.front_depth_mm) as mark:
                Polygon2D([
                    (-9, -2), (-9, 2), (2.5, 2), (2.5, 5),
                    (9, 0), (2.5, -5), (2.5, -2),
                ]).move(x=right_x, y=y)
            mark.extrude(0.10).with_appearance("#FFFFFF")

    def _build_housing(self):
        # Equal inset on all four sides: one native drafted upper extrusion.
        body = TaperedBox(
            self.width_mm, self.height_mm, self.depth_mm,
            from_z=self.front_depth_mm, inset=self.rear_inset_mm,
            anchor=Anchor.BOTTOM, name="Box",
        )
        body = self._cut_rear_bays(body)
        mounts = tuple(
            (x, y)
            for x in (-self.mount_x_mm, self.mount_x_mm)
            for y in (-self.mount_y_mm, 0, self.mount_y_mm)
        )
        body = self._add_mounting_tubes(body, mounts)
        body = self._add_reinforcement_bosses(body)
        body = self._add_locator_pins(body)
        body = self._drill_mounting_tubes(body, mounts)
        return self._trim_housing_sides(body)

    def _cut_rear_bays(self, body):
        """Leave two end rails and three crossbars around four electronics bays."""
        # Rear face along Y:
        # -h     -q       0       +q       +h
        # |rail| bay |rib| bay |rib| bay |rib| bay |rail|
        # h = half_height, q = quarter_height, rib = half_crossbar.
        half_height = self.height_mm / 2
        quarter_height = half_height / 2
        half_crossbar = self.rear_crossbar_mm * END_SCALE / 2
        end_rail = self.rear_end_rail_mm * END_SCALE
        with Sketch("Four rear electronics bays", plane=Plane.XY, offset=self.depth_mm) as bays:
            for bottom, top in (
                (-half_height + end_rail, -quarter_height - half_crossbar),
                (-quarter_height + half_crossbar, -half_crossbar),
                (half_crossbar, quarter_height - half_crossbar),
                (quarter_height + half_crossbar, half_height - end_rail),
            ):
                self._rear_bay_profile(bottom, top)
        return body - bays.extrude(
            self.depth_mm - self.front_depth_mm, dir=Direction.NEGATIVE,
        )

    def _add_mounting_tubes(self, body, mounts):
        """Cut each rear relief before adding its mounting tube."""
        # Preserve alternating cut/add order: the tube fills the center of
        # its own relief. Drill the blind mounting bores only after supports.
        for x, y in mounts:
            body = body + self._rear_bore(RELIEF_DIAMETER_MM,RELIEF_DEPTH_MM,x,y,self.depth_mm)
            body = body + Cylinder(d=MOUNT_OUTER_MM,
                h=self.depth_mm + MOUNT_PROUD_MM - self.front_depth_mm,
                anchor=Anchor.BOTTOM).at(x=x, y=y, z=self.front_depth_mm)
        return body

    def _add_reinforcement_bosses(self, body):
        """Add six counterbored reinforcement bosses beside the mount tubes."""
        # From rear (+Z), boss positions relative to the six mounting tubes:
        #     -X             +X
        #      o              o   y=+mount_y_mm
        #      b              b   y=+mount_y_mm-BOSS_OFFSET_MM
        #                     b   y=+BOSS_OFFSET_MM
        #      o              o   y=0
        #      b                  y=-BOSS_OFFSET_MM
        #      b              b   y=-mount_y_mm+BOSS_OFFSET_MM
        #      o              o   y=-mount_y_mm
        # The middle pair is intentionally staggered in the measured v2 source.
        for x, y in ((-self.mount_x_mm,-self.mount_y_mm+BOSS_OFFSET_MM),
                    (self.mount_x_mm,-self.mount_y_mm+BOSS_OFFSET_MM),
                    (self.mount_x_mm,BOSS_OFFSET_MM),(-self.mount_x_mm,-BOSS_OFFSET_MM),
                    (-self.mount_x_mm,self.mount_y_mm-BOSS_OFFSET_MM),
                    (self.mount_x_mm,self.mount_y_mm-BOSS_OFFSET_MM)):
            boss_length = RECESS_DEPTH_MM + BOSS_BORE_DEPTH_MM
            body = body + Cylinder(d=BOSS_DIAMETER_MM,h=boss_length, anchor=Anchor.BOTTOM).at(
                x=x, y=y, z=self.depth_mm - boss_length)
            body = body + self._rear_bore(RECESS_DIAMETER_MM,RECESS_DEPTH_MM,x,y,self.depth_mm)
            body = body + self._rear_bore(BOSS_BORE_DIAMETER_MM,BOSS_BORE_DEPTH_MM,x,y,
                                     self.depth_mm-RECESS_DEPTH_MM)
        return body

    def _add_locator_pins(self, body):
        """Two diagonally opposed locating pins protrude beyond the rear face."""
        for x, y in ((75,110),(-75,-110)):
            body = body + Cylinder(d=PIN_DIAMETER_MM,h=PIN_HEIGHT_MM,anchor=Anchor.BOTTOM).at(
                x=x, y=y, z=self.depth_mm)
        return body

    def _drill_mounting_tubes(self, body, mounts):
        """Blind bores enter from the proud tube ends and stop at the front layer."""
        for x, y in mounts:
            body = body + self._rear_bore(self.hole_diameter_mm,
                self.depth_mm + MOUNT_PROUD_MM - self.front_depth_mm,x,y,self.depth_mm + MOUNT_PROUD_MM)
        return body

    def _trim_housing_sides(self, body):
        """Restore the drafted side envelope after adding the rear supports."""
        # XZ section at either side: trim from the front layer to the inset
        # rear edge. The wedge is swept along Y through the whole housing.
        #
        # +Z        rear inset
        #  ^        |<--->|
        #  |        +-----+  depth_mm
        #  |         \    |  removed wedge
        #  |          \   |
        #  |           +--+  front_depth_mm
        #  +--------------- > +X
        half_width_mm = self.width_mm / 2
        rise_mm = self.depth_mm - self.front_depth_mm
        for label in ("Left", "Right"):
            with Sketch(f"{label} panel side trim", plane=Plane.XZ) as trim:
                profile = Path2D([
                    Start(half_width_mm, self.front_depth_mm),
                    LineBy(-self.rear_inset_mm, rise_mm),
                    Right(self.rear_inset_mm + 5),
                    Down(rise_mm),
                    Close(),
                ])
                if label == "Left":
                    profile.mirror(Axis.Y)
            body = body - trim.extrude(self.height_mm + 2, dir=Direction.BOTH)
        return body

    def _rear_bore(self, diameter, depth, x, y, z):
        # The source records three different entry levels; keep the explicit
        # component-local source datums until a stable generated-face selector
        # is available for all the partially trimmed bosses.
        return Hole(d=diameter, depth=depth, direction=Vector(0, 0, -1)).at(x, y, z)

    def _rear_bay_profile(self, bottom, top):
        """One source bay with central clearance notches and rounded corners."""
        # XY outline, bottom and top are the un-notched bay limits.
        #
        #        +-------/----\-------+  top
        #       (                      )
        #       |                      |  x=±inner_half_width
        #       (                      )
        #        +-------\____/-------+  bottom
        #             notch_half_width
        # Four exact quarter circles preserve the measured source profile.
        radius = 5 * self.width_mm / 160
        inner_half_width = self.width_mm / 2 - self.rear_side_rail_mm * SIDE_SCALE
        tangent_x = inner_half_width - radius
        notch_half_width = 15 * self.width_mm / 160
        notch_depth = 3 * self.height_mm / 320
        Path2D([
            Start(-tangent_x, bottom),
            LineTo(-notch_half_width - notch_depth, bottom),
            LineTo(-notch_half_width, bottom - notch_depth),
            LineTo(notch_half_width, bottom - notch_depth),
            LineTo(notch_half_width + notch_depth, bottom),
            LineTo(tangent_x, bottom),
            ArcTo(
                through=(tangent_x + Q * radius, bottom + radius - Q * radius),
                end=(inner_half_width, bottom + radius),
            ),
            LineTo(inner_half_width, top - radius),
            ArcTo(
                through=(tangent_x + Q * radius, top - radius + Q * radius),
                end=(tangent_x, top),
            ),
            LineTo(notch_half_width + notch_depth, top),
            LineTo(notch_half_width, top + notch_depth),
            LineTo(-notch_half_width, top + notch_depth),
            LineTo(-notch_half_width - notch_depth, top),
            LineTo(-tangent_x, top),
            ArcTo(
                through=(-tangent_x - Q * radius, top - radius + Q * radius),
                end=(-inner_half_width, top - radius),
            ),
            LineTo(-inner_half_width, bottom + radius),
            ArcTo(
                through=(-tangent_x - Q * radius, bottom + radius - Q * radius),
                end=(-tangent_x, bottom),
            ),
            Close(),
        ])

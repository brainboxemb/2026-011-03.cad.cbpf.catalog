"""Exact plain Corner geometry shared by both handed variants."""
import math

from cbpf import *
import Hub75CouplerDimensions as dims

from Hub75CouplerReferenceFeatures import (
    cut_reference_marks, cut_corner_reference_holes,
)

CORNER_OUT_MM = 19.5
DIAGONAL = math.sqrt(0.5)


class CornerGeometry:
    """Shared stock, rib clearance and panel fastening for each corner coupler."""

    size_mm = 80
    wall_mm = 4
    base_depth_mm = 3
    guide_depth_mm = 6
    fit_mm = 0.25
    screw_d_mm = 3.4
    screw_x_mm = 8
    right = False
    reference_pattern = False

    def build(self):
        """Form the stock, clear the panel ribs, fit fasteners and add the interface."""
        # XZ outline of the left blank before rounding (not to scale):
        #
        #                 +Z
        #                 ^
        #      outside_x  |  arm_x
        #             +------+         Z=CORNER_OUT_MM
        #             |      |
        #     +-------+      +-------+ Z=top
        #     |                      |
        #     +-------+      +-------+ Z=bottom
        #             |      |
        #             +------+         Z=-half
        # -CORNER_OUT_MM             +half  -> +X
        #
        # Round convex and concave corners separately. The fitted
        # panel rib establishes the inner limits of the guide walls.
        half = self.size_mm / 2
        inside_x = dims.RIB_X_MM + self.fit_mm
        inside_top = self.fit_mm - dims.EDGE_END_REAR_MM
        inside_bottom = -dims.EDGE_END_INNER_MM - self.fit_mm
        arm_x = inside_x + self.wall_mm
        outside_x = dims.SEAM_WIDTH_MM/2 - self.fit_mm - self.wall_mm
        top = inside_top + self.wall_mm
        bottom = inside_bottom - self.wall_mm
        stock_body = self._build_rounded_blank(half, outside_x, arm_x, top, bottom)
        body = stock_body
        # Reinforce the screw/bushing station before cutting the fitted recess.
        support_z = -dims.EDGE_SCREW_IN_MM-dims.BUSHING_Z_MM
        support = Cylinder(r=dims.BUSHING_RADIUS_MM+dims.BUSHING_GAP_MM+self.wall_mm,
                           h=self.base_depth_mm+self.guide_depth_mm,
                           axis=Axis.Y, anchor=Anchor.FRONT)
        body = body + support.at(x=self.screw_x_mm, y=-self.base_depth_mm, z=support_z)
        body = body - self._rib_clearance(inside_x, inside_top, inside_bottom)
        body = self._mounting_features(body, support_z)
        # Optional retained-source markings belong to the stock's front face.
        if self.reference_pattern:
            body = cut_reference_marks(body, stock_body.front, self.base_depth_mm, (
                (Axis.X, -1, 4), (Axis.X, 1, 10),
                (Axis.Y, -1, 10), (Axis.Y, 1, 4),
            ))
            body = cut_corner_reference_holes(
                body, self.size_mm, self.base_depth_mm, arm_x, -bottom,
            )
        body = self._tube_interface(body)
        # Reflect the entire finished part, including its tube interface.
        if self.right:
            body = body.mirror(Plane.YZ)
        return body

    def _build_rounded_blank(self, half, outside_x, arm_x, top, bottom):
        """Extrude the rounded XZ outline through the base and guide depth."""
        outer_radius_mm = cadmath.min(dims.OUTER_RADIUS_MM,
                        cadmath.min((arm_x-outside_x)/2, (top-bottom)/2)-0.01)
        inner_radius_mm = cadmath.min(dims.INNER_RADIUS_MM,
                        cadmath.min(cadmath.min(half-arm_x, CORNER_OUT_MM+outside_x),
                                    cadmath.min(CORNER_OUT_MM-top, half+bottom))-0.01)
        with Sketch("Rounded Corner stock", plane=Plane.XZ, offset=self.base_depth_mm) as stock:
            Path2D(_rounded_corner_profile(
                half_size_mm=half,
                outside_x_mm=outside_x,
                arm_x_mm=arm_x,
                top_mm=top,
                bottom_mm=bottom,
                outer_radius_mm=outer_radius_mm,
                inner_radius_mm=inner_radius_mm,
            ))
        return stock.extrude(self.base_depth_mm+self.guide_depth_mm,
                             dir=Direction.NEGATIVE, name="Corner")

    def _tube_interface(self, body):
        """Leave the standard coupler without tube hardware."""
        return body

    def _rib_clearance(self, inside_x, top, bottom):
        """Loft the rib recess with clearance and a tapered insertion tip."""
        depth = self.guide_depth_mm+dims.GUIDE_MARGIN_MM
        taper = 0.1*cadmath.min(depth, dims.TAPER_LENGTH_MM)
        seam = dims.SEAM_WIDTH_MM/2-self.fit_mm
        r = dims.BAY_RADIUS_MM-self.fit_mm
        with Sketch("Corner clearance foot", plane=Plane.XZ) as foot:
            Path2D(_panel_rib_clearance_profile(seam, inside_x, top, bottom, r))
        with Sketch("Corner clearance tip", plane=Plane.XZ, offset=-depth) as tip:
            Path2D(_panel_rib_clearance_profile(seam-taper, inside_x, top+taper, bottom, r))
        return Loft([foot, tip])

    def _mounting_features(self, body, support_z):
        """Cut the bushing and screw seats, then join the locating pad and pin."""
        clearance = Cylinder(r=dims.BUSHING_RADIUS_MM+dims.BUSHING_GAP_MM,
                             h=self.guide_depth_mm+dims.GUIDE_MARGIN_MM,
                             axis=Axis.Y, anchor=Anchor.FRONT)
        body = body - clearance.at(x=self.screw_x_mm, z=support_z)
        mount = (
            Hole(r=dims.TUBE_RADIUS_MM+dims.TUBE_GAP_MM, depth=dims.TUBE_DEPTH_MM,
                 direction=Vector(0, -1, 0)).at(0, 0, 0)
            + Hole(d=self.screw_d_mm+2*dims.RELIEF_RADIUS_MM, depth=dims.RELIEF_DEPTH_MM,
                   direction=Vector(0, 1, 0)).at(0, -self.base_depth_mm, 0)
            + Hole(d=self.screw_d_mm, depth=self.base_depth_mm-dims.TUBE_DEPTH_MM,
                   direction=Vector(0, -1, 0)).at(0, -dims.TUBE_DEPTH_MM, 0)
        )
        body = body + mount.move(x=self.screw_x_mm, z=-dims.EDGE_SCREW_IN_MM)
        locator = (
            Cylinder(r=dims.PAD_RADIUS_MM, h=dims.PAD_HEIGHT_MM+dims.GUIDE_MARGIN_MM,
                     axis=Axis.Y, anchor=Anchor.FRONT).at(y=-dims.GUIDE_MARGIN_MM)
            + Cylinder(r=dims.PIN_RADIUS_MM, h=dims.PIN_HEIGHT_MM,
                       axis=Axis.Y, anchor=Anchor.FRONT).at(y=dims.PAD_HEIGHT_MM)
        )
        return body + locator.move(x=self.screw_x_mm, z=support_z)


def _rounded_corner_profile(
    *, half_size_mm, outside_x_mm, arm_x_mm, top_mm, bottom_mm,
    outer_radius_mm, inner_radius_mm,
):
    """Twelve orthogonal corners with exact tangent quarter-circle arcs.

    Use the fixed edge directions, never numeric evaluation of symbolic
    coordinates. Each corner arc starts/ends at the tangent points and
    its through point is the 45-degree point on the circle.
    """
    # Retained explicit arcs: the original Small/Large radius domain
    # contains overlapping tangent trims (#12). Do not silently clamp
    # radii or replace the independent reference in a source cleanup.
    out = CORNER_OUT_MM
    vertices = (
        (outside_x_mm, out, outer_radius_mm),
        (arm_x_mm, out, outer_radius_mm),
        (arm_x_mm, top_mm, inner_radius_mm),
        (half_size_mm, top_mm, outer_radius_mm),
        (half_size_mm, bottom_mm, outer_radius_mm),
        (arm_x_mm, bottom_mm, inner_radius_mm),
        (arm_x_mm, -half_size_mm, outer_radius_mm),
        (outside_x_mm, -half_size_mm, outer_radius_mm),
        (outside_x_mm, bottom_mm, inner_radius_mm),
        (-out, bottom_mm, outer_radius_mm),
        (-out, top_mm, outer_radius_mm),
        (outside_x_mm, top_mm, inner_radius_mm),
    )
    east, west, up, down = (1, 0), (-1, 0), (0, 1), (0, -1)
    directions = (east, down, east, down, west, down,
                  west, up, west, up, east, up)
    q = 1-DIAGONAL
    elements = []
    for index, (x, z, radius) in enumerate(vertices):
        dx, dz = directions[index-1]
        ex, ez = directions[index]
        start = (x-dx*radius, z-dz*radius)
        through = (x+(ex-dx)*q*radius, z+(ez-dz)*q*radius)
        end = (x+ex*radius, z+ez*radius)
        elements.append(Start(*start) if index == 0 else LineTo(*start))
        elements.append(ArcTo(through=through, end=end))
    return [*elements, Close()]


def _panel_rib_clearance_profile(seam, inside_x, top, bottom, r):
    """Return the oversized rib-clearance outline with its rounded bay."""
    d, q = DIAGONAL, 1-DIAGONAL
    span = dims.CLEARANCE_SPAN_MM
    return [
        Start(seam, top), LineTo(span, top), LineTo(span, bottom),
        LineTo(inside_x+r, bottom),
        ArcBy(through=(-d*r, -q*r), end=(-r, -r)),
        LineTo(inside_x, -span), LineTo(seam, -span), Close(),
    ]


CornerCoupler = component(name="CornerCoupler")(CornerGeometry)

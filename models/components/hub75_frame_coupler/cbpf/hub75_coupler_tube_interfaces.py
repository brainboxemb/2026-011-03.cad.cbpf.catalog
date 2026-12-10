"""Shared slide-rail and dovetail receiver geometry for HUB75 couplers.

Edge and Corner choose their own mounting stations and foot clearances.
Both use the same Medium interface section and insertion axis.
"""
from cbpf import *

# Coupler-local axes: X across the stations, Y normal to the mounting
# face, Z along the slide. Sections are in XY; extrude along +Z.
#
#                 +Z (slide axis)
#                  ^
#                  |
#                  |
#  -X <------------+------------> +X
#
# Tube clearance axis runs along X at (Y=8.5, Z=10).
TUBE_AXIS_Y_MM = 8.5
TUBE_AXIS_Z_MM = 10
TUBE_CLEARANCE_D_MM = 10.5
FOOT_WIDTH_MM = 12.5
FOOT_REAR_Y_MM = -0.55
FOOT_START_Z_MM = 1.8
RAIL_START_Z_MM = 2
RAIL_LENGTH_MM = 14.75
RAIL_ENTRY_MM = 0.18
RAIL_ENTRY_SECONDARY_MM = 0.65
RECEIVER_START_Z_MM = TUBE_AXIS_Z_MM-8.8
RECEIVER_LENGTH_MM = 15.55
GROOVE_START_Z_MM = TUBE_AXIS_Z_MM-8.2
GROOVE_LENGTH_MM = 18.7
RECEIVER_WIDTH_MM = 16
RECEIVER_REAR_Y_MM = TUBE_AXIS_Y_MM-11
RECEIVER_FRONT_Y_MM = TUBE_AXIS_Y_MM-6.95


def add_slide_rails(body, stations):
    """Join the male rail at every requested X station."""
    for center in stations:
        points = _rail_points(center)
        with Sketch(f"Male slide rail {center}", plane=Plane.XY, offset=RAIL_START_Z_MM) as sketch:
            # The same vertices define the five insertion-end chamfer picks.
            Path2D([
                Start(*points[0]),
                *(LineTo(*point) for point in points[1:]),
                Close(),
            ])
        body = body + sketch.extrude(RAIL_LENGTH_MM)
    return body


def chamfer_rail_entries(body, stations):
    """Bevel the five head edges at each rail's insertion end."""
    # Keep the existing picks until a semantic selector identifies the
    # same five edges and asymmetric chamfer directions.
    picks = []
    for center in stations:
        points = _rail_points(center)
        for i in range(2, 7):
            a, b = points[i], points[i+1]
            picks.append(((a[0]+b[0])/2, (a[1]+b[1])/2, RAIL_START_Z_MM+RAIL_LENGTH_MM))
    return body.chamfer(RAIL_ENTRY_MM, distance2=RAIL_ENTRY_SECONDARY_MM, edges=picks)


def add_dovetail_receivers(body, stations, fit_mm):
    """Join the receiver feet, then cut the open female grooves."""
    # Groove section in XY (schematic):
    #     wider region   |<------ 2h ------>|
    #                     \                /
    #     narrow land       |<--- 2n --->|
    #                     /                \
    #     wider region   |<------ 2h ------>|
    # h = 6 + fit_mm; n = 5.4 + fit_mm.
    # Clearance is applied on both sides; keep the axial stops fixed.
    # Source #235 adds solid feet, #237 removes the open female profile.
    for center in stations:
        foot = Box(RECEIVER_WIDTH_MM, RECEIVER_FRONT_Y_MM-RECEIVER_REAR_Y_MM,
                   RECEIVER_LENGTH_MM, anchor=Anchor.BOTTOM).move(
            x=center, y=(RECEIVER_FRONT_Y_MM+RECEIVER_REAR_Y_MM)/2,
            z=RECEIVER_START_Z_MM,
        )
        body = body + foot
    h, n = 6 + fit_mm, 5.4 + fit_mm
    y = TUBE_AXIS_Y_MM
    for center in stations:
        with Sketch(f"Female dovetail groove {center}", plane=Plane.XY, offset=GROOVE_START_Z_MM) as sketch:
            Path2D([
                Start(center + (-h), y - 9.1),
                LineTo(center + h, y - 9.1),
                LineTo(center + h, y - 8.05),
                LineTo(center + n, y - 7.45),
                LineTo(center + n, y - 7.05),
                LineTo(center + h, y - 6.45),
                LineTo(center + h, y + 6),
                LineTo(center + (-h), y + 6),
                LineTo(center + (-h), y - 6.45),
                LineTo(center + (-n), y - 7.05),
                LineTo(center + (-n), y - 7.45),
                LineTo(center + (-h), y - 8.05),
                Close(),
            ])
        body = body - sketch.extrude(GROOVE_LENGTH_MM)
    return body


def cut_boxes(body, stations, width, y0, y1, z0, depth):
    """Cut the same rectangular clearance at each X station."""
    for center in stations:
        cutter = Box(width, y1-y0, depth, anchor=Anchor.BOTTOM).move(
            x=center, y=(y0+y1)/2, z=z0,
        )
        body = body - cutter
    return body


def _rail_points(center):
    """Eight vertices of the fixed male slide section (XY)."""
    #          +Y
    #       +---------+  y=1.15; head width 6.6
    #       |         |  y=0.75
    #        \       /
    #         |     |    y=-0.25; neck width 4.9
    #         +-----+    y=-1.5
    #          center    +X ->
    # The sketch is extruded from Z=2 to 16.75.
    return [(center+x, y) for x, y in (
        (-2.45,-1.5), (2.45,-1.5), (2.45,-0.25), (3.3,0.75),
        (3.3,1.15), (-3.3,1.15), (-3.3,0.75), (-2.45,-0.25),
    )]

"""Edge-coupler tube interface and source-specific rear reinforcement."""
from cbpf import *
from hub75_coupler_tube_interfaces import (
    FOOT_REAR_Y_MM, FOOT_START_Z_MM, FOOT_WIDTH_MM,
    add_dovetail_receivers, add_slide_rails, chamfer_rail_entries, cut_boxes,
)

# Two stations on the Medium Edge coupler, measured along local X:
#
#     -20 mm       0       +20 mm
#        |---------+---------|
#       slide               slide
#              center
EDGE_STATIONS_MM = (-20, 20)
EDGE_FOOT_FRONT_Y_MM = 3.1


# Exact retained R5 rear-support tangent points. The very short vertical
# shoulder at the outer edge is not a tangent fillet: keep the exact arcs.
OUTER_X_MM = 33.99584408607707
OUTER_TOP_Z_MM = 2.6
OUTER_ARC_Z_MM = 2.855
SHOULDER_TOP = (29.0232346092357, 7.3323576836617)
SHOULDER_BOTTOM = (28.372609476841365, 13.52264231633825)
OUTER_ARC_MID = (30.6501910543, 4.1392758726)
LOWER_ARC_MID = (26.7456530318, 16.7157241274)
INNER_ARC_END = (12.269872981077809, 15.5)
INNER_SLOPE_END = (12.15440292723989, 15.3)
NOTCH_END = (7.824275908317697, 12.8)
NOTCH_ARC_MID = (10.3242759083, 13.4698729811)
REAR_CUT_Z_MM = 17.10822346032927


def add_edge_slide_rails(body, *, base_depth_mm, reference_pattern):
    """Clear the feet, join the rails and reinforce the rear of the coupler."""
    body = _foot_clearances(body)
    body = add_slide_rails(body, EDGE_STATIONS_MM)
    body = _clear_entry(body)
    body = chamfer_rail_entries(body, EDGE_STATIONS_MM)
    return _rear_geometry(body, base_depth_mm=base_depth_mm,
                          reference_pattern=reference_pattern)


def add_edge_receivers(body, *, fit_mm, base_depth_mm, reference_pattern):
    """Reinforce the rear, then join and cut the female receivers."""
    body = _foot_clearances(body)
    body = _clear_entry(body)
    body = _rear_geometry(body, base_depth_mm=base_depth_mm,
                          reference_pattern=reference_pattern)
    return add_dovetail_receivers(body, EDGE_STATIONS_MM, fit_mm)


def _foot_clearances(body):
    return cut_boxes(body, EDGE_STATIONS_MM, FOOT_WIDTH_MM, FOOT_REAR_Y_MM,
                     EDGE_FOOT_FRONT_Y_MM, FOOT_START_Z_MM, 3)


def _clear_entry(body):
    return cut_boxes(body, EDGE_STATIONS_MM, 12.4, 5.4, 6.1, 3.55, 0.45)


def _rear_geometry(body, *, base_depth_mm, reference_pattern):
    """Join the rear support and its three separate reinforcing plates."""
    # XZ view, symmetric about X=0:
    #     outer plate   middle plate   outer plate
    #       /---.          __          .---\
    #      /     '--------'  '--------'     \
    #     +----------------------------------+
    # The rear support is one seamless outline (#227); the three
    # reinforcing plates are separate joins (#229).
    with Sketch("R5 rear support", plane=Plane.XZ, offset=3) as sketch:
        Path2D([
            Start(-25, 3.1),
            LineTo(25, 3.1),
            LineTo(OUTER_X_MM, OUTER_TOP_Z_MM),
            LineTo(OUTER_X_MM, OUTER_ARC_Z_MM),
            ArcTo(through=OUTER_ARC_MID, end=SHOULDER_TOP),
            LineTo(*SHOULDER_BOTTOM),
            ArcTo(through=LOWER_ARC_MID, end=(23.4, 18)),
            LineTo(16.6, 18),
            ArcTo(through=(14.1, 17.3301270189), end=INNER_ARC_END),
            LineTo(*INNER_SLOPE_END),
            ArcTo(through=NOTCH_ARC_MID, end=NOTCH_END),
            # Continue across the center and traverse the reflected side.
            LineTo(*_reflect_x(NOTCH_END)),
            ArcTo(through=_reflect_x(NOTCH_ARC_MID), end=_reflect_x(INNER_SLOPE_END)),
            LineTo(*_reflect_x(INNER_ARC_END)),
            ArcTo(through=(-14.1, 17.3301270189), end=(-16.6, 18)),
            LineTo(-23.4, 18),
            ArcTo(through=_reflect_x(LOWER_ARC_MID), end=_reflect_x(SHOULDER_BOTTOM)),
            LineTo(*_reflect_x(SHOULDER_TOP)),
            ArcTo(through=_reflect_x(OUTER_ARC_MID), end=(-OUTER_X_MM, OUTER_ARC_Z_MM)),
            LineTo(-OUTER_X_MM, OUTER_TOP_Z_MM),
            Close(),
        ])
    body = body + sketch.extrude(2.45, dir=Direction.NEGATIVE)

    with Sketch("Middle rear plate", plane=Plane.XZ, offset=0.65) as sketch:
        Path2D([
            Start(-13.75, 3.1),
            LineTo(13.75, 3.1),
            LineTo(13.75, REAR_CUT_Z_MM),
            ArcTo(through=(12.9209849584, 16.385978193), end=INNER_ARC_END),
            LineTo(*INNER_SLOPE_END),
            ArcTo(through=NOTCH_ARC_MID, end=NOTCH_END),
            LineTo(*_reflect_x(NOTCH_END)),
            ArcTo(through=_reflect_x(NOTCH_ARC_MID), end=_reflect_x(INNER_SLOPE_END)),
            LineTo(*_reflect_x(INNER_ARC_END)),
            ArcTo(through=(-12.9209849584, 16.385978193), end=(-13.75, REAR_CUT_Z_MM)),
            Close(),
        ])
    body = body + sketch.extrude(3.9, dir=Direction.NEGATIVE)

    # Use one right-hand section for both separate outer plates. The
    # independent contour mirror changes only the left-hand sketch.
    for left, name in ((True, "Left rear plate"), (False, "Right rear plate")):
        with Sketch(name, plane=Plane.XZ, offset=0.65) as sketch:
            wing = Path2D([
                Start(26.25, REAR_CUT_Z_MM),
                ArcTo(through=(27.7026041872, 15.5470762078), end=SHOULDER_BOTTOM),
                LineTo(*SHOULDER_TOP),
                ArcTo(through=OUTER_ARC_MID, end=(OUTER_X_MM, OUTER_ARC_Z_MM)),
                LineTo(OUTER_X_MM, OUTER_TOP_Z_MM),
                LineTo(26.25, 3.065956502017),
                Close(),
            ])
            if left:
                wing.mirror(Axis.Y)
        body = body + sketch.extrude(3.9, dir=Direction.NEGATIVE)

    if reference_pattern:
        depth = cadmath.min(0.4, base_depth_mm-0.2)+0.05
        for z, width in ((5, 2.2), (10, 4)):
            body = body - Box(width, depth, 0.8, anchor=Anchor.CENTER).move(
                y=-base_depth_mm-0.05+depth/2, z=z,
            )
    return body


def _reflect_x(point):
    """Reflect a fixed XZ boundary point about the centerline."""
    return -point[0], point[1]

"""Edge-coupler tube interface and source-specific rear reinforcement."""
from cbpf import Anchor, Box, Direction, Plane, Sketch, cadmath
from models.components.hub75_frame_coupler.cbpf.tube_interfaces import (
    FOOT_REAR_Y_MM, FOOT_START_Z_MM, FOOT_WIDTH_MM,
    add_dovetail_receivers, add_slide_rails, arc_segment, chamfer_rail_entries,
    closed_path, cut_boxes, line_segment,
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
    # Source #227/#229 use fixed mounting datums. Each of the three
    # disconnected #229 regions is joined directly to the existing body.
    with Sketch("R5 rear support", plane=Plane.XZ, offset=3) as sketch:
        _rear_support()
    body = body + sketch.extrude(2.45, dir=Direction.NEGATIVE)
    for name, profile in (
        ("Middle rear plate", _rear_middle),
        ("Left rear plate", lambda: _rear_wing(-1)),
        ("Right rear plate", lambda: _rear_wing(1)),
    ):
        with Sketch(name, plane=Plane.XZ, offset=0.65) as sketch:
            profile()
        body = body + sketch.extrude(3.9, dir=Direction.NEGATIVE)
    if reference_pattern:
        depth = cadmath.min(0.4, base_depth_mm-0.2)+0.05
        for z, width in ((5, 2.2), (10, 4)):
            body = body - Box(width, depth, 0.8, anchor=Anchor.CENTER).move(
                y=-base_depth_mm-0.05+depth/2, z=z,
            )
    return body


def _mirror_point(p, sign):
    return (sign*p[0], p[1])


def _symmetric_path(start, right):
    """Join the two symmetric boundary chains, without a sketch seam."""
    left_start = _mirror_point(start, -1)
    points = [start, *(end for end, _ in right)]
    left = [
        (_mirror_point(points[i], -1),
         None if through is None else _mirror_point(through, -1))
        for i, (_, through) in reversed(list(enumerate(right)))
    ]
    return closed_path(left_start, [
        line_segment(start), *right, line_segment(_mirror_point(points[-1], -1)), *left[:-1],
    ])


def _rear_support():
    """Return the symmetric R5 support outline in XZ."""
    return _symmetric_path((25, 3.1), [
        line_segment((OUTER_X_MM, OUTER_TOP_Z_MM)),
        line_segment((OUTER_X_MM, OUTER_ARC_Z_MM)),
        arc_segment(SHOULDER_TOP, OUTER_ARC_MID),
        line_segment(SHOULDER_BOTTOM),
        arc_segment((23.4, 18), LOWER_ARC_MID),
        line_segment((16.6, 18)),
        arc_segment(INNER_ARC_END, (14.1, 17.3301270189)),
        line_segment(INNER_SLOPE_END),
        arc_segment(NOTCH_END, NOTCH_ARC_MID),
    ])


def _rear_middle():
    """Return the central reinforcing plate outline in XZ."""
    return _symmetric_path((13.75, 3.1), [
        line_segment((13.75, REAR_CUT_Z_MM)),
        arc_segment(INNER_ARC_END, (12.9209849584, 16.385978193)),
        line_segment(INNER_SLOPE_END),
        arc_segment(NOTCH_END, NOTCH_ARC_MID),
    ])


def _rear_wing(sign):
    """Return a left or right outer reinforcing plate outline in XZ."""
    start = (26.25, REAR_CUT_Z_MM)
    segments = [
        arc_segment(SHOULDER_BOTTOM, (27.7026041872, 15.5470762078)),
        line_segment(SHOULDER_TOP),
        arc_segment((OUTER_X_MM, OUTER_ARC_Z_MM), OUTER_ARC_MID),
        line_segment((OUTER_X_MM, OUTER_TOP_Z_MM)),
        line_segment((26.25, 3.065956502017)),
    ]
    return closed_path(_mirror_point(start, sign), [
        (_mirror_point(end, sign),
         None if mid is None else _mirror_point(mid, sign))
        for end, mid in segments
    ])

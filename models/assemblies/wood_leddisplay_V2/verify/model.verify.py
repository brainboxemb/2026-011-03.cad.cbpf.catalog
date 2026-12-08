"""Source-independent design relationships for the five-panel V2 cabinet.

Historical SCPF design intent: scpf/model.py, assemblies/wood_frame.py,
parts/side_board.py and parts/rear_board.py. No imports from model geometry.
Full qualification reuses the already observed native edit states.
"""
from math import isclose, pi


REUSE_ASSEMBLY_EDITS = {
    "test_frame_thickness": ("frame_wood_thickness_mm", 13),
    "test_opening_width": ("opening_width_mm", 854),
    "test_lower_compartment_height": ("lower_compartment_height_mm", 75),
    "test_cabinet_depth": ("cabinet_depth_mm", 125),
    "test_side_panel_depth": ("side_panel_depth_mm", 122),
    "test_rear_board_thickness": ("panel_wood_thickness_mm", 10),
    "test_corner_radius": ("corner_radius_mm", 5),
}


def near(actual, expected, label, tolerance=0.0001):
    if not isclose(actual, expected, rel_tol=0, abs_tol=tolerance):
        raise AssertionError(f"{label}: {actual} != {expected}")


def lower_bays(state, *, width=844, thickness=12, height=70, depth=120):
    """Clear space, not divider centre spacing; 30/40/30 of usable width."""
    left, right = state.part("Left"), state.part("Right")
    a, b = state.part("DividerLeft"), state.part("DividerRight")
    shelf, bottom = state.part("Shelf"), state.part("Bottom")
    clear = width - 2 * thickness
    near(right.minimum[0] - left.maximum[0], width, "inside width")
    for actual, fraction in (
        (a.minimum[0] - left.maximum[0], 0.30),
        (b.minimum[0] - a.maximum[0], 0.40),
        (right.minimum[0] - b.maximum[0], 0.30),
    ):
        near(actual, fraction * clear, "clear bay width")
    near(bottom.maximum[2], thickness, "storage floor")
    near(shelf.minimum[2] - bottom.maximum[2], height, "clear storage height")
    near(shelf.minimum[0], left.maximum[0], "shelf fits left wall")
    near(shelf.maximum[0], right.minimum[0], "shelf fits right wall")
    for divider in (a, b):
        near(divider.minimum[2], bottom.maximum[2], "divider on floor")
        near(divider.maximum[2], shelf.minimum[2], "divider supports shelf")
        near(divider.size[0], thickness, "divider thickness")
        near(divider.size[1], depth - 10, "divider rear zone")
        near(divider.volume, thickness * height * (depth - 10), "divider volume", 0.05)
    near(shelf.size[2], thickness, "shelf thickness")
    near(shelf.size[1], depth - 10, "shelf rear zone")
    near(shelf.volume, width * thickness * (depth - 10), "shelf volume", 0.05)


def display_stack(state, *, thickness=12, height=70):
    opening_bottom = 2 * thickness + height
    opening_top = opening_bottom + 362
    near(state.part("Shelf").maximum[2], opening_bottom, "display opening floor")
    near(state.part("Roof").minimum[2], opening_top, "display opening ceiling")
    near(state.part("Roof").maximum[2], opening_top + thickness, "cabinet height")
    window = state.part("Window")
    near(window.minimum[2], opening_bottom + 1, "window lower clearance")
    near(window.maximum[2], opening_top - 1, "window upper clearance")
    for i in range(1, 6):
        panel = state.part(f"Panel-{i}")
        near(panel.origin[0], (i - 3) * 160, "panel pitch")
        near((panel.minimum[2] + panel.maximum[2]) / 2,
             opening_bottom + 181, "panel centered in opening")
    for corner in ("TopLeft", "TopRight"):
        for side in ("Front", "Rear"):
            near(state.part(f"{corner}-{side}").origin[2],
                 opening_top + thickness, "top bracket follows roof")


def side_volume(state, *, thickness=12, depth=120, height=444):
    # The fixed 30 x 202 slot is a 172 x 30 rectangle plus two R15 ends.
    slot_area = (202 - 30) * 30 + pi * 15**2
    for name in ("Left", "Right"):
        side = state.part(name)
        near(side.size[1], depth, f"{name} depth")
        near(side.size[2], height, f"{name} height")
        near(side.volume, thickness * (depth * height - slot_area),
             f"{name} slotted volume", 0.05)


def rear_volume(state, *, width=844, thickness=9, height=374, depth=120):
    # One open 50 x 202 recess with two internal rounded R20 corners.
    recess_area = 50 * 202 - 2 * 20**2 * (1 - pi / 4)
    rear = state.part("Rear")
    near(rear.minimum[1], depth - thickness, "rear board fits cabinet depth")
    near(rear.maximum[1], depth, "rear board flush with cabinet datum")
    near(rear.volume, thickness * (width * height - 2 * recess_area),
         "rear board with both recesses", 0.05)


def test_frame_thickness(model):
    state = model.edit("frame_wood_thickness_mm", 13)
    lower_bays(state, thickness=13)
    display_stack(state, thickness=13)
    side_volume(state, thickness=13, height=445)
    rear_volume(state, height=375)


def test_opening_width(model):
    state = model.edit("opening_width_mm", 854)
    lower_bays(state, width=854)
    rear_volume(state, width=854)


def test_lower_compartment_height(model):
    state = model.edit("lower_compartment_height_mm", 75)
    lower_bays(state, height=75)
    display_stack(state, height=75)
    side_volume(state, height=449)
    rear_volume(state)


def test_cabinet_depth(model):
    state = model.edit("cabinet_depth_mm", 125)
    lower_bays(state, depth=125)
    rear_volume(state, depth=125)
    side_volume(state)  # Side depth is a separate input, not cabinet depth.
    near(state.part("Roof").maximum[1], 121, "roof follows side depth")


def test_side_panel_depth(model):
    state = model.edit("side_panel_depth_mm", 122)
    lower_bays(state)
    rear_volume(state)
    side_volume(state, depth=122)
    near(state.part("Bottom").maximum[1], 122, "bottom follows side depth")
    near(state.part("Roof").maximum[1], 123, "rear roof overhang")


def test_rear_board_thickness(model):
    state = model.edit("panel_wood_thickness_mm", 10)
    rear_volume(state, thickness=10)
    lower_bays(state)


def test_corner_radius(model):
    state = model.edit("corner_radius_mm", 5)
    for name, depth in (("Bottom", 120), ("Roof", 131)):
        expected = 868 * 12 * depth - 2 * 5**2 * (1 - pi / 4) * depth
        near(state.part(name).volume, expected, f"{name} rounded corners", 0.05)

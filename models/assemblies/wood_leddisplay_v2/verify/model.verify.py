"""Source-independent design relationships for the five-panel V2 cabinet.

Historical SCPF design intent: scpf/model.py, assemblies/wood_frame.py,
parts/side_board.py and parts/rear_board.py. No imports from model geometry.
Full qualification reuses the already observed native edit states.
"""
from __future__ import annotations

from typing import TYPE_CHECKING
from math import isclose, pi

from cad_model_build.snapshot_batch import query

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


REUSE_ASSEMBLY_EDITS = {
    "test_frame_thickness": ("frame_wood_thickness_mm", 13),
    "test_opening_width": ("opening_width_mm", 854),
    "test_lower_compartment_height": ("lower_compartment_height_mm", 75),
    "test_cabinet_depth": ("cabinet_depth_mm", 125),
    "test_side_panel_depth": ("side_panel_depth_mm", 122),
    "test_rear_board_thickness": ("panel_wood_thickness_mm", 10),
    "test_corner_radius": ("corner_radius_mm", 5),
    "test_bracket_width": ("bracket_width_mm", 26),
    "test_opening_height": ("opening_height_mm", 366),
    "test_panel_recess": ("panel_recess_depth_mm", 27),
    "test_glazing_depth": ("glazing_wood_depth_mm", 13),
    "test_glazing_width": ("glazing_wood_width_mm", 13),
    "test_roof_front_overhang": ("roof_front_overhang_mm", 12),
    "test_roof_rear_overhang": ("roof_rear_overhang_mm", 2),
}


def test_frame_thickness(model: NativeModelProbe) -> None:
    """Verify frame thickness against independent cabinet geometry."""
    state = model.edit("frame_wood_thickness_mm", 13)
    lower_bays(state, thickness=13)
    display_stack(state, thickness=13)
    side_volume(state, thickness=13, height=445)
    rear_volume(state, height=375)


def test_opening_width(model: NativeModelProbe) -> None:
    """Verify opening width against independent cabinet geometry."""
    state = model.edit("opening_width_mm", 854)
    lower_bays(state, width=854)
    rear_volume(state, width=854)


def test_lower_compartment_height(model: NativeModelProbe) -> None:
    """Verify lower compartment height against independent cabinet geometry."""
    state = model.edit("lower_compartment_height_mm", 75)
    lower_bays(state, height=75)
    display_stack(state, height=75)
    side_volume(state, height=449)
    rear_volume(state)


def test_cabinet_depth(model: NativeModelProbe) -> None:
    """Verify cabinet depth against independent cabinet geometry."""
    state = model.edit("cabinet_depth_mm", 125)
    lower_bays(state, depth=125)
    rear_volume(state, depth=125)
    side_volume(state)  # Side depth is a separate input, not cabinet depth.
    near(state.part("Roof").maximum[1], 121, "roof follows side depth")


def test_side_panel_depth(model: NativeModelProbe) -> None:
    """Verify side panel depth against independent cabinet geometry."""
    state = model.edit("side_panel_depth_mm", 122)
    lower_bays(state)
    rear_volume(state)
    side_volume(state, depth=122)
    near(state.part("Bottom").maximum[1], 122, "bottom follows side depth")
    near(state.part("Roof").maximum[1], 123, "rear roof overhang")


def test_rear_board_thickness(model: NativeModelProbe) -> None:
    """Verify rear board thickness against independent cabinet geometry."""
    state = model.edit("panel_wood_thickness_mm", 10)
    rear_volume(state, thickness=10)
    lower_bays(state)


def test_corner_radius(model: NativeModelProbe) -> None:
    """Verify corner radius against independent cabinet geometry."""
    state = model.edit("corner_radius_mm", 5)
    for name, depth in (("Bottom", 120), ("Roof", 131)):
        expected = 868 * 12 * depth - 2 * 5**2 * (1 - pi / 4) * depth
        near(state.part(name).volume, expected, f"{name} rounded corners", 0.05)


def test_bracket_width(model: NativeModelProbe) -> None:
    """Verify bracket width against independent cabinet geometry."""
    state = model.edit("bracket_width_mm", 26)
    linked = set()
    for corner, x, z in (
        ("TopLeft", -434, 468), ("TopRight", 434, 468),
        ("BottomLeft", -434, 0), ("BottomRight", 434, 0),
    ):
        for side, y in (("Front", 13), ("Rear", 107)):
            bracket = state.part(f"{corner}-{side}")
            linked.add(bracket.component)
            near(bracket.size[1], 26, "bracket width")
            for actual, expected in zip(bracket.origin, (x, y, z), strict=True):
                near(actual, expected, "bracket seat follows width")
    if len(linked) != 1:
        raise AssertionError("Eight brackets must reuse one native definition")


def test_opening_height(model: NativeModelProbe) -> None:
    """Verify opening height against independent cabinet geometry."""
    state = model.edit("opening_height_mm", 366)
    lower_bays(state)
    display_stack(state, opening_height=366)
    side_volume(state, height=448)
    rear_volume(state, height=378)


def test_panel_recess(model: NativeModelProbe) -> None:
    """Verify panel recess against independent cabinet geometry."""
    state = model.edit("panel_recess_depth_mm", 27)
    for i in range(1, 6):
        panel = state.part(f"Panel-{i}")
        near(panel.minimum[1], 27, "panel front setback")
        near(panel.size[1], 14.5, "fixed panel depth")
        near(panel.origin[0], (i - 3) * 160, "panel pitch")
        near(panel.origin[1], 27, "LED front datum")
        frame = panel.placement["frame"]
        upright = i % 2 == 1
        expected_axes = {
            "x": (-1 if upright else 1, 0, 0),
            "y": (0, 0, 1 if upright else -1),
            "z": (0, 1, 0),
        }
        for axis, expected in expected_axes.items():
            for actual, direction in zip(frame[axis], expected, strict=True):
                near(actual, direction, f"panel {i} local {axis} direction", 1e-8)
        near(panel.origin[1] - state.part("Window").maximum[1], 11,
             "LED front clearance to window")
    near(state.part("Window").minimum[1], 12, "window stays fixed")
    display_stack(state)
    _check_assembly_review(state)


def _check_assembly_review(state):
    """Verify all 26 displayed bodies and restore the physical assembly."""
    backend = state.part("Window").backend
    groups = (
        (("GlassBottom", "GlassTop", "GlassLeft", "GlassRight"), (0, -960, 0)),
        (("Window",), (0, -640, 0)),
        (tuple(f"Panel-{i}" for i in range(1, 6)), (0, -320, 0)),
        (tuple(f"{corner}-{side}"
               for corner in ("TopLeft", "TopRight", "BottomRight", "BottomLeft")
               for side in ("Front", "Rear")), (0, 300, 0)),
    )
    stationary = {"Bottom", "Left", "Right", "Roof", "Rear",
                  "Shelf", "DividerLeft", "DividerRight"}
    offsets = {label: delta for labels, delta in groups for label in labels}
    assert set(state.parts) == stationary | set(offsets)
    assert len(state.parts) == 26

    # Resolve parent IDs from the independently verified physical paths,
    # not from the authored exploded-view intent.
    wanted = {}
    for labels, delta in groups:
        parent_index = -1 if labels == ("Window",) else -2
        identities = {state.part(label).placement["path"][parent_index]
                      for label in labels}
        (identity,) = identities
        wanted[identity] = delta
    assert len(wanted) == 4

    def physical_transforms():
        tree = query(backend, "component.list", {})
        return {row["id"]: row["transform"]
                for component in tree["components"]
                for row in component.get("occurrences", [])}

    def check_display(displacements):
        measured = {body.name: body for body in backend.measure()}
        assert len(measured) == 26
        assert set(measured) == {part.body["name"] for part in state.parts.values()}
        for label, part in state.parts.items():
            body = measured[part.body["name"]]
            delta = displacements.get(label, (0, 0, 0))
            assert body.closed
            near(body.volume_mm3, part.volume, label + " volume", 0.05)
            for actual, nominal, shift in zip(body.minimum, part.minimum, delta, strict=True):
                near(actual, nominal + shift, label + " minimum")
            for actual, nominal, shift in zip(body.maximum, part.maximum, delta, strict=True):
                near(actual, nominal + shift, label + " maximum")

    (view,) = query(backend, "explode.list", {})["views"]
    assert view["name"] == "Assembly review"
    assert len(view["moves"]) == 4
    assert {identity: tuple(delta) for identity, delta in view["moves"]} == wanted
    transforms = physical_transforms()
    bom = query(backend, "assembly.bom", {})
    try:
        query(backend, "explode.show", {"view": view["id"]})
        check_display(offsets)
        assert physical_transforms() == transforms
        assert query(backend, "assembly.bom", {}) == bom
    finally:
        query(backend, "explode.show", {"view": None})

    check_display({})
    assert physical_transforms() == transforms
    assert query(backend, "assembly.bom", {}) == bom
    interference = query(backend, "inspect.interference", {"budget_s": 120})
    assert interference["checked"] == 26
    assert not interference["unchecked"] and not interference["budget_exceeded"]
    assert not interference.get("truncated", False) and not interference["interferences"]
    state.part("Window").observations.append({
        "kind": "exploded_presentation", "view": view["name"],
        "moves": [{"labels": list(labels), "offset_mm": delta} for labels, delta in groups],
        "displayed_bodies": 26, "physical_transforms_unchanged": True,
        "bom_unchanged": True, "assembled_state_restored": True,
    })


def test_glazing_depth(model: NativeModelProbe) -> None:
    """Verify glazing depth against independent cabinet geometry."""
    state = model.edit("glazing_wood_depth_mm", 13)
    glazing(state, depth=13)


def test_glazing_width(model: NativeModelProbe) -> None:
    """Verify glazing width against independent cabinet geometry."""
    state = model.edit("glazing_wood_width_mm", 13)
    glazing(state, width=13)


def test_roof_front_overhang(model: NativeModelProbe) -> None:
    """Verify roof front overhang against independent cabinet geometry."""
    roof_overhang(model.edit("roof_front_overhang_mm", 12), front=12)


def test_roof_rear_overhang(model: NativeModelProbe) -> None:
    """Verify roof rear overhang against independent cabinet geometry."""
    roof_overhang(model.edit("roof_rear_overhang_mm", 2), rear=2)


def near(actual, expected, label, tolerance=0.0001):
    """Assert a numerical relationship with a useful diagnostic."""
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


def display_stack(state, *, thickness=12, height=70, opening_height=362):
    """Verify vertical datums and panel/window placement."""
    opening_bottom = 2 * thickness + height
    opening_top = opening_bottom + opening_height
    near(state.part("Shelf").maximum[2], opening_bottom, "display opening floor")
    near(state.part("Roof").minimum[2], opening_top, "display opening ceiling")
    near(state.part("Roof").maximum[2], opening_top + thickness, "cabinet height")
    window = state.part("Window")
    near(window.minimum[2], opening_bottom + (opening_height - 360) / 2, "window lower clearance")
    near(window.maximum[2], opening_top - (opening_height - 360) / 2, "window upper clearance")
    for i in range(1, 6):
        panel = state.part(f"Panel-{i}")
        near(panel.origin[0], (i - 3) * 160, "panel pitch")
        near((panel.minimum[2] + panel.maximum[2]) / 2,
             opening_bottom + opening_height / 2, "panel centered in opening")
    for corner in ("TopLeft", "TopRight"):
        for side in ("Front", "Rear"):
            near(state.part(f"{corner}-{side}").origin[2],
                 opening_top + thickness, "top bracket follows roof")


def side_volume(state, *, thickness=12, depth=120, height=444):
    """Compute side wall volumes after the fixed slots."""
    # The fixed 30 x 202 slot is a 172 x 30 rectangle plus two R15 ends.
    slot_area = (202 - 30) * 30 + pi * 15**2
    for name in ("Left", "Right"):
        side = state.part(name)
        near(side.size[1], depth, f"{name} depth")
        near(side.size[2], height, f"{name} height")
        near(side.volume, thickness * (depth * height - slot_area),
             f"{name} slotted volume", 0.05)


def rear_volume(state, *, width=844, thickness=9, height=374, depth=120):
    """Compute rear board volume after its two recesses."""
    # One open 50 x 202 recess with two internal rounded R20 corners.
    recess_area = 50 * 202 - 2 * 20**2 * (1 - pi / 4)
    rear = state.part("Rear")
    near(rear.minimum[1], depth - thickness, "rear board fits cabinet depth")
    near(rear.maximum[1], depth, "rear board flush with cabinet datum")
    near(rear.volume, thickness * (width * height - 2 * recess_area),
         "rear board with both recesses", 0.05)


def glazing(state, *, width=12, depth=12):
    """Verify mitred strips and the fixed window relationship."""
    # Four mitred strips: trapezoid area = width * (outer length - width).
    for name in ("GlassBottom", "GlassTop", "GlassLeft", "GlassRight"):
        strip = state.part(name)
        horizontal = name in ("GlassBottom", "GlassTop")
        length = 844 if horizontal else 362
        near(strip.size[0 if horizontal else 2], length, "retainer outer length")
        near(strip.size[2 if horizontal else 0], width, "retainer width")
        near(strip.minimum[1], 0, "retainer front datum")
        near(strip.maximum[1], depth, "retainer depth")
        near(strip.volume, width * (length - width) * depth,
             "mitred retainer volume", 0.05)
    window = state.part("Window")
    near(window.minimum[1], depth, "window against retainers")
    near(window.size[1], 4, "fixed window thickness")


def roof_overhang(state, *, front=10, rear=1):
    """Verify roof extent and independent rounded volume."""
    roof = state.part("Roof")
    near(roof.minimum[1], -front, "roof front edge")
    near(roof.maximum[1], 120 + rear, "roof rear edge")
    area = 868 * 12 - 2 * 4**2 * (1 - pi / 4)
    near(roof.volume, area * (120 + front + rear), "roof volume", 0.05)
    near(state.part("Bottom").maximum[1], 120, "bottom depth unchanged")
    near(state.part("Rear").maximum[1], 120, "rear datum unchanged")

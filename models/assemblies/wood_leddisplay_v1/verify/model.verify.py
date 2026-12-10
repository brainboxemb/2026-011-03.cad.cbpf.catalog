"""Independent design checks; inspect native edited geometry, not Forge IR."""
from __future__ import annotations

from typing import TYPE_CHECKING
from math import isclose, pi

from cad_model_build.snapshot_batch import query

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


# Full qualification observes these states in the retained 24-edit sequence.
# Focused development still opens an independent saved baseline per test.
REUSE_ASSEMBLY_EDITS = {
    "test_wood_thickness": ("frame_wood_thickness_mm", 13),
    "test_opening_width": ("opening_width_mm", 854),
    "test_panel_recess": ("panel_recess_depth_mm", 27),
    "test_cabinet_depth": ("cabinet_depth_mm", 105),
    "test_bracket_width": ("bracket_width_mm", 26),
    "test_corner_radius": ("corner_radius_mm", 5),
    "test_opening_height": ("opening_height_mm", 366),
    "test_rear_board_thickness": ("panel_wood_thickness_mm", 10),
    "test_roof_front_overhang": ("roof_front_overhang_mm", 12),
    "test_roof_rear_overhang": ("roof_rear_overhang_mm", 2),
    "test_glazing_depth": ("glazing_wood_depth_mm", 13),
    "test_glazing_width": ("glazing_wood_width_mm", 13),
}


def test_wood_thickness(model: NativeModelProbe) -> None:
    """Verify wood thickness against independent cabinet geometry."""
    state = model.edit("frame_wood_thickness_mm", 13)
    opening(state, 844, 13)
    near(state.part("Bottom").size[2], 13, "bottom thickness")
    near(state.part("Roof").size[2], 13, "roof thickness")
    near(state.part("Left").minimum[2], 13, "left sits on bottom")
    near(state.part("Right").minimum[2], 13, "right sits on bottom")
    near(state.part("Roof").maximum[2], 388, "overall height")
    for bracket in brackets(state):
        near(abs(bracket.origin[0]), 435, "bracket follows outside width")
        near(bracket.volume, 35136.38448349045, "bracket volume", 0.05)
    near(state.part("TopLeft-Front").origin[2], 388, "top bracket follows roof")
    # Shared component fixing seats follow material thickness; check two
    # oppositely oriented physical occurrences.
    holes = [{"axis": axis, "point_mm": point, "radius_mm": 2.7}
             for distance in (25, 43)
             for axis, point in (("z", [distance, 0, 0]),
                                 ("x", [0, 0, -distance]))]
    for name in ("TopLeft-Front", "BottomRight-Rear"):
        state.part(name).require_bores(holes)


def test_opening_width(model: NativeModelProbe) -> None:
    """Verify opening width against independent cabinet geometry."""
    state = model.edit("opening_width_mm", 854)
    opening(state, 854, 12)
    near(state.part("GlassTop").size[0], 854, "glazing strip follows opening")
    near(state.part("Window").size[0], 840, "window stock width unchanged")
    for bracket in brackets(state):
        near(abs(bracket.origin[0]), 439, "bracket follows outside width")


def test_panel_recess(model: NativeModelProbe) -> None:
    """Verify panel recess against independent cabinet geometry."""
    state = model.edit("panel_recess_depth_mm", 27)
    for index in range(1, 6):
        panel = state.part(f"Panel-{index}")
        near(panel.minimum[1], 27, "panel front recess")
        near(panel.size[1], 14.5, "panel thickness unchanged")
        near(panel.origin[0], (index - 3) * 160, "panel pitch")
        near(panel.origin[1], 27, "LED front datum")
        frame = panel.placement["frame"]
        upright = index % 2 == 1
        expected_axes = {
            "x": (-1 if upright else 1, 0, 0),
            "y": (0, 0, 1 if upright else -1),
            "z": (0, 1, 0),
        }
        for axis, expected in expected_axes.items():
            for actual, direction in zip(frame[axis], expected, strict=True):
                near(actual, direction, f"panel {index} local {axis} direction", 1e-8)
        near(panel.origin[1] - state.part("Window").maximum[1], 11,
             "LED front clearance to window")
    near(state.part("Window").minimum[1], 12, "window stays fixed")
    _check_assembly_review(state)


def _check_assembly_review(state):
    """Verify all 23 displayed bodies and restore the physical assembly."""
    backend = state.part("Window").backend
    groups = (
        (("GlassBottom", "GlassTop", "GlassLeft", "GlassRight"), (0, -960, 0)),
        (("Window",), (0, -640, 0)),
        (tuple(f"Panel-{i}" for i in range(1, 6)), (0, -320, 0)),
        (tuple(f"{corner}-{side}"
               for corner in ("TopLeft", "TopRight", "BottomRight", "BottomLeft")
               for side in ("Front", "Rear")), (0, 300, 0)),
    )
    stationary = {"Bottom", "Left", "Right", "Roof", "Rear"}
    offsets = {label: delta for labels, delta in groups for label in labels}
    assert set(state.parts) == stationary | set(offsets)
    assert len(state.parts) == 23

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
        assert len(measured) == 23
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
    assert interference["checked"] == 23
    assert not interference["unchecked"] and not interference["budget_exceeded"]
    assert not interference.get("truncated", False) and not interference["interferences"]
    state.part("Window").observations.append({
        "kind": "exploded_presentation", "view": view["name"],
        "moves": [{"labels": list(labels), "offset_mm": delta} for labels, delta in groups],
        "displayed_bodies": 23, "physical_transforms_unchanged": True,
        "bom_unchanged": True, "assembled_state_restored": True,
    })


def test_cabinet_depth(model: NativeModelProbe) -> None:
    """Verify cabinet depth against independent cabinet geometry."""
    state = model.edit("cabinet_depth_mm", 105)
    for name in ("Bottom", "Left", "Right"):
        near(state.part(name).size[1], 105, f"{name} depth")
    near(state.part("Rear").minimum[1], 105, "rear follows cabinet")
    near(state.part("Roof").maximum[1], 115, "roof overlaps back")
    for corner in ("TopLeft", "TopRight", "BottomRight", "BottomLeft"):
        near(state.part(f"{corner}-Rear").origin[1], 93, "rear bracket follows depth")


def test_bracket_width(model: NativeModelProbe) -> None:
    """Verify bracket width against independent cabinet geometry."""
    state = model.edit("bracket_width_mm", 26)
    linked = {b.component for b in brackets(state)}
    if len(linked) != 1:
        raise AssertionError("Eight brackets must reuse one native definition")
    for bracket in brackets(state):
        near(bracket.size[1], 26, "bracket width")
        near(bracket.volume, 38256.53174226175, "independent bracket volume", 0.05)
    near(state.part("TopLeft-Front").origin[1], 13, "front bracket datum")
    near(state.part("TopLeft-Rear").origin[1], 87, "rear bracket datum")


def test_corner_radius(model: NativeModelProbe) -> None:
    """Verify corner radius against independent cabinet geometry."""
    state = model.edit("corner_radius_mm", 5)
    for name, depth in (("Bottom", 100), ("Roof", 120)):
        expected = 868 * depth * 12 - 2 * depth * 5**2 * (1 - pi / 4)
        near(state.part(name).volume, expected, f"{name} rounded corners", 0.05)
    for bracket in brackets(state):
        near(bracket.volume, 35182.89299351899, "independent radius volume", 0.05)


def test_opening_height(model: NativeModelProbe) -> None:
    """Verify opening height against independent cabinet geometry."""
    state = model.edit("opening_height_mm", 366)
    lower, upper = 12, 12 + 366
    for name in ("Left", "Right"):
        wall = state.part(name)
        near(wall.minimum[2], lower, "side wall sits on bottom")
        near(wall.maximum[2], upper, "side wall reaches roof")
        near(wall.volume, 12 * 100 * 366, "side board volume", 0.05)
    near(state.part("Roof").minimum[2], upper, "roof on side walls")
    near(state.part("Roof").maximum[2], upper + 12, "cabinet height")
    near(state.part("Rear").maximum[2], upper, "rear reaches underside of roof")
    near(state.part("Rear").volume, 868 * 9 * upper, "rear board volume", 0.05)
    window = state.part("Window")
    near(window.size[2], 360, "window stock height")
    near(window.minimum[2] - lower, 3, "window bottom clearance")
    near(upper - window.maximum[2], 3, "window top clearance")
    for index in range(1, 6):
        panel = state.part(f"Panel-{index}")
        near(panel.origin[0], (index - 3) * 160, "panel pitch")
        near((panel.minimum[2] + panel.maximum[2]) / 2,
             (lower + upper) / 2, "panel center follows opening")
    for corner in ("TopLeft", "TopRight"):
        for side in ("Front", "Rear"):
            near(state.part(f"{corner}-{side}").origin[2], upper + 12,
                 "top bracket follows roof")
    glazing(state, height=366)


def test_rear_board_thickness(model: NativeModelProbe) -> None:
    """Verify rear board thickness against independent cabinet geometry."""
    state = model.edit("panel_wood_thickness_mm", 10)
    rear = state.part("Rear")
    near(rear.minimum[1], 100, "rear board starts behind frame")
    near(rear.maximum[1], 110, "rear stock grows outward")
    near(rear.volume, 868 * 374 * 10, "rear stock volume", 0.05)
    roof_geometry(state, rear_thickness=10)


def test_roof_front_overhang(model: NativeModelProbe) -> None:
    """Verify roof front overhang against independent cabinet geometry."""
    state = model.edit("roof_front_overhang_mm", 12)
    roof_geometry(state, front=12)
    near(state.part("Rear").maximum[1], 109, "rear board unchanged")


def test_roof_rear_overhang(model: NativeModelProbe) -> None:
    """Verify roof rear overhang against independent cabinet geometry."""
    state = model.edit("roof_rear_overhang_mm", 2)
    roof_geometry(state, rear_overhang=2)
    near(state.part("Rear").maximum[1], 109, "rear board unchanged")


def test_glazing_depth(model: NativeModelProbe) -> None:
    """Verify glazing depth against independent cabinet geometry."""
    glazing(model.edit("glazing_wood_depth_mm", 13), depth=13)


def test_glazing_width(model: NativeModelProbe) -> None:
    """Verify glazing width against independent cabinet geometry."""
    glazing(model.edit("glazing_wood_width_mm", 13), width=13)


def near(actual, expected, label, tolerance=0.0001):
    """Assert a numerical relationship with a useful diagnostic."""
    if not isclose(actual, expected, rel_tol=0, abs_tol=tolerance):
        raise AssertionError(f"{label}: {actual} != {expected}")


def brackets(state):
    """Return all eight physical bracket occurrences."""
    return [state.part(f"{corner}-{side}")
            for corner in ("TopLeft", "TopRight", "BottomRight", "BottomLeft")
            for side in ("Front", "Rear")]


def opening(state, width, thickness):
    """Check clear width and stock thickness relationships."""
    left, right = state.part("Left"), state.part("Right")
    near(right.minimum[0] - left.maximum[0], width, "clear opening")
    for wall in (left, right):
        near(wall.size[0], thickness, "side thickness")
    for name in ("Bottom", "Roof", "Rear"):
        near(state.part(name).size[0], width + 2 * thickness, f"{name} width")


def roof_geometry(state, *, rear_thickness=9, front=10, rear_overhang=1):
    """Derive roof geometry from cabinet and overhang dimensions."""
    roof = state.part("Roof")
    near(roof.minimum[1], -front, "roof front edge")
    near(roof.maximum[1], 100 + rear_thickness + rear_overhang, "roof rear edge")
    area = 868 * 12 - 2 * 4**2 * (1 - pi / 4)
    near(roof.volume, area * (100 + rear_thickness + front + rear_overhang),
         "rounded roof volume", 0.05)
    near(state.part("Bottom").maximum[1], 100, "cabinet datum unchanged")


def glazing(state, *, width=12, depth=12, height=362):
    """Verify mitred strips and the fixed window relationship."""
    # Independent mitred trapezoid area, per original GlassStrip.
    for name in ("GlassBottom", "GlassTop", "GlassLeft", "GlassRight"):
        strip = state.part(name)
        horizontal = name in ("GlassBottom", "GlassTop")
        length = 844 if horizontal else height
        near(strip.size[0 if horizontal else 2], length, "glazing outer length")
        near(strip.size[2 if horizontal else 0], width, "glazing strip width")
        near(strip.minimum[1], 0, "glazing front datum")
        near(strip.maximum[1], depth, "glazing depth")
        near(strip.volume, width * (length - width) * depth,
             "mitred glazing volume", 0.05)
    window = state.part("Window")
    near(window.minimum[1], depth, "window follows rear face of glazing")
    near(window.size[1], 4, "window stock thickness")
    for index in range(1, 6):
        near(state.part(f"Panel-{index}").minimum[1], 25, "panel setback unchanged")

"""V2 cabinet assembly presentation verification, shared by its representations."""
from math import isclose

from cad_model_build.snapshot_batch import query


def check_assembly_review(state, expected_bodies):
    """Check the cabinet-owned view on every actual body, then restore it."""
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
    assert set(state.placements) == stationary | set(offsets)
    assert len(state.placements) == 26

    # Resolve parent IDs from the independently verified physical paths,
    # not from the authored exploded-view intent.
    wanted = {}
    for labels, delta in groups:
        parent_index = -1 if labels == ("Window",) else -2
        identities = {state.bodies(label)[0].placement["path"][parent_index]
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
        assert len(measured) == expected_bodies
        assert set(measured) == {
            body.body["name"] for bodies in state.placements.values() for body in bodies
        }
        for label, bodies in state.placements.items():
            delta = displacements.get(label, (0, 0, 0))
            for part in bodies:
                body = measured[part.body["name"]]
                context = f"{label} / {body.name}"
                assert body.closed
                near(body.volume_mm3, part.volume, context + " volume", 0.05)
                for actual, nominal, shift in zip(body.minimum, part.minimum, delta, strict=True):
                    near(actual, nominal + shift, context + " minimum")
                for actual, nominal, shift in zip(body.maximum, part.maximum, delta, strict=True):
                    near(actual, nominal + shift, context + " maximum")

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
    assert interference["checked"] == expected_bodies
    assert not interference["unchecked"] and not interference["budget_exceeded"]
    assert not interference.get("truncated", False) and not interference["interferences"]
    state.part("Window").observations.append({
        "kind": "exploded_presentation", "view": view["name"],
        "moves": [{"labels": list(labels), "offset_mm": delta} for labels, delta in groups],
        "displayed_bodies": expected_bodies, "physical_transforms_unchanged": True,
        "bom_unchanged": True, "assembled_state_restored": True,
    })


def near(actual, expected, label, tolerance=0.0001):
    """Assert a numerical relationship with a useful diagnostic."""
    if not isclose(actual, expected, rel_tol=0, abs_tol=tolerance):
        raise AssertionError(f"{label}: {actual} != {expected}")

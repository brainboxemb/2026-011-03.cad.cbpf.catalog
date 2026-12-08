"""Independent design checks for the native sheet-metal bracket.

The retained production STEP defines the nominal solid. Paired edits prove
specific geometry and restore risks, including one edited thickness reopen
and the four-bend K-factor/allowance contract. See verification.md.
"""

from __future__ import annotations

from math import isclose, radians, tan
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.parameter_verification import verify_table
from cad_model_build.snapshot_batch import query, reset_document

MINIMUM = (-2.005, 0, -2.01)
MAXIMUM = (133.378113837, 60, 30)
REFERENCE_VOLUME_MM3 = 30855.259738561967


def test_blank_width(model: NativeModelProbe) -> None:
    """Check width extension and restore along X."""
    _check_extension(model, "width_mm", 120, 125, 0)


def test_blank_depth(model: NativeModelProbe) -> None:
    """Check depth extension and restore along Y."""
    _check_extension(model, "depth_mm", 60, 65, 1)


def test_long_flange_height(model: NativeModelProbe) -> None:
    """Check coupled long flange and adjacent corner intersection."""
    # Diagnostic hypothesis: the adjoining 60-degree flange is trimmed by
    # the long flange corner. A 5 mm vertical increase moves the intersection
    # horizontally by 5 / tan(60 degrees). Check this explicitly, not via a
    # looser tolerance or a replacement reference STEP.
    extended, restored = model.edit_sequence((
        ("long_flange_height_mm", 35), ("long_flange_height_mm", 30),
    ))
    expected = (MAXIMUM[0] + 5 / tan(radians(60)), MAXIMUM[1], 35)
    print(f"Native bracket long flange edit: min={extended.minimum}, "
          f"max={extended.maximum}, volume={extended.volume}; "
          f"restored max={restored.maximum}, volume={restored.volume}", flush=True)
    _check_bounds(extended, expected)
    assert extended.volume > REFERENCE_VOLUME_MM3
    _check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def test_hem_length(model: NativeModelProbe) -> None:
    """Check added hem material without moving the external envelope."""
    # An inward return grows in material, without moving the external bend
    # or the other flanges. It must restore the original envelope and mass.
    extended, restored = model.edit_sequence((
        ("hem_length_mm", 10), ("hem_length_mm", 8),
    ))
    print(f"Native bracket hem edit: min={extended.minimum}, "
          f"max={extended.maximum}, volume={extended.volume}", flush=True)
    _check_bounds(extended, MAXIMUM)
    # Entire 60 mm hem span, 2 mm material, 2 mm longer return.
    assert isclose(extended.volume, REFERENCE_VOLUME_MM3 + 60 * 2 * 2,
                   rel_tol=0, abs_tol=0.05)
    _check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def test_end_flange_height(model: NativeModelProbe) -> None:
    """Check independent end-flange height and restore."""
    # The third flange has its own native height, independent of the two
    # long flanges. A longer end flange must add material; the long-side
    # blank extent and the hem's outside bend remain fixed.
    extended, restored = model.edit_sequence((
        ("end_flange_height_mm", 22), ("end_flange_height_mm", 20),
    ))
    print(f"Native bracket end flange edit: min={extended.minimum}, "
          f"max={extended.maximum}, volume={extended.volume}", flush=True)
    for a, b in zip(extended.minimum, MINIMUM, strict=True):
        assert isclose(a, b, rel_tol=0, abs_tol=0.0001)
    assert isclose(extended.maximum[1], MAXIMUM[1], rel_tol=0, abs_tol=0.0001)
    assert extended.volume > REFERENCE_VOLUME_MM3
    _check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def test_thickness(model: NativeModelProbe) -> None:
    """Check thickness propagation and edited save/reopen."""
    # A change in sheet rule thickness must propagate through all existing
    # edge flange/hem references. Do not prescribe an unverified corner trim.
    states = model.edit_sequence((("thickness_mm", 2.5), ("thickness_mm", 2)))
    thicker = next(states)
    print(f"Native bracket thickness edit: min={thicker.minimum}, "
          f"max={thicker.maximum}, volume={thicker.volume}", flush=True)
    assert thicker.volume > REFERENCE_VOLUME_MM3
    assert thicker.minimum[2] < MINIMUM[2]
    # One representative edited persistence checkpoint exercises the complete
    # rule/edge-flange/hem chain without repeating any parameter transaction.
    _check_edited_reopen(model, thicker, {"thickness_mm": 2.5})
    restored = next(states)
    _check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def test_end_flange_angle(model: NativeModelProbe) -> None:
    """Check independent end-flange angle edit and restore."""
    _check_changed_flange(model, "end_flange_angle_deg", 60, 65)


def test_long_flange_angle(model: NativeModelProbe) -> None:
    """Check independent long-flange angle edit and restore."""
    _check_changed_flange(model, "long_flange_angle_deg", 90, 85)


def test_bend_radius(model: NativeModelProbe) -> None:
    """Check edited inner and outer bend cylinder radii."""
    states = model.edit_sequence((("bend_radius_mm", 2.5), ("bend_radius_mm", 2)))
    edited = next(states)
    # The inner and outer bend cylinders differ by the 2 mm material.
    faces = query(model.backend, "model.faces", {"body": edited.body["name"]})["faces"]
    radii = [face["cylinder"]["radius"] for face in faces if face.get("cylinder")]
    for wanted in (2.5, 4.5):
        assert any(isclose(r, wanted, rel_tol=0, abs_tol=0.0001) for r in radii), radii
    model.edits[-1]["checks"].append({"kind": "bend_radii", "observed": radii})
    restored = next(states)
    _check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def test_k_factor(model: NativeModelProbe) -> None:
    """Check native rule and four independent bend allowances."""
    states = model.edit_sequence((("k_factor", 0.45), ("k_factor", 0.44)))
    for wanted in (0.45, 0.44):
        body = next(states)
        rules = query(model.backend, "sheet.rules", {})["rules"]
        (rule,) = [row for row in rules if row["rule"]["name"] == "Steel 2mm"]
        print(f"Native bracket rule K={wanted}: {rule}", flush=True)
        assert isclose(rule["values"]["k_factor"], wanted, rel_tol=0, abs_tol=1e-8)
        model.edits[-1]["checks"].append({"kind": "sheet_rule_k_factor", "observed": rule})
        flat = query(model.backend, "sheet.flat_pattern", {
            "body": body.body["name"], "summary": True,
        })
        print(f"Native bracket flat pattern K={wanted}: {flat}", flush=True)
        assert flat["body"] == body.body["name"]
        assert len(flat["bends"]) == 4, flat
        assert isclose(flat["thickness"], 2, rel_tol=0, abs_tol=0.0001)
        assert isclose(flat["k_factor"], wanted, rel_tol=0, abs_tol=1e-8)
        # Native source: two 90-degree upward bends, one 60-degree
        # upward bend, and the inherited 0.01 mm-gap downward hem.
        for bend, (angle, radius, direction) in zip(
            flat["bends"], ((90, 2, "up"), (90, 2, "up"),
                            (60, 2, "up"), (180, 0.005, "down")), strict=True,
        ):
            assert isclose(bend["angle_deg"], angle, rel_tol=0, abs_tol=0.0001)
            assert isclose(bend["radius"], radius, rel_tol=0, abs_tol=0.0001)
            assert bend["direction"] == direction
            assert isclose(bend["allowance"], radians(angle) * (radius + wanted * 2),
                           rel_tol=0, abs_tol=0.0001), bend
        model.edits[-1]["checks"].append({"kind": "flat_pattern", "observed": flat})
    _check_bounds(body, MAXIMUM)
    assert isclose(body.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def _check_bounds(body: Body, maximum: tuple[float, ...] | list[float]) -> None:
    """Check independent minimum and requested maximum bounds."""
    for actual, expected in ((body.minimum, MINIMUM), (body.maximum, maximum)):
        assert all(isclose(a, b, rel_tol=0, abs_tol=0.0001)
                   for a, b in zip(actual, expected, strict=True)), (actual, expected)


def _check_extension(model: NativeModelProbe, name: str, original: float, increased: float, axis: int) -> None:
    """Check a straight blank extension and restoration on one axis."""
    extended, restored = model.edit_sequence(((name, increased), (name, original)))
    maximum = list(MAXIMUM)
    maximum[axis] += increased - original
    print(f"Native bracket edit {name}={increased}: min={extended.minimum}, max={extended.maximum}, volume={extended.volume}", flush=True)
    _check_bounds(extended, maximum)
    assert extended.volume > REFERENCE_VOLUME_MM3
    _check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)


def _check_edited_reopen(model: NativeModelProbe, body: Body, changes: dict[str, float]) -> None:
    """Save and reopen the representative edited state; retain native evidence."""
    expected = {name: dict(row) for name, row in model.contract["parameters"].items()}
    for name, value in changes.items():
        expected[name]["value"] = value
    with TemporaryDirectory(prefix="bracket-edit-", dir=model.saved.parent) as tmp:
        checkpoint = Path(tmp) / "edited.sc"
        model.engine.save(checkpoint)
        reset_document(model.engine, model.backend)
        query(model.backend, "doc.open", {"path": str(checkpoint.resolve())})
        table = {}
        for kind in ("user", "all"):
            response = query(model.backend, "parameters.list", {"filter": kind})
            assert not response["cycles"]
            table[kind] = {row["name"]: row for row in response["parameters"]}
        verify_table(table, expected, model.contract.get("forbidden_parameters", []))
        (reopened,) = model.engine.measure()
        assert reopened.closed
        assert isclose(reopened.volume_mm3, body.volume, rel_tol=0, abs_tol=0.05)
        for actual, wanted in ((reopened.minimum, body.minimum),
                               (reopened.maximum, body.maximum)):
            assert all(isclose(a, b, rel_tol=0, abs_tol=0.0001)
                       for a, b in zip(actual, wanted, strict=True))
        model.edits[-1]["checks"].append({
            "kind": "edited_reopen", "status": "passed",
            "parameters": changes, "volume_mm3": reopened.volume_mm3,
            "minimum": reopened.minimum, "maximum": reopened.maximum,
        })


def _check_changed_flange(model: NativeModelProbe, name: str, original: float, changed: float) -> None:
    """Require changed volume after angle edit and nominal restoration."""
    edited, restored = model.edit_sequence(((name, changed), (name, original)))
    print(f"Native bracket {name} edit: min={edited.minimum}, "
          f"max={edited.maximum}, volume={edited.volume}", flush=True)
    # A change in the flange angle must change the solid, not only the
    # parameter table. The original source fixes the restored envelope/mass.
    assert not isclose(edited.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)
    _check_bounds(restored, MAXIMUM)
    assert isclose(restored.volume, REFERENCE_VOLUME_MM3, rel_tol=0, abs_tol=0.05)

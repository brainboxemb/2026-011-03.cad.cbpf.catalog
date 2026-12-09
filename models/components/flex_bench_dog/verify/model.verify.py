"""Design envelope and retained independent complex-solid volumes."""

from __future__ import annotations

from dataclasses import asdict
from math import isclose, sqrt
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING

from cad_model_build.snapshot_batch import query, reset_document

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check independent dimension changes and restoration of Free geometry."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    reference = model.contract["bodies"][0]
    # Changed-state volumes from the independent rounded-root diagnostic calculation.
    cases = (
        ("hole_diameter_mm", 19.9, 11599.401975693065),
        ("interference_mm", 0.3, 11744.013882243376),
        ("rim_diameter_mm", 22.2, 11725.468668553345),
        ("slot_width_mm", 1.6, 11656.313594179162),
        ("slot_corner_radius_mm", 0.6, 11713.848440441576),
    )
    states = tuple(row for name, value, volume in cases for row in (
        (name, value, volume), (name, nominal[name], reference["volume_mm3"]),
    ))
    changes = tuple((name, value) for name, value, _ in states)
    values = nominal.copy()
    for (name, value, volume), body in zip(states, model.edit_sequence(changes), strict=True):
        values[name] = value
        radius = values["rim_diameter_mm"] / 2
        bounds = [-radius, -radius, reference["minimum"][2],
                  radius, radius, reference["maximum"][2]]
        assert all(isclose(a, b, abs_tol=body.tolerance, rel_tol=0)
                   for a, b in zip(body.minimum + body.maximum, bounds, strict=True))
        assert isclose(body.volume, volume, abs_tol=model.contract["tolerance_mm3"], rel_tol=0)


def test_installed_checkbox(model: NativeModelProbe) -> None:
    """Check the Installed rule, both states and the saved Installed model."""

    backend, engine = model.backend, model.engine
    reset_document(engine, backend)
    query(backend, "doc.open", {"path": str(model.saved.resolve())})
    table = query(backend, "config.table", {})
    assert table["active"] == "Normal" and table["matches"]
    assert [row["name"] for row in table["rows"]] == ["Normal"]
    (rule,) = table["rules"]
    assert rule["name"] == "Installed" and not rule["enabled"]
    assert rule["effect"]["parameter"] == "installed"

    reference = model.contract["bodies"][0]
    nominal_installed = model.contract["parameters"]["installed"]["value"]
    assert nominal_installed == 0
    # Installed volume comes from the independent rounded-root CadQuery reconstruction.
    volumes = {False: reference["volume_mm3"], True: 11658.39234078546}
    top = reference["maximum"][2]
    engraving_depth_mm = 0.6

    def check_state(enabled: bool) -> dict:
        """Check the selected representation and independent logo points."""
        table = query(backend, "config.table", {})
        assert table["active"] == "Normal" and table["matches"]
        assert table["rules"][0]["enabled"] is enabled
        parameters = query(backend, "parameters.list", {"filter": "user"})
        installed = next(p for p in parameters["parameters"] if p["name"] == "installed")
        assert installed["value"] == (1 if enabled else nominal_installed) and not installed.get("error")
        bodies = [asdict(b) for b in engine.measure()]
        assert len(bodies) == 1 and bodies[0]["closed"]
        body = bodies[0]
        assert isclose(body["volume_mm3"], volumes[enabled], abs_tol=model.contract["tolerance_mm3"], rel_tol=0)
        bounds = body["minimum"] + body["maximum"]
        assert all(isclose(a, b, abs_tol=model.contract["tolerance_mm"], rel_tol=0)
                   for a, b in zip(bounds, reference["minimum"] + reference["maximum"], strict=True))
        # The supplied logo has a top face and two side faces; all three
        # diamond centres stay on the original Z=20 surface. Centre and
        # downward spoke are recessed to Z=19.4.
        # Sample three island centres, all three spokes, the outer ring
        # and a point outside the artwork in one surface query.
        points = [(0, 2), (-sqrt(3), -1), (sqrt(3), -1),
                  (0, 0), (0, -2), (-sqrt(3), 1), (sqrt(3), 1),
                  (0, 4), (2 * sqrt(3), 0), (-2 * sqrt(3), 0), (5, 0)]
        heights = [top] * 3 + [top - engraving_depth_mm] * 7 + [top]
        hits = query(backend, "view.pick", {
            "rays": [{"origin": [x, y, top + 5], "dir": [0, 0, -1]} for x, y in points],
            "bodies": [body["name"]], "clouds": False,
        })
        assert hits["frame"] == "rays" and not hits.get("warnings"), hits
        assert len(hits["hits"]) == len(heights) and all(hits["hits"]), hits
        assert all(isclose(hit["point"][2], z, abs_tol=model.contract["tolerance_mm"], rel_tol=0)
                   for hit, z in zip(hits["hits"], heights, strict=True)), hits
        assert len({hit["face"] for hit in hits["hits"][:3]}) == 3, hits
        assert len({hit["face"] for hit in hits["hits"][3:-1]}) == 1, hits
        return {"configuration": table, "parameters": parameters, "geometry": bodies,
                "logo_picks": hits}

    check_state(False)
    for enabled in (True, False):
        query(backend, "config.rule", {"rule": {**rule, "enabled": enabled}})
        result = query(backend, "config.activate", {"row": "Normal"})
        assert result["errors"] == [] and result["matches"]
        state = check_state(enabled)
        # Reopen the edited Installed state once; Free is the existing baseline.
        if enabled:
            with TemporaryDirectory(dir=model.saved.parent) as temp:
                saved = Path(temp) / "installed.sc"
                engine.save(saved)
                reset_document(engine, backend)
                query(backend, "doc.open", {"path": str(saved.resolve())})
                state["reopened"] = check_state(True)
        model.edits.append({"configuration_drive": "Installed",
                            "enabled": enabled, "native_response": result,
                            **state})

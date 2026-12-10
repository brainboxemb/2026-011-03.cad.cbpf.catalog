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
    # Changed-state volumes from the independent regular-logo calculation.
    cases = (
        ("hole_diameter_mm", 19.9, 11595.461849569434),
        ("interference_mm", 0.3, 11740.047820955848),
        ("rim_diameter_mm", 22.2, 11721.507031003151),
        ("slot_width_mm", 1.6, 11652.374848217261),
        ("slot_corner_radius_mm", 0.6, 11709.896013692185),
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
    # Installed volume comes from the independent CadQuery reconstruction.
    volumes = {False: reference["volume_mm3"], True: 11654.439532946024}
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

def test_height_sequence(model: NativeModelProbe) -> None:
    """Check independent heights, combined edits, fit configuration and persistence."""
    nominal = model.contract["bodies"][0]["volume_mm3"]
    # Independent CadQuery reconstruction (reference/reference_calculation.py).
    cases = (
        (("above_worktop_mm", 25), 25, 20, 13282.203137416764),
        (("above_worktop_mm", 20), 20, 20, nominal),
        (("insertion_length_mm", 15), 20, 15, 10415.975172082803),
        (("above_worktop_mm", 25), 25, 15, 11986.771498877701),
        ({"above_worktop_mm": 20, "insertion_length_mm": 20}, 20, 20, nominal),
    )
    states = model.edit_sequence(tuple(change for change, *_ in cases))
    for (_, above, insertion, volume), state in zip(cases, states, strict=True):
        report = check_height_geometry(model, state.body, above, insertion, volume)
        model.edits[-1]["checks"].append(report)
        if (above, insertion) == (25, 15):
            check_combined_height_reopen(model, volume)


def check_combined_height_reopen(model: NativeModelProbe, free_volume: float) -> None:
    """Reopen changed dimensions, toggle Installed, then restore Free."""
    backend, engine = model.backend, model.engine
    evidence = model.edits[-1]["checks"]
    with TemporaryDirectory(dir=model.saved.parent) as temp:
        path = Path(temp) / "changed-heights.sc"
        engine.save(path)
        reset_document(engine, backend)
        query(backend, "doc.open", {"path": str(path.resolve())})
        table = query(backend, "config.table", {})
        (rule,) = table["rules"]
        assert table["active"] == "Normal" and table["matches"]
        assert rule["name"] == "Installed" and not rule["enabled"]
        evidence.append({**measure_combined_height(model, free_volume, False),
                         "kind": "edited_reopen"})
        for enabled, volume in ((True, 11943.981054346315), (False, free_volume)):
            query(backend, "config.rule", {"rule": {**rule, "enabled": enabled}})
            result = query(backend, "config.activate", {"row": "Normal"})
            assert result["errors"] == [] and result["matches"]
            state = measure_combined_height(model, volume, enabled)
            evidence.append({**state, "kind": "height_configuration",
                             "native_response": result})


def measure_combined_height(model: NativeModelProbe, volume: float, installed: bool) -> dict:
    """Check the actual saved/activated combined-height document."""
    table = query(model.backend, "config.table", {})
    assert table["active"] == "Normal" and table["matches"]
    assert table["rules"][0]["enabled"] is installed
    parameters = query(model.backend, "parameters.list", {"filter": "user"})
    values = {row["name"]: row for row in parameters["parameters"]}
    expected = {name: row["value"] for name, row in model.contract["parameters"].items()}
    expected.update(above_worktop_mm=25, insertion_length_mm=15, installed=int(installed))
    assert set(values) == set(expected)
    assert all(not values[name].get("error") and isclose(values[name]["value"], value,
               rel_tol=0, abs_tol=1e-8) for name, value in expected.items())
    (body,) = model.engine.measure()
    return {**check_height_geometry(model, asdict(body), 25, 15, volume, installed),
            "configuration": table, "parameters": parameters}


def check_height_geometry(model: NativeModelProbe, body: dict, above: float,
                          insertion: float, volume: float, installed: bool = False) -> dict:
    """Verify the physical datum, end bevels, flat slot root and engraving height."""
    tolerance = model.contract["tolerance_mm"]
    assert body["closed"]
    assert isclose(body["volume_mm3"], volume, rel_tol=0,
                   abs_tol=model.contract["tolerance_mm3"])
    bounds = body["minimum"] + body["maximum"]
    assert all(isclose(a, b, rel_tol=0, abs_tol=tolerance)
               for a, b in zip(bounds, (-11, -11, -insertion, 11, 11, above), strict=True))
    # Independent nominal radii: head r=10, collar r=11, Free stem r=10.1
    # at its lower end. Chamfer setbacks are measured along adjacent faces.
    interference_radius = 0 if installed else 0.1
    slope = interference_radius / insertion
    bevel_radius = (10 + interference_radius - 1
                    + 0.5 * (sqrt(1 + slope * slope) - slope))
    diagonal = bevel_radius / sqrt(2)
    rays = [
        # Slot roof and a material leg, viewed from below.
        ((0, 0, -insertion - 5), (0, 0, 1), (0, 0, -4)),
        ((3, 3, -insertion - 5), (0, 0, 1), (3, 3, -insertion)),
        # Fixed collar seat and outside wall, viewed along -X.
        ((20, 0, 0.5), (-1, 0, 0), (10.5, 0, 0.5)),
        ((20, 0, 1.25), (-1, 0, 0), (11, 0, 1.25)),
        # Top and bottom bevels.
        ((20, 0, above - 0.3), (-1, 0, 0), (9.7, 0, above - 0.3)),
        ((20, 20, -insertion + 0.5), (-1 / sqrt(2), -1 / sqrt(2), 0),
         (diagonal, diagonal, -insertion + 0.5)),
        # One uncut island, the engraved centre and the exterior top.
        ((0, 2, above + 5), (0, 0, -1), (0, 2, above)),
        ((0, 0, above + 5), (0, 0, -1), (0, 0, above - 0.6)),
        ((5, 0, above + 5), (0, 0, -1), (5, 0, above)),
    ]
    hits = query(model.backend, "view.pick", {
        "rays": [{"origin": list(origin), "dir": list(direction)}
                 for origin, direction, _ in rays],
        "bodies": [body["name"]], "clouds": False,
    })
    assert hits["frame"] == "rays" and not hits.get("warnings"), hits
    assert len(hits["hits"]) == len(rays) and all(hits["hits"]), hits
    for hit, (_, _, expected) in zip(hits["hits"], rays, strict=True):
        assert all(isclose(a, b, rel_tol=0, abs_tol=tolerance)
                   for a, b in zip(hit["point"], expected, strict=True)), (hit, expected)
    return {"kind": "height_geometry", "above_worktop_mm": above,
            "insertion_length_mm": insertion, "installed": installed,
            "expected_volume_mm3": volume, "geometry": body,
            "expected_points_mm": [point for _, _, point in rays],
            "surface_picks": hits}

"""Design envelope and retained independent complex-solid volumes."""
from math import isclose

def test_parameter_sequence(model):
    changes = (("hole_diameter_mm", 19.9),
               ("hole_diameter_mm", 20),
               ("interference_mm", 0.3),
               ("interference_mm", 0.2),
               ("rim_diameter_mm", 22.2),
               ("rim_diameter_mm", 22),
               ("slot_width_mm", 1.6),
               ("slot_width_mm", 1.5),
               ("slot_corner_radius_mm", 0.6),
               ("slot_corner_radius_mm", 0.5),)
    volumes = [11595.461849569434,11711.40681062187,11740.047820955848,11711.40681062187,11721.507031003151,11711.40681062187,11652.374848217261,11711.40681062187,11709.896013692185,11711.40681062187]
    p = {"hole_diameter_mm":20,"interference_mm":0.2,"rim_diameter_mm":22,"slot_width_mm":1.5,"slot_corner_radius_mm":0.5}
    for change, volume, body in zip(changes, volumes, model.edit_sequence(changes), strict=True):
        p.update(change if isinstance(change, dict) else (change,))
        r = p["rim_diameter_mm"]/2
        bounds = [-r,-r,-20,r,r,20]
        assert all(isclose(a, b, abs_tol=0.0001, rel_tol=0)
                   for a, b in zip(body.minimum + body.maximum, bounds, strict=True))
        assert isclose(body.volume, volume, abs_tol=0.05, rel_tol=0)


def test_installed_checkbox(model):
    """Check the actual native drive, both states and saved restoration."""
    from dataclasses import asdict
    from tempfile import TemporaryDirectory
    from pathlib import Path
    from cad_model_build.snapshot_batch import query, reset_document

    backend, engine = model.backend, model.engine
    reset_document(engine, backend)
    query(backend, "doc.open", {"path": str(model.saved.resolve())})
    table = query(backend, "config.table", {})
    assert table["active"] == "Normal" and table["matches"]
    assert [row["name"] for row in table["rows"]] == ["Normal"]
    (rule,) = table["rules"]
    assert rule["name"] == "Installed" and not rule["enabled"]
    assert rule["effect"]["parameter"] == "installed"

    # Independent CadQuery 2.8.0 oracle, not the native candidate.
    volumes = {False: 11711.40681062187, True: 11654.439532946024}

    def check_state(enabled):
        table = query(backend, "config.table", {})
        assert table["active"] == "Normal" and table["matches"]
        assert table["rules"][0]["enabled"] is enabled
        parameters = query(backend, "parameters.list", {"filter": "user"})
        installed = next(p for p in parameters["parameters"] if p["name"] == "installed")
        assert installed["value"] == int(enabled) and not installed.get("error")
        bodies = [asdict(b) for b in engine.measure()]
        assert len(bodies) == 1 and bodies[0]["closed"]
        body = bodies[0]
        assert isclose(body["volume_mm3"], volumes[enabled], abs_tol=0.05, rel_tol=0)
        bounds = body["minimum"] + body["maximum"]
        assert all(isclose(a, b, abs_tol=0.0001, rel_tol=0)
                   for a, b in zip(bounds, [-11, -11, -20, 11, 11, 20], strict=True))
        # The supplied logo has a top face and two side faces; all three
        # diamond centres stay on the original Z=20 surface. Centre and
        # downward spoke are recessed to Z=19.4.
        points = [(0, 2), (-1.7320508075688772, -1), (1.7320508075688772, -1),
                  (0, 0), (0, -2)]
        hits = query(backend, "view.pick", {
            "rays": [{"origin": [x, y, 25], "dir": [0, 0, -1]} for x, y in points],
            "bodies": [body["name"]], "clouds": False,
        })
        assert len(hits["hits"]) == 5 and all(hits["hits"]), hits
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

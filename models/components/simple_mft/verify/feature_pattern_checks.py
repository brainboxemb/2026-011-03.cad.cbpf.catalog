"""Independent lead-in bore checks at every edited worktop state."""
from dataclasses import asdict
from math import isclose, pi, sqrt
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

from cad_model_build.model_probe import single_body
from cad_model_build.snapshot_batch import query, reset_document

# Reuse the independent original wall layout, never the candidate source.
walls = run_path(str(Path(__file__).with_name("model.verify.py")))["walls"]
NOMINAL = {
    "width_mm": 805, "depth_mm": 555, "thickness_mm": 18,
    "hole_diameter_mm": 20, "corner_chamfer_mm": 20,
    "hole_pitch_mm": 76, "hole_chamfer_mm": 0.5,
}
CHANGES = (
    ("width_mm", 815), ("depth_mm", 565), ("thickness_mm", 19),
    ("hole_diameter_mm", 19.5), ("corner_chamfer_mm", 21),
    ("hole_pitch_mm", 75), ("hole_chamfer_mm", 0.7),
)


def test_feature_pattern_edits(model):
    """Check nominal, all established dimension edits, bevel edit and reopen."""
    reset_document(model.engine, model.backend)
    query(model.backend, "doc.open", {"path": str(model.saved.resolve())})
    values = dict(NOMINAL)
    check_board(current_body(model), values)
    for (name, value), body in zip(CHANGES, model.edit_sequence(CHANGES), strict=True):
        values[name] = value
        check_board(body, values)
    with TemporaryDirectory(prefix="mft-pattern-edit-", dir=model.saved.parent) as tmp:
        path = Path(tmp) / "edited.sc"
        model.engine.save(path)
        reset_document(model.engine, model.backend)
        query(model.backend, "doc.open", {"path": str(path.resolve())})
        reopened = current_body(model)
        check_board(reopened, values)
        model.edits[-1]["checks"].append({
            "kind": "edited_reopen", "geometry": reopened.body,
            "checks": reopened.observations,
        })
    # Independent pitch edit from the nominal saved model.
    check_board(model.edit("hole_pitch_mm", 75), {**NOMINAL, "hole_pitch_mm": 75})


def current_body(model):
    return single_body([asdict(body) for body in model.engine.measure()],
                       model.backend, model.contract["tolerance_mm"])


def check_board(body, values):
    """Verify exact stations, open axes, cones, unchanged slots and material."""
    w, d, h = (values[key] for key in ("width_mm", "depth_mm", "thickness_mm"))
    p, diameter, c = (values[key] for key in
                      ("hole_pitch_mm", "hole_diameter_mm", "hole_chamfer_mm"))
    r = diameter / 2
    corner = values["corner_chamfer_mm"]
    for actual, expected in ((body.minimum, (-w / 2, -d / 2, 0)),
                             (body.maximum, (w / 2, d / 2, h))):
        assert all(isclose(a, e, rel_tol=0, abs_tol=0.0001)
                   for a, e in zip(actual, expected, strict=True))
    area = w * d - 2 * corner**2 - 8 * (80 * 24 + pi * 12**2)
    volume = area * h - 51 * (pi * r**2 * h + pi * c**2 * (r + c / 3))
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=0.05)
    expected_walls = walls(p, diameter, h)
    for wall in expected_walls:
        if wall.get("through"):
            wall["axial_interval_mm"] = [0, h - c]
    body.require_cylindrical_walls(expected_walls)
    body.require_presentation({"material": "MDF", "density_g_cm3": 0.70,
                               "color": "#C8A46A"})
    faces = query(body.backend, "model.faces", {"body": body.body["name"]})["faces"]
    cylinders = [face for face in faces if face.get("cylinder")]
    assert len(cylinders) == 67
    centers = {(round(i * p, 6), round(j * p, 6))
               for i in range(-4, 5) for j in range(-3, 4)
               if not 1 <= abs(i) == abs(j) <= 3}
    cones = [face for face in faces if face.get("cone")]
    assert len(cones) == len(centers) == 51
    assert {tuple(round(v, 6) for v in face["cone"]["apex"][:2])
            for face in cones} == centers
    for face in cones:
        cone = face["cone"]
        assert isclose(cone["apex"][2], h - r - c, rel_tol=0, abs_tol=0.0001)
        assert all(isclose(abs(a), b, rel_tol=0, abs_tol=0.0001)
                   for a, b in zip(cone["axis"], (0, 0, 1), strict=True))
        assert isclose(cone["half_angle_deg"], 45, rel_tol=0, abs_tol=0.0001)
        assert isclose(face["area"], pi * (2 * r + c) * c * sqrt(2),
                       rel_tol=1e-7, abs_tol=0.01)
    body.observations.append({
        "kind": "trial_lead_in", "bore_count": len(centers),
        "cone_count": len(cones), "slot_caps": len(cylinders) - len(centers),
        "expected_volume_mm3": volume, "volume_mm3": body.volume,
    })

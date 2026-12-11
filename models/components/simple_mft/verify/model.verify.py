"""Verify the lead-in bores, saved edits and immutable historical reference."""
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.model_probe import single_body
from cad_model_build.reference_verification import reference_bytes
from cad_model_build.snapshot_batch import query, reset_document
from models.components.simple_mft.verify.worktop_geometry import (
    NOMINAL, check_board, historical_reference, verify_worktop_pair,
)

CHANGES = (
    ("width_mm", 815), ("depth_mm", 565), ("thickness_mm", 19),
    ("hole_diameter_mm", 19.5), ("corner_chamfer_mm", 21),
    ("hole_pitch_mm", 75), ("hole_chamfer_mm", 0.7),
)


def test_parameter_sequence(model):
    """Prove the established six edits, bevel edit and saved edited reopen."""
    reset_document(model.engine, model.backend)
    query(model.backend, "doc.open", {"path": str(model.saved.resolve())})
    values = dict(NOMINAL)
    check_worktop(current_body(model), values)
    for (name, value), body in zip(CHANGES, model.edit_sequence(CHANGES), strict=True):
        values[name] = value
        check_worktop(body, values)
    with TemporaryDirectory(prefix="mft-edit-", dir=model.saved.parent) as tmp:
        path = Path(tmp) / "edited.sc"
        model.engine.save(path)
        reset_document(model.engine, model.backend)
        query(model.backend, "doc.open", {"path": str(path.resolve())})
        reopened = current_body(model)
        check_worktop(reopened, values)
        model.edits[-1]["checks"].append({
            "kind": "edited_reopen", "geometry": reopened.body,
            "checks": reopened.observations,
        })


def test_independent_pitch(model):
    """Prove pitch independently, then check the exact historical geometry delta."""
    check_worktop(model.edit("hole_pitch_mm", 75), {**NOMINAL, "hole_pitch_mm": 75})
    reset_document(model.engine, model.backend)
    query(model.backend, "doc.open", {"path": str(model.saved.resolve())})
    (candidate,) = model.engine.measure()
    source = Path(__file__).resolve().parents[1] / "cbpf" / "model.py"
    data = reference_bytes(source, historical_reference())
    with TemporaryDirectory(prefix="mft-reference-", dir=model.saved.parent) as tmp:
        path = Path(tmp) / "production-reference.step"
        path.write_bytes(data)
        imported = query(model.backend, "file.insert_step", {
            "path": str(path.resolve()), "name": "OriginalMFT", "link": False,
        })
        assert imported["content_sha256"] == sha256(data).hexdigest()
        bodies = model.engine.measure()
        assert len(bodies) == 2
        (reference,) = [b for b in bodies if b.name != candidate.name]
        model.edits[-1]["checks"].append(
            verify_worktop_pair(model.backend, candidate, reference)
        )


def current_body(model):
    return single_body([asdict(body) for body in model.engine.measure()],
                       model.backend, model.contract["tolerance_mm"])


def check_worktop(body, values):
    """Verify geometry and the standalone one-body material inventory."""
    check_board(body, values)
    body.require_presentation({"material": "MDF", "density_g_cm3": 0.70,
                               "color": "#C8A46A"})

"""Both Free clamp interfaces share the same bore and envelope."""

from __future__ import annotations

from math import isclose, sqrt

from cad_model_build.snapshot_batch import query

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def verify_clamp(model: NativeModelProbe, volumes: list[float]) -> None:
    """Verify the four edit states against independent interface volumes."""
    changes = ({"clamp_interference_mm": 0.3}, {"clamp_interference_mm": 0.5},
               {"tube_d_mm": 11, "clamp_interference_mm": 0.4}, {"tube_d_mm": 10})
    p = {"tube_d_mm": 10, "clamp_interference_mm": 0.4}
    for change, volume, body in zip(changes, volumes, model.edit_sequence(changes), strict=True):
        p.update(change)
        r = (p["tube_d_mm"] - p["clamp_interference_mm"])/2
        bounds = [-r-4.05,-8,-6,(r+1)/sqrt(2)+1,8,6]
        # Temporary rejected-candidate diagnostic: inspect actual sketch and body.
        observed = query(model.backend, "sketch.inspect", {"sketch": "Open clamp ring"})
        print(f"RING SKETCH {change}: {observed}", flush=True)
        faces = query(model.backend, "model.faces", {"body": body.body["name"]})["faces"]
        print(f"RING CYLINDERS {change}: {[f for f in faces if f.get('cylinder')]}", flush=True)
        assert all(isclose(a, b, abs_tol=0.0001, rel_tol=0)
                   for a, b in zip(body.minimum + body.maximum, bounds, strict=True)), (
            f"Edit {change}: bounds {body.minimum + body.maximum}, expected {bounds}; "
            f"volume {body.volume}, expected {volume}"
        )
        assert isclose(body.volume, volume, abs_tol=0.05, rel_tol=0), (
            f"Edit {change}: volume {body.volume}, expected {volume}"
        )
        body.require_cylindrical_walls([{"axis": "z", "center_mm": [0,0], "radius_mm": r,
                                        "axial_interval_mm": [-6,6], "sweep_deg": 270,
                                        "through": True}])

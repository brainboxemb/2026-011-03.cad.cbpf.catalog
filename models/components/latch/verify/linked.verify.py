"""Linked real Latch: shared nested definition and independent sheet histories."""
from math import isclose

from cad_model_build.snapshot_batch import query


def test_linked_latch_sheet_ownership(model):
    # The normal assembly and saved-model contract verifies 16 independently
    # expected bodies and six physical group placements, material and contact.
    # This additional check is specific to the reusable purchased assembly:
    # one nested Latch definition, two instances, exactly three child groups.
    nodes = query(model.backend, "component.list", {})["components"]
    (latch,) = [node for node in nodes if node["name"] == "Latch"]
    assert len(latch["occurrences"]) == 2
    assert len(latch["children"]) == 3 and not latch["bodies"]
    groups = {node["name"]: node for node in nodes
              if node["name"] in ("_LatchBase", "_LatchHandle", "_LatchBail")}
    assert {name: len(node["bodies"]) for name, node in groups.items()} == {
        "_LatchBase": 3, "_LatchHandle": 2, "_LatchBail": 3,
    }

    # Select one occurrence by independent world pose and reference volumes.
    # All four native sheet histories, including the rotated spring, must
    # survive grouping and save/reopen with their distinct sheet rules.
    first = [body for body in model.engine.measure() if body.maximum[0] < 50]
    assert len(first) == 8
    for volume, rule, thickness, bends, rolls in (
        (1812.6928811929433, "Mounting foot 2 mm", 2, 4, 0),
        (2511.06368709236, "Operating handle 1.6 mm", 1.6, 2, 0),
        (1315.194288265069, "Pull bail 2 mm", 2, 6, 0),
        (197.9925805646614, "Locking spring 0.7 mm", 0.7, 0, 2),
    ):
        (body,) = [body for body in first
                   if isclose(body.volume_mm3, volume, rel_tol=0, abs_tol=0.05)]
        flat = query(model.backend, "sheet.flat_pattern", {
            "body": body.name, "summary": True,
        })
        assert flat["rule"] == rule
        assert isclose(flat["thickness"], thickness, rel_tol=0, abs_tol=1e-7)
        assert len(flat["bends"]) == bends
        assert flat.get("rolls", 0) == rolls

"""Independent corrected-radius oracle for the original coupler design.

Evaluate retained SolidCraft source coordinates and original operations,
not CBPF candidate measurements. Correct only the inner-radius bound
(the adjacent outer radius and 0.25 mm straight span must fit). The
original v1.2 OpenSCAD PLUS profile omitted the adjacent outer radius.
The nominal Medium replay must agree with the retained contract.

This is a one-time design qualification helper; it does not enter the
model import roots or ordinary catalog build.
"""
import hashlib
import json
import runpy
from dataclasses import asdict
from pathlib import Path
from math import isclose

from cad_model_build.snapshot_batch import query, reset_document

VERIFY = Path(__file__).resolve().parent
SOURCE = VERIFY.parent / "reference/hub75-screen-2panel-couplers.json"
SOURCE_BLOB = "a33efc1531e6e14116bd667f584ff9bb5659c0a7"
STATES = ((80, 4, 3, 6), (60, 2, 2, 4), (100, 6, 4, 10))
INPUTS = ("mid_size", "mid_wall", "mid_base", "mid_guide")
EDIT_KEYS = ("size_mm", "wall_mm", "base_depth_mm", "guide_depth_mm")
STRAIGHT_MM = 0.25


def _source():
    raw = SOURCE.read_bytes()
    blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    if blob != SOURCE_BLOB:
        raise RuntimeError(f"Unexpected retained source: {blob}")
    return json.loads(raw)


def _corrected_radius(model, member):
    """Bound the physical source radii independently with ordinary arithmetic."""
    n = model.name
    half = n("mid_size") / 2
    if member == "center":
        spans = (half - n("mid_x"), half - n("mid_z"))
        outer, key = n("mid_outer_r"), "mid_inner_r"
    elif member == "edge":
        spans = (half - n("mid_x"), half + n("edge_outer_z"),
                 half - n("edge_inner_z"))
        outer, key = n("edge_or"), "edge_cr"
    else:
        spans = (half - n("mid_x"), n("corner_out") + n("corner_outer_x"),
                 n("corner_out") + n("edge_outer_z"), half - n("edge_inner_z"))
        outer, key = n("corner_or"), "corner_cr"
    inner = min(n("mid_ri"), min(spans) - outer - STRAIGHT_MM)
    assert inner > 0
    assert min(spans) - outer - inner >= STRAIGHT_MM - 1e-9
    model.values[key] = inner
    return outer, inner


def _center_case(model, values, features=(65, 67, 69, 71, 73, 75, 77, 79, 80)):
    """Evaluate the retained Center sketches in the original local frame."""
    n = model.name
    case = dict(zip(("size", "wall", "base", "guide"), values))
    sketches = {}
    for feature_id in features:
        feature = model.features[feature_id]
        plane = feature["plane"]
        kind = plane["base"]["name"]
        offset = model.number(plane["distance"])
        offset = offset + n("mid_datum") if kind == "XZ" else offset - n("mid_row")
        source = feature["sketch"]

        def point(index):
            p = source["points"][index]
            x, y = [model.number(p.get("exprs", {}).get(k, p["pos"][i]))
                    for i, k in enumerate(("x", "y"))]
            return [x, -y - n("mid_row")] if kind == "XZ" else [x, y + n("mid_datum")]

        curves = []
        for i, curve in enumerate(source["curves"]):
            if curve.get("construction"):
                continue
            if curve["type"] == "circle":
                radii = [k for k in source["constraints"]
                         if k["type"] == "radius" and k["c"] == i]
                radius = (n(radii[0]["param"])
                          if radii and radii[0].get("param") in model.expressions
                          else curve["r"])
                curves.append(dict(type="circle", center=point(curve["c"]), radius=radius))
                continue
            a, b = curve["a"], curve["b"]
            if curve.get("reversed"):
                a, b = b, a
            row = dict(type=curve["type"], start=point(a), end=point(b))
            if curve["type"] == "arc":
                through = [k["p"] for k in source["constraints"]
                           if k["type"] == "point_on_curve" and k["c"] == i]
                assert len(through) == 1
                row["through"] = point(through[0])
            curves.append(row)
        sketches[str(feature_id)] = dict(plane=kind, offset=offset, curves=curves)
    case["sketches"] = sketches
    return case


def _center_marks(model, backend, values):
    """Cut the original fixed mark profiles, clipped by the actual base."""
    marks = _center_case(model, values, (145,))["sketches"]["145"]
    identity = query(backend, "sketch.create", {
        "name": "Source Center reference marks",
        "plane": {"origin": [0, marks["offset"], 0],
                  "x_dir": [1, 0, 0], "y_dir": [0, 0, 1]},
        "frame": "component",
    })["sketch"]
    # The source cross has twelve fixed vertices. Each subsequent
    # rectangle has TWO fixed opposite corners and two unconstrained
    # coordinates solved by horizontal/vertical constraints. Rebuild
    # those two corners; their stored Medium coordinates are not inputs.
    curves = marks["curves"]
    for curve in curves[:12]:
        assert curve["type"] == "line"
        query(backend, "sketch.line", {"points": [curve["start"], curve["end"]]})
    assert (len(curves) - 12) % 4 == 0
    for i in range(12, len(curves), 4):
        x1, z1 = curves[i]["start"]
        x2, z2 = curves[i + 2]["start"]
        loop = [[x1, z1], [x2, z1], [x2, z2], [x1, z2]]
        for a, b in zip(loop, loop[1:] + loop[:1]):
            query(backend, "sketch.line", {"points": [a, b]})
    profiles = query(backend, "sketch.finish", {})["profiles"]
    assert profiles == 1 + (len(curves) - 12) // 4, profiles
    query(backend, "solid.extrude", {
        "sketch": identity, "distance": model.number("min(ref_mark_depth,mid_base-0.2 mm)+0.05 mm"),
        "direction": "negative", "operation": "cut", "targets": ["Retained"],
    })


def _cut_reference_pattern(model, backend, member, values, edge, corner, pattern):
    """Apply the independent legacy mark/hole recipe to the corrected base."""
    if member == "center":
        _center_marks(model, backend, values)
        # Center's original XZ points use mid_row, not the top panel datum.
        model.values["panel_h"] = model.name("mid_row")
        hole_feature, per_station = 153, 8
    else:
        _, mark_cut, hole_feature, per_station = pattern["FAMILIES"][member]
        if member == "edge":
            edge["PROFILES"][147] = 33
        else:
            corner["PROFILES"].update({149: 29, 151: 29})
        model.execute(backend, mark_cut)
    pattern["cut_holes"](model, backend, hole_feature,
                         per_station * (values[0] // 20 - 2))


def reference_states(engine, backend, member, *, patterned=False):
    """Rebuild the independent corrected source for each size state."""
    source = _source()
    edge = runpy.run_path(str(VERIFY / "edge/reference-replay.py"))
    corner = runpy.run_path(str(VERIFY / "corner/reference-replay.py"))
    center = runpy.run_path(str(VERIFY / "center/reference-replay.py"))
    pattern = runpy.run_path(str(VERIFY / "edge/reference-pattern-replay.py"))
    records = {}
    for values in STATES:
        reset_document(engine, backend)
        inputs = dict(zip(INPUTS, values))
        if member.startswith("corner"):
            component = 90 if member == "corner-left" else 94
            model = corner["NumericSource"](source, inputs, component)
            radii = _corrected_radius(model, member)
            for feature in corner["OPERATIONS"][component]:
                model.execute(backend, feature)
        else:
            model = edge["NumericSource"](source, inputs)
            radii = _corrected_radius(model, member)
            if member == "center":
                center["_reference"](backend, _center_case(model, values))
            else:
                for feature in edge["PLAIN_OPERATIONS"]:
                    model.execute(backend, feature)
        if patterned:
            _cut_reference_pattern(model, backend, member, values, edge, corner, pattern)
        (body,) = engine.measure()
        assert body.closed
        records[values[0]] = asdict(body)
        print("CORRECTED_RADIUS_REFERENCE " + json.dumps(
            dict(member=member, patterned=patterned, values=values, radii=radii, body=records[values[0]])), flush=True)
    return records


def verify_corrected_size_edits(model, member, *, patterned=False):
    """Compare native edits with separately replayed physical geometry."""
    records = reference_states(model.engine, model.backend, member, patterned=patterned)
    nominal = model.contract["bodies"][0]
    assert isclose(records[80]["volume_mm3"], nominal["volume_mm3"],
                   abs_tol=model.contract["tolerance_mm3"], rel_tol=0), "Independent Medium mismatch"
    changes = [dict(zip(EDIT_KEYS, values)) for values in (*STATES[1:], STATES[0])]
    for change, body in zip(changes, model.edit_sequence(changes), strict=True):
        expected = records[change["size_mm"]]
        assert all(isclose(a, b, abs_tol=body.tolerance, rel_tol=0)
                   for a, b in zip(body.minimum + body.maximum,
                                   expected["minimum"] + expected["maximum"], strict=True))
        assert isclose(body.volume, expected["volume_mm3"],
                       abs_tol=model.contract["tolerance_mm3"], rel_tol=0), (
                           member, change, body.volume, expected["volume_mm3"])


if __name__ == "__main__":
    import argparse
    import os
    from cad_model_build.snapshot_batch import SnapshotBatch

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--member", choices=("center", "edge", "corner-left", "corner-right"),
                        required=True)
    parser.add_argument("--patterned", action="store_true")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    allowed_paths = tuple(filter(None, os.environ.get(
        "CBPF_SOLIDCRAFT_ALLOWED_PATHS", "").split(os.pathsep)))
    with SnapshotBatch(args.output, allowed_paths=allowed_paths) as batch:
        engine, backend = batch.session("reference")
        evidence = reference_states(engine, backend, args.member, patterned=args.patterned)
    (args.output / "corrected-radius-reference.json").write_text(
        json.dumps(evidence, indent=2) + "\n")

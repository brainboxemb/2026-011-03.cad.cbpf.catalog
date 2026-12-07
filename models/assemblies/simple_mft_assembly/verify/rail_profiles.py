"""Independent folded M8 rail drawing and complete perforation boundary.

No model imports, fitted candidate data, distance field or STEP changes.
Local axes: width X, station Y, web thickness Z. The three assembly
placements and the historical left seed pattern are explicit expectations.
"""
from math import isclose, pi
import json
from dataclasses import asdict

from cad_model_build.profile_verification import (
    prism_expectation, verify_prism_geometry, matches_profile_bounds,
)
from cad_model_build.snapshot_batch import query


def _line(x, z):
    return {"line": [x, z]}


def _arc(x, z, cx, cz, angle):
    return {"arc": {"end": [x, z], "center": [cx, cz], "sweep_deg": angle}}


def _stock(length):
    # 27 wide, 18 high, 1.25 thickness, 15 opening, R1.25 internal.
    # This is the finished C-section, not the flat development algorithm.
    return prism_expectation({"id": "folded-rail-section", "axis": "y",
        "extent": [0, length], "loops": [{"start": [-7.5, 18], "segments": [
            _line(-11, 18), _arc(-13.5, 15.5, -11, 15.5, 90),
            _line(-13.5, 2.5), _arc(-11, 0, -11, 2.5, 90),
            _line(11, 0), _arc(13.5, 2.5, 11, 2.5, 90),
            _line(13.5, 15.5), _arc(11, 18, 11, 15.5, 90),
            _line(7.5, 18), _line(7.5, 16.75), _line(11, 16.75),
            _arc(12.25, 15.5, 11, 15.5, -90),
            _line(12.25, 2.5), _arc(11, 1.25, 11, 2.5, -90),
            _line(-11, 1.25), _arc(-12.25, 2.5, -11, 2.5, -90),
            _line(-12.25, 15.5), _arc(-11, 16.75, -11, 15.5, -90),
            _line(-7.5, 16.75), _line(-7.5, 18),
        ]}]})


def _slot(a, b, radius):
    # A and B are the two end-arc centers, clockwise cut loop.
    dx, dy = b[0]-a[0], b[1]-a[1]
    distance = (dx*dx + dy*dy)**0.5
    x, y = -dy*radius/distance, dx*radius/distance
    start = [a[0]+x, a[1]+y]
    return {"start": start, "segments": [
        {"line": [b[0]+x, b[1]+y]},
        _arc(b[0]-x, b[1]-y, *b, -180),
        {"line": [a[0]-x, a[1]-y]},
        _arc(*start, *a, -180),
    ]}


def _stations(length, historical_seed):
    if historical_seed:
        assert length == 519
        return [12.5, 62.5], [37.5], [87.5]
    return ([12.5+50*i for i in range(41) if 18.75+50*i <= length],
            [37.5+100*i for i in range(21) if 42.5+100*i <= length],
            [87.5+100*i for i in range(21) if 91.7+100*i <= length])


def _local_expectation(length, historical_seed=False, shift_first=0):
    stock = _stock(length)
    rounds, longitudinal, transverse = _stations(length, historical_seed)
    rounds[0] += shift_first
    holes = [{"circle": {"center": [0, y], "radius": 6.25}} for y in rounds]
    holes += [_slot((0, y-1.8), (0, y+1.8), 3.2) for y in longitudinal]
    holes += [_slot((-3.3, y), (3.3, y), 4.2) for y in transverse]
    # Draw the perforated straight web independently. Its outer rectangle
    # already belongs to the folded stock, so transfer only its cut boundary.
    web = prism_expectation({"id": "web", "axis": "z", "extent": [0, 1.25],
        "loops": [{"start": [-11, 0], "segments": [
            _line(11, 0), _line(11, length), _line(-11, length), _line(-11, 0)
        ]}, *holes]})
    cut_area = (22*length*1.25 - web["volume_mm3"])/1.25
    expected_area = (len(rounds)*pi*6.25**2
        + len(longitudinal)*(3.6*6.4+pi*3.2**2)
        + len(transverse)*(6.6*8.4+pi*4.2**2))
    assert isclose(cut_area, expected_area, rel_tol=0, abs_tol=1e-7)
    assert isclose(stock["volume_mm3"], length*(55*1.25+pi*(2.5**2-1.25**2)),
                   rel_tol=0, abs_tol=1e-7)
    # Both original web planes lose the complete hole area; their centroid
    # can move as a consequence, so retain plane, orientation and exact area.
    web_planes = 0
    for i, face in enumerate(stock["faces"]):
        normal, point, area, *center = face
        if normal in ((0, 0, -1), (0, 0, 1)) and isclose(
                area, 22*length, rel_tol=0, abs_tol=1e-7):
            assert point[2] in (0, 1.25)
            stock["faces"][i] = (normal, point, area-cut_area)
            web_planes += 1
    assert web_planes == 2
    stock["volume_mm3"] -= cut_area*1.25
    stock["faces"].extend(web["faces"][4:-2])
    stock["edges"].extend(web["edges"][12:])
    for name in ("arc_edges", "cylinders", "circle_edges", "circle_seams"):
        stock[name].extend(web[name])
    return stock


# Explicit world placement, independent of CBPF model transformations.
# Each map is (origin, local X direction, local Y direction, local Z direction).
PLACEMENTS = {
    "upper": ((-384.5, 259.5, -13.5), (0,0,1), (1,0,0), (0,1,0)),
    "lower": ((-384.5, -259.5, -13.5), (0,0,-1), (1,0,0), (0,-1,0)),
    "left": ((-384.5, -259.5, -13.5), (0,0,1), (0,1,0), (-1,0,0)),
}
LENGTHS = {"upper": 1000, "lower": 1000, "left": 519}


def expectation(position, historical_seed=False, shift_first=0):
    stock = _local_expectation(LENGTHS[position], historical_seed, shift_first)
    origin, *axes = PLACEMENTS[position]

    def direction(v):
        return tuple(sum(v[j]*axes[j][i] for j in range(3)) for i in range(3))

    def point(p):
        return tuple(a+b for a,b in zip(origin, direction(p), strict=True))

    a, b = point(stock["minimum"]), point(stock["maximum"])
    return {
        "minimum": tuple(min(x,y) for x,y in zip(a,b,strict=True)),
        "maximum": tuple(max(x,y) for x,y in zip(a,b,strict=True)),
        "volume_mm3": stock["volume_mm3"],
        "faces": [(direction(n), point(p), area, *(point(c) for c in centers))
                  for n,p,area,*centers in stock["faces"]],
        "edges": [(point(a),point(b)) for a,b in stock["edges"]],
        "arc_edges": [(point(a),point(b),point(m),length)
                      for a,b,m,length in stock["arc_edges"]],
        "cylinders": [(direction(n),point(p),r,area)
                      for n,p,r,area in stock["cylinders"]],
        "circle_edges": [(direction(n),point(p),r) for n,p,r in stock["circle_edges"]],
        "circle_seams": [(direction(n),point(p),r,d) for n,p,r,d in stock["circle_seams"]],
    }


def _verify(body, faces, edges, expected):
    # Sheet-metal circles may be represented as a single closed cap edge
    # without an exposed axial seam. If seams are exposed, every seam must
    # be verified; never ignore an observed edge or arbitrary partial set.
    without_seams = (len(expected["edges"])+len(expected["arc_edges"])
                     +len(expected["circle_edges"]))
    if len(edges) == without_seams:
        expected = {**expected, "circle_seams": []}
    verify_prism_geometry(body, faces, edges, expected, 0.05)


def verify_rail_pair(backend, candidate, reference):
    actual, original = asdict(candidate), asdict(reference)
    matches = [p for p in PLACEMENTS if matches_profile_bounds(actual, expectation(p))]
    if not matches:
        return None
    (position,) = matches
    historical_seed = position == "left"
    report = {"kind": "independent_folded_rail", "position": position}
    for role, body, old in (("candidate", actual, False),
                            ("reference", original, historical_seed)):
        expected = expectation(position, old)
        faces = query(backend, "model.faces", {"body": body["name"]})["faces"]
        edges = query(backend, "model.edges", {"body": body["name"]})["edges"]
        try:
            _verify(body, faces, edges, expected)
        except RuntimeError:
            print("RAIL_RAW_FACES " + json.dumps({"position": position, "role": role, "rows": faces}), flush=True)
            print("RAIL_RAW_EDGES " + json.dumps({"position": position, "role": role, "rows": edges}), flush=True)
            raise
        report[role] = {"body": body, "faces": faces, "edges": edges,
                        "opening_counts": [len(s) for s in _stations(LENGTHS[position], old)]}
        if role == "candidate" and position == "upper":
            # Real native observation must reject an equal-volume, equal-bounds
            # displacement of one round hole. No additional CAD operation.
            try:
                _verify(body, faces, edges, expectation(position, shift_first=0.25))
            except RuntimeError:
                report["equal_volume_shift_rejected"] = True
            else:
                raise RuntimeError("Independent rail profile accepted shifted opening")
    if historical_seed:
        current, previous = (_stations(519, old) for old in (False, True))
        assert all(set(old) <= set(new) for new,old in zip(current,previous,strict=True))
        assert sum(len(set(new)-set(old)) for new,old in zip(current,previous,strict=True)) == 17
        delta = expectation(position, True)["volume_mm3"]-expectation(position)["volume_mm3"]
        assert isclose(original["volume_mm3"]-actual["volume_mm3"], delta,
                       rel_tol=0, abs_tol=0.05)
        report["historical_missing_openings"] = 17
        report["volume_delta_mm3"] = delta
    return report

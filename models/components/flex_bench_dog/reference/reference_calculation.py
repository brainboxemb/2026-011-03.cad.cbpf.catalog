"""Optional independent source-geometry oracle; not part of Forge execution.

Run with CadQuery 2.8.0. The dimensions and feature order come from the
original production SCPF source, not the experimental Forge candidate.
The independent production STEP remains a separate native comparison.
"""
import json
from math import hypot, cos, sin, radians, sqrt
from pathlib import Path

import cadquery as cq


def edge_at(shape, point, kind=None):
    vertex = cq.Vertex.makeVertex(*point)
    candidates = [
        (edge.distance(vertex), edge)
        for edge in shape.Edges()
        if kind is None or edge.geomType() == kind
    ]
    distance, edge = min(candidates, key=lambda item: item[0])
    assert distance < 1e-6, (point, distance)
    return edge


def measure(hole=20, interference=0.2, rim=22, slot=1.5, radius=0.5,
            installed=0, regular_logo=False, export=None, *,
            above_worktop=20, insertion_length=20):
    collar = cq.Solid.makeCylinder(rim / 2, 1.5)
    collar = collar.chamfer(
        1, 1, [edge_at(collar, (rim / 2, 0, 0), "CIRCLE")]
    )
    head = cq.Solid.makeCylinder(hole / 2, above_worktop - 1.5, cq.Vector(0, 0, 1.5))
    stem_d = hole + interference * (1 - installed)
    if installed:
        taper = cq.Solid.makeCylinder(hole / 2, insertion_length, cq.Vector(0, 0, -insertion_length))
    else:
        taper = cq.Solid.makeCone(stem_d / 2, hole / 2, insertion_length,
                                     cq.Vector(0, 0, -insertion_length))
    dog = collar.fuse(head).fuse(taper).clean()
    dog = dog.chamfer(
        1, 1, [edge_at(dog, (stem_d / 2, 0, -insertion_length), "CIRCLE")]
    )
    span = hole + interference + 2
    slot_depth = insertion_length - 4.0
    for width, depth in ((span, slot), (slot, span)):
        cut = cq.Solid.makeBox(
            width, depth, slot_depth,
            cq.Vector(-width / 2, -depth / 2, -insertion_length)
        )
        dog = dog.cut(cut).clean()
    half = slot / 2
    corners = ((half, half), (-half, half), (-half, -half), (half, -half))
    dog = dog.fillet(radius, [edge_at(dog, (x, y, -4.0 - slot_depth / 2)) for x, y in corners])
    dog = dog.chamfer(0.6, 0.6, [edge_at(dog, (hole / 2, 0, above_worktop), "CIRCLE")])
    if regular_logo:
        # Independent construction: two concentric hexagons and three
        # radial bars clipped to the outer hexagon, not the CBPF islands.
        before = dog.Volume()
        r, w, depth = 4.0, 0.6, 0.6

        def hex_prism(apothem):
            radius = apothem / cos(radians(30))
            points = [(radius * cos(radians(a)), radius * sin(radians(a)))
                      for a in range(30, 390, 60)]
            return cq.Workplane("XY", origin=(0, 0, above_worktop)).polyline(points).close().extrude(-depth).val()

        outer = hex_prism(r * cos(radians(30)) + w / 2)
        inner = hex_prism(r * cos(radians(30)) - w / 2)
        engraving = outer.cut(inner)
        for angle in (-90, 30, 150):
            bar = cq.Workplane("XY", origin=(0, 0, above_worktop)).center(r / 2, 0).rect(r, w).extrude(-depth).val()
            bar = bar.rotate((0, 0, 0), (0, 0, 1), angle)
            engraving = engraving.fuse(bar.intersect(outer)).clean()
        dog = dog.cut(engraving).clean()
        h = r * sqrt(3) / 2
        area = 2 * sqrt(3) * (h + w / 2)**2 - 3 * r * h * (1 - w / h)**2
        assert abs((before - dog.Volume()) / depth - area) < 1e-7
    else:
        segments = (
            ((0, 4), (3.5, 2)), ((3.5, 2), (3.5, -2)),
            ((3.5, -2), (0, -4)), ((0, -4), (-3.5, -2)),
            ((-3.5, -2), (-3.5, 2)), ((-3.5, 2), (0, 4)),
            ((0, 0), (0, 4)), ((0, 0), (3.5, -2)), ((0, 0), (-3.5, -2)),
        )
        for (x0, y0), (x1, y1) in segments:
            dx, dy = x1 - x0, y1 - y0
            length = hypot(dx, dy)
            ux, uy = dx / length, dy / length
            px, py = -uy * 0.3, ux * 0.3
            ex, ey = ux * 0.3, uy * 0.3
            points = (
                (x0 - ex + px, y0 - ey + py), (x1 + ex + px, y1 + ey + py),
                (x1 + ex - px, y1 + ey - py), (x0 - ex - px, y0 - ey - py),
            )
            cut = cq.Workplane("XY", origin=(0, 0, above_worktop)).polyline(points).close().extrude(-0.6)
            dog = dog.cut(cut.val()).clean()
    assert dog.isValid() and len(dog.Solids()) == 1
    if export is not None:
        cq.exporters.export(dog, str(export))
    bounds = dog.BoundingBox()
    return {
        "closed": True,
        "minimum": [bounds.xmin, bounds.ymin, bounds.zmin],
        "maximum": [bounds.xmax, bounds.ymax, bounds.zmax],
        "volume_mm3": dog.Volume(),
    }


def main():
    names = ("hole_diameter_mm", "interference_mm", "rim_diameter_mm",
             "slot_width_mm", "slot_corner_radius_mm")
    defaults = [20, 0.2, 22, 1.5, 0.5]
    print("default", json.dumps(measure(*defaults)))
    print("installed", json.dumps(measure(*defaults, installed=1)))
    for index, value in enumerate((19.9, 0.3, 22.2, 1.6, 0.6)):
        params = defaults.copy()
        params[index] = value
        print(names[index], value, json.dumps(measure(*params)))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--regular-logo", action="store_true")
    parser.add_argument("--export", type=Path)
    args = parser.parse_args()
    if args.regular_logo:
        print("regular Free", json.dumps(measure(regular_logo=True, export=args.export)))
        print("regular Installed", json.dumps(measure(installed=1, regular_logo=True)))
        for index, value in enumerate((19.9, 0.3, 22.2, 1.6, 0.6)):
            params = [20, 0.2, 22, 1.5, 0.5]
            params[index] = value
            print(index, json.dumps(measure(*params, regular_logo=True)))
        for installed in (0, 1):
            for above, insertion in ((25, 20), (20, 15), (25, 15)):
                print(f"height {installed=} {above=} {insertion=}", json.dumps(measure(
                    installed=installed, regular_logo=True, above_worktop=above,
                    insertion_length=insertion)))
    else:
        main()

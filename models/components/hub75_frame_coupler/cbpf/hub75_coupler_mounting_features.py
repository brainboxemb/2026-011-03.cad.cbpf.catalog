"""Shared panel screw-seat geometry for the three coupler families."""
from cbpf import *
import hub75_coupler_dimensions as dims


def mounting_seat(base_depth_mm, screw_d_mm, *, x_mm, z_mm):
    """Revolve the screw passage and its two stepped recesses at one station."""
    screw_radius_mm = screw_d_mm / 2
    relief_radius_mm = screw_radius_mm + dims.RELIEF_RADIUS_MM
    tube_radius_mm = dims.TUBE_RADIUS_MM + dims.TUBE_GAP_MM

    # Radial XY section, starting at the rear face and rising toward Y=0.
    #                 axis
    # panel Y=0        |----------+  tube recess
    #                  |          |
    #                  |----+-----+
    #                  |    |        screw passage
    #                  |    |
    # rear             |----+--+     relief
    # Y=-base_depth    +-------+
    plane = Plane.XY.move(x=x_mm, y=-base_depth_mm, z=z_mm)
    with Sketch("Mounting seat section", plane=plane) as section:
        Path2D([
            Start(0, 0),
            Right(relief_radius_mm),
            Up(dims.RELIEF_DEPTH_MM),
            Left(dims.RELIEF_RADIUS_MM),
            Up(base_depth_mm - dims.RELIEF_DEPTH_MM - dims.TUBE_DEPTH_MM),
            Right(tube_radius_mm - screw_radius_mm),
            Up(dims.TUBE_DEPTH_MM),
            Left(tube_radius_mm),
            Close(),
        ])
    return section.revolve(axis=Axis.Y)

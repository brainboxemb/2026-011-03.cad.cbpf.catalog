"""Native locking spring rivet; source profile, independent qualification only."""
from cbpf import Axis, Plane, Polygon2D, Sketch

# Diagnostic editable shank diameter; the retained product uses this default.
shank_diameter_mm = 3.1

with Sketch("locking spring rivet profile", plane=Plane.XZ) as profile:
    Polygon2D([
        (0, 0),
        (1.95, 0),
        (1.95, 0.37),
        (shank_diameter_mm / 2, 0.37),
        (shank_diameter_mm / 2, 2.72),
        (2.15, 2.72),
        (2.15, 3.04),
        (1.85, 3.24),
        (0, 3.24),
    ])
model = profile.revolve(axis=Axis.Z).with_material(
    "Galvanized steel", density_g_cm3=7.85, color="#B7BDC2",
)

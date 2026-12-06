"""Native left bail rivet; source profile, independent qualification only."""
from cbpf import Axis, Plane, Polygon2D, Sketch

# Diagnostic editable shank diameter; the retained product uses this default.
shank_diameter_mm = 4

with Sketch("left bail rivet profile", plane=Plane.XY) as profile:
    Polygon2D([
        (0, -6.25),
        (2.2, -6.25),
        (2.45, -6.45),
        (2.45, -6.63),
        (shank_diameter_mm / 2, -6.63),
        (shank_diameter_mm / 2, -10.47),
        (2.6, -10.47),
        (2.6, -10.92),
        (2.25, -11.12),
        (0, -11.12),
    ])
model = profile.revolve(axis=Axis.Y).with_material(
    "Galvanized steel", density_g_cm3=7.85, color="#B7BDC2",
)

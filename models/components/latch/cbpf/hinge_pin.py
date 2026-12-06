"""Native Ø3.8 x 16.9 mm source hinge pin."""
from cbpf import Axis, Cylinder

diameter_mm = 3.8
length_mm = 16.9

model = Cylinder(d=diameter_mm, h=length_mm, axis=Axis.Y).with_material(
    "Galvanized steel", density_g_cm3=7.85, color="#B7BDC2",
)

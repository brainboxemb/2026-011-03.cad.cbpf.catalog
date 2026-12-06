"""Native locking spring contour-roll diagnostic; pre-punch contract pending."""
from cbpf import Plane, Sketch

width_mm = 8.4

THICKNESS_MM = 0.7
BEND_RADIUS_MM = 0.8
K_FACTOR = 0.42

# Native XZ contour of the retained source: straight mounting leg, R0.8
# 90-degree roll, straight leg, R1.0 262-degree return curl.
# Retain the source chain coordinates in the CBPF right-handed XZ plane.
# Relative to the historical occurrence this local body is rotated 180°
# about X; the assembly placement, not the geometry, accounts for that.
with Sketch("Locking spring contour", plane=Plane.XZ) as contour:
    chain = (
        contour.chain(start=(43, -2))
        .line_to((56.85, -2))
        .tangent_arc_to((58.35, -3.5))
        .line_to((58.35, -16.3))
        .tangent_arc_to((56.41340572836789, -14.61654428313933))
        .finish()
    )

spring = chain.contour_flange(
    distance=width_mm, thickness=THICKNESS_MM, bend_radius=BEND_RADIUS_MM,
    k_factor=K_FACTOR, rule_name="Locking spring 0.7 mm",
)

# The physical Ø3.2 pre-punch belongs on the flat mounting leg, centered
# 2.5 mm from its start and halfway across the width. S110 cannot author
# that cut on a native contour-flange receiver. Keep this diagnostic parked.
model = spring.with_material("Spring steel", density_g_cm3=7.85, color="#9EA5AB")

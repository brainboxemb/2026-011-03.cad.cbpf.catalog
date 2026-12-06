"""Parked native feasibility probe — NOT the perforated Mounting Rail M8.

The original profile construction is retained without pretending that
metadata perforation is equivalent to four physical cut features.
"""
from math import pi

from cbpf import Polygon2D, Sketch, num

length_mm = 250

PROFILE_WIDTH_MM = 27.0
PROFILE_HEIGHT_MM = 18.0
THICKNESS_MM = 1.25
OPENING_MM = 15.0
BEND_RADIUS_MM = 1.25
K_FACTOR = 0.40

# Develop the original 27/18 C-profile from its neutral-axis bend allowance.
bend_allowance_mm = pi / 2 * (BEND_RADIUS_MM + K_FACTOR * THICKNESS_MM)
projection_mm = BEND_RADIUS_MM + THICKNESS_MM - bend_allowance_mm / 2
back_span_mm = PROFILE_WIDTH_MM - 2 * projection_mm
side_span_mm = PROFILE_HEIGHT_MM - 2 * projection_mm
lip_span_mm = (PROFILE_WIDTH_MM - OPENING_MM) / 2 - projection_mm
flat_half_mm = (back_span_mm + 2 * side_span_mm + 2 * lip_span_mm) / 2
inner_fold_mm = back_span_mm / 2
outer_fold_mm = inner_fold_mm + side_span_mm

with Sketch("Flat rail blank") as blank:
    Polygon2D([
        (-flat_half_mm, 0), (flat_half_mm, 0),
        (flat_half_mm, length_mm), (-flat_half_mm, length_mm),
    ])

rail = blank.sheet_metal(
    thickness=THICKNESS_MM,
    bend_radius=BEND_RADIUS_MM,
    k_factor=K_FACTOR,
    rule_name="Mounting Rail M8 Rule",
)

# Fixed point picks reproduce the exact historical 250 mm default.
# Length edit/association remains unqualified, as does the missing cut/pattern.
for x_mm in (-outer_fold_mm, outer_fold_mm, -inner_fold_mm, inner_fold_mm):
    rail = rail.fold(
        line=((num(x_mm), 0, 0), (num(x_mm), 250, 0)),
        angle=90, fixed=(0, 125, 0), flip=False,
    )

model = rail

# Change 0129 — V2 detailed panel integration and rear review

Issue #39. DEV `d2ef57d0f760d8e709ed19a80735428c2500954a`, exact CBPF S128 / SolidCraft 0.57.0. Follow accepted V1 integration 0127 and compact verification 0128; no merge before 0128 permanent acceptance.

## Objective and limits

Add the actual Detailed representation to the independent V2 cabinet. Keep the existing Basic source ID, fourteen parameters, geometry, window, storage, bracket and rear-board design; reuse only the purchased panel component. Share the V2 cabinet definition between its two entrypoints, not with V1. Preserve all Basic reference bytes and verification. Fixed Detailed panels use their existing material/appearance, not the fictitious envelope density. Add one rear-facing exploded camera using the already stored Assembly review view for both display owners. Correct V1 and V2 variant-local aliases and extra_views metadata according to the stable renderer's documented variant ownership; no renderer or schema changes.

## Acceptance

- V2 Basic retains all 26 bodies, 28 edit/restore transactions, seven reopens, 14 named checks and independent STEP/profile correction. V2 Detailed has 26 placements and 61 bodies (21 cabinet, 40 panel), five linked panel occurrences with corrected signed frames, closure, independently specified bounds and volumes, applicable colors, and complete interference. At nominal rear-board plane Y=111, data/power/housing-pin gaps are 72.73/76/68.5 mm. No Detailed production STEP or actual mating plug fit claim.
- Retain the same 28 Detailed cabinet edit states and seven reopens using existing compact edits, including four explicit panel translation groups derived from original V2 frames (Z+2 for thickness and opening height, Y+2 for recess, Z+5 for lower compartment height). No new edit transactions. Existing V1 Basic/Detailed checks unchanged; full both owners as snapshots/metadata change.
- Published variant-local gallery restores original front exploded image and old Basic alias. Detailed gallery additionally presents the rear view, visually inspected from actual durable output; all original images/geometry unaffected where deterministic. View activation and restoration use existing capture path. No new CAD features, hardware, cable geometry, CI architecture or Pages renderer.
- Exact candidate green, predecessor 0128 permanent gates, governed integration and independent permanent full qualification. Inspect actual rear images and generated HTML after publication; disclose any remaining occlusion. Electrical routing and fastening data remain open.

## Status

Reserved. Candidate camera is an engineering review choice, not physical geometry. Implementation and qualification pending.

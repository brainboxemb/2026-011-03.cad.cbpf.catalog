# Change 0085 — Coupler profile ownership

Source audit #133; maintainer review on 2026-12-10.

## Scope

Keep the Center quadrant and the Edge/Corner base profiles directly in
their owning sketch methods. The three module functions only return a list
of Path2D elements and each has one local call site. Preserve every path
element, parameter expression, corner radius, sketch plane, reflection and
extrusion. Keep reusable profiles used for both ends of a loft and genuinely
shared or mathematical helpers until their individual review is complete.
Do not change API pins, geometry, verification expectations or publication.

## Reading

Read AGENTS.md, the mandatory Forge authoring skill, pinned S128
model-authoring guide and Path2D, sketch reflection and extrusion records
during the current source review. The previous scan covered all 98 model
Python files at DEV 71996014e81b8141a7fc7c2d5926936d4d6c0451; it is an
initial screen, not an engineering acceptance of all models.

## Acceptance

- Keep actual CAD construction visible in the owning methods. Update the
  skill and AGENTS.md to reject gratuitous single-use list wrappers.
- Compare exact original path element order and bound dimensions. Full
  ten coupler variants and five dependent frame cases; include independent
  references, 21 coupler edit transactions and patterned assembly evidence.
- Inspect exact-head CI before merge and record permanent gates separately.
- Reporting and performance investigation are tracked in #348 and #10.
  No acceptance based on elapsed time alone.

## Status

Implemented the three exact Path2D lists inside their owning sketch methods. Original argument expressions have been substituted directly, preserving every element and its order. Strengthened the mandatory skill and AGENTS guidance. Full qualification pending.

# Change 0079 — Male clamp dovetail profile

Source review #133 A11; follow-up to step0033 and Changes 0074/0078.

## Mechanical design

The male clamp has a 12 mm head, 10.8 mm neck, 2.05 mm depth, two 0.4 mm flat groove bottoms and 0.2 mm straight tip bevels. A complete XZ section joins the ring web. Two separate 45-degree flank cuts reproduce the retained source correction. Define the section at the dovetail datum, with local X=0 at the ring datum and negative X toward the head; place the complete profile once. Define the upper flank correction once and reflect its lower counterpart about local Axis.X. Do not transform individual vertices or replace the straight tip bevels by radius fillets.

## API and implementation

Read the mandatory Forge skill, pinned S128 model-authoring guide, Path2D, move2d, contour mirror/copy and extrude contracts, path_elements.py and contour_copy_mirror example. A contour mirror in the active sketch is a public independent reflection, not an associative native pattern. Keep two distinct cuts and their original lower/upper order. Keep the symbolic web overlap and datum; do not introduce new exposed dimensions.

## Acceptance

- Compare the 14 theoretical section vertices and both four-vertex correction contours with the retained original at nominal and all existing edited states, preserving the straight bevels and groove geometry.
- Full qualification of both Free clamps and all five declared frame cases, including eight saved-model parameter edits and original independent STEP comparisons. No changes to geometry, verification expectations, references, materials, variant IDs, pin, process flags or publication.
- Review actual source and full exact-head results before governed merge; record permanent DEV results. Keep curved ring #791 and female chamfer #752 upstream gaps separate.

## Status

Implemented a local 14-vertex dimension-driven Path2D and one symbolic sketch move. The two flank corrections use one four-vertex profile and public independent reflection across local Axis.X. Independent arithmetic at the nominal and four edited states agrees with the original vertices within 1.78e-15 mm. The straight tip bevels and original two-cut sequence are unchanged. Full qualification passed.


Accepted in #341 at DEV `2885882c9605f4ec753921edc9f26417d1adae10`. Exact-head full run 48392631113: Seven cases, both original clamp STEP comparisons and eight saved-model edits. CAD build and verification 95.36 s; total build pipeline 107.63 s. Permanent DEV CI 48393166791, qualification 48393185067 and branch cleanup 48393171464 passed. The permanent gates respect the current restricted owner selection; they are not additional full CAD builds of these parked owners.

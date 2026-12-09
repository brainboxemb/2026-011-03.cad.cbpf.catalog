# Change 0080 — Latch hook blank

Source review #133 A12; step0022 follow-up. No new milestone.

## Design intent

The fixed keeper has a 24 mm mounting width, two R5 lobes concentric with mounting holes (14 mm pitch, 5 mm from the front), and a 15 mm wide neck. The straight transition from the lobes to the neck is tangent. The single fold has a 20 mm outer projection, 10.5 mm height, 2 mm thickness, inside R2.1, K=0.44 and the original measured 138.7667505744678-degree fold angle. Use these physical dimensions to derive the flat blank. Preserve the actual 15.3 mm neck start and original fold angle; do not infer a new design requirement.

## Construction

Read the mandatory Forge skill, pinned S128 model-authoring guide, Path2D and native corner radius, fold and extrude contracts/examples, actual source and independent hook.json, README and STEP verification. The desired sketch consists of a six-corner profile with two R5 tangent fillets. Derive the theoretical sharp corners from the known circle and tangent to the neck start. Use the same dimensions for mounting hole placement. Derive fold X from the formed outer projection and outer bend radius. Derive developed tip X from the formed height, straight tip length and neutral-axis bend allowance. Keep original one base, one pre-fold physical cut and one fold. Use plain English source comments and a small plan/side view.

## Acceptance

- Analytic tangent, bend and tip reconstruction matches the retained source coordinates and original outer/inner tip geometry within 1e-10 mm. No substituted approximate arcs or extra features.
- Full independent LH-01–LH-05, original STEP, native history, hole centers, material and nominal reopen. No change to references, acceptance, parameters, pin, process flags or publication.
- If the native corner radius is not equivalent, retain exact source and document the cause rather than alter the design.

## Status

Implemented a six-vertex local Path2D with two R5 corner radii, mounting dimensions and separate blank, hole and fold operations. The tangent calculation gives (7.209449193419513, ±11.48534661555803), agreeing with hook.json within 4e-15 mm. The outer radius 4.1 mm gives fold X=15.9 mm, neutral bend allowance 7.217371335658224 mm and straight tip 5.031916017022925 mm. The developed end is 28.14928735268115 mm, the outer tip height 10.5 mm and inner tip X=13.5 mm. Retained exact original angle and neck start. Full qualification passed.


Accepted in #342 at DEV `cc53e52c237cb4b0dfeb311a3cebb26cdd0f978f`. Exact-head full run 48393399446: Independent original STEP, LH-01–LH-05 and nominal reopen. CAD build and verification 1.28 s; total build pipeline 15.62 s. Permanent DEV CI 48393610889, qualification 48393631631 and branch cleanup 48393614878 passed. The permanent gates respect the current restricted owner selection; they are not additional full CAD builds of these parked owners.

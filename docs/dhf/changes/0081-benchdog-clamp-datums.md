# Change 0081 — Benchdog Clamp source construction

Source audit #133 A14; follow-up to the accepted Benchdog Clamp WIP geometry. No new functional design step.

## Objective

Make the five physical definitions and six occurrences understandable from the public assembly build. The slide, two linked hinge arms and pin share the actual rail slot center, hinge axis and axial spans. The dummy rail and dog remain reference parts, not a new working mechanism. Replace the private corner-box helper with public Box anchors. Reuse fixed physical section dimensions and explain their reference frame; preserve the independent 12/7 mm slide and 12.55/8.30 mm rail dimensions rather than conflating them. Keep the two 4 mm arms and 16 mm span, 0.25 mm eye axial clearance, 0.2 mm diametral pin clearance and the original source placement compensation. Keep existing component/occurrence labels and parameter inventory.

## Dependencies and non-scope

Read the mandatory Forge skill, S128 model-authoring guide, Box/Anchor/at contracts and anchor_corner/parametric_bottom_box examples, component/assembly placement and named polygon edge contracts. Existing exact rail section is point-defined; retain one Polygon2D and the three semantic vertex fillets. No private API, added joint, change to fit, reference, tolerance, parameter exposure, process activation, publication or pin. Retain the proven cylindrical hinge cuts until the relevant composed Y-normal face-hole placement is established; do not introduce new geometry to use Hole.

## Acceptance

- Source review: assembly first, no custom corner-box helper, clearly named common rail/hinge datums and physical sizes, compact orientation diagrams, explicit public placement. Preserve source-specific measured stations.
- Independent arithmetic matches every original primitive bound and the 20 rail vertices at all existing test states. Keep five definitions and six closed occurrences, original transforms, contacts, volumes and clearances.
- Full BC-01–BC-05 including eight native edits, four edited reopens, nominal reopen, six independent STEP bodies and full rail profile. Do not remove the two existing zero-counter exceptions or claim functional joint behavior.
- Exact-head full CI before governed merge; inspect permanent DEV gates. Record rejected attempts and any limitations.

## Status

Implemented public assembly first, shared physical slot/hinge dimensions, direct Box anchors and cylinder placement, named rail profile vertices and diagrams. The original source component frames, nominal 16 mm hinge span and separate actual rail/slide dimensions are preserved. Independent arithmetic compares original and proposed primitive dimensions and bounds, 20 rail vertices and arm stations across the nine existing nominal/edit states; maximum difference is zero at double precision. Full qualification passed.


Accepted in #343 at DEV `d86aae33dbfb284d806cf03850cad94fed9e22df`. Exact-head full run 48394102031: Six-body independent STEP, eight edits, four edited reopens and original rail profile. CAD build and verification 8.15 s; total build pipeline 23.26 s. Permanent DEV CI 48394332855, qualification 48394351392 and branch cleanup 48394336819 passed. The permanent gates respect the current restricted owner selection; they are not additional full CAD builds of these parked owners.

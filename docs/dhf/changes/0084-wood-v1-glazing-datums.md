# Change 0084 — Wood LED Display V1 cabinet construction

Source audit #133 A14, follow-up to the accepted V1 cabinet. Keep the two cabinet designs independent.

## Objective

Make the mitred glazing profile and physical assembly datums readable. Four glazing strips use 45-degree end mitres: the outside length is the clear opening dimension, the inside length is shorter by twice the strip width. The cabinet front is Y=0, opening begins above the bottom board, roof extends beyond both cabinet ends in Y, and the rear board starts at the cabinet-depth datum. Retain the five fixed-pitch panel envelopes, fixed window stock and eight identical corner brackets. Document orientation of the horizontal and vertical retainers and rear/front bracket stations.

## Construction and boundaries

Read the mandatory Forge authoring skill, pinned S128 model-authoring guide, Path2D, extrude-sketch, Box and occurrence placement contracts and linked path/extrusion examples. Replace the four absolute glazing vertices with a connected dimension-driven Path2D, preserving XZ plane and positive-Y extrusion. Keep the public Box anchor and semantic edge selectors for boards, existing linked instances, material variants and explicit first placement. Fixed and symbolic occurrence positions express actual cabinet dependencies; do not introduce new attachment behavior. Use plain English comments and compact layout diagrams. Do not change geometry, physical material, parameter inventory, independent reference, acceptance, pin, process or publication.

## Acceptance

- Compare the original and new glazing profile vertices at nominal and all existing edited states; preserve area width × (outer length − width), depth and the four occurrence frames.
- Full V1-01–V1-08: 23 physical bodies, 24 saved-model edits, five edited reopens, nominal reopen, independent production STEP, material, clearances and linked bracket identity. No altered expectations.
- Inspect exact-head full CI before governed merge; record permanent DEV results separately from full V1 qualification.

## Status

Implemented the connected four-edge mitred profile and clarified the panel, bracket, board and glazing placement frames. Independent coordinate arithmetic agrees exactly at both horizontal and vertical nominal/edited lengths and widths (eight combinations). No occurrence placement, parameter, material or independent verification changes. Full qualification pending.


First full run 48490853992 failed before model compilation: the generated comment edits contained literal backslash-n text and hid the following statement, causing an indentation error. Corrected the actual line breaks and moved the cabinet section diagram to WoodFrame. No CAD acceptance result was produced by that failed run.

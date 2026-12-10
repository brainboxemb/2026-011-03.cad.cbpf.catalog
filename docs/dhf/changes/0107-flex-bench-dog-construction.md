# Change 0107 — Flex Bench Dog construction

Issue #372, parent #133. Express the accepted cross slot through public dimension-driven Path2D and make the component's build sequence readable. Separate functional height inputs (#373) and physical slot roof rounding (#260) are not part of this geometry-preserving change.

## Design and dependencies

Worktop datum Z=0, head and collar above it, tapered Free or nominal Installed stem below it. A single closed cross with four concave tangent radii cuts upwards 16 mm leaving 4 mm of material. Preserve the current logo, dimensions, chamfer selection, operation order, configuration, nominal reference, all saved-edit tests and command counts. CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17, SolidCraft 0.57.0. Read AGENTS, skill, development policy, live plan, independent Flex Bench Dog verification specification and public Path2D, Start, Right, Down, Left, Up, Polygon2D, Sketch, extrude contracts and editable path radius example. No private API.

## Checkpoints

1. Clarify the Stepdown Rule in AGENTS and the existing skill: a meaningful one-use engineering operation merits a method, a one-use element list does not. Keep sketches and material operations together.
2. Keep build() as a mechanical sequence (head, stem, slots, top chamfer, logo). Replace the twelve absolute cross vertices with directional path lengths and four tangent radii at the corresponding vertices. Check ordered vertex equality and radius placement against the original. No overlapping profiles or new helper mini-language.
3. Full exact-head qualification of Flex Bench Dog and Simple MFT assembly, including nominal Free reference STEP, all existing saved parameter edits/restores, Installed configuration and reopen, consumer checks. Preserve exact expected values and limits; inspect the actual command trace. No activation or publication changes.
4. Integrate with /merge only after successful candidate evidence; inspect permanent DEV gates. Record outcomes, including failures, before calling accepted.

## Status

Implemented candidate: split head, stem, cross cut and engraving into cohesive methods; retain top chamfer in the original sequence. The four corner radii are assigned to the outgoing directional elements as confirmed by the pinned Path2D normalization. The path uses one arm length and one slot width; nominal and changed widths follow the same twelve theoretical vertices as the original. Existing reference and verification files remain unchanged. Candidate full qualification pending.

Accepted: PR #374, exact head 6a279f6fd0d844d0bdc7836e1f886d6153bc0c74, full run 48529153858 passed both owners, 10 dimension edits, 2 configuration transitions with Installed reopen, original independent STEP and four MFT edits. CAD build and verification 52.59 s, total pipeline 70.39 s; dog 5.65 s and MFT assembly 52.09 s. DEV 7673e3e3ee232663c652f6389c0be58db51915bc, permanent CI 48529601850, qualification 48529618978 and cleanup 48529605477 all passed. No geometry/verification changes or activation.

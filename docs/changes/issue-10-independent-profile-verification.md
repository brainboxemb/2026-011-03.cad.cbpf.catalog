# Issue #10 — Verify designed profiles directly, not by dense surface sampling

## Problem
The 2026-12-07 S119 full catalog run executed 81 inspect.compare calls.
Wood LED Display V1/V2 alone consumed 246.37 summed compare seconds. The
glazing strip is not a rectangular bar: it is an independently specified
mitred trapezoidal profile extruded 12 mm. Its 844 mm length and 12 mm
mitres give 119808 mm³. Its six planar faces require no dense distance field.

## Change and scope
- Keep exact historic reference blobs, body mapping, all parameter, reopen,
  assembly, interference, appearance and correction obligations unchanged.
- For each display's four mitred strips and window, explicitly declare
  independent world-space XZ polygons and Y extrusion interval in the model
  expectation. Verify both generated and imported bodies against that
  expectation using closure, bounds, volume, all six analytic planar faces
  with plane normals, positions and area, and the complete twelve-edge
  inventory including length, endpoints and midpoint. No sample tolerance
  relaxation, no candidate-derived expectation, no comparison against itself.
- Record independent-profile evidence separately from direct STEP comparisons
  and linked-definition reuse. Unsupported topology, missing pairs, unexpected
  geometry or missing evidence fail qualification; never silently pass.
- Leave every other model/body on its existing comparison method. No changes
  to SolidCraft, CBPF, scheduling or reference assets.
- This is a first concrete replacement, not a global migration-check removal.
  Broader separation of migration parity and regression design checks remains
  an explicit follow-up based on the risk each check protects.

## Acceptance checklist
- [ ] Unit tests: correct profile; same bounds/volume with wrong boundary;
  wrong geometry, topology, placement, missing pair; both independent bodies.
- [ ] Full native qualification of both existing display owners at exact pin.
- [ ] Inspect independent-profile evidence for all ten physical pairs;
  confirm original historic V2 correction and remaining STEP checks execute.
- [ ] Compare measured RPC counts and phase times to prior full S119 evidence;
  do not call independent runner differences controlled speedup.
- [ ] Integrate only after exact candidate qualification and policy review.

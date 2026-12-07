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
- [x] Unit tests: correct profile; same bounds/volume with wrong boundary;
  wrong geometry, topology, placement, missing pair; both independent bodies.
- [x] Full native qualification of both existing display owners at exact pin.
- [x] Inspect independent-profile evidence for all ten physical pairs;
  confirm original historic V2 correction and remaining STEP checks execute.
- [x] Compare measured RPC counts and phase times to prior full S119 evidence;
  do not call independent runner differences controlled speedup.
- [x] Integrate only after exact candidate qualification and policy review.

## Accepted evidence — 2026-12-07

PR [#111](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/111),
exact head `55fb9856682ee8a03db4c6ad2f407009a6b8bfe3`, full focused
[CI 47874878747](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47874878747):
209/209 build tests, both native model cases passed at S119. All ten physical
profile pairs accepted, 23/23 V1 and 26/26 V2 bodies, historical V2 rear correction
passed. All 52 edit states and 12 edited reopen checkpoints preserved.

Measured native profile phase 0.0991 s total; remaining sampled comparisons
21 -> 15 RPCs, 246960528 -> 180913680 bidirectional sample points (exactly
66046848 eliminated). Remaining compare time 166.73 s vs prior 246.37 s;
independent runner and scope, not a controlled wall-time speedup. Merged by
policy to DEV `374db42ae1a2ab84a13a23d428aab6550d84d7ac`.
Independent local CadQuery 2.8 / OCCT test generated and STEP-reimported each
of the ten expected solids; all accepted, a mirrored mitre with identical bounds
and volume was rejected. This is supplementary evidence, not SolidCraft CI.

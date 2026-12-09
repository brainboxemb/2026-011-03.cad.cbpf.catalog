# Change 0051 — MFT corner component quality

Step0024, #275; related #133 and #176.

## Objective and scope

Review the two separately printable MFT corner parts together because their
interfaces and affected assemblies are shared. Improve source ownership,
plain engineering documentation and public CBPF construction. The bracket
retains its native rail hole patterns and local face-bound gusset machining.
The insert adopts the accepted S128 diagonal mirror API with one shared plane.
No physical design, parameter defaults, material, independent geometry
expectations, reference blobs, toolchain, process flags, shared infrastructure,
publication or Remote descriptor changes.

## Checkpoints

1. Inspect both component sources, existing expectations, historical design
   basis, exact S128 API and both consumer entrypoints.
2. Refactor each build into clear private construction methods, retaining
   operation order and parameter semantics. Correct local datum and stage
   descriptions. Use direct diagonal reflection for the insert. Confirm the
   actual emitted operation counts before accepting count changes.
3. Full selected component and consumer verification: bracket, insert,
   two-rail MFT corner and Simple MFT assembly.
4. Review the four quality aspects; integrate only on exact successful
   evidence via /merge; record the permanent gates and retrospective.

## Acceptance

- Bracket: one closed body, nominal bounds (-18,-18,0)..(75,75,33),
  volume 49683.07342572093 mm³, 15 native inputs, seven cylinder walls,
  countersink cone, PETG presentation and ten cumulative edits at existing
  0.0001 mm/0.01 mm³ limits and specific sampled-centroid allowances.
  Keep optional X-arm overrides and qualify the actual upper-left consumer.
  The historical STEP predates the access hole and bottom-origin revision.
- Insert: one closed body, nominal bounds (-18.25,-18.25,0)..(5.5,5.5,26.6),
  volume 6544.030830062914 mm³, eight inputs, four cylindrical walls,
  eight cap positions, PETG presentation and all eight cumulative edits.
  Compare unchanged independent STEP at existing translation and 0.05 mm/
  0.05 mm³ limits. Two native mirrors share one plane; four joins, one
  named-edge fillet; expected solid.move 6 -> 4 and one construction plane.
- Both actual consumers pass their existing independent geometry, fit,
  ownership and edit checks; no changes to their CAD or acceptance limits.
- Source quality reviewed separately from CI success.

## Status

Reserved on DEV 03170de00511ebdf74aa88813a19174b1525b451, S128
18dfc7c33ce0191dc572619cb4c41fbc374efb17.

Initial source candidate: split both classes into owned private construction methods, share triangular gusset geometry, retain the original bracket operation order and use the exact S128 documented transformed-plane mirror for the insert. Initial qualification deliberately retains the old insert operation counts to obtain the real count diagnostic before any witness update. The two actual consumers are selected explicitly in build.yml. No expected geometry or reference changes.

Run 48307352492: all four nominal geometries passed, both part edit sequences passed (10 + 8 edits), insert independent STEP passed, both consumer model checks passed. The intentionally retained old witness rejected solid.move=4 rather than 6. Update exactly that count and assert one construct.plane.at_angle in the final trace; no independent numeric geometry change. Review of the historical analytic design formulas reproduced all 20 nominal/edited volume values exactly in arithmetic. Reuse those formulas and the independent YAML parameter defaults, tolerance and presentation values in the existing Python tests; retain every original edit and physical assertion. Expand the two verification specifications with the actual requirements and limits. Final full qualification required. The initial diagnostic ran the consumers as well as the insert; those runs were useful to expose any model/assembly regressions but repeated work is avoidable in future count-only studies.

Accepted on DEV through PR #276. Exact full head 52c7aff0665df38609c8be8da1d8b0bf87f9f844 passed 48307999382; merged DEV dd40502509acdd996504ab64fa02fb981cf9fde4 has the identical tree. Permanent primary 48308447083, independent qualification 48308466500 and cleanup 48308451642 passed (no automatically selected models due to the existing process-disabled owner policy). See [final review](../history/reviews/step0024-mft-corner-quality.md).

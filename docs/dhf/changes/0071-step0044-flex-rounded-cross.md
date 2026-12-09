# Change 0071 — Flex Bench Dog rounded cross

Step0044; #260, #133 A04. Base 1a965714b83c9446920ee3a631a6239150ea8ccb, CBPF S128.

## Objective

First qualify the geometry-preserving part of the maintainer's proposed slot redesign: radius on the four reentrant XY polygon corners before extrusion and subtraction, not four numeric solid-edge picks after cutting. Evaluate semantic TOP selection for the head chamfer independently of the new slot roof. Keep the 16 mm slot depth and highest cut point Z=-4, all exterior dimensions, logo, Free/Installed rule, and six parameters. The proposed rounded upper termination changes geometry and remains a separate diagnostic pending independent design evidence and acceptance; do not modify the nominal STEP or numerical expectations in this equivalence step.

## Acceptance

- Public CBPF syntax only, one rounded cross extrusion, same native cut; verify native sketch fillet witness in place of solid fillet.
- Existing independent nominal Free STEP, 10 individual dimension edit/restore states and Installed enable/save/reopen/disable with independent volume and logo checks. Include every actual consumer if present; owner dependencies must be reviewed.
- No relaxation of tolerances or changes to configuration, pin, process or publication. If the reentrant sketch geometry does not pass, retain the accepted model and identify the specific gap rather than hiding numeric picks or changing the design.
- Full exact qualification, permanent gates, separate retrospective. A later rounded root candidate must derive its own independent geometry; no claim that equivalent cross rounding proves rounded root geometry or strength.

Declared downstream consumer: Simple MFT Assembly, whose Installed dog uses this reusable definition. Explicitly include it in full work-branch qualification; no changed assembly expectations.

Exact full run 48377301400 rejected the separate TOP selector in both owners: INVALID_EDGE_SELECTION, Expected one exact top face. Restore the accepted head chamfer selection for the isolated cross-rounding test. Do not infer concave sketch failure from this separate selector error.

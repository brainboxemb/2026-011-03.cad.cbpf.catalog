# Change 0029 — Plate verification specification and corner checks

Catalog step0007, issue #202. Authorized 2026-12-09.

## Objective

Review Plate using the accepted verification specification convention.
Check the corner fillets directly as well as by the volume formula.

## Acceptance

- Preserve CAD source, seven user inputs, original nine parameter edits
  and numerical limits.
- Add an all-seven-input regression edit. Check the four quarter-cylinder
  corners and four complete bore walls at nominal and edited dimensions,
  including clear bore axes, using the existing test helpers.
- Document independent expected geometry, methods, actual test functions,
  limits and evidence. Explicit model and regression groups in ci.yml.
- Select only plate on the work branch; retain process:false on DEV.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or shared infrastructure changes.

## Status

Accepted on DEV via PR #203 at 2d143201de4590adfd99eca7df5d86b9e0fc5e2a. Regression, full and both permanent gates passed. See the [final review](../history/reviews/step0007-plate.md).

Regression candidate f56374be2ac62d978ef3bf366899a22ba324c12f passed [48244834766](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244834766): one model, one combined edit, no failures, CAD build and verification 1.33 s, total build pipeline 24.39 s. The direct corner checks and the nominal/edited bore checks passed without adjusting the limits. All 18 relative specification links resolve. Full verification uses identical geometry and test files.

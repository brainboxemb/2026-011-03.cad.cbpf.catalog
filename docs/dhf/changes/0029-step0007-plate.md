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

In progress.

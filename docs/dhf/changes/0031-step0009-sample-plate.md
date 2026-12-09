# Change 0031 — Sample Plate verification specification and corner checks

Catalog step0009, issue #208. Authorized 2026-12-09.

## Objective

Review Sample Plate using the accepted verification specification convention.
Check its rounded corners directly and add a short combined regression test.

## Acceptance

- Preserve CAD source, three inputs, all four original edit/restore
  states, numerical limits and the independent STEP reference.
- Refactor only the shared model-local assertions; add an all-three-input
  combined edit and direct checks of the four R6 quarter-cylinder corners.
  Preserve the bore and boss checks.
- Retain the single default drawing declaration and existing drawing
  export checks. Document what the drawing checks do and do not prove.
- Explicit model and regression groups; select only sample-plate on the
  work branch and retain process:false on DEV.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or shared infrastructure changes.

## Status

Accepted on DEV via PR #209 at 6297d2104ae1dfd21fad94c3981b19460e0603c1. Regression, full and both permanent gates passed. See the [final review](../history/reviews/step0009-sample-plate.md).

Regression candidate 90419b8809e99c558c7b532329933ebed8d2a5a9 passed [48246696639](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246696639): one model, one combined edit, direct corner and bore checks, independent STEP comparison and drawing export. CAD build and verification 4.09 s, total build pipeline 22.30 s. All 21 relative links resolve. Full verification uses identical geometry, drawing declaration, reference and test files.

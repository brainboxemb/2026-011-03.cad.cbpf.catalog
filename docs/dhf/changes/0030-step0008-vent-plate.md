# Change 0030 — Vent Plate verification specification and coverage

Catalog step0008, issue #205. Authorized 2026-12-09.

## Objective

Review Vent Plate using the accepted verification specification convention.
Exercise all twelve inputs and check the rounded corners directly.

## Acceptance

- Preserve CAD source, twelve inputs, all twelve original edits and
  numerical comparison limits.
- Add independent length, width and radius edits, plus an all-input
  combined regression change. Keep the existing slot face-coordinate
  and multiplicity checks.
- Check all four quarter-cylinder corners at nominal and edited dimensions
  using the same functions as Plate. Use independent dimensions and formula.
- Document actual test functions, selection and limitations. Explicit
  model and regression groups; select only vent-plate on the work branch.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- Keep process:false on DEV; no publication, MAIN, EXP or shared
  infrastructure changes.

## Status

Accepted on DEV via PR #206 at e1f2ae4abf468acfc7f76f09f86ea937436328b7. Regression, full and both permanent gates passed. See the [final review](../history/reviews/step0008-vent-plate.md).

Regression candidate 2eefee5d76cffbc7de1579f759dc3665519d0cfa passed [48245784797](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245784797): one model, one all-input combined edit, no failures, CAD build and verification 1.50 s, total build pipeline 21.40 s. All 19 relative specification links resolve. Independent geometric calculation confirms positive clearance between openings and rounded plate boundaries in every tested state. The full candidate retains identical CAD and executable test files.

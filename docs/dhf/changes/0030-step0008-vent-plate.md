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

In progress.

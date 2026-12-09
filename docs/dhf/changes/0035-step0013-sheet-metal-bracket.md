# Change 0035 — Sheet Metal Bracket verification specification and selection

Catalog step0013, issue #220. Authorized 2026-12-09.

## Objective

Complete the basic-model verification review using the accepted
specification convention. Retain all established sheet-metal checks.

## Acceptance

- Preserve CAD source, ten inputs, nominal STEP, all twenty existing
  parameter transactions, edited-thickness persistence and numerical limits.
- Independently recalculate the corner extension, hem volume increase and
  four bend allowances. Distinguish exact geometry checks from directional
  volume assertions and persistence comparisons.
- Explicit model and regression lists in ci.yml. Initially retain all ten
  tests in regression; no independent combined-state geometry oracle exists.
- Document actual test functions, selection and limitations.
- Select only sheet-metal-bracket on the work branch; retain process:false.
- Regression and full pass on S128 before governed merge; check
  permanent DEV gates and record the retrospective.
- Semantic edge-selector adoption #5 remains separate. No publication,
  MAIN, EXP or shared infrastructure changes.

## Status

In progress.

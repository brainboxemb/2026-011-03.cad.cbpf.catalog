# Change 0028 — CSG Cube verification specification

Catalog step0006, issue #199. Authorized 2026-12-08.

## Objective

Review CSG Cube using the accepted verification specification convention.

## Acceptance

- Preserve CAD source, single editable size, expected volume, forbidden
  derived parameters, existing Python tests and numerical limits.
- Independently recalculate the mathematical volume integral.
- Describe the nominal and two edited states, actual test functions,
  execution and limitations. Do not claim direct bore or sphere inspection.
- Explicit model group includes both scale edits; regression selects scale-up.
  Keep process:false; select only csg-cube on the work branch.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or general infrastructure changes.

## Status

In progress.

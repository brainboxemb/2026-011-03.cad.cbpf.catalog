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

Accepted on DEV via PR #200 at 76952c5e5d1a30a51a4ebf07bd373aeddced1d8d. Regression, full and both permanent gates passed. See the [final review](../history/reviews/step0006-csg-cube.md).

Independent numerical quadrature at 50 mm returned 36,621.83544347811 mm³, differing from the retained oracle by less than 0.00001 mm³. All 15 relative links resolve. Regression candidate c22bdacb3ff322e27d781c2e5fddecf9da5d66e0 passed [48158343316](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48158343316): one model, one scale-up edit, no failures, CAD build and verification 3.42 s, total build pipeline 20.78 s. The full candidate retains identical model and test files.

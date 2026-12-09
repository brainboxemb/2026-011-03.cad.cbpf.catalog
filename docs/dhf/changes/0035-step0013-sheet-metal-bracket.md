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

Accepted on DEV via PR #221 at 4eb363ef091a89e8021bf52ee088e5f00a9d7689. Regression, full and both permanent gates passed. See the [final review](../history/reviews/step0013-sheet-metal-bracket.md).

Regression candidate 70f0033d79addcb3f2b4fe0db673bf2f4aca50fd passed [48251543487](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251543487): all ten tests, 20 parameter edits, edited thickness reopen, bend radii and flat-pattern allowance checks, and nominal STEP comparison passed. CAD build and verification 6.56 s, total build pipeline 23.63 s. All 21 relative links resolve. Full verification retains identical CAD, reference and test files.

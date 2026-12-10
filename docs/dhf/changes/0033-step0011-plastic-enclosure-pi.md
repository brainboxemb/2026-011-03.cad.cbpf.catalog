# Change 0033 — Plastic Enclosure Pi verification specification

Catalog step0011, issue #214. Authorized 2026-12-09.

## Objective

Review Plastic Enclosure Pi using the accepted verification specification
convention and add an explicit combined regression test.

## Acceptance

- Preserve CAD source, five parameters, six existing edit/restore
  states, material, appearance, numerical limits and restored STEP.
- Share the existing model-local assertions between the cumulative
  sequence and a combined edit of all five inputs. Reuse the independent
  fifth-state expectation, not a measured candidate value.
- Document the nominal geometry, actual checks, test functions and
  limitations. Distinguish the historical seven-state reference
  comparisons from the current nominal STEP comparison.
- Explicit model and regression groups; select only plastic-enclosure-pi
  on the work branch; retain process:false on DEV.
- Regression and full verification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or shared infrastructure changes.

## Status

Accepted on DEV via PR #215 at 80e12538171c9c90ad7b3f987cef6bb63ef186f4. Regression, full and both permanent gates passed. See the [final review](../history/reviews/step0011-plastic-enclosure-pi.md).

Regression candidate bb9b3e0f7ea138e7bd3899fe72f5e9c459b6432f passed [48249229558](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48249229558): one combined five-input edit, preserved independent fifth-state volume, presentation and nominal STEP comparison passed. CAD build and verification 11.41 s, total build pipeline 26.61 s. All 21 relative specification links resolve. Full verification uses identical geometry, reference and test files.

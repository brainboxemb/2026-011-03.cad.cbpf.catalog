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

In progress.

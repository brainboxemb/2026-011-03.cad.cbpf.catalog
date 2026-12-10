# Change 0032 — Plastic Enclosure verification specification and test selection

Catalog step0010, issue #211. Authorized 2026-12-09.

## Objective

Review Plastic Enclosure using the accepted verification specification
convention and separate full and regression parameter tests.

## Acceptance

- Preserve CAD source, accepted literal XY positions, support-normal
  association, nominal STEP, four inputs and numerical limits.
- Move the eight existing single-body YAML edit/restore checks to
  model-local Python using the same measurement and face-check helpers.
  Independently derive shell, lip and feature volume; match every old
  expected state exactly, including all hole centres and plane intervals.
- Add an all-four-input combined regression edit. Preserve the nominal
  YAML contract and command inventory. The single-body YAML runner did
  not save and reopen edited states; do not claim new persistence proof.
- Explicit model and regression groups; select only plastic-enclosure on
  the work branch; retain process:false on DEV.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- Upstream associative XY placement #210 remains deferred. No publication,
  MAIN, EXP or shared infrastructure changes.

## Status

Accepted on DEV via PR #212 at f41929111bd62beff149a3921c74a78173b0cb40. Regression, full and both permanent gates passed. See the [final review](../history/reviews/step0010-plastic-enclosure.md).

Regression candidate aa47439fb563ffd6e5c7ebbf8a0df1e1ae5c2b3f passed [48247729296](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247729296): one model, one four-input combined edit, nominal STEP comparison passed, no failures. CAD build and verification 9.17 s, total build pipeline 27.51 s. Independently calculated volumes match all eight original YAML edit rows exactly (maximum difference zero); all 20 relative links resolve. The full candidate retains identical CAD, reference and test files.

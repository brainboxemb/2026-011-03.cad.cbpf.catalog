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

In progress.

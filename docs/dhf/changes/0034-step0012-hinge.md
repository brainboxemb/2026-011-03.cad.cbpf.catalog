# Change 0034 — Hinge verification specification

Catalog step0012, issue #217. Authorized 2026-12-09.

## Objective

Review Hinge using the accepted verification specification convention.
Preserve the complete joint-motion test, including persistence and limits.

## Acceptance

- Preserve CAD source, supplied JSON/SC, all YAML expectations and limits.
- Independently derive leaf union volume and transforms at 0, 60, 90
  and 180 degrees; match all existing expected bounds.
- Document nominal pose, actual joint checks, all six drive requests,
  save/reopen, restore, test functions and mode behavior.
- Do not invent parameter tests. Full and regression use the same
  model-owned joint_motion sequence; no generic runner changes.
- Select only hinge on the work branch; retain process:false on DEV.
- Regression and full pass on S128 before governed merge; check
  permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or shared infrastructure changes.

## Status

In progress.

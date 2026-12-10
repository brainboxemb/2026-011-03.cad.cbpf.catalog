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

Accepted on DEV via PR #218 at 10e2fea427f4202e8864ecf86ecaf87277778b2e. Regression, full and both permanent gates passed. See the [final review](../history/reviews/step0012-hinge.md).

Regression candidate c4aa2c9523802ecfae2bb04d011fcef745a08d4b passed [48250530355](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250530355): both leaves, six joint drives, limits, edited save/reopen and restored original pose passed. CAD build and verification 1.04 s, total build pipeline 19.63 s; joint-motion phase 0.19 s. Independent numerical integration gives 5576.406766230662 mm³ per leaf; rigid transforms and bounds agree with all four distinct expected angles. All 16 relative specification links resolve. Full verification retains the identical model and contract.

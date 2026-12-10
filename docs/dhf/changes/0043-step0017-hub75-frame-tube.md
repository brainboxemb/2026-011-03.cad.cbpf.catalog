# Change 0043 — HUB75 Frame Tube verification specification

Catalog step0017, [issue #248](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/248).

## Objective and acceptance

- Preserve the one-extrusion annular cross section, all three length edits, independent volume and wall/bore checks, presentation and tolerances.
- Read nominal dimensions, wall geometry and limits from the existing YAML, calculate the annular area independently and check each changed length. Explicitly select the existing test for full and regression.
- Document SOURCE.md in a reference README. Preserve the historical note and identify the current one-extrusion sketch separately. No fabricated parent document or STEP reference.
- Keep CAD, expected YAML, dependencies and activation unchanged. Qualify regression and full, measure actual costs and follow normal DEV integration and final review.

## Status

Regression [48278829391](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278829391) passed at `5072f6e4934d17b188ed80bc64290fbcd738173c`: one test, three length edits, wall/bore and presentation checks. CAD 1.51 s, pipeline 12.66 s, CI job 23 s. All ten relative links resolve; CAD, expected YAML and retained SOURCE.md unchanged. No construction change warranted. Full [48278998894](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278998894) passed, exact head 4db87f56c366e0fd019d93966604f65de075417e: 1.19 s CAD, 15.11 s pipeline, 23 s job. Accepted via #249 at 82310d1dd9152ce826bd095802e43d5475ac833c, permanent DEV gates passed. See [final review](../history/reviews/step0017-hub75-frame-tube.md).

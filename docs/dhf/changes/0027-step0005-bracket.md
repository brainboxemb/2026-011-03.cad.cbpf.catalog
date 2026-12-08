# Change 0027 — Bracket verification specification and parameter coverage

Catalog step0005, issue #196. Authorized 2026-12-08.

## Objective

Review Bracket using the accepted Bolted Flange specification structure.
Preserve the model and strengthen its parameter verification.

## Acceptance

- Preserve CAD source, eight existing inputs and numerical limits.
- Retain seven cumulative edits; add a separate height edit and a combined
  regression edit of all eight parameters. Calculate all expected volumes
  from the independent L-section formula.
- Apply the same bore-wall and axis-clearance checks at nominal dimensions
  as after edits. Retain nominal hole centres and command counts.
- Explicit model and regression groups in the model's ci.yml; keep
  process:false and select only bracket on the work branch.
- Record the actual shared test functions, expectations and limitations.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or general infrastructure changes.

## Status

Accepted on DEV via PR #197 at d6cece0de7fe4a679c63f0be88a093db72c8d299. Regression, full and permanent gates passed. See the [final review](../history/reviews/step0005-bracket.md).

Regression candidate 70492ebe5209711b4c3e9c7a5f09b154c718b411 passed [48153842496](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48153842496): one model, one combined edit, no failures, CAD build and verification 1.11 s, total build pipeline 17.83 s. All 18 relative specification links resolve.

# Change 0026 — Wall Hook structure and verification

Catalog step0004, issue #193. Authorized 2026-12-08.

## Objective

Separate drawing authoring from model geometry and use the accepted Bolted
Flange verification specification structure.

## Acceptance

- Extract the drawing declaration unchanged into a uniquely named local helper.
  The original component remains the model root; no duplicate model build.
- Keep the nominal geometry, parameters, STEP reference and numerical limits.
  Preserve eight existing edit/restore checks. Add one combined regression
  edit with expected volume calculated independently from the reference.
- Document actual checks, shared functions, execution modes and evidence gaps.
  Check drawing export without claiming full drawing content verification.
- Run regression and full verification explicitly for Wall Hook at S128.
  Keep process:false on DEV, and leave all other model configurations unchanged.
- No infrastructure changes, publication, MAIN promotion or EXP changes.
  Integrate through /merge and record a post-acceptance review.

## Status

Accepted on DEV via PR #194 at 952994f1c6e02ab7758dfc157f5f615674b3f6d5. Regression and full model checks passed on the explicit Wall Hook candidates. Permanent DEV checks passed without selecting the parked Wall Hook. See the [final review](../history/reviews/step0004-wall-hook.md).

Regression candidate `0d56b17c9951bca0accaaa9c22cbafa6a07c470a` passed [48150767496](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48150767496): one native variant, one combined edit, independent STEP comparison and drawing artifacts, 9.40 s CAD build and verification / 25.15 s total build pipeline. The full candidate will retain identical model, verification and drawing files; only the branch's verification mode changes.
 
Maintainer clarification at 20:20 UTC: use concrete timing terminology in AGENTS.md and reports; do not rename machine-readable metrics in this model delivery.

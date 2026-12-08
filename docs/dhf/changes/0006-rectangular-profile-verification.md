# Issue #10 — Rectangular profiles, second bounded replacement

## Purpose
Extend the now accepted profile verifier from the glazing to the remaining
explicitly rectangular display components. Do not invent a generic bounds-only
shortcut. Each physical profile is an independent design expectation.

## Scope
- V1: two plywood side boards (12 × 100 × 362 mm), rear board
  (868 × 9 × 374 mm), five BASIC panel envelopes.
- V2: shelf (844 × 110 × 12 mm), two lower dividers (12 × 110 × 70 mm),
  five BASIC panel envelopes.
- Each panel: 159.7 × 14.5 × 319.71 mm, 160 mm pitch; independent world
  positions use the retained design datums (center Z 193/275 mm).
- 16 additional physical profiles, 26 total across both displays.
  Preserve rounded boards, V2 hand slots, brackets and source correction.
  No compiler, tool, common verifier, model geometry, tolerance or asset change.
- Qualify exactly the two owners, not the entire catalog in the PR.
  Use the existing accepted complete independent profile verifier.

## Prior evidence and expected effect
The paired S119 reports from 47866080365 show six additional direct comparisons
of these rectangular components, totaling 72,650,712 bidirectional samples.
If the new profiles pass, the pair should retain 9 sampled RPCs (including
the historical V2 correction), compared with 21 before #111.
This is a work-count target, not a wall-time promise.
Independent CadQuery 2.8 generated and STEP-reimported all 16 proposed
rectangular solids; all passed the exact accepted profile verifier locally.
No claim of native qualification from this diagnostic.

## Acceptance
- [x] Both complete native display qualifications pass, all 26 physical
  profile pairs pass with both actual and immutable reference evidence.
- [x] Remaining sampled checks and historical correction pass; all 52 native
  edits and 12 edited reopens retained.
- [x] Check sample counts and profile timings, report comparable scope.
- [x] Merge by policy only after the actual qualification.

## Accepted evidence — 2026-12-07

PR [#112](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/112),
exact head `7008fbe53711246d24438073fa7a36dfc8c43135`, full focused
[CI 47876494358](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47876494358)
passed both owners: 26/26 profile pairs, 49/49 bodies, 52 edits, 12 edited
reopens, historical correction passed. Remaining sampled RPCs 9 vs original
21; 108262968 samples vs original 246960528 (56.16% eliminated).
Profile phase 0.1473s; remaining compare 102.69s; native wall 213.60s.
Independent runner/scope, not a controlled wall-time gain. Merged by policy
into DEV `5cc56a3ea776293b521c5839669922185efebfb9`.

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
- [ ] Both complete native display qualifications pass, all 26 physical
  profile pairs pass with both actual and immutable reference evidence.
- [ ] Remaining sampled checks and historical correction pass; all 52 native
  edits and 12 edited reopens retained.
- [ ] Check sample counts and profile timings, report comparable scope.
- [ ] Merge by policy only after the actual qualification.

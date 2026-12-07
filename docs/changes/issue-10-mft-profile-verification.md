# Issue #10 — Direct MFT right-extension and GuideRail profiles

## Scope
Start from actual S121 consumer evidence #115; this isolated dependent
candidate must not be merged before that pin/model is accepted on DEV.
S121 focused run 47880199845 measured 7 inspect.compare calls / 62.84 s,
native wall 121.12 s. Three calls are unnecessary for the following reasons.

- The right extension is a plain 195 × 555 × 18 mm board. Verify both
  candidate and historical reference against its independently specified
  rectangular drawing (12 edges, 6 faces, 1948050 mm³).
- GuideRail is a fixed measured 59-vertex Festool cross section, original
  data blob bdc9595202ad73b0c62f4d421bde38aafe915481. Independently calculated
  shoelace area 446.7737 mm², length 800 mm, volume 357418.96 mm³,
  177 edges and 61 faces. Translate the original source coordinates to
  the explicit assembly datums X321.9, Z18, Y[-400,400]. Verify the entire
  boundary of both solids using the already accepted profile verifier.
- Historical FlexBenchDog is known intentionally different after the
  approved logo and Installed state; the old sampled comparison was
  recorded but never a pass assertion. Keep original STEP blob, exact
  historic closed/bounds/volume signature, current independently expected
  Installed geometry and 11 explicit logo surface checks. Link the old
  diagnostic evidence instead of repeating it every run.
- Retain all other source comparisons, all 11 bodies, contacts, 40/40/21
  openings, four root edits and the 17-region left-rail discrepancy.
  Do not lower tolerances or modify any geometry, engine or reference.

The two former direct profile comparisons executed 20,399,900 sample
points combined; the old dog sampled another 128,874. Expected remaining
sampled calls: four, not seven. Time gain must be measured.

## Acceptance
- [x] Full targeted actual S121 MFT qualification, both profile pairs
  accepted independently, exact original reference and all other checks.
- [x] Inspect actual phase times and RPC counts; no runner-controlled claim.
- [ ] Requalify exact reconciled candidate after #115 and #116.
- [x] Keep existing global full qualification rules.

## Diagnostic result
Run 47882457668 passed at e1b82b7d. 216 build tests, 11 closed bodies, all four edits, both independent profiles. Sampled calls 7 to 4, eliminating 20,528,774 points from original run. Native 121.117 to 67.025 s; summed compare 62.837 to 29.675 s. Different runner, not controlled timing. Reconcile onto bbf76692 (S121/Hinge), without changing model or root pin.

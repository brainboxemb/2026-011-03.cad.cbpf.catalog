# Issue #10 — Verify complete independent MFT worktop drawing

## Scope
The standalone Simple MFT and assembled worktop repeat dense comparisons
of the same source design. The worktop has an independently specified
805 × 555 × 18 mm chamfered perimeter, 51 surviving round 20 mm holes,
and eight 24 mm wide slots with 80 mm center spacing. Use the actual
complete 2D boundary rather than a distance field.

Extend the existing straight/circular-arc profile verifier with explicit
full-circle internal cut loops. A closed circle has arbitrary seam
azimuth; prove its entire analytic cylinder, exact circumference, radial
location, cap plane and straight axial seam instead of requiring a fixed
native seam vertex. Keep complete face/edge inventory and original tight
geometry and volume tolerances. No relaxed comparison fallback.
Allow exactly one explicit independent profile in the existing single-body
STEP gate. Retain the immutable historical STEP and compare both bodies
against the same independent drawing. All other parameter/presentation,
material, cylindrical-wall and edited-state checks remain.

Independent counts: 8 outer line segments, 51 full circles, 8 × 4 slot
segments; 93 faces, 273 edges, 182 vertices when each full circle has one
native seam. The expected volume is 7397527.729135619 mm³. Full native
qualification must prove the actual API seam representation, not a mock
assumption. The existing #115 S121 pin qualification is not interrupted;
this first standalone proof uses the unchanged accepted catalog pin.
The assembly should reuse the same independent drawing only after success.

## Acceptance
- [ ] Positive and mutation tests with a displaced circle at equal volume
  and bounds; seam azimuth invariant, incorrect length/position rejected.
- [ ] Existing build tests and full native standalone Simple MFT proof:
  original candidate/reference complete topology and independent drawing.
- [ ] Preserve every original edit check and reference byte.
- [ ] Record measured RPC/phase differences; integrate only after
  reconciliation with the accepted S121 pin and pending profile changes.

## Native diagnostic and shared worktop

Run 47883523033 at a99a29bd passed 220 tests and exact standalone profile on S119, including all seven edits; zero sampled calls, native 18.773 s, host 35.276 s, reference profile 0.873 s. Reconcile onto accepted S121/Hinge/#118 at 93e62241. The actual MFT assembly uses the same component at identity placement and default thickness 18 mm. Reuse its independent owner-local worktop profile in the assembly verifier, with an explicit identity/default-datum check; no modeling imports, no candidate-derived geometry. Require both exact full cases; the assembly retains all four edits, its two other profiles, original left-rail discrepancy and two long-rail comparisons. Expected sampled assembly calls: 3 instead of 4.

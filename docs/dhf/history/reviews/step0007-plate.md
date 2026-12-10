# Step0007 — Plate verification specification and corner checks

Accepted on DEV on 2026-12-09. Issue #202, Change 0029, PR #203.

## Result

Plate follows the accepted Bolted Flange specification structure. All 18
relative links resolve. CAD source, seven user inputs, original nine
parameter edits and numerical limits are unchanged.

The four rounded corners are now checked directly: cylinder radii,
centres, quarter-cylinder areas, axial centres and outward angular
directions. The nominal mounting holes are checked for complete walls
and clear axes as well as positions. The edited-state checks use the
same shared verification functions. The new combined regression edit
changes all seven inputs at once. The full test performs ten edits.
Independent volume: 57,955.04440784613 mm³ nominal, 88,537.38082227994 mm³
after the combined change.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | f56374be / [48244834766](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244834766) | 1 variant, 1 edit, passed | 1.33 | 24.39 |
| Full | c8e6c6b6 / [48245012783](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245012783) | 1 variant, 10 edits, passed | 2.47 | 19.49 |
| DEV build | 2d143201 / [48245135704](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245135704) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | 2d143201 / [48245154221](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245154221) | 32 Pages module tests passed; no active affected model | — | — |

Candidate and merged tree: e1650b9ca5d6ac9efb0aa09974371e2295b27369.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft
0.57.0 / v0.3.13. Plate was selected explicitly on its work branch and
remains process-disabled on DEV. Only Bolted Flange remains active.
Permanent checks are not additional Plate geometry evidence.

## Work review

The implementation PR opened at 06:34:36 UTC. Regression passed at
06:35:15 and full verification at 06:36:25. The governed merge completed
at 06:36:53; both permanent gates passed by 06:37:33.
No failed qualification runs or changes to comparison limits.
Active labor was not measured. The elapsed interval includes automated
checks and review. Existing verification helpers were sufficient; no
framework changes or model-specific workarounds were needed.

## Remaining work

Bore rays check the axes, not the entire opening. Cylinder measurements
do not establish every edge transition. Arbitrary parameter ranges,
edited-state save/reopen and independent STEP comparison are not
qualified. No publication or changes to MAIN or EXP. Vent Plate is next.

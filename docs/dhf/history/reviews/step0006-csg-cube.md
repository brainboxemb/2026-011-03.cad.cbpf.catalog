# Step0006 — CSG Cube verification specification

Accepted on DEV on 2026-12-09. Issue #199, Change 0028, PR #200.

## Result

The specification follows the accepted Bolted Flange structure. All 15
relative links resolve. CAD source, single editable size, forbidden derived
parameter names, numerical expectations, tolerances and both Python tests
are unchanged. Both independent scale edits are explicitly selected for
the full test; scale-up is the regression edit. No redundant combined test
is needed for one input.

The independent quadrature returned 36,621.83544347811 mm³, compared with
the retained expectation 36,621.8354519 mm³ (difference 0.00000842189 mm³).
The existing ±1 mm³ limit remains unchanged.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | c22bdacb / [48158343316](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48158343316) | 1 variant, 1 edit, passed | 3.42 | 20.78 |
| Full | dbd7ab03 / [48158545134](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48158545134) | 1 variant, 2 edits, passed | 4.35 | 19.97 |
| DEV build | 76952c5e / [48244092512](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244092512) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | 76952c5e / [48244113643](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244113643) | 32 Pages module tests passed; no active affected model | — | — |

Candidate and merged tree: 4964c633baa6db97119b8a7c1d754eeff8f6821a.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0
/ v0.3.13. Only Bolted Flange is active on DEV; CSG Cube was explicitly
selected on its work branch and remains process-disabled. Permanent gates
do not constitute additional CSG Cube geometry evidence.

## Work review

The implementation PR opened on December 8 at 20:50:24 UTC. Regression
passed at 20:50:57; full tests passed at 20:51:58. The governed merge
completed on December 9 at 06:29:04 UTC and permanent checks passed at
06:29:35. No failed qualification runs. The overnight interval between
user turns is not active work; active labor was not measured.

## Remaining work

Bounds and volume do not prove the individual sphere or trimmed bore
surfaces. Edited-state persistence, arbitrary input sizes and independent
STEP comparison are not qualified. The previous chat report understated
the quadrature difference; the exact difference above is authoritative.
No infrastructure or publication changes. Plate is next.

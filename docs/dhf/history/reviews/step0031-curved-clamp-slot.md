# Step0031 — Curved slot investigation and clamp lip verification

Accepted verification-only change on DEV, 2026-12-09; #296, Change 0058, PR #297.
Curved-slot adoption rejected at S128; upstream CBPF #791.

## Result

Both proposed native curved-slot constructions pass nominal geometry but
fail the first interference edit (0.4 → 0.3 mm). Replacing solid rotation
with a rotated sketch frame produces the same failure. The diagnostic
run directly inspected the solved sketch and its cylindrical faces.

| Quantity | Expected edited | Observed edited |
| --- | ---: | ---: |
| Centerline radius (mm) | 5.85 | 5.85 |
| Outer radius (mm) | 6.85 | 6.80 |
| Inner radius (mm) | 4.85 | 4.90 |
| Lip radius (mm) | 1 | 0.95 |
| Wall width (mm) | 2 | 1.90 |
| Female volume (mm³) | 1074.699295 | 1042.813095 |
| Male volume (mm³) | 1227.708488 | 1195.829368 |

Native sketch reports fully constrained, no failing constraints. The
centerline radius updates through k7, sweep remains 270 degrees, but k13
locates the outer start at fixed X=6.8 mm. No explicit width dimension.
The CBPF translator passes width only as a creator argument, not a
dimension; SolidCraft supports a width dimension role. Exact fix and
regression ownership are tracked in [CBPF #791](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/791).
No engine or library changes here.

Restore accepted four-arc modeling source byte-for-byte. The existing
four edits per variant now also independently check both semicircular
lip radii, centers and areas, and bore angular direction. Reuse the
same face observation and existing axial clearance rays; no extra
parameter transaction. Nominal STEP, expected YAML and tolerances
unchanged. No consumer build expansion needed: active source unchanged.

## Qualification

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| A | 71a008b / 48326571726 | Rejected: first edit | 2.65 | 13.73 |
| B | e0021fc / 48326810091 | Rejected: same failure | 1.61 | 15.55 |
| C | 7da9031 / 48327075153 | Diagnostic confirms wrong width | 1.82 | 15.80 |
| Final | d73700bc / [48327586701](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48327586701) | Both full cases, eight edits passed | 6.46 | 19.05 |
| DEV primary | 48327925758 | Passed | — | — |
| DEV qualification | 48327960694 | Passed | — | — |
| Cleanup | 48327930284 | Passed | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact qualified head d73700bc6b7910e8f818468c7d0e96dbcddbc6d9 and merged
DEV 6028d15caeb66afc8bcaf225031ca23f91b40369 have identical tree 96e6699c18cdbfdf5b43b5e1812121f3b4ffe7dc.

## Work review

Issue opened 14:38:42 UTC; first PR 14:39:41, final run complete
14:45:12; merge and permanent checks followed. Three deliberate failed
experiments, all on the same two actual variants, no assembly wasted.
No active labor measurement. One unsuccessful 404 lookup of an
incorrect API documentation path was corrected by tree inspection.
Retain existing four-arc source until the library fix is accepted.
Next: evaluate public Tube for purchased HUB75 frame tube (A07);
separately review clamp source structure and semantic finishing.
No publication, process flag or pin change.

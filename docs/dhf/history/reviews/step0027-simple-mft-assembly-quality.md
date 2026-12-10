# Step0027 — Simple MFT assembly source quality

Accepted on DEV on 2026-12-09; #284, Change 0054, PR #285.

## Result

The eleven original physical bodies, poses, material, linked definitions and
40/40/21 rail openings are preserved. Installation is grouped in five
private methods with named datums, rail-owned dimensions and explicit
worktop layout. Guide X=414 is its center, not its origin.
The old specification overstated edited pose and interference coverage.
All eleven frames and envelopes and complete interference are now checked
after each of the same four root edits. All original geometry, independent
profile/STEP, volume, bore and logo checks remain. No tolerance or reference
change. Presentation and baseline reopen are checked separately; individual
edited states are not reopened.

## Qualification

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| Source only | 47fabb3 / [48313864462](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48313864462) | Four edits passed | 64.17 | 75.97 |
| Final | 207d171b / [48314313135](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48314313135) | Four edits, added pose and clearance checks passed | 51.97 | 65.41 |
| DEV primary | 48314675656 | Pages tests passed, no automatic CAD owner | — | — |
| DEV qualification | 48314693016 | Pages tests passed, no automatic CAD owner | — | — |
| Cleanup | 48314679995 | Passed | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact qualified head 207d171b34398ba8c6fcb5002d1090e9ae458178 and merged
DEV 0dcfa839844ee9fa31f2f3d749f5a65d998f7a1d have identical tree c975ecd2d5632de0b10ee7a092f93eb87245166f.

## Performance review

| Operation | Source-only seconds | Final seconds |
| --- | ---: | ---: |
| Four native parameter changes | 24.38 | 19.17 |
| Original STEP import | 6.86 | 5.23 |
| 32 face observations | 2.84 | 2.23 |
| Interference (2 / 6 observations) | 1.88 | 4.02 |

Different EPYC runners prevent causal speedup claims. Native parameter
recomputation dominates; each edit already occurs once. Original STEP
proof uses independent profiles, not generic sampled comparison.
No weakened checks. Follow-up #10 owns performance improvements.

## Work review and limits

Request 13:32:19 UTC; first candidate 13:34:46, source-only run completed
13:36:15; final run completed 13:38:31; merged 13:39:09. No failed run.
Two full runs because the coverage gap was identified after starting the
first; review exact tests before launching full qualification next time.
Retrospective resumed after the maintainer's separate chamfer request.
Active labor not independently measured. No publication or activation.
Chamfer design change #286 is parked separately pending generic CBPF
pattern capability; no worktop geometry change here.
Next: MFT rail corner subassembly quality and reference delta verification.

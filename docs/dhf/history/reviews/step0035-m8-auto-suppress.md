# Step0035 — M8 automatic pattern suppression

Accepted on DEV on 2026-12-09; #305, Change 0062, PR #306.

The reusable rail now uses the public linear sketch pattern with
auto_suppress=True on the exclusive transverse cut. The initial length must
accommodate the pattern (default 250 mm); the short entry explicitly sets
50 mm afterward. Direct initial 50 mm construction is not a requirement.
CBPF #803 was withdrawn after maintainer correction; no library change.
The README and verification specification describe the same contract.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Standalone experiment | 48334076174 | Two cases, 30 edits passed |
| Full consumers | 5a330905 / 48338215598 | Four cases, 37 edits passed |
| Final full | 41c68654 / [48339147302](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48339147302) | Four cases, 37 edits passed |
| DEV primary | 48340043984 | Passed; no model owners selected |
| DEV impacted | 48340071108 | Passed; no model owners selected |
| Cleanup | 48340054599 | Passed |

Exact final head 41c6865415576c69b90c1e17f90a8097928816bd and
DEV 619b93da2760d1a5ad6986e3aa0aba02d1db8f2d share tree
e8ae7ef06518095cb43b970f58fc274a9d3eed47.
CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.

Final CAD build and verification 66.20 s, pipeline 80.19 s. Standalone
28+2 edits, linked corner 3 edits (150→85→175→150, including suppressed
reopen), Simple MFT 4 edits. The actual 50 mm folded rail has one round,
one longitudinal and zero transverse openings, four bends, volume
3951.400313430594 mm³ within existing limits. Independent checks and
reference bytes unchanged. No activation or publication.

The experiment PR opened 15:15:46 UTC; final CI checkout 15:39:53 and CAD
finished 15:41:15; accepted squash 15:44:00. Elapsed events, not measured
active labor. Repeated full qualification followed documentation updates
and concurrent clamp acceptance/review conflicts on build.yml and the
change index. Avoid that overlap by completing one integration before
starting another affecting shared selection files. The initial issue #803
misread the agreed S127 contract; the corrected acceptance intentionally
requires positive initial count. No unsupported direct initialization claim.

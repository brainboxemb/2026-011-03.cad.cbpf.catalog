# Step0017 — HUB75 Frame Tube verification specification

Accepted on DEV on 2026-12-09. Issue #248, Change 0043, PR #249.

## Result

The verification specification documents the 10 mm outside diameter,
8 mm bore, 360 mm nominal length and independent annular area 9π mm².
The existing Python test reads nominal dimensions, wall geometry,
presentation and limits from YAML, retaining all three edits and clear-bore
checks. Both modes select the same existing test. The reference README
links the retained SOURCE.md and distinguishes its historical construction
from the current one-extrusion annular sketch. Ten relative links resolve.
CAD source, expected YAML, SOURCE.md, tolerances, dependencies and activation
remain unchanged. No missing parent assets or STEP file were fabricated.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Regression | 5072f6e4 / [48278829391](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278829391) | Passed, 1 test, 3 edits | 1.51 s | 12.66 s | 23 s |
| Full | 4db87f56 / [48278998894](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278998894) | Passed, same checks | 1.19 s | 15.11 s | 23 s |
| Merge policy | [48279158866](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48279158866) | Passed | — | — | — |
| DEV build | [48279207099](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48279207099) | Passed | — | — | — |
| DEV qualification | [48279225211](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48279225211) | Passed | — | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact full head 4db87f56c366e0fd019d93966604f65de075417e and merged
DEV 82310d1dd9152ce826bd095802e43d5475ac833c have identical file inventories and blob IDs.
Branch cleanup 48279211245 was in_progress at review preparation.

## Work review

Issue opened 10:11:32 UTC; PR opened 10:13:03; regression passed
10:13:34; full passed 10:14:30; merged 10:15:13; permanent build and
qualification complete by 10:15:51. Elapsed from issue creation
4 min 19 s, including CI. No failed qualification. Parameter change
calls total 0.05/0.04 s. No further CAD construction optimization is
justified. No infrastructure or publication changes.

The requested work block began 09:46:01 UTC and covered approved
Corner Bracket optimization, Flex Bench Dog, Guide Rail and this tube.
Elapsed through the tube permanent gates: 29 min 50 s. Active labor
was not separately measured. Do not equate elapsed time with active work.

## Limits and next step

No edited save/reopen, independent STEP or physical material/fit claim.
The component remains process-disabled for permanent DEV. Next proposed
owner: HUB75 Panel (step0018).

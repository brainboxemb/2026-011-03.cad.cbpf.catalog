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

## Follow-up — native assembly presentation, 2026-12-10

Changes [0119](../../changes/0119-mft-exploded-view.md), [0120](../../changes/0120-live-exploded-snapshot.md), [0124](../../changes/0124-mft-view-composition.md) and [0125](../../changes/0125-mft-review-projection.md) add and refine a stored named native presentation. The existing public with_exploded_view API binds eleven exact occurrence targets; physical geometry, four parameter edits and independent reference checks remain intact. The saved design opens assembled. Live selection, screenshot and restoration reuse the existing persistent session, avoiding the invalid save/reopen presentation path.

| PR | Exact full run | CAD / pipeline (s) | Permanent full run | CAD / pipeline (s) |
| --- | --- | ---: | --- | ---: |
| #390 | 48573477837 | 46.93 / 58.20 | 48575105929 | 52.94 / 66.53 |
| #391 | 48575867248 | 63.31 / 81.41 | 48576492316 (52 cases) | 431.08 / 442.62 |
| #395 | 48581037223 | 44.59 / 60.27 | 48581491049 | 53.37 / 68.63 |
| #396 | 48582297251 | 48.87 / 60.26 | 48582771403 | 67.38 / 79.70 |

All listed runs passed. The full catalog run is not an isolated MFT timing. Exact revisions and ordinary/cleanup runs are in the change records. #391's earlier run was superseded by the gallery declaration; no failed CAD run in these changes. First composition and 0124 were technically qualified but visually incomplete. 0125 used the actual image projection to separate the hidden members. Final durable build `8e1d84e1c2e67db73b7c5c3d6768111aa4c68e0a` has the inspected PNG `6590ad7861b45dd2ea692a6835dd5a1bcad77f3e`; the four ordinary PNG and STEP blobs remain identical. All eleven members are identifiable; cross rail partly occluded. Generated Pages route verified, public HTTP not independently checked. No physical disassembly path or manufacturing fit claimed. #45 is closed; template #113 remains separate. Active labor not separately timed. The original source-quality acceptance remains historical; the catalog is now active.

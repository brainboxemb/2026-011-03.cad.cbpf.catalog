# Step0025 — Mounting Rail M8 source quality

Accepted on DEV on 2026-12-09. Issue #278, Change 0052, PR #279.

## Result

| Review aspect | Outcome |
| --- | --- |
| Geometry | Fixed 27 × 18 × 1.25 section, 15 mm opening, R1.25/K0.40, four 90° folds and all complete openings preserved. The historical two-opening delta remains 222.4104647545135 mm³. |
| CBPF construction | Rectangular developed blank with a symbolic Y center; existing independent sketch patterns, physical cuts and native conditional transverse suppression. The proven fixed-direction fold datum is retained rather than creating four additional dependent sketches. |
| Source quality | Build reads in fabrication order through developed section, blank, mandatory openings, optional cut and folds. Physical pitches, station dimensions, slot lengths and complete-profile thresholds are named or derived. The bracket imports the rail-owned section constants instead of duplicating them. |
| Verification | All 28 standard and two short-stock edits, selected edited reopens, native suppression identity, folded profile and original reference checks retained. Specification describes actual dimensions, discrete threshold checks and limitations; all six new relative links resolve. |

The full selected consumer gate includes the bracket and both actual
assemblies. No independent expected YAML, Python test, STEP/reference
asset, material, process flag or toolchain change. Only stock length is
editable. The original fold reference segment is 250 mm; independent
native bend-length checks show the complete bend follows stock length
from 50 to 2000 mm. This is not a continuous manufacturing tolerance
or physical strength claim.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline |
| --- | --- | --- | ---: | ---: |
| Full | 8c77ac47 / [48309631689](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48309631689) | Five cases, 47 edits, all passed | 62.92 s | 78.77 s |
| DEV primary | [48310047176](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48310047176) | Passed; no automatically selected owner | — | — |
| DEV qualification | [48310065653](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48310065653) | Passed; no automatically selected owner | — | — |
| Cleanup | [48310052037](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48310052037) | Passed | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact qualified head 8c77ac4722e5a0a39b2ca3e55090c8e44d194088 and
merged DEV 87a2a1f6987f036d55c589cf29df0a31ac7ba29f have identical
tree 9693a6aa258c3c057af136c0f1d218785572ee9b.

## Performance

| Case | Individual build and verification seconds | Edits |
| --- | ---: | ---: |
| Rail 250 mm | 32.43 | 28 |
| Internal rail 50 mm | 2.83 | 2 |
| MFT corner bracket | 5.02 | 10 |
| MFT corner assembly | 28.06 | 3 |
| Simple MFT assembly | 62.41 | 4 |

Parallel worker times overlap. Three workers, 47 parameter changes
38.02 summed worker seconds, two comparisons 13.54 s. Runtime preparation
9.30 s includes image pull 9.26 s and overlapping wheel preparation
8.05 s. No speedup claimed. Simple MFT remains the dominant worker.

## Work review and limits

Issue opened 13:09:37 UTC, draft PR 13:11:52, full run
13:11:55–13:13:26, merge 13:14:11, permanent qualification completed
13:14:55, cleanup 13:14:57. Elapsed 5 min 20 s to cleanup; active labor
not measured independently. Single full run, no failed qualification or
rerun. The earlier corner review's diagnostic lesson was applied.

The next worktop review should examine actual finished hole count and
consumer-selected material: the current description says 59 holes
although slots absorb eight of the cut circles. This is a separate
documentation/source-quality issue, not a rail geometry defect.
Publication freeze remains unchanged.

# Step0020 — HUB75 Tube Clamp verification specification

Accepted on DEV on 2026-12-09. Issue #263, Change 0047, PR #264.

## Result

Both Free variants retain two editable dimensions, eight cumulative edit
transactions, independent bounds and volumes, the cylindrical seat checks
and both nominal STEP comparisons. The specification now explains the
two interfaces, numeric edit expectations and actual inspection methods.
The seat check measures radius, center, axis, area, axial centroid and
two clear center rays; it does not independently pin the angular midpoint
of the opening or prove every point of the bore unobstructed.

The reference README lists the actual retained SC/JSON/STEP assets and
Git blobs. The moved verification link is repaired; all 17 relative links
in the two updated documents resolve. The historical configuration
description in SOURCE.md is explicitly marked as legacy, not the current
CBPF implementation. No CAD source, expectation YAML, Python test,
binary reference, activation flag, dependency or shared module changed.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Full | 10bd82f8 / [48286822972](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48286822972) | Passed, 2 variants, 8 edits, 2 STEP comparisons, 20 axial center rays | 4.30 s | 18.37 s | 38 s |
| Merge policy | [48287057707](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287057707) | Passed | — | — | — |
| DEV build | [48287091217](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287091217) | Passed | — | — | — |
| DEV qualification | [48287109941](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287109941) | Passed | — | — | — |
| Branch cleanup | [48287095610](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287095610) | Passed | — | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact head 10bd82f8893df14a4da430795bb9647c2136f37e and merged DEV
fae5d1c2592a47e37da979dfd38b979d58da31b5 have identical Git tree
653c586a9316e32acfba6bcafd7a218fe48ca78b.

Full and regression run the same Python edits and nominal STEP comparisons;
no shorter regression group exists. No duplicate focused/regression run
was necessary. Nominal documents are saved; edited states are in memory.

## Work review and limitations

Issue opened 10:57:44 UTC, draft PR 10:59:49, full passed 11:00:35,
merged 11:01:17 and all permanent gates passed by 11:02:00.
Elapsed 4 min 16 s including CI; active labor not measured separately.
No failed qualification or rerun. Two workers, Xeon 6975P-C; model
creation 0.60 cumulative seconds and parameter changes 1.54 cumulative
seconds. No performance gain claimed. Root-documentation CI overhead
remains tracked by #259.

Installed deformation, physical fit and edited save/reopen are not
established. The retained Male SC container is not present locally.
The model remains process-disabled; no activation or publication.
Next owner: Latch, the fixed eight-body source-pose product, not its
retired diagnostic roots.

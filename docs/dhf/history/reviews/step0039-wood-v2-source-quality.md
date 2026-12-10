# Step0039 — Wood V2 source quality

Accepted on DEV on 2026-12-09; #133, Change 0066, PR [#317](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/317).

## Source and decisions

Separated physical cabinet parts, assemblies and material ownership. Removed num() around fixed handle-slot constants, not symbolic parameters. Preserved 18 protected verification/reference/source blobs. Full case covers 26 bodies, 14 parameters, 28 edits and seven edited reopens. Native edit telemetry reported zero recomputed/restored despite passing geometry checks; this review does not certify that telemetry. No geometry or material contract change. No rejected CAD candidate recorded.

## Acceptance evidence

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | 8a51cb38 / [48345339994](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48345339994) | 1 cases, 28 edits passed |
| DEV primary | [48346800263](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48346800263) | Passed |
| DEV impacted | [48346820747](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48346820747) | Passed |

Qualified source `8a51cb38794f238fc2596cfbd3eaadee57251e25`; squash DEV `ab3d2577c5199bff8bab60e19348ba4074f8498b`.
CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
CAD build and verification 50.68 s; total pipeline 61.97 s. Permanent DEV remains restricted to Bolted Flange; these owner tests were explicitly selected in the work branch. No reactivation or publication.

## Chronology

PR opened 16:09:01 UTC; squash 16:15:53 UTC. These are elapsed event timestamps, not measured active labor. No separate active-labor timing recorded.

## Follow-up — V1 and V2 assembly presentation, 2026-12-10

Changes [0121](../../changes/0121-wood-v1-exploded-view.md), [0122](../../changes/0122-wood-v2-exploded-view.md), and [0123](../../changes/0123-display-view-composition.md) add the same four view-only group displacements to the independent V1 and V2 models. The cabinet (including V2 storage members) stays at its datum. Existing panel-recess edit observes the persisted view and independently checks all 23/26 displayed envelopes, volumes, transforms, BOM and restoration/interference. No extra edit transaction or physical change.

| PR | Exact full run | CAD / pipeline (s) | Permanent full run | CAD / pipeline (s) |
| --- | --- | ---: | --- | ---: |
| #392 | 48577445474 | 45.98 / 57.25 | 48578693304 | 35.58 / 51.50 |
| #393 | 48578978056 | 36.30 / 50.85 | 48579426139 | 47.58 / 62.23 |
| #394 | 48580100209 | 84.13 / 95.50 | 48580764391 | 80.23 / 93.05 |

All passed; final paired runs preserve all 52 original edits and 26 named checks. First PNGs were too overlapping; 0123 increases layer spacing and selects an oblique camera. The actual improved images in build `cb74207210e831cdcc4d207561a395267ef71c55` explain the assembly order and V2 storage bays. Two far lower brackets remain occluded. Original assembled PNGs and STEP files are byte-identical. Exact generated Pages links checked, public HTTP independently unverified. #40 closed for assembly-order presentation. Actual glazing hardware and rear mechanical/electrical integration (#38/#39) remain separate. No controlled timing improvement or independently measured active labor claimed.

## Follow-up — detailed panel integration, 2026-12-10

Changes [0126](../../changes/0126-panel-front-orientation.md)–[0129](../../changes/0129-v2-detailed-panel-integration.md) correct the purchased panel front datum and add real Detailed variants of both independent cabinets. Local panel Z=0 now lies at cabinet Y=25 nominal and local +Z points into the cabinet. Odd/even poses follow the existing screen parity. Neither cabinet dimensions nor the Basic STEP references changed. The Detailed geometry derives from the owner-supplied corrected panel source; five linked panel occurrences each own eight actual bodies, not eight separate physical placements.

| PR | Exact full run | CAD / pipeline (s) | Permanent full run | CAD / pipeline (s) |
| --- | --- | ---: | --- | ---: |
| #398 | 48587046037 | 77.51 / 88.70 | 48587865739 | 62.69 / 76.73 |
| #399 | 48589610446 | 72.73 / 88.07 | 48590350447 | 117.25 / 129.02 |
| #400 | 48591078493 | 81.24 / 95.11 | 48591731807 (53 cases) | 502.97 / 514.78 |
| #401 | 48592351713 | 161.10 / 175.62 | 48594859157 | 256.30 / 272.88 |

All passed. The full catalog run is not an isolated display timing. Final four-variant runs retain all 104 cabinet edit/restore transactions and 26 Basic named checks plus both immutable Basic STEP comparisons. V1/V2 Detailed verify 58/61 closed bodies with 23/26 physical placements, all existing parameter states and five/seven selected edited reopens. Change 0128 replaces the 3697-line V1 explicit YAML with 1228 lines; comparison of all 552 placement states gives zero coordinate difference and unchanged other fields. All 306 build tests and all 53 catalog cases passed. V2 uses 1464 lines, including 20 explicit panel translations. No second framework or extra edit transaction.

The first new variant HTML omitted its exploded gallery and old alias because the trusted renderer intentionally requires variant-owned resource metadata. Corrected both model-local declarations in 0129; added one rear-facing capture per variant via the existing stored view. Actual durable build `f16be4ea491db19d1262c12f6a8e96576f3f93fc` has the inspected rear PNGs and exact generated galleries and alias redirects. Nine prior PNG/STEP blobs remain identical; the cabinet partially obscures one outer panel in each rear view. These are assembly overviews, not cable insertion drawings. Public HTTP independently unverified.

Minimum source-derived rear gaps in the retained single-input edit states occur at recess=27: V1 housing/pins 55.5 mm, data 59.73 mm, power 63 mm; V2 66.5, 70.73, 74 mm. Complete SolidCraft interference checks passed even where conservative bounding boxes intersect at bracket width=26. Actual mating plug dimensions, thread/engagement, mounting contact datum and hardware, cable bend radii and access/chain assignment remain unsourced. See #39 for the measurement checklist, #38 for the separate glazing design. No manufacturing tolerance, simultaneous parameter extremes, independent Detailed STEP or electrical access claim.

The four-variant pipeline exceeds the 120 s target. Exact worker reports show the two new Detailed IDs are absent from S121 scheduling weights and both assigned to a single worker. Follow #10 to refresh matching exact-source full/baseline profiles before changing concurrency. No controlled speedup or active-labor timing claimed.

Change [0130](../../changes/0130-detailed-assembly-review.md) adds one named Detailed assembly review per owner to the existing recess=27 edit. All 104 original transactions, 28 named checks, 309 build tests and both Basic STEP comparisons pass in #402 (48596959129, CAD 269.78 s / pipeline 285.52 s). Exact merged source `5954a9e062d974c7092a69961d5b4a2565651950` passed ordinary baseline 48598212582 (54 cases, 152.98 / 165.02 s) and independent full 48598231523 (54 cases, 364.37 / 379.41 s). All 16 display PNG/STEP blobs are unchanged in build `700cc45c2ea0f7f95ebbcdcc5de419f2651b3390`. No extra parameter edit, geometry change or electrical fit claim. Full/baseline raw profiles retrieved at the same exact source for the separate #10 scheduling refresh.

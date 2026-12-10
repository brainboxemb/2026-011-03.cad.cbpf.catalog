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

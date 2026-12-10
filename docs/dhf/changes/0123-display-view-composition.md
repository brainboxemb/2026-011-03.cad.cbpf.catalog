# Change 0123 — Display assembly view composition

Catalog #40. DEV base `3619d4ae42a249c8713320fb5d774cb9f90456ba`; CBPF S128 / SolidCraft 0.57.0. Follow 0121 and 0122 without changing their physical acceptance.

## Objective and limits

Actual V1 and V2 exploded PNG inspection shows the assembly order but the window obscures much of the panel faces and the V2 lower compartment is partly hidden. Improve the existing named presentation by increasing layer separation in world Y and using a more oblique camera. Retain the same four groups, stationary wood frame, default assembled state and existing snapshot/gallery route. The offsets and camera are illustration choices only; no physical geometry, definition, parameter, reference, tolerance, renderer or CI architecture changes.

## Acceptance

- V1 and V2 full qualification, all 52 existing edit transactions, 26 named checks, all existing reopens and independent STEP evidence. The presentation checks use the new exact offsets and prove all 23/26 displayed and restored body envelopes, unchanged transforms/BOM and interference. No new edit transactions.
- Both assembled PNG and STEP blobs remain unchanged against the prior accepted build (where deterministic). Actual exploded images must improve readability of the glazing, panel layer and cabinet/storage; inspect both before closing #40. No PR publication.
- Exact candidate green and 0122 permanent gates pass before governed integration. Inspect durable DEV artifacts and generated gallery after integration.

## Status

Accepted via #394. Exact candidate `b11e6dbca8a9eec0e02314736577166fb0031077`, full 48580100209: 52 edits, 26 named checks, both independent STEP comparisons; 84.13 s CAD / 95.50 s pipeline. DEV `32811c118a575a00fd900fdaeb5229db68178425`; ordinary 48580737707, full 48580764391 (80.23 s / 93.05 s) and cleanup 48580742343 passed. Build cb74207210e831cdcc4d207561a395267ef71c55; inspected PNGs V1 b0888f3b0e7676471f8bc5d95f50e1976a3f52ea and V2 73447a413282803bcaf187f48803d71019208bda, exact generated gallery. Layers and V2 storage bays readable; far lower bracket pair remains occluded. Both ordinary PNG/STEP blobs unchanged. Issue #40 closed for assembly-order review, not electrical or individual fastener visualization.

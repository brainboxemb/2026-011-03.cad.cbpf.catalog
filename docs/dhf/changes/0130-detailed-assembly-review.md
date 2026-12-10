# Change 0130 — Detailed assembly review verification

Issue #39, following permanent acceptance of 0129/#401. DEV `5302b8ecf26af6912b3e64e401d5884389c60c8d`; retain CBPF S128 / SolidCraft 0.57.0.

## Objective and limits

The existing named Basic presentation checks prove the exact four group moves and all displayed body bounds, but the model observation adapter only resolves single-body placements. Extend the existing adapter to expose the actual bodies of an independently matched multi-body placement. Preserve the existing strict single-body `part(label)` access; never return a fabricated aggregate body. Record label/path/component/body count directly during the independent native placement match, not by guessing body names. Keep the existing model-owned tests and runner. Move each cabinet's existing presentation assertion into its own reusable verification helper, so Basic and Detailed check the same design intent without duplication. No CAD source, camera, physical design, parameter, pin, reference, CI or renderer changes.

## Acceptance

- Unit witnesses: labelled multi-body placements resolve through independently matched occurrence paths, reject wrong component, wrong body count, open/missing/duplicate/unowned body; single-body access remains strict. Shared named edit observation retains evidence from every actual body, not an additional edit.
- V1 Basic/Detailed and V2 Basic/Detailed retain all 104 existing edit/restore transactions, 26 Basic named checks and both independent Basic STEP comparisons. Each Detailed variant adds one named assertion on its existing recess=27 state. Check exact five eight-body panel occurrences and independent connector/housing rear limits and gaps: V1 59.73/63/55.5 mm and V2 70.73/74/66.5 mm (data/power/housing-pins). Check signed frames and 11 mm front clearance. Same model-owned four moves, 58/61 actual displayed and restored body bounds/volumes, unchanged physical transforms/BOM and complete restored interference. No extra parameter edit. Original physical checks and reopens remain intact.
- Full selected owners and build-module tests, independent permanent qualification after governed integration. No production Detailed STEP or electrical mating/access proof claimed. Record added cost and preserve all existing evidence.

## Status

Implemented and merged via #402. Exact candidate `bec6c012e353a2ff895e10ce602ff0f61c6c3e75`, full 48596959129: 309 build tests, 104 original edit/restore transactions, 26 Basic named checks and both independent Basic STEP comparisons, one new named Detailed check per owner (58/61 displayed and restored bodies, signed frames and rear gaps). CAD 269.78 s / pipeline 285.52 s, three workers/six SolidCraft processes. DEV `5954a9e062d974c7092a69961d5b4a2565651950`; ordinary 48598212582 passed (309 build tests, 54/54 catalog cases, baseline CAD 152.98 s / pipeline 165.02 s); independent full 48598231523 passed (309 build tests, 54/54 catalog cases, CAD 364.37 s / pipeline 379.41 s). Exact durable build `700cc45c2ea0f7f95ebbcdcc5de419f2651b3390` and Pages manifest bind this DEV source; all 16 PNG/STEP blobs across the four display variants are identical to the accepted prior build. No new parameter transaction or CAD geometry change. Permanent acceptance complete. Performance remains open #10.

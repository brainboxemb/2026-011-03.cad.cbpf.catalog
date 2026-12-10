# Change 0130 — Detailed assembly review verification

Issue #39, following permanent acceptance of 0129/#401. DEV `5302b8ecf26af6912b3e64e401d5884389c60c8d`; retain CBPF S128 / SolidCraft 0.57.0.

## Objective and limits

The existing named Basic presentation checks prove the exact four group moves and all displayed body bounds, but the model observation adapter only resolves single-body placements. Extend the existing adapter to expose the actual bodies of an independently matched multi-body placement. Preserve the existing strict single-body `part(label)` access; never return a fabricated aggregate body. Record label/path/component/body count directly during the independent native placement match, not by guessing body names. Keep the existing model-owned tests and runner. Move each cabinet's existing presentation assertion into its own reusable verification helper, so Basic and Detailed check the same design intent without duplication. No CAD source, camera, physical design, parameter, pin, reference, CI or renderer changes.

## Acceptance

- Unit witnesses: labelled multi-body placements resolve through independently matched occurrence paths, reject wrong component, wrong body count, open/missing/duplicate/unowned body; single-body access remains strict. Shared named edit observation retains evidence from every actual body, not an additional edit.
- V1 Basic/Detailed and V2 Basic/Detailed retain all 104 existing edit/restore transactions, 26 Basic named checks and both independent Basic STEP comparisons. Each Detailed variant adds one named assertion on its existing recess=27 state. Check exact five eight-body panel occurrences and independent connector/housing rear limits and gaps: V1 59.73/63/55.5 mm and V2 70.73/74/66.5 mm (data/power/housing-pins). Check signed frames and 11 mm front clearance. Same model-owned four moves, 58/61 actual displayed and restored body bounds/volumes, unchanged physical transforms/BOM and complete restored interference. No extra parameter edit. Original physical checks and reopens remain intact.
- Full selected owners and build-module tests, independent permanent qualification after governed integration. No production Detailed STEP or electrical mating/access proof claimed. Record added cost and preserve all existing evidence.

## Status

Reserved. Implementation and qualification pending.

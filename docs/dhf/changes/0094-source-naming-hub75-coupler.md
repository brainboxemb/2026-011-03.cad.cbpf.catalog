# Change 0094 — HUB75 coupler module naming

Issue #351. Complete the ten reusable coupler modules as one coherent source-only group, including their direct frame consumer.

## Scope

Rename the ten mixed-case Hub75 coupler Python modules to lowercase snake_case, update their imports, all plain and patterned entrypoints, direct display-frame imports and live source_files metadata. Keep physical names, public variant IDs, classes, parameters, geometry, owner directories, exact reference assets, toolchain and process flags unchanged. No aliases. Do not mix in the separate source-quality or performance experiments.

## Acceptance and checkpoints

1. Review the ten reusable sources and exact prior 98-file import inventory, including changes 0092/0093. Check flat-root destination collisions. Review the coupler verification specification, independent reference inventory, S128 model-authoring guide and public sketch/solid pattern, mirror, loft, cylinder/cone, hole and symbolic cadmath records and linked examples. Preserve the rounded stock, guide geometry, mounting seats, rail/receiver interface and optional rear details.
2. Rename atomically, change only import tokens and source metadata, preserve identical blobs where possible. Retain the ten historical patterned standalone entrypoints as qualification sources, not new products. Do not edit historical records.
3. Full qualification of hub75-frame-coupler and hub75-display-frame-2panel: ten plain couplers (21 parameter transactions, nine independent STEP comparisons) and five assembly cases including patterned rail/receiver. No reduced coverage or tolerance changes.
4. Review exact head CI; integrate via /merge; verify permanent CI, qualification and cleanup. No publication or promotion. Windows execution separately unverified unless actually run.

## Status

Ten reusable modules renamed atomically, three retain their exact Git blobs. Twenty plain/patterned entrypoints and one direct frame consumer updated; seven renamed modules change import tokens only. Live source_files metadata updated. No case-folded flat-root destination collision. PR #359 full fifteen-case qualification passed (run 48509613977; 21 coupler edits, nine independent STEP comparisons; CAD 122.83 s, pipeline 139.25 s). Integrated at DEV 20f3efa7a567e9cdeede3357b0a89f5ea5d90d6b; CI 48510145377, qualification 48510162525 and cleanup 48510149741 all passed. Windows execution not verified.

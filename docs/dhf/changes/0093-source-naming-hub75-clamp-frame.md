# Change 0093 — HUB75 clamp and display frame module naming

Issue #351. Complete a coherent source-name group: the two clamp variants, their shared ring geometry and their direct two-panel frame consumer. One seven-case full qualification covers both owners.

## Scope

Rename Hub75TubeClampFemale.py, Hub75TubeClampMale.py, Hub75TubeClampGeometry.py, Hub75DisplayFrame.py and Hub75MechanicalFrame.py to corresponding lowercase snake_case names. Update imports and live source_files metadata only. Preserve physical names, class and parameter names, model IDs, owner directories, exact source geometry, independent references, toolchain and process flags. No compatibility aliases. Do not modify the existing source geometry, including the known fixed-pick entry chamfer and curved ring limitations tracked upstream.

## Acceptance and checkpoints

1. Review the maintained source, exact import inventory of all 98 maintained CBPF Python files at DEV 1bd42ea4cb39859289e90b0ccc80edd8e348719f and intervening Change 0092; verify no destination module collision. Source reviews at DEV d2ca4feb871e74e4092d2afa9be01e0d957e2716 use the pinned S128 model-authoring guide and public assembly/component, material/placement, Sketch, plane, extrusion, path (ArcTo/LineBy), rounded rectangle, contour mirror, num and chamfer records and linked examples. Retain the qualified Free ring and male/female slide interfaces, linked panel, coupler and tube placements.
2. Rename atomically. Keep unchanged blobs where imports do not change; for changed blobs, show only import changes. Update both metadata files; check all five entrypoints and the two clamp entrypoints. Historical records stay unchanged.
3. Full qualification of hub75-tube-clamp and hub75-display-frame-2panel: two clamp variants (TC-01–05, four edits and independent STEP each) and five frame cases (DF-01–04, full assembly/contact and existing nominal save/reopen). No changed coverage, tolerances or parked-owner activation. Record Linux results separately from untested Windows execution.
4. Review exact head CI, integrate via /merge, check permanent CI and cleanup. No publication or promotion.

## Status

Source and contract review completed. Five modules renamed atomically, shared ring module retains its exact blob; changed Python files differ only in module imports (11 files). Two live metadata files updated. No case-folded flat-root destination collision. PR #358 full seven-case qualification passed (run 48508534400; CAD 93.73 s, pipeline 104.65 s; eight clamp parameter edits and two independent STEP comparisons). Integrated at DEV c2e54e669e1335798ba5e74a306ac61e29cad224; CI 48509007843, qualification 48509022601 and cleanup 48509011227 all passed. Windows execution not verified.

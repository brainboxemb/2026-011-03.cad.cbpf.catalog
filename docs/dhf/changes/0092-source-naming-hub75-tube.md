# Change 0092 — HUB75 frame tube module naming

Issue #351. Continue the accepted lowercase snake_case source naming work.

## Scope

Rename Hub75FrameTube10mm.py to hub75_frame_tube_10mm.py and Hub75FrameTubeMaterials.py to hub75_frame_tube_materials.py. Keep the two module blobs, physical class Hub75FrameTube10mm, material, parameters, public IDs, process flags and independent verification unchanged. Update the standalone entrypoint, mechanical frame consumer, live source metadata and broken current verification source link. Do not retain aliases or touch historical evidence.

## Checkpoints and acceptance

1. Inventory all 98 maintained CBPF Python files at DEV 1bd42ea4cb39859289e90b0ccc80edd8e348719f; identify direct references and check flat-root case-folded names.
2. Review the existing annular profile and assembly placement against the S128 model-authoring guide and component decorator, material, with_material, occurrence at and Sketch.extrude records (pin 18dfc7c33ce0191dc572619cb4c41fbc374efb17), including their linked examples. Retain the single annular extrusion and linked physical tube definitions.
3. Rename atomically with unchanged module blobs; verify import-only consumer changes and live paths.
4. Full qualification of hub75-frame-tube-10mm and hub75-display-frame-2panel (six cases including the two patterned qualification variants). Preserve HT-01–03 and DF-01–04, three tube length edits, all existing assembly/contact and reopen checks; no new gates or changed tolerances. Record exact run evidence and Windows execution separately. Do not activate parked owners or publish.
5. Integrate via /merge only after successful candidate CI and review permanent evidence.

## Status

Source and contract review completed. All 98 maintained CBPF Python files were read; the standalone entrypoint and MechanicalFrame are the only consumers of the two renamed modules. Exact original blobs retained; two import-only source edits, two metadata paths and one broken verification link corrected. No flat-root destination collision. Full six-case qualification passed in PR #357 (run 48507623039, three tube edits; CAD build and verification 97.41 s, total pipeline 107.66 s). Integrated DEV d2ca4feb871e74e4092d2afa9be01e0d957e2716; permanent CI 48508089385, qualification 48508104211 and cleanup 48508092817 passed. Windows execution remains unverified. The existing tube verification does not require edited reopen or independent STEP comparison; no new claim is made for those checks.

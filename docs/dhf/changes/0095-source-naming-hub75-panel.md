# Change 0095 — HUB75 panel module naming

Issue #351. Complete lowercase snake_case for the final mixed-case maintained CBPF Python filename.

## Scope

Rename HubPanel.py to hub75_panel.py (physical acronym retained as hub75 in filenames). Preserve the exact model blob and class names Hub75Panel and RenderDetail, both representations and their original placement and material behavior. Update qualified module references and import statements in the two standalone entrypoints and five assembly consumers (five-panel screen, two-panel screen, display frame, both wooden cabinets); update panel source_files metadata. No alias, geometry, reference, process flag or toolchain change. Owner-directory naming is separate.

## Acceptance and checkpoints

1. Review the 98-file source inventory, actual panel source and seven importing sources, declared owner dependencies, independent panel and consumer verification specifications. Read the S128 guide and relevant public component/assembly instance, placement, TaperedBox, Polygon2D, sketch, path, hole/absolute entry and primitive records/examples. Retain the single panel definition, measured drafted housing and eight-body Detailed representation, Basic envelope, panel datum and linked occurrences.
2. Atomic rename using identical Git blob; update import/module tokens and live metadata only. Confirm all 98 maintained CBPF Python filenames match lowercase snake_case and destination has no flat-root case-insensitive collision.
3. Full qualification of six owners: hub75-panel (two variants; ten detailed edits, four edited reopens and bore inspections), hub75-screen and hub75-screen-2panel (linked placements), hub75-display-frame-2panel (five cases), wood-leddisplay-v1/v2 (24/28 edits, five/seven edited reopens and independent cabinet STEP checks). Eleven cases total. Existing acceptance checks unchanged.
4. Review exact head CI; integrate via /merge; verify permanent CI, qualification and cleanup. No publication or promotion. Do not claim Windows execution without actual evidence.

## Status

Final mixed-case Python module renamed using exact original blob. Seven import and qualified module-reference consumers updated; source_files metadata updated. No case-folded collision. All 98 maintained CBPF Python filenames lowercase snake_case after this change; full eleven-case qualification passed in PR #360, run 48510471375 (62 panel/cabinet edits, 16 edited reopens, two independent cabinet STEP comparisons; CAD 215.23 s, pipeline 232.93 s). Integrated DEV e176051eaa9c7361d0aade74c6d1c168d3bb7132; CI 48511297789, qualification 48511317146 and cleanup 48511300973 passed. Windows execution not verified.

# Change 0089 — MFT model module naming

Issue #351, follow-up to accepted Change 0088. Apply the established
lowercase snake_case module convention to the MFT consumer group.

## Scope

- FlexBenchDog.py → flex_bench_dog.py
- MountingRailM8.py → mounting_rail_m8.py
- SimpleMFT.py → simple_mft.py

Keep the three geometry blobs byte-identical. Update module imports in
their entrypoints and the short rail case, MFT rail corner bracket,
MFT rail corner assembly and Simple MFT assembly. Update live source
metadata and source links. Do not change class names, model IDs,
physical definitions, design, independent verification, pin or process.
Historical source paths remain historical. Guide Rail import architecture
is a separate issue (#119); do not change it here.

## Review and acceptance

Read AGENTS, the mandatory Forge skill and pinned S128 model-authoring
guide, actual imports and all six owner verification specifications.
The flat source import inventory covers 98 CBPF files; no other direct
imports of the three renamed modules were found. Review the 62 live
text files in the MFT owner group for path references and check unique
case-folded reusable filenames. Apply the migration atomically without
duplicate aliases.

Full seven-case qualification: Flex Bench Dog (FB-01–05), Simple MFT
(MFT-01–05), Mounting Rail M8 nominal and short (MR-01–06), MFT rail
corner bracket (MB-01–05) and both consumers (MC-01–04, MA-01–05).
Retain original independent geometry/profile/STEP, parameter edits,
save/reopen, configurations and material/assembly checks. Record Linux
qualification separately from Windows compatibility.

## Status

Implemented the three exact blob renames and all seven direct import sites, three live source_files fields and Flex Bench Dog verification source link in one Git tree. No physical class, geometry, reference or parameter changes. Full seven-case qualification passed (PR #354, run 48503277951); permanent DEV CI 48503711324, qualification 48503724566 and cleanup 48503714842 passed.

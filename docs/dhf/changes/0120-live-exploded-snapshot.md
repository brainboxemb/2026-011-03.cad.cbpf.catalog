# Change 0120 — Live exploded snapshot selection

Catalog #45; first real consumer #390 (Change 0119); template #113. DEV base `e9660bc63ab3b48f981f52ff6cd0b23df0bfe3a0`. Retain exact CBPF S128 / SolidCraft 0.57.0.

## Objective and limits

The existing snapshot configuration already carries `exploded_view`. The old CLI checkpoint/reopen renderer cannot preserve the active view, as demonstrated by accepted CBPF S123 native save/reopen tests. Reuse the existing persistent CBPF SnapshotBatch to resolve the named view, select its observed ID, capture the PNG in the same session and restore assembled in finally. Remove the invalid exploded checkpoint path; ordinary camera fallback remains unchanged. This is a correction to the catalog's CBPF-specific adapter, not a second renderer or change to template/Pages schema. Template #113 retains the analogous owner-layer issue.

## Acceptance

- Exact named selection (missing/ambiguous name fails), supported native camera only for explicit explosion, no silent ordinary fallback. Restore assembled even if selection/render fails. No extra SolidCraft process or model save.
- Existing ordinary snapshots and exports stay on their original path. Retain the existing unit suite and add ordering, missing/ambiguous name, unsupported camera and failed-capture restoration witnesses. Update the obsolete checkpoint mock, not the physical acceptance criteria.
- Declare one model-local Simple MFT exploded snapshot using its already qualified Assembly review view; preserve ordinary snapshots and all model/verification/reference bytes. Full MFT check plus build-module suite. Inspect actual image evidence and native presentation metadata. If image bytes cannot be retrieved or visually reviewed, disclose that separately. No HUB75-specific logic.
- Exact candidate green before governed integration; prior Change 0119 permanent gates must pass. Preserve permanent independent qualification and automatic publication policy; no PR publication. Assess actual generated DEV artifact and Pages path after integration.

## Status

Accepted via #391, exact candidate `2ff79b67931781129d0d3f5036f22387d22ef315`, full 48575867248: 303 build tests, MA-01–06 and four edits, 63.31 s CAD / 81.41 s pipeline. Initial candidate 48575643448 cancelled after adding the missing existing gallery declaration. DEV `0c718439679bc46d6be8090bcd6ce376fb6b55f8`; ordinary 48576461482 (52 cases, 106.62 s CAD / 119.79 s pipeline), full 48576492316 (52 cases, 303 build and 59 Pages tests, 431.08 s CAD / 442.62 s pipeline) and cleanup 48576466045 passed. Build 8876c74f6a2f4bec67aba87a9143dd664b2b2c6a contains inspected MFT PNG 21bd686fa2fd143451716203a771eca506fd8b50; all four ordinary PNG blobs unchanged. Actual DEV HTML and manifest reference this exact build. Issue #45 closed; separate template #113 remains open. Initial MFT composition occludes far corner hardware; follow-up 0124/0125. Public HTTP independently unverified.

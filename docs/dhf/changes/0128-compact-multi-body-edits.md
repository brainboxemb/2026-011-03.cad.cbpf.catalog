# Change 0128 — Compact multi-body placement edits

Issue #39; actual V1 Detailed consumer introduced by 0127/#399. DEV `8719ec4b8087403c61d6ff29e0395a74308493c1`; retain CBPF S128 / SolidCraft 0.57.0. No merge before predecessor permanent acceptance.

## Objective and limits

The accepted full PR uses 3697 lines of V1 Detailed expectation YAML because compact placement edits reject multi-body placements. Extend the existing compact edit expansion (not a new test framework) to express a rigid translation of a named multi-body occurrence from its nominal world frame. `translation_mm: [dx, dy, dz]` is an explicit independent expected displacement, shifting the origin and each body's world bounds; axes, volumes, closure, appearance and ownership remain identical. Only a fixed multi-body placement with simple body geometry/appearance fields can use this shorthand; reject unsupported world-space geometric predicates, mixed edits, nonfinite values, missing labels and malformed fields. Existing single-body edit syntax and explicit multi-body assembly states remain valid. No changes to CAD, CI orchestration, renderer, reference assets or required checks.

## Acceptance

1. Existing unit suite and new positive/negative witnesses: mixed single/multi-body assembly, nonzero signed shifts, untouched nominal state, restore, unchanged unrelated metadata, same expanded body inventory, invalid vector/rotation/fields, unsupported geometry predicates. No permissive fallback.
2. Convert V1 Detailed sidecar to nominal rows plus existing sparse cabinet patches and explicit panel translations. Compare every expanded state against the previously accepted explicit source (23 placements, 58 bodies, 24 edits and five selected reopens); all frames, bounds, volumes, identities, appearance and existing bracket witnesses equal within original tolerances; no candidate-observation data. Record line reduction.
3. Full selected V1 Basic/Detailed and build-module tests pass; independent permanent qualification required (build module changes may affect all owners). No extra native edit, new model, dependency or tolerance. Keep existing Basic YAML unchanged. V2 work follows accepted simplification.

## Status

Implemented and accepted via #400. V1 Detailed sidecar decreases from 3697 to 1228 lines (66.8%); source-to-source comparison of 24 old explicit assembly states / 552 placements / 15 translated occurrences found identical non-coordinate fields and maximum coordinate difference 0 mm. Exact candidate `3021b3eccb25a3e93596c2b54741771f1dbc7238`, full 48591078493: 306 build tests and both V1 variants passed, CAD 81.24 s / pipeline 95.11 s. DEV `d2ef57d0f760d8e709ed19a80735428c2500954a`; ordinary 48591711344 (53 cases, baseline CAD 160.33 s / pipeline 172.53 s), independent full 48591731807 (53 cases, 306 build tests, CAD 502.97 s / pipeline 514.78 s) and cleanup 48591716900 passed. Exact build `86664fda9459df3185c830b695d3b179dfd34e35` retained all six pre-existing V1 PNG/STEP blobs unchanged. No measured candidate output used, no physical or verification-scope changes.

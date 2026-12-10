# Change 0128 — Compact multi-body placement edits

Issue #39; actual V1 Detailed consumer introduced by 0127/#399. DEV `8719ec4b8087403c61d6ff29e0395a74308493c1`; retain CBPF S128 / SolidCraft 0.57.0. No merge before predecessor permanent acceptance.

## Objective and limits

The accepted full PR uses 3697 lines of V1 Detailed expectation YAML because compact placement edits reject multi-body placements. Extend the existing compact edit expansion (not a new test framework) to express a rigid translation of a named multi-body occurrence from its nominal world frame. `translation_mm: [dx, dy, dz]` is an explicit independent expected displacement, shifting the origin and each body's world bounds; axes, volumes, closure, appearance and ownership remain identical. Only a fixed multi-body placement with simple body geometry/appearance fields can use this shorthand; reject unsupported world-space geometric predicates, mixed edits, nonfinite values, missing labels and malformed fields. Existing single-body edit syntax and explicit multi-body assembly states remain valid. No changes to CAD, CI orchestration, renderer, reference assets or required checks.

## Acceptance

1. Existing unit suite and new positive/negative witnesses: mixed single/multi-body assembly, nonzero signed shifts, untouched nominal state, restore, unchanged unrelated metadata, same expanded body inventory, invalid vector/rotation/fields, unsupported geometry predicates. No permissive fallback.
2. Convert V1 Detailed sidecar to nominal rows plus existing sparse cabinet patches and explicit panel translations. Compare every expanded state against the previously accepted explicit source (23 placements, 58 bodies, 24 edits and five selected reopens); all frames, bounds, volumes, identities, appearance and existing bracket witnesses equal within original tolerances; no candidate-observation data. Record line reduction.
3. Full selected V1 Basic/Detailed and build-module tests pass; independent permanent qualification required (build module changes may affect all owners). No extra native edit, new model, dependency or tolerance. Keep existing Basic YAML unchanged. V2 work follows accepted simplification.

## Status

Implemented. The V1 Detailed sidecar decreases from 3697 to 1228 lines (66.8%). A source-to-source comparison resolved all 24 prior explicit assembly states and compared 552 placements with the compact expansion, including 15 translated panel occurrences. All non-coordinate fields matched exactly; maximum coordinate difference was 0 mm in the independent comparison. No measured candidate output was used. Full CI and permanent qualification pending.

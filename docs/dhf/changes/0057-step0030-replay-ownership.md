# Change 0057 — Retained replay source ownership

Step0030, #133 A01, reconciles stale draft PR #134. Reserved on DEV 9363a7a80b1df3be1aca7e7d30bb7850caf5fa82; S128.

## Objective

Keep active cbpf/ exclusively for public model authoring. Move the seven
retained independent replay helpers to owner-local verify/ and the three
immutable JSON inputs to reference/. Keep the historical audit and update
its current dispositions without reverting newer model specifications.

## Scope and acceptance

- Exactly the seven listed replay scripts and three JSON fixtures moved.
  JSON blobs identical; script changes limited to paths required by relocation.
  Active model code, variants, independent expected results, STEP, pin,
  process flags and publication unchanged.
- Current watches, links and regeneration instructions point to the new
  paths; cross-owner numeric evaluator remains independently owned.
  Keep actual product geometry such as edge/reference_features.py in cbpf/.
- Current module CI tests and baseline builds of the four affected owners
  (normal configured dependency expansion) pass. This is path/ownership
  cleanup, not new geometry or fresh historical native replay qualification.
  Existing independent model evidence is preserved.
- Reconcile old audit #134 with exact current DEV; do not overwrite newer
  verification specs. Supersede stale draft only after accepted replacement.

## Checkpoints

Inventory current and proposed Git blobs; inspect script paths and live
references; relocate preserving content; validate exact tree; CI and
policy integration, permanent gates and retrospective.

Candidate: exact Git tree comparison confirms ten old paths removed, ten intended destination files added, no surviving cbpf/ geometry, expected YAML or STEP modified. Three JSON hashes preserved; two scripts identical and five scripts differ by one path-only line against current DEV. Current model docs and watches updated without reinstating superseded specifications. The original broad connector scan exceeded its call budget; targeted path and known evaluator references reviewed. Baseline/module CI pending, not historical replay.

Accepted via #294. Exact baseline/module run 48323117926 passed at fa0ceda0b040c1b6b0e2edb1e4dd125c9231b3d7. Merged DEV 12b8c30968c9404aafaa1a183cb5ca5435ee7d8f has the identical tree. Permanent primary 48323515242, qualification 48323535852 and cleanup 48323520814 passed. See [final review](../history/reviews/step0030-replay-ownership.md).

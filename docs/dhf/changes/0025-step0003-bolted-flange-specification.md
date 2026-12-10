# Change 0025 — Bolted Flange verification specification

Catalog step0003, issue #189. Maintainer direction 2026-12-08.

## Objective

Establish a readable verification specification for Bolted Flange before
reviewing the other basic models. Begin with the model description, separate
design requirements from procedures and implementation, identify actual test
helpers and native commands, and state limits of the proof.

## Scope and acceptance

- One model-local specification, retaining the existing filename
  verify/verification.md and test-case IDs. Explain the eight inputs,
  independent calculations, all existing checks and acceptance limits.
- Map each check and test case to the actual YAML fields or Python functions.
  Identify the shared verification functions, native operations, execution
  modes and evidence files. Include a verified local command line.
- Distinguish the nominal save/reopen check from edited-state persistence;
  disclose centreline-only clearance and other coverage limitations.
- No changes to geometry, executable assertions, numerical tolerances,
  test selection, pins, publication or the active model inventory.
- Qualify the exact candidate with Bolted Flange full tests; integrate
  via /merge; verify permanent gates and record the final review.
- Wall Hook drawing separation and its specification are deferred until
  this model is accepted. No changes to EXP or MAIN.

## Status

Accepted on DEV via PRs #190 and #191, final revision f0d0120998ae77fa9967177c3014c23ed09a6104. Both permanent gates passed. See the [final review](../history/reviews/step0003-bolted-flange-specification.md). Supersedes the unintegrated Wall Hook-first reservation 58673230.

Maintainer approved the final editorial revision at 19:55 UTC: use the shorter
reviewed specification as the basis, start with Model description, retain a
compact mapping of checks to actual test functions and CAD operations, assign
BF-07 to the nominal command count, and distinguish focused from full mode.
Record evidence limitations and refer infrastructure improvements to i004.
Apply the document convention in AGENTS.md and the verification guide.
No executable test or acceptance change.

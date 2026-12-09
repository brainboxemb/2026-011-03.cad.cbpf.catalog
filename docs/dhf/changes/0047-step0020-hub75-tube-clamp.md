# Change 0047 — HUB75 Tube Clamp verification specification

Step0020, [issue #263](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/263).

## Objective and acceptance

- Describe the Female Slot and Male Dovetail Free designs, two editable
  inputs, common ring and interface dimensions, all eight parameter
  transactions, independent volumes, bore and envelope limits.
- Preserve the exact existing independent reference STEP and expected
  YAML/Python checks. Audit whether each stated requirement is actually
  checked. Keep geometry and all pass limits unchanged.
- Repair the moved reference verification link and record actual retained
  SC/JSON/STEP files and Git blobs. Distinguish original authoring source
  configurations and legacy SCPF behavior from current CBPF Free-only
  geometry. No Installed/physical fit claim.
- Use only the selected owner in full verification. Check the existing
  Python edit coverage and available regression selection without adding
  a generic test or repeating identical edit transactions.
- No CAD, toolchain, shared infrastructure, process flags, publication or
  other owner changes. Integrate exact-head evidence through merge policy,
  then document permanent acceptance.

## Status

Implemented documentation and provenance clarification. Audit confirms both Python tests run unchanged in full/regression, and that seat area, axial centroid and center-ray checks do not prove all edited opening geometry. No stronger claim made. Full qualification pending.

# Change 0049 — Latch Hook verification specification

Step0022, [issue #269](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/269).

## Objective and acceptance

- Document the fixed 2 mm sheet-metal keeper, independent envelope and
  volume, mounting hole centers/radius, material and construction.
- Correct a discovered coverage defect: existing holes and presentation
  expectations are skipped without a declared parameter table. Declare
  the empty user parameter table to execute these existing checks at
  saved nominal reopen; retain all values and tolerances.
- Correct misleading manufacturing stage order and reference inventory.
  Distinguish source geometry from independently measured requirements.
- Full selected owner qualification with evidence of both hole centers,
  material, appearance, zero edits and independent STEP comparison.
- No CAD, new editable parameters, toolchain, shared infrastructure,
  process flags, publication or consumer changes.

## Status

Implemented: the explicit empty parameter table activates the existing hole and presentation checks. No independent expected value or tolerance changed. Corrected stage order and source documentation. Full qualification pending.

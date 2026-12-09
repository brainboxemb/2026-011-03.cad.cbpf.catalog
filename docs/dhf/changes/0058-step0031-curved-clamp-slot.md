# Change 0058 — Curved clamp slot qualification

Step0031, #296, #133 A02; reserved on DEV f362355f2279b42b6f8dca833086135bf0066147, S128.

## Objective

Use the public curved-slot primitive for the existing Free clamp ring if
both nominal and edited geometry remain identical. Historical S121 draft
#136 failed its first native edited envelope assertion. Establish whether
the accepted S128 pin resolves the actual consumer failure.

## Acceptance

- Both Free variants retain exact independent nominal and four edited
  geometry states each, complete 270-degree bore, material and existing
  STEP reference/tolerances. No physical design or parameter changes.
- Diagnose actual versus expected values on any failed native edit.
  Test actual clamp owners first; only expand to affected assemblies
  after the component candidate passes. Keep existing edit transaction
  count and independent geometry assertions.
- Distinguish a missing feature or association from an incorrect consumer
  orientation or test assumption. No private API, baked parameters or
  tolerance relaxation. If blocked, record exact rejected evidence and
  retain the accepted four-arc construction.
- No pin, process flag or publication change. Use normal exact-head
  qualification and policy integration for any accepted code.

## Checkpoints

Reserve change; review source and historical failure; focused actual
component full qualification; investigate and verify any public alternative;
qualify consumers if accepted; integration and retrospective.

Candidate A reproduces the historical slot plus +45 degree solid rotation on S128. Preserve all original assertions, add actual/expected diagnostic text only. Full component-owner gate before assembly expansion.

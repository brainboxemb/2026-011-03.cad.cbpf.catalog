# Change 0056 — Guide Rail profile quality

Step0029, #291. Reserved on DEV acf99da3a51f6c4586b2faaf9bd42907d032e435; S128.

## Objective

Give active CBPF ownership of the fixed measured extrusion profiles.
Retain historical SCPF coordinates byte-for-byte as independent design
evidence. Verify every straight boundary segment and surface, not only
stock envelope and volume. Reuse the same independent reader in Simple MFT.

## Scope and acceptance

- Both measured profiles retain exact 59/99 vertices, 184.2 × 10.5 /
  182.5 × 10.28 mm section and 446.7737 / 461.2817955 mm² area.
- Preserve one editable length, profile selection, symmetric extrusion,
  material and the 600 → 400 → 1000 → 600 mm edit sequence. Check all
  faces and edges at each edited state using the existing independent
  profile oracle; retain every existing envelope, volume and presentation
  check and nominal saved-document check.
- Pin original SCPF coordinate blobs and parse literal points without
  importing model code. Share the independent source with Simple MFT
  reference proof. Use the actual Festool width in assembly authoring.
- Qualify both rail variants and actual Simple MFT assembly in full.
  No physical design, independent expected YAML, historical coordinate
  or STEP bytes, tolerances, upstream pin, process flags, new framework
  or publication change. Third-party original STEP is not retained.

## Checkpoints

Source and independent contract review; implementation; full exact-head
qualification and review; policy integration, permanent gates and retrospective.

Candidate: active profiles.py owns exact copies of the original 59/99 coordinates. Historical files remain immutable independent source data (no model import in verification). Shared pinned reader normalizes perimeter orientation only for the existing boundary oracle and checks all faces and edges at each of six original edits. MFT reuses reader and active Festool width for centering; its original independent datums and STEP remain unchanged. Full qualification pending.

Accepted via #292. Exact full 48320904882 passed. Merged DEV 614b72c577cc2af64e5889f77c4fc9f587c82015 has the identical tree. Permanent primary 48321353821, qualification 48321383937 and cleanup 48321358504 passed. See [final review](../history/reviews/step0029-guide-rail-quality.md).

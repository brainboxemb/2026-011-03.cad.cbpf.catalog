# Change 0054 — Simple MFT assembly source quality

Step0027, #284.

## Objective

Make the assembly read as the installation of a work surface, guide, rails,
corner fittings and bench dog. Name the placement datums, reuse rail-owned
section dimensions and make the worktop layout explicit at its instance.
Correct obsolete length-driven rail documentation and review verification
cost without weakening the physical acceptance.

## Scope and acceptance

- Preserve 11 closed bodies, two root inputs, all occurrence names,
  exact nominal and edited poses, material, linked rail/insert definitions,
  independent geometry and interference limits.
- Full exact owner qualification: guide length 800/820/800 and thickness
  18/20/18; 40/40/21 complete rail openings and both asymmetric corner
  interfaces. Retain the immutable seven-body historical STEP, independent
  profiles, explicit 17-opening historical left-rail delta and installed
  dog logo/volume evidence. No tolerance changes.
- No changes to reusable component geometry, native API, pin, process flags,
  publication, shared verification infrastructure or physical design.
- Review per-operation cost; avoid duplicated verification only when the
  same independent design evidence is preserved.

## Checkpoints

Source and contract review; source/documentation refactor; full qualification;
policy integration, permanent gates and retrospective.

## Status

Reserved on DEV 604053679c58f45f57b3a60130a3ed37788d0797; accepted S128.

Candidate: source split into five installation methods, shared rail-section constants, explicit fixed worktop instance dimensions and bracket foot dimension. Named support, guide and corner datums preserve accepted poses. Documentation now states 40/40/21 actual openings and the 17-opening historical delta; guide X=414 is its center, not its local origin. Existing independent expectations and tests are unchanged. Full qualification pending.

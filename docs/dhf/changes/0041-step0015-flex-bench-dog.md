# Change 0041 — Flex Bench Dog verification specification

Catalog step0015, [issue #242](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/242), authorized component review resumed after Change 0040.

## Objective and acceptance

- Preserve FB-01–FB-05, five independent dimension edit/restore pairs, actual Free/Installed configuration rule and its save/reopen, eleven logo ray points and independent regular-logo STEP. Preserve original expected YAML, CAD source, reference files and limits.
- Reuse the loaded independent nominal YAML for parameter restoration, bounds, nominal volume and shared limits. Keep independent changed volumes and Installed geometry evidence, not measurements from the CAD candidate.
- Use explicit owner-local test selection for the two existing tests. Both are needed in recurring regression: one proves dimensional edits, the other proves configuration, logo and persistence. No state reduction or shared runner changes.
- Document all three reference files with relative links and original blob IDs. Describe product dimensions, test states and limits in plain engineering English. Verify links and unchanged geometry/reference assets.
- Measure isolated full and regression. Investigate actual model construction only if measured cost warrants it; no speculative redesign or changed acceptance thresholds. Follow governed DEV integration and permanent gates, then final review. Retain process:false, S128 and publication freeze.

## Status

Reserved.

# Change 0046 — HUB75 Frame Coupler verification specification

Catalog step0019, [issue #258](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/258).

## Objective and acceptance

- Preserve the ten selected plain variants, 21 existing edit states and
  nine independent nominal STEP comparisons. The 19 retained STEP blobs
  and all nine selected reference pins already match. Do not change
  CAD, expected YAML, tolerances, variant IDs, process flags or toolchain.
- Describe product interfaces, nominal parameter groups, bounds and
  volumes, all size/fit edit expectations and inspection limits.
  Distinguish the patterned Center reference from the plain volume oracle;
  no claim of physical fit, configuration tables or edited reopen.
- Repair the three moved verification links in reference README and link
  the actual STEP/source assets, retaining original provenance and history.
- Clarify model presentation text; no structural metadata change.
- Select the single owner hub75-frame-coupler in full mode. The legacy
  YAML edits are full-only, so a separate regression would not establish
  them. Review actual measured cost without changing requirements.
- No radius/tangent correction (#11/#12), new reference, generic test
  framework, activation, infrastructure or publication change. Integrate
  through exact-head full acceptance and merge policy.

## Status

Reserved; specification and presentation text updated. All 19 inventory STEP blobs and nine selected reference pins match. The three broken verification links are corrected and actual assets linked. Existing ten selected expected YAML files remain unchanged; no synthetic reference or new test. Full qualification pending.

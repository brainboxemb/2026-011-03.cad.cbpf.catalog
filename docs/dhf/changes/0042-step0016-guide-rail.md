# Change 0042 — Guide Rail verification specification

Catalog step0016, [issue #245](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/245).

## Objective and acceptance

- Preserve Festool and Makita cross sections, all six length changes, presentation and tolerances. Independently recalculate polygon areas and bounds from the retained coordinate sources; compare with the nominal YAML.
- Use matching nominal YAML for the shared length test; area equals nominal independent volume divided by nominal length. Preserve all three length states per variant and all existing checks.
- Describe profile provenance, dimensions, expected results, limits and absence of original third-party STEP. No synthetic reference files.
- Keep CAD source, YAML expectations, process flags, shared infrastructure and dependencies unchanged. Run isolated regression and full; investigate only material measured cost. Integrate through merge policy, permanent gates and final review.

## Status

Independent polygon arithmetic reproduced Festool 59 points / 446.7737 mm² / 184.2 × 10.5 mm and Makita 99 points / 461.2817955 mm² / 182.5 × 10.28 mm. Both stored nominal volumes match the independent areas multiplied by 600 mm. All 12 relative links resolve; CAD, source polygons, expected YAML and owner CI unchanged. Regression [48277671257](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48277671257) passed at `c55f5c23094c71e8dbb9cd455cd5bdce0fc69fe4`: two tests, six length edits and presentation checks. CAD 2.01 s, pipeline 19.35 s, CI job 36 s. No construction change warranted. Full [48277868370](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48277868370) passed, exact head faf94291306717a381bd88f794a99a47ddfa8323: 2.21 s CAD, 17.05 s pipeline, 29 s job. Accepted via #246 at d22f5b150e0eae978bf6306d32e9c39885fbc3f0, permanent DEV gates passed. See [final review](../history/reviews/step0016-guide-rail.md).

# Step0018 — HUB75 Panel verification specification

Accepted on DEV on 2026-12-09. Issue #251, Change 0044, PR #252.

## Result

Both representations, eleven Detailed inputs, eight closed Detailed bodies,
six blind mounting bores, ten edit/restore states and four edited reopens
remain covered. The new specification describes dimensions, expected
volumes, inspection methods and numerical limits. Reference README links
the retained corrected v2 JSON and explains that its original SC container
is absent. All 14 relative links in both documents resolve.

Seven YAML anchors reuse 33 identical body mappings. Expanding only the
new aliases reconstructs the original YAML byte-for-byte, including
existing aliases and state order. The Detailed file is 497 → 387 lines.
CAD, Basic expectations, independent reference blobs, model CI, tolerances,
activation and dependencies are unchanged.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Initial selection | cd952bd0 / [48280726906](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280726906) | Failed before CAD: variant incorrectly selected as owner | — | — | — |
| Full | db97053c / [48280875977](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280875977) | Passed, both variants, 10 edits, 4 reopens | 39.37 s | 54.11 s | 77 s |
| Merge policy | [48281217238](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281217238) | Passed | — | — | — |
| DEV build | [48281247526](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281247526) | Passed | — | — | — |
| DEV qualification | [48281266078](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281266078) | Passed | — | — | — |
| Branch cleanup | [48281253782](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281253782) | Passed | — | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact full head db97053cb057eaca0f18d752ed633ac7eb4fca7c and merged DEV
391981f3a1f193ad52685524dd8b6b1ae2e2422b have identical Git tree c94b31b7739475415505f449ecc7c50595e1ba53.
No separate regression run: legacy YAML edits/reopens run only in full,
so full is the necessary gate, not a reduction of verification.

## Work review and performance

Issue opened 10:22:01 UTC, PR opened 10:24:04, initial CI failed before CAD
at 10:24:22. Selection corrected to the single owner containing both
variants; full completed 10:26:20. Permanent gates complete by 10:27:47.
Elapsed from issue creation: 5 min 46 s, including CI. Active labor not
separately measured. The incorrect owner/variant selection was avoidable;
check owner ci.yml id before creating build.yml. One attempted broad
consumer-config read exceeded the connector's per-call limit; narrower
reads established the relevant owner list without repeating CI.

Full run (Xeon 6975P-C): parameter changes 21.92 s, edited assembly
save/reopen 5.79 s, model creation 4.85 s. Parameter changes dominate.
The isolated S121 crossover #164 / [48048668728](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48048668728)
used four original and four grouped runs on one EPYC 9V74 host with
identical semantic signatures: mean two-variant CAD batch 28.60 → 23.11 s,
model creation 5.13 → 4.29 s, parameter changes 12.57 → 8.98 s.
The broader nine-variant crossover #161 / [48046011912](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48046011912)
did not establish a speedup (107.89 vs 113.74 s, variable controls).
Local evidence is not a catalog-wide performance claim. The original
model blob still matches the earlier control. No construction change
or speedup is accepted in this step.

## Limits and next step

Six inputs have nominal-only evidence. No physical continuous range,
electrical or fit claim; no independent STEP asset retained. The model
remains process-disabled, so permanent DEV does not repeat panel geometry.
Publication remains frozen. Investigate construction cost in a separate
diagnostic change before moving to HUB75 Frame Coupler (step0019).

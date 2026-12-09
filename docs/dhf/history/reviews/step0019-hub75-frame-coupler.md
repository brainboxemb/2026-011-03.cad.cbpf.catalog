# Step0019 — HUB75 Frame Coupler verification specification

Accepted on DEV on 2026-12-09. Issue #258, Change 0046, PR #261.

## Result

Ten plain variants, 21 edit states and nine independent nominal STEP
comparisons remain covered. The specification documents nominal
parameters, dimensions, bounds, volumes, edit states and inspection
limits. The patterned Center reference is distinguished from the plain
Center volume oracle; no synthetic plain reference was introduced.
Three broken verification links were repaired. All 46 relative links
resolve, all 19 retained STEP blobs and nine selected reference pins
match. Across 101 owner blobs, only model.yml, verification.md and
reference/README.md changed; CAD, expected YAML, tolerances, references,
variant identities, process flags and toolchain remain unchanged.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Full | 2dad456b / [48284882112](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48284882112) | Passed, 10 variants, 21 edits, 9 STEP comparisons | 25.62 s | 39.45 s | 47 s |
| Merge policy | [48285176124](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48285176124) | Passed | — | — | — |
| DEV build | [48285212907](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48285212907) | Passed | — | — | — |
| DEV qualification | [48285228572](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48285228572) | Passed | — | — | — |
| Branch cleanup | [48285217864](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48285217864) | Passed | — | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact full head 2dad456b57bfded9cf58efd927361b5a4e346c22 and merged DEV
bbc56fd14735d2af7c87846ae470b95f8edee14a have identical Git tree
fd8cefabe44b389743a34466344cc25502ad30ad.
No separate regression run: legacy YAML edits are full-only.

## Work review and performance

Issue opened 10:43:47 UTC, PR opened 10:48:13, full completed
10:49:07, merged 10:50:13, all permanent gates passed by 10:50:55.
Elapsed 7 min 8 s, including CI; active labor not separately measured.
One full CAD qualification run, no failed qualification or rerun.
The AMD EPYC 9V45 host used three workers; 10/10 scheduling weights
covered. Model creation consumed 19.17 cumulative seconds, parameter
changes 10.98 cumulative seconds. These are aggregate worker timings,
not additive wall-clock durations. No speedup claimed or test removed.
Documentation-only PR selection overhead remains tracked by #259.

## Limits and next step

No edited save/reopen, physical fit, configuration table or new radius
approval is established. #11/#12 remain separate design decisions.
The model remains process-disabled; permanent DEV does not repeat the
owner geometry. Publication remains frozen. Next owner candidate:
HUB75 Tube Clamp, after checking independent Free-state references and
edit coverage. Panel construction approval remains pending in #254.

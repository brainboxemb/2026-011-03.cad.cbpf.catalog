# Step0015 — Flex Bench Dog verification specification

Accepted on DEV on 2026-12-09. Issue #242, Change 0041, PR #243.

## Result

FB-01–FB-05 retained. The verification specification describes the
independent nominal geometry, all five changed volumes, configuration
states, eleven logo sample locations and numerical limits. Python reads
nominal parameters, restored volumes, bounds and limits from the existing
expected YAML; changed-state and Installed volumes remain independent
CadQuery results. Both existing tests are selected explicitly in full
and regression. The five edit/restore pairs, two configuration changes,
Installed save/reopen and 44 logo rays are retained. The three reference
files are linked with their original blob IDs; 13 relative links resolve.
No CAD source, expected YAML, reference asset, tolerance, dependency or
activation change.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Regression | 4469804c / [48276389331](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276389331) | Passed, 2 tests, 10 dimension edits, 2 configuration changes, 1 edited reopen, STEP | 5.90 s | 21.47 s | 35 s |
| Full | 6e3d19a7 / [48276589893](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276589893) | Same checks passed | 4.28 s | 18.55 s | 28 s |
| Merge policy | [48276759425](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276759425) | Passed | — | — | — |
| DEV build | [48276784378](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276784378) | Passed | — | — | — |
| DEV qualification | [48276800396](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276800396) | Passed | — | — | — |
| Branch cleanup | [48276788254](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276788254) | Passed | — | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact full head 6e3d19a70f35eb0b14e025a0bc4d1656f642194d and merged
DEV 7a82730f22b17555441f31a479f04dee3f68b963 have identical file inventories and blob IDs.
The independent regular-logo STEP remains 0b334add2ff25a4fab778487885b8f5c8bbaecf1.

## Work review

Step started after Corner Bracket's accepted review at 09:55:54 UTC.
PR opened 09:59:08; regression passed 09:59:50; full passed 10:00:52;
merged 10:01:22; permanent gates complete by 10:02:09.
Elapsed from prior review merge to permanent acceptance: 6 min 15 s.
Active labor not separately measured. No failed qualification. Different
host CPU models account for possible timing variation; no speedup is
claimed for the Python cleanup. Parameter change RPCs total 1.59 s
regression / 1.13 s full. No CAD construction change is justified by
these measured costs. Both tests remain necessary and no narrower
regression scope was invented. No infrastructure or publication changes.

## Limits and next step

No continuous range, elastic-fit or material simulation claim. Only
Installed edited persistence is checked; the STEP covers nominal Free.
The original production STEP is historical, not the current comparison.
Process remains disabled, so permanent DEV does not repeat the part's
geometry qualification. Next owner: Guide Rail, step0016. Preliminary
independent polygon arithmetic reproduced both source areas and bounds.

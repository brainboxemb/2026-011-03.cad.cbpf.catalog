# Step0016 — Guide Rail verification specification

Accepted on DEV on 2026-12-09. Issue #245, Change 0042, PR #246.

## Result

Both retained polygon sources were independently checked by shoelace
arithmetic. Festool: 59 points, 446.7737 mm², 184.2 × 10.5 mm.
Makita: 99 points, 461.2817955 mm², 182.5 × 10.28 mm. At 600 mm the
independent volumes match the existing YAML. Both length tests now read
nominal volume, length, bounds, presentation and tolerances from YAML.
All six edits (400, 1000 and 600 mm per variant) remain. All 12 relative
documentation links resolve. Original source polygons, CAD, expected YAML,
owner CI, limits and process flags unchanged. No manufactured STEP
reference introduced; original third-party files are not retained.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Regression | c55f5c23 / [48277671257](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48277671257) | Passed, 2 tests, 6 edits | 2.01 s | 19.35 s | 36 s |
| Full | faf94291 / [48277868370](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48277868370) | Passed, same checks | 2.21 s | 17.05 s | 29 s |
| Merge policy | [48278047183](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278047183) | Passed | — | — | — |
| DEV build | [48278076949](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278076949) | Passed | — | — | — |
| DEV qualification | [48278097157](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278097157) | Passed | — | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact full head faf94291306717a381bd88f794a99a47ddfa8323 and merged
DEV d22f5b150e0eae978bf6306d32e9c39885fbc3f0 have identical file inventories and blob IDs.
Branch cleanup run 48278080765 was completed (success) at review preparation.

## Work review

Issue opened 10:04:48 UTC, PR opened 10:06:22, regression passed
10:07:05, full passed 10:08:05, merged 10:08:44, permanent build and
qualification completed by 10:09:15. Elapsed from issue creation
4 min 27 s, including CI. Active labor not separately measured.
No failed qualification. Parameter change RPCs total 0.40/0.41 s.
No construction optimization or narrower regression is justified.
Differences in runners do not demonstrate a speedup. No infrastructure
or publication changes.

## Limits and next step

No manufacturer-certified geometry or fit claim. Bounds and volume
do not establish every vertex of an edited profile, and no edited
save/reopen is asserted. Both profile owners remain process-disabled
for permanent DEV. Next owner: HUB75 Frame Tube, step0017. Initial
inspection found the retained SOURCE.md but no reference README;
the historical two-extrusion note must be distinguished from the
current one-extrusion annular sketch.

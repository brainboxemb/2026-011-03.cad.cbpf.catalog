# Change 0045 — HUB75 Panel mounting-bore investigation

Follow-up to step0018 / Change 0044 and [issue #254](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/254).
Diagnostic evidence complete; production construction approval pending.
The diagnostic branches were closed without merge.

## Objective

Reduce repeated construction and parameter recomputation of the six final
blind mounting bores. Compare the original 24 hole operations with a
six-circle sketch and one depth-limited subtraction for the final six.
Preserve the exact existing independent geometry and tolerances, all ten
edit/restore states and four edited reopens. Verify every direct consumer.
No change to the original production CAD, pin, process flags, shared
infrastructure or publication until a separate approval.

## Current S128 qualification

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0,
runtime image digest
`sha256:2c4335dd7124c03237e48006608fbdbc591e1a37636e9e37dd05bab011344849`.
Original model blob `d1fce26a5c947bc369a7b8c7f539e1035e0fcbeb`;
grouped model blob `646fcf54399d992c86e3357b86cf9c3d1f1c01f0`.
Both match the earlier S121 comparison.

| Run | Scope | CAD build and verification | Total pipeline | CI job |
| --- | --- | ---: | ---: | ---: |
| [48280875977](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280875977) | Original, 2 panel variants, 10 edits, 4 reopens; passed | 39.37 s | 54.11 s | 77 s |
| [48282011791](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48282011791) | Grouped, same checks; passed | 44.70 s | 56.01 s | 67 s |
| [48282389981](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48282389981) | Grouped, 5 direct consumer owners, 9 variants, 52 edits, 12 edited reopens; passed | 183.88 s | 195.83 s | 221 s |

Original and grouped isolated jobs used different CPU models (Xeon
6975P-C and EPYC 9V74); timings cannot be attributed to the construction.
Consumer qualification used EPYC 7763 and 3 workers. Consumer sources,
contracts and reference bytes were unchanged. Exact diagnostic revisions
`4a629b48eea7675d14079280a605a2e1dd4533d8` and
`5ad2c6b7b5abf0666b91763e28a17bbf10ebb177`, [PR #255](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/255).

## Same-host panel comparison

[PR #256](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/256), exact diagnostic
`b3b5becbe5a090bfe67487df2378475b71aca02e`,
[run 48283001026](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48283001026).
One Xeon Platinum 8573C runner, two workers, one wheel and immutable
image, four separate full builds in grouped/original/original/grouped
order. Original is a read-only source overlay; final grouped build is
the normal branch output. All four passed: two panel variants, ten
parameter changes, four edited reopens, 16 observations of all six
bore floors, eight Detailed bodies and one Basic body. Identical
inspection signature
`7e815e57d426d3acead508030dcc936a36a31212efa3c95342e86b9d6ac46904`.
Temporary host hook and driver were never merged.

| Metric | Original mean | Grouped mean | Reduction |
| --- | ---: | ---: | ---: |
| CAD build and verification | 53.35 s | 44.54 s | 16.5% |
| Detailed model creation | 6.77 s | 5.74 s | 15.2% |
| Ten parameter changes | 29.51 s | 23.00 s | 22.1% |
| Recomputed operations | 352 | 319 | 9.4% |
| Cache restores | 458 | 451 | — |
| Individual hole operations | 24 | 18 | 6 fewer |

Original CAD trials 53.59 / 53.10 s; grouped 45.39 / 43.70 s.
The previous S121 isolated four-per-source comparison #164 /
[48048668728](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48048668728)
also showed a local improvement (28.60 → 23.11 s). The broader
nine-variant crossover #161 / [48046011912](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48046011912)
did not establish a speedup. Current evidence supports a local
construction improvement, not a catalog-wide timing claim.

## Decision and limitations

Consider replacing the final six individually authored holes by one
depth-limited cut from the six-circle sketch. Automatic hole annotations,
machining-feature metadata, continuous parameter ranges and physical fit
are not proven equivalent. Only explicit owner approval can authorize
a new acceptance branch from current DEV with full checks. No change
to the accepted panel or consumers was made.

Potential further grouping must preserve relief, mounting-tube and boss
operation order. At the observed mount positions, same-type mount
stations are at least 142 mm apart and boss stations at least 129 mm
apart, but adjacent mount/boss centers can be 11 mm apart, less than
the sum of relief radius 5 mm and boss radius 7 mm. Broad grouping is
not covered by the current experiment.

Issue opened 10:30:30 UTC; isolated result complete 10:32:43; consumer
result complete 10:37:26; paired benchmark complete 10:41:05.
Elapsed to paired result 10 min 35 s including overlapping CI.
Active labor not separately measured. No diagnostic qualification failed.
Both diagnostic PRs closed unmerged; #254 remains open for approval.

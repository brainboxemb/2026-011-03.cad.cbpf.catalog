# Step0013 — Sheet Metal Bracket verification specification and selection

Accepted on DEV on 2026-12-09. Issue #220, Change 0035, PR #221.

## Result

The specification follows the accepted Bolted Flange structure. CAD
source, executable checks, all ten inputs, twenty existing edit/restore
transactions, edited thickness save/reopen, numerical limits and
independent production STEP are unchanged.

Both explicit test groups retain all ten tests in their former sorted
execution order. The independent evidence covers separate parameter
states; replacing it with one combined edit would not establish
equivalent geometry. No weaker combined assertion was introduced.
The independent corner extension is 2.886751345948 mm, hem volume
increase 240 mm³, and the four bend allowances follow
radians(angle) × (radius + K × thickness).

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | 70f0033d / [48251543487](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251543487) | 10 tests, 20 edits, reopen, STEP and bend checks passed | 6.56 | 23.63 |
| Full | f4c91928 / [48251715291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251715291) | 10 tests, 20 edits, reopen, STEP and bend checks passed | 10.60 | 25.76 |
| DEV build | 4eb363ef / [48251878414](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251878414) | Passed; publication skipped | — | — |
| DEV qualification | 4eb363ef / [48251892853](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251892853) | Passed; no active affected model | — | — |

Candidate and merged tree: 37150473bac87f4272b6397fa6d1da53ac2a478c.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft
0.57.0 / v0.3.13. Reference STEP blob c6323c6ebe53cfcdc5f5af10e0578235ab646326
is unchanged. Only Bolted Flange remains active on DEV; permanent checks
are not additional bracket geometry evidence. Full-run parameter changes
took 2.28 s and STEP comparison 3.77 s. The two runs used different CPU
types, so their times are observations, not a controlled benchmark.

## Basic-model review completion

All eleven basic owners now have a Verification Specification with the
same six main sections and an independent-calculation appendix. All 210
relative document links resolved in the exact full candidate. Ten
single-body owners have explicit model/regression groups; the fixed
Hinge uses its existing ordered YAML joint-motion contract instead.
The eleven owners have been individually qualified at S128 in their
respective delivery steps. This is not a new combined-catalog run.
Only Bolted Flange is enabled in the ordinary DEV lane.

## Work review

The implementation PR opened at 07:23:04 UTC. Regression passed at
07:23:38 and full at 07:24:53. The governed merge completed at
07:25:26, followed by both successful permanent gates. No failed
qualification runs, changed tolerances or shared framework changes.
Active labor was not measured; elapsed intervals include automated CI.
The preceding Pi and Hinge reviews were completed in the same requested
work block.

## Remaining work

Several edited checks assert directional change rather than complete
solid equality; only the thickness state has an edited reopen checkpoint.
The flat-pattern checks do not prove a manufacturing DXF or full unfolded
perimeter. Combined-state qualification is not established. Semantic
edge-selector adoption #5 remains separately scoped. No publication,
MAIN promotion, EXP changes or reactivation of parked owners.
The basic-model review is complete; further catalog-owner work follows
the existing delivery plan and maintainer scope.

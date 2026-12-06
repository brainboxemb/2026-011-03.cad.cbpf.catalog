# Migration report — Sheet Metal Bracket

**Completed 2026-12-06 on dev**, CBPF S107; PR [#7](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/7),
merge `09d2f9f03d09fbfc2143fce54b793ad8ddb06493`.
This is a retrospective, not a prospective qualification plan. Main
publication is outside this acceptance boundary.

## Scope and result

The initial source already existed in the historical SCPF migration PR
#497; the CBPF geometry file required only namespace reconciliation.
The 42-line model is unchanged from the transferred CBPF geometry.
The original native rule, three flange commands and one hem are retained.
The immutable production STEP is blob `c6323c6ebe53cfcdc5f5af10e0578235ab646326`.
The final contract has 77 lines of JSON and 206 lines of model-owned Python
checks. There are ten authored parameters and 20 edit/restore transactions.
Native STEP maximum deviation 3.0316726906676195e-10 mm; volume difference
1.4588295016437769e-9 mm³. One distinct edited thickness save/reopen, the
bend radii and K-factor-dependent four-bend flat pattern passed. No
tolerance relaxation. No manufacturing DXF/PDF or fabricated-part claim.

## Measured execution and chronology

All times in this table are measured CI metrics; host includes native.
Timestamps are UTC. The elapsed development window includes other parallel
work; active agent labor was not instrumented and cannot be reconstructed
reliably. Prior historical migration effort is not included in the sums.

| UTC start | Run | Native s | Host s | Outcome / purpose |
| --- | --- | ---: | ---: | --- |
| 12:33:24 | 47649926499 | 2.20 | 18.05 | Failed: incorrect assumption about long flange envelope |
| 14:21:45 | 47660380857 | 5.77 | 28.16 | Correct coupled envelope; three edit/restore pairs |
| 14:24:55 | 47660692398 | 5.47 | 19.15 | Hem change and native command inventory |
| 14:26:37 | 47660860942 | 5.90 | 20.51 | End flange and thickness |
| 14:30:56 | 47661289639 | 9.63 | 27.77 | Complete ten-input coverage; edited reopen |
| 14:34:02 | 47661604990 | 8.28 | 26.48 | Activation candidate and flat pattern |
| 14:35:56 | 47661798127 | 9.82 | 28.14 | Final analytic bend allowance assertions |
| 14:39:04 | 47662102004 | 1.37 | 16.58 | Integrated dev baseline publication |
| 14:39:11 | 47662112638 | 6.84 | 22.04 | Integrated impacted full qualification |
| | Total (9 runs) | 55.28 | 206.88 | 7 candidate runs, 2 permanent runs |

The resumed qualification window (first successful job start 14:21:45 to
permanent qualification completion 14:39:41) is approximately 18 minutes.
The PR existed since 11:19 UTC; this is not evidence of continuous labor.
The final successful PR run is
[47661798127](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47661798127).
The permanent full qualification is
[47662112638](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47662112638).

## Review: why a small migration took too long

- The initial independent expectation was wrong: a 5 mm increase of a
  flange height also moves the end intersection by 5·cot(60°). This was a
  test-authoring error, not a CBPF defect.
- The model geometry already matched production. Six successful PR
  qualifications then incrementally added assertions to the same model.
  The last two both repeated all 20 edit transactions and the default
  STEP comparison. This was avoidable serial test-authoring churn.
- The final 42-line model is small relative to 283 lines of verification.
  This ratio is descriptive, not a coverage target. Much of the mechanism
  (persistence, command transport, generic sheet-rule behavior) is already
  owned by CBPF/runtime. Only product-specific design risks belong here.
- Native execution was not the main bottleneck: the nine observed runs
  consumed 55.28 native seconds versus 206.88 host seconds; the remaining
  wall-clock time includes authoring, reviewing, scheduling and parallel
  tasks. Do not equate elapsed time with agent labor.

## Improvements for subsequent migrations

Inspect the production source, existing contracts and upstream qualification
before authoring one consolidated model-specific acceptance contract. Select
representative independent edit risks, reuse each edit state for all applicable
assertions, retain the independent STEP and one distinct persistence checkpoint
where warranted. Do not retest every API mechanism on every model. Prefer a
single focused qualification plus a correction run only if needed. If a
standard composition fails, record a minimal upstream reproducer and park
the owner rather than inventing a model-specific workaround.

Every finished model must receive a retrospective like this, identifying
actual acceptance, measured execution, observed mistakes, avoidable work,
upstream blockers and improvements. Record elapsed and CI time separately;
mark active labor unknown unless measured. Do not write a completion report
for an unfinished or merely green diagnostic candidate.

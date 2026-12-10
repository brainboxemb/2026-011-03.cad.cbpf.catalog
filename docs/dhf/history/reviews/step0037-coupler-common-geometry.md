# Step0037 — Coupler common geometry

Accepted on DEV on 2026-12-09; #133, Change 0064, PR [#314](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/314).

## Source and decisions

Moved 41 shared mounting and rear-reference constants into owner-local modules, preserving their values. Edge stock and support construction are named separately; added physical section diagrams. All 62 protected verification/reference blobs were unchanged; no stale import in 68 other active files. No geometry, parameter, toolchain or reference change. No rejected CAD candidate recorded for this step. Further work on tangent domains and entry selection belongs to separate steps.

## Acceptance evidence

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | b3ed07d4 / [48343193828](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48343193828) | 15 cases, 21 edits passed |
| DEV primary | [48343965603](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48343965603) | Passed |
| DEV impacted | [48343985297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48343985297) | Passed |

Qualified source `b3ed07d4e1968ae3daece726750545b09fc4052c`; squash DEV `6dc163e4bd39023330d9611c5af754a20259a6ff`.
CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
CAD build and verification 133.60 s; total pipeline 145.50 s. Permanent DEV remains restricted to Bolted Flange; these owner tests were explicitly selected in the work branch. No reactivation or publication.

## Chronology

PR opened 15:59:00 UTC; squash 16:02:38 UTC. These are elapsed event timestamps, not measured active labor. No separate active-labor timing recorded.

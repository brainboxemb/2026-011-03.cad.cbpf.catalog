# Step0042 — Wall Hook rounded window

Accepted on DEV on 2026-12-09; #133, Change 0069, PR [#323](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/323).

## Source and decisions

Used public Polygon2D vertex radii before the triangular window cut, replacing three numeric solid-edge picks. Outer fillet/chamfer, access bore, countersinks and drawing retained. Native witness changes from two solid fillets to one solid fillet plus three sketch fillets. Independent nominal production STEP passes. Nine existing hole edits and radius 2→1.8→2 mm pass. Independent checks derive upper two arc centers, radius, sweep and axial extent from triangle geometry; lower arc excluded from this specific check because of possible access-bore intersection. Restoration checks original geometry and bores. First candidate run [48364745210](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48364745210) passed; reconciled with panel change before final run. No changed tolerances or reference bytes. Not a proof of arbitrary radius range.

## Acceptance evidence

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | ca5c292d / [48365191014](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365191014) | 1 cases, 11 edits passed |
| DEV primary | [48365896664](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365896664) | Passed |
| DEV impacted | [48365915176](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365915176) | Passed |

Qualified source `ca5c292dcb94d43e42cabadbb4ac87b7df0684cc`; squash DEV `a17f64f38b8014eed0d9ed179b724dcb1e625df8`.
CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
CAD build and verification 19.35 s; total pipeline 30.12 s. Permanent DEV remains restricted to Bolted Flange; these owner tests were explicitly selected in the work branch. No reactivation or publication.

## Chronology

PR opened 17:41:33 UTC; squash 17:47:17 UTC. These are elapsed event timestamps, not measured active labor. No separate active-labor timing recorded.

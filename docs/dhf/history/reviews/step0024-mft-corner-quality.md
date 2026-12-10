# Step0024 — MFT corner component quality

Accepted on DEV on 2026-12-09. Issue #275, Change 0051, PR #276; resolves
the diagonal mirror handoff #176.

## Result

| Review aspect | Outcome |
| --- | --- |
| Geometry | Bracket and insert retain one closed physical body each, their original envelopes, volumes, interfaces, material and all public parameter values. |
| CBPF construction | Bracket shares one triangle builder; gussets are machined locally before union, with existing native rail-hole patterns and optional X stations. Insert reflects the lip and lug across one native x=y plane, retains four joins and the named-edge root fillet. |
| Source quality | Build methods show construction order; private methods own the walls, gussets, foot, rail holes, insert outline, clips and fillets. Owner READMEs correctly describe local origins and installed placement. |
| Verification | Both specifications state physical dimensions, inspection and limits. Python checks reuse independent YAML inputs, tolerances and presentation; historical analytical volume formulas replace duplicated literal tables, reproducing all 20 nominal/edited values exactly. Every original edit and physical assertion is retained. |

Bracket is not identical to its old STEP because of the approved driver
access. The corner assembly verified the existing volume delta
769.6902001294948 mm³. Its insert comparison remains identical, maximum
deviation 4.974e-13 mm. No STEP or reference asset changed. Only two
native command witnesses change in insert YAML: four rather than six
moves and one shared angled plane; two mirrors remain.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline |
| --- | --- | --- | ---: | ---: |
| Initial diagnostic | f38f1443 / [48307352492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48307352492) | All physical checks passed; old move count rejected (6 expected, 4 actual) | 49.61 s | 66.20 s |
| Final full | 52c7aff0 / [48307999382](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48307999382) | Four owners, 25 edits, both components and both assemblies passed | 57.79 s | 72.96 s |
| DEV primary | [48308447083](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48308447083) | Passed; no automatically selected owners | — | — |
| DEV qualification | [48308466500](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48308466500) | Passed; no automatically selected owners | — | — |
| Cleanup | [48308451642](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48308451642) | Passed | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact full head 52c7aff0665df38609c8be8da1d8b0bf87f9f844 and merged DEV
dd40502509acdd996504ab64fa02fb981cf9fde4 have identical tree
2ab5347b216d84dc542699a8cdde2fdf2ed4276b.
The process-disabled owners do not receive a second CAD build on DEV.

## Performance

| Model | Individual build and verification seconds | Edit transactions |
| --- | ---: | ---: |
| MFT rail corner bracket | 6.31 | 10 |
| MFT rail corner insert | 4.79 | 8 |
| MFT rail corner assembly | 24.47 | 3 |
| Simple MFT assembly | 57.20 | 4 |

Parallel worker times overlap; do not sum model times as batch wall time.
Final runner AMD EPYC 9V74, four CPUs available, three workers. Summed
RPC costs: 25 parameter edits 26.06 s, three comparisons 11.78 s,
three STEP imports 6.29 s. Runtime preparation 8.80 s includes
image pull 8.74 s and overlapping wheel preparation 6.84 s.
No performance improvement claimed from the refactor.

## Work review and limits

Request 12:55:30 UTC, issue opened 12:56:52, draft PR 12:59:12,
initial diagnostic completed 13:00:35, final full 13:02:49–13:04:13,
merge 13:05:17, permanent qualification completed 13:05:47,
cleanup 13:06:10. Elapsed 10 min 40 s to cleanup, including CI and
connector calls; active labor was not measured independently.

The initial diagnostic deliberately retained the old count to confirm
the actual operation delta, but unnecessarily selected both consumers
before the final witness update. Scope future count-only experiments
to the affected part; qualify all impacted consumers on the final
source. No failed geometry or tolerance change. The Simple MFT assembly
dominates runtime; #10 now records the measured costs and a proposal
to replace the expensive historical bracket nonidentity comparison
only after a stronger independent localized difference proof exists.

The bracket rail dimensions still mirror the shared rail contract;
review common ownership with the next rail component. Retained
explicit wall-normal hole directions and physical depth because they
correctly represent the qualified patterned holes. No speculative face
or sketch topology change. No physical load or printed-part fit claim.
All process flags and publication freeze remain unchanged.

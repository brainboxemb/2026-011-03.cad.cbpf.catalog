# Step0029 — Guide Rail profile quality

Accepted on DEV on 2026-12-09; #291, Change 0056, PR #292.

## Result

| Review aspect | Outcome |
| --- | --- |
| Geometry | Exact 59/99 unique source vertices, section widths/heights/areas, symmetric extrusion and material retained. |
| CBPF construction | One public Polygon2D and symmetric extrusion; no new modeling operations or editable parameters. |
| Source quality | Active section data owns its source in cbpf/profiles.py; no active historical SCPF imports. Actual MFT uses the rail-owned Festool width for guide centering. |
| Verification | Both pinned historical source blobs are parsed without importing model code. Existing independent profile oracle checks all 177/297 edges and 61/101 faces at each of the same three edits per profile. Original bounds, volume, parameter and presentation checks remain. MFT reuses the same independent reader with its independent placement datums. |

Static comparison confirmed exact point literals, unique vertices and
no consecutive collinear triples. The two retained profiles have
signed areas 446.7737 and -461.2817955 mm²; the Makita verification
loop is reversed for the oracle only. Active point order remains
unchanged. No historical coordinate or STEP blob, expected YAML,
tolerance or pin changed. Separate historical data and current authoring
are intentional; the old files are immutable evidence, not an active
model dependency. Original third-party STEP not retained. No
manufacturer fit or fabrication accuracy claim.

## Acceptance

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| Full | 78c68528 / [48320904882](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48320904882) | Three cases, ten edits passed | 68.41 | 79.41 |
| DEV primary | 48321353821 | Passed | — | — |
| DEV qualification | 48321383937 | Passed | — | — |
| Cleanup | 48321358504 | Passed | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact qualified head 78c68528a330de47dfe7f972e68724451542b9a3 and
merged DEV 614b72c577cc2af64e5889f77c4fc9f587c82015 have identical tree 3900be355fcee0b3dcfe6a159c679ced78c2a943.
Parked models are excluded from automatic permanent CAD builds.

## Performance and limits

| Model | Individual build and verification seconds | Edits |
| --- | ---: | ---: |
| Festool | 2.24 | 3 |
| Makita | 3.88 | 3 |
| Simple MFT assembly | 67.70 | 4 |

Parallel worker times overlap. EPYC 7763, four CPU affinity, three
workers. Ten parameter changes total 25.08 worker s; 38 face RPCs
2.94 s; 18 edge RPCs 0.49 s; six interference checks 5.17 s.
Six additional face and edge observations for the rails establish
stronger geometry evidence with no extra parameter transaction.
The assembly dominates wall time; no controlled before/after speedup
claim. Full boundary observations are at the edited lengths including
the return to nominal, not every saved reopen.

Issue opened 14:10:00 UTC, candidate PR 14:11:41, full completed
14:13:19, merged 14:14:00. Single full run, no failed qualification.
Minor TC-02 requirement cross-reference corrected in this retrospective;
the actual executed test already checked GR-04. Active labor not
independently measured. Publication and activation unchanged.
Next: reconcile the outstanding source/replay separation audit #133/#134
with current DEV; coordinate intentional Flex Bench Dog geometry #260
with the Forge workstream rather than introducing a catalog workaround.

# Step0043 — Hinge axis source

Accepted on DEV on 2026-12-09; #133 A14, Change 0070, PR #325.

The fixed joint anchor now reads the same knuckle Y/Z fields as the cylinder, rather than duplicating 33 and 4 mm. Public wildcard import and component-local section/orientation comments added. Existing leaf fields, fixed construction-time frame, joint name, limits, native pose and all independent reference and verification files retained. Only the Hinge model.py blob changed within the owner; root ci.yml also unchanged.

S128 AnchorFrame accepts literal coordinates only. The existing assembly exposes no CAD user parameters. This change removes duplicate source values; it does not qualify editable anchors or arbitrary leaf overrides.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Initial full PR | 671fb8b3 / [48366979291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48366979291) | Passed |
| Final full PR | d7544c77 / [48367275071](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48367275071) | 1 case, six joint drives, existing 90-degree save/reopen and restored 60-degree pose passed |
| DEV primary | 48367662206 | Passed |
| DEV impacted | 48367688219 | Passed |
| Cleanup | 48367667199 | Passed |

Exact final qualified source d7544c772e127f94ea46ec84351624751708881c; squash DEV 000129e842719656e12768aa8ac95268451c0ddb. CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0. CAD build and verification 1.19 s, total build pipeline 16.99 s. Reconciled the candidate with the preceding accepted documentation-only change before final qualification. No failed CAD run. PR opened 17:52:36 UTC, merged 17:55:59 UTC. Elapsed timestamps, not measured active labor.

Permanent DEV remains restricted to Bolted Flange; Hinge was explicitly selected on the work branch. No reactivation, publication, library change or new reference. No claim for continuous collision-free motion or hinge strength.

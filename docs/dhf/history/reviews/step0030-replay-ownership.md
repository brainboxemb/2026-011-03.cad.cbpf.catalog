# Step0030 — Retained replay source ownership

Accepted on DEV on 2026-12-09; #133 A01, Change 0057, PR #294.
Reconciles old draft #134 without replacing current model specifications.

## Result

Seven independent replay scripts moved from cbpf/ into owner-local verify/.
Two retained their exact blobs and five differ by one path-only line.
Three immutable native-command fixtures moved to reference/:
production-replay.json and restored-replay.json for Pi, and
center/reference-source.json for HUB75 coupler. All three Git blob IDs
are unchanged. Cross-owner numeric evaluator watches and current
documentation links follow the new paths. Product geometry file
edge/reference_features.py remains in cbpf/.

Exact recursive tree comparison against DEV 9363a7a80b1df3be1aca7e7d30bb7850caf5fa82
found ten original paths removed and the ten intended destinations
added. No surviving active CBPF geometry source, expected YAML, STEP
blob, public variant, process flag or toolchain changed. The current
source inventory contains none of the ten misplaced paths. The original
audit is retained with current disposition updates.

## Acceptance

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| Initial | 823671b7 / 48322957299 | Cancelled by newer head after link correction | — | — |
| Final | fa0ceda0 / [48323117926](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48323117926) | 122 CI tests and 15 baseline cases passed | 17.29 | 29.12 |
| DEV primary | 48323515242 | Passed | — | — |
| DEV qualification | 48323535852 | Passed | — | — |
| Cleanup | 48323520814 | Passed | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact qualified head fa0ceda0b040c1b6b0e2edb1e4dd125c9231b3d7 and
merged DEV 12b8c30968c9404aafaa1a183cb5ca5435ee7d8f have identical tree 7570bd49258d515665580fa1a54acfa410e13158.
The selected baseline covers Pi (1), coupler (10), panel (2), clamp (2).
It is not a new full model or historical regeneration qualification.
Original reference and edit evidence remains valid and unchanged.

## Work review and limits

Candidate PR opened 14:21:59 UTC. A remaining Panel README directory
link was found after the first qualification started; corrected in
fa0ceda0. Initial run cancelled automatically. The new exact final run
completed 14:23:53; merged 14:24:45. Three model workers on Intel Xeon
6975P-C. No failed geometry or software test. Active labor not
independently measured. The initial broad file scan exceeded the
connector call limit; targeted checks and exact tree comparison were
completed instead. This is not a new whole-catalog audit or a fresh
historical SolidCraft replay. Historical replay execution remains #72.

Next: A02 #136, the curved-slot clamp candidate. Its historical S121
run 47921987815 passed nominal female geometry but failed the first
edited envelope check (interference 0.3 mm). Reconcile on current
accepted API and prove edited geometry before adoption. Do not treat
nominal success as evidence of native associativity. No publication,
activation or new dependency pin.

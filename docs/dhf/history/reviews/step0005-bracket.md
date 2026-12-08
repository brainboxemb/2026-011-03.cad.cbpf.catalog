# Step0005 — Bracket verification specification and parameter coverage

Accepted on DEV on 2026-12-08. Issue #196, Change 0027, PR #197.

## Result

The L Bracket specification follows the accepted Bolted Flange structure.
All 18 relative links resolve. The existing model source, eight parameters,
nominal geometry and comparison limits are unchanged.

The nominal test now checks the two complete cylindrical bore walls and
their clear axes, in addition to the existing hole-centre, body and command
checks. The seven cumulative edits are retained, with a separate height
change and an all-eight-input combined regression change. Expected volumes
are calculated from the L-section area minus the two holes; nominal
22,385.309769726144 mm³, height edit 24,185.309769726144 mm³, combined
38,928.16378150447 mm³. Full tests make nine parameter changes, regression
makes one.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | 70492ebe / [48153842496](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48153842496) | 1 variant, 1 edit, passed | 1.11 | 17.83 |
| Full | 33c3612c / [48154036750](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48154036750) | 1 variant, 9 edits, passed | 2.25 | 19.46 |
| DEV build | d6cece0d / [48154266542](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48154266542) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | d6cece0d / [48154288263](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48154288263) | 32 Pages module tests passed; no active affected model | — | — |

Candidate and merged tree: f9c61a22a5d9bd2787a01ac401efc707dd2e7b64.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17, SolidCraft 0.57.0
/ v0.3.13. Bracket remains process-disabled on DEV; the model evidence
comes from the explicit PR runs, not the permanent gates. No publication
or infrastructure changes. Only Bolted Flange remains active.

## Work review

The implementation PR was created at 20:26:42 UTC. Regression passed
at 20:27:18, full at 20:28:16. Governed merge completed at 20:28:59;
the permanent gates passed by 20:29:34. No failed qualification runs.
The final review was delayed by an unrelated discussion, then resumed at
the maintainer's direction at 20:46 UTC. Active labor was not measured.
Elapsed time includes CI and separate user turns.

## Remaining work

The fillet is checked through its contribution to volume and command count,
not an independent radius measurement. Seven changes are cumulative,
not individually isolated. Bore rays check the axes, not all of the open
cross-section. No edited-state save/reopen or independent STEP comparison
is claimed. General infrastructure work remains on EXP. CSG Cube is next.

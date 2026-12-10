# Step0012 — Hinge verification specification

Accepted on DEV on 2026-12-09. Issue #217, Change 0034, PR #218.

## Result

The specification follows the accepted Bolted Flange structure. All 16
relative links resolve. The model, original source, YAML expectations and
numerical limits are unchanged.

Independent integration of the plate/cylinder overlap gives
5576.406766230662 mm³ per leaf. The independent rigid-transform formula
and transformed plate corners reproduce the four distinct angle states,
including the original 60-degree source pose. Both test modes retain
all six drive requests, the two clamped requests, component and joint
identity checks, edited save/reopen at 90 degrees, and the 60-degree
restore. The fixed hinge has no user dimensions; no artificial Python
parameter suite or unsupported selection schema was introduced.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | c4aa2c95 / [48250530355](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250530355) | 1 variant, six drives and reopen passed | 1.04 | 19.63 |
| Full | 34e3a520 / [48250677511](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250677511) | 1 variant, six drives and reopen passed | 1.28 | 21.03 |
| DEV build | 10e2fea4 / [48250823217](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250823217) | Passed; publication skipped | — | — |
| DEV qualification | 10e2fea4 / [48250834861](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250834861) | Passed; no active affected model | — | — |

Candidate and merged tree: fc004f6df0eea1e040efacbbfbcb8caa5a3f9f62.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft
0.57.0 / v0.3.13. Only Bolted Flange remains active on DEV; permanent
checks are not additional Hinge geometry evidence. Joint-motion phase
took 0.19 s in regression and 0.22 s in full.

## Work review

The implementation PR opened at 07:15:52 UTC. Regression passed at
07:16:22 and full at 07:17:26. The governed merge completed at
07:17:59, followed by both successful permanent gates.
No failed qualification runs, changed tolerances or shared framework
changes. Active labor was not measured; elapsed intervals include CI.

## Remaining work

The current runner cannot use focused mode for Hinge because it requires
a model-local Python parameter test. This is documented, not worked around.
The motion tests do not establish continuous collision-free travel,
physical fit or strength. Only the 90-degree edited state is reopened;
the restored original pose is checked in memory. Sheet Metal Bracket
is next.

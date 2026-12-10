# Step0004 — Wall Hook structure and verification

Accepted on DEV on 2026-12-08. Issue #193, Change 0026, PR #194.

## Result

Separated the unchanged technical drawing declaration into
`cbpf/wall_hook_drawing.py`; the original component remains the model
root. Geometry, nominal parameters, STEP reference and numerical limits
are unchanged. The model-local specification follows Bolted Flange's
accepted structure. All 21 relative links resolve.

The eight existing edit/restore checks are retained. The new combined
regression test changes four screw-hole inputs together. Its expected
volume, 10130.320247766707 mm³, is calculated from the independent nominal
STEP volume and two analytical bore-volume differences. The full model
group executes nine edits; the regression group executes one.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | 0d56b17c / [48150767496](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48150767496) | 1 variant, 1 edit, STEP comparison and drawing export passed | 9.40 | 25.15 |
| Full | 187e44b9 / [48151025189](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48151025189) | 1 variant, 9 edits, STEP comparison and drawing export passed | 14.30 | 28.76 |
| DEV build | 952994f1 / [48152618571](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48152618571) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | 952994f1 / [48152647776](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48152647776) | 32 Pages module tests passed; no active affected model | — | — |

Candidate and merged tree: de2662d501d4513597f49b7a44feee1fc17763ad.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft
0.57.0 / v0.3.13. Only Bolted Flange remains active on DEV. Wall Hook
was explicitly selected on the work branch without changing process:false.
The permanent runs are not additional Wall Hook geometry evidence.

Full test operation timings: parameter changes 4.28 s, STEP comparison
1.52 s, drawing artifact generation 0.74 s. These are individual measured
phases, not the complete CAD batch or CI job.

## Work review

The implementation PR was created at 20:10:58 UTC, regression passed
at 20:11:35 and full qualification passed at 20:12:56. The maintainer
resumed work at 20:19:53; governed merge completed at 20:20:27.
Both permanent gates passed. Active labor was not measured; elapsed
time includes CI and separate user turns. No failed qualification runs.
One connector read failed with a temporary server disconnect and succeeded
after retry.

The maintainer requested clearer timing terminology at 20:20 UTC.
AGENTS.md now specifies the measured scope of each timing and prohibits
ambiguous timing labels. Existing JSON keys and historical evidence are
unchanged.

## Remaining work

Drawing generation checks the file format and inspection output, not
every drawing dimension. Twelve of sixteen inputs are nominal-only.
The edited-state tests do not independently measure the full countersink
cone or tool access geometry; the retained nominal STEP check covers
the complete nominal shape within its comparison limits.
No tolerance or general test framework changes. Bracket is next.

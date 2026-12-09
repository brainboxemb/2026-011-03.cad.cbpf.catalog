# Step0009 — Sample Plate verification specification and corner checks

Accepted on DEV on 2026-12-09. Issue #208, Change 0031, PR #209.

## Result

The specification follows the accepted Bolted Flange structure. All 21
relative links resolve. CAD source, three inputs, four original
edit/restore states, numerical limits and independent STEP are preserved.
The minimal default drawing declaration remains unchanged.

The four R6 corners are now checked directly at nominal and edited
dimensions. The existing bore and boss checks are retained. The model-local
assertions are shared by the four-state test and the new combined edit
of all three inputs. Full verification performs five edits; regression one.
Independent nominal volume is 34,793.84037290878 mm³, combined
56,304.778443079034 mm³.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | 90419b88 / [48246696639](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246696639) | 1 variant, 1 edit, STEP and drawing passed | 4.09 | 22.30 |
| Full | 7a288f14 / [48246861751](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246861751) | 1 variant, 5 edits, STEP and drawing passed | 7.00 | 22.69 |
| DEV build | 6297d210 / [48246992034](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246992034) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | 6297d210 / [48247008885](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247008885) | 32 Pages module tests passed; no active affected model | — | — |

Candidate and merged tree: bf448387a230b771cecaf0b37b1098e3270a09db.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft
0.57.0 / v0.3.13. Reference STEP blob ef6bb8323241da2d0eea0094c936f425990e53c0
is unchanged. Only Bolted Flange remains active on DEV; permanent checks
are not additional Sample Plate geometry evidence.

Full run individual operation timings: parameter changes 0.36 s, STEP
comparison 4.46 s and drawing artifact generation 0.16 s. These are
measured phases, not the complete CAD build or CI job.

## Work review

The implementation PR opened at 06:48:35 UTC; regression passed at
06:49:07 and full verification at 06:50:27. The governed merge completed
at 06:50:47. Both permanent gates passed by 06:51:15. No failed
qualification runs, changed tolerances or shared framework changes.
Active labor was not measured; elapsed intervals include automated CI.

## Remaining work

Bore and corner checks do not prove every boundary. STEP comparison
covers nominal geometry only. Edited-state persistence, arbitrary input
ranges and drawing-view correctness remain unqualified. The default
drawing is one declaration, not a separate drawing-authoring program;
no additional helper was introduced. Plastic Enclosure is next.


## Source authoring follow-up — 2026-12-09

Change 0082 / #344 separates the mounting end offset from the independent boss diameter. Three sketches, five edits, nominal reopen, original STEP and drawing checks passed in 48394683576. Retain the finite bore until equivalent compound-union face support is qualified.

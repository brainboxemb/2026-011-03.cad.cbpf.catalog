# Step0011 — Plastic Enclosure Pi verification specification

Accepted on DEV on 2026-12-09. Issue #214, Change 0033, PR #215.

## Result

The specification follows the accepted Bolted Flange structure. All 21
relative links resolve. CAD source, five parameters, six existing
edit/restore states, independent volume values, presentation, numerical
limits and restored STEP remain unchanged.

The new combined edit changes all five inputs together and must reach
the independent fifth-state volume of 28,407.87668549596 mm³. Full
verification performs seven edits; regression one. Both retain the
nominal restored STEP comparison and final-body presentation checks.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | bb9b3e0f / [48249229558](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48249229558) | 1 variant, 1 edit, STEP passed | 11.41 | 26.61 |
| Full | e56f3be9 / [48249381100](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48249381100) | 1 variant, 7 edits, STEP passed | 17.29 | 35.11 |
| DEV build | 80e12538 / [48249583089](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48249583089) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | 80e12538 / [48249599945](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48249599945) | 32 Pages module tests passed; no active affected model | — | — |

Candidate and merged tree: 963f9ffe5d1ff66b9034d162e37778d95fd32e15.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft
0.57.0 / v0.3.13. Reference STEP blob f4da31253e08aed2ce2bd698beef67992d97cc4b
is unchanged. Only Bolted Flange remains active on DEV; permanent checks
are not additional Pi enclosure geometry evidence.

Full-run measured parameter changes: 4.89 s. STEP comparison: 7.81 s.
These operation times are not the complete CAD build or CI job.

## Work review

The implementation PR opened at 07:06:46 UTC. Regression passed at
07:07:24 and full verification at 07:08:37. The governed merge completed
at 07:09:17; both permanent gates passed. No failed qualification runs,
changed tolerances or shared framework changes. Active labor was not
measured; the elapsed interval includes automated CI.

## Remaining work

Current edited-state checks cover envelope, volume and presentation,
not individual feature dimensions, edited persistence or complete
edited STEP comparison. The historical seven-state reference comparison
remains historical evidence, not a current gate. The earlier regressed
production reference remains historical only. Hinge is next.


## Source authoring follow-up — 2026-12-09

Change 0083 / #345 separates shell, posts, openings, vents and engraving into readable operations, and selects PETG at the public component factory. Seven edits, nominal reopen, restored independent STEP and material checks passed in 48395339114. Original fixed PCB and connector positions remain unchanged.

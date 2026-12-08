# i003 — Independent verification plan and regression

Accepted on DEV on 2026-12-08. Change 0019, controlling issue #172, implementation PR #173. This retrospective is documentation only, not a new numbered change or milestone.

## Scope and result

Corrected the i002 process error: existing assertions had been reverse-documented as requirements and the technical pilot pass was mistaken for approval to roll out. Bolted Flange is the sole revised model example. The current plan describes the product, independent numerical expectations, inspection methods, test procedures and acceptance criteria in accessible engineering English. Research and implementation history remain in [Change 0019](../../changes/0019-i003-independent-verification-pilot.md). AGENTS.md and the verification guide now require readable engineering language.

- Full model testing includes the nominal state, the original 15 parameter edits and TC-04 (one transaction changing all eight inputs). Routine regression selects the nominal checks and TC-04 only. Unchanged owners without explicit regression tests retain all existing checks, including assembly and reference checks.
- Existing runner and CI structure retained. Directly changed owners receive full checks; unchanged downstream owners receive regression. Pure dependency-pin updates select regression; missing history, other root configuration changes and shared infrastructure changes retain full qualification. Regression cannot supply a full promotion receipt.
- All 27 model-owned behavioral entrypoints reviewed; only Bolted Flange opts into reduced regression. No CAD geometry, expected YAML, numeric tolerance, public variant or dependency pin changed. No catalog-wide rollout or MAIN promotion.

## Exact acceptance evidence

Toolchain: CBPF step0121, `84e953381052c73319491a52aea43ddcc3c7234a`; SolidCraft 0.57.0, container v0.3.13.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Focused full pilot | 4bc95682 / [48093241563](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48093241563) | 245 host tests; 1 model, 15 edits; native 6.04 s, host 24.68 s |
| Regression controls | 53cc2267 / [48097010291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48097010291) | 359 host tests; 3 models, 9 edits (Flange 1, Sample Plate 4, Simple MFT Assembly 4); native 65.69 s, host 82.13 s |
| Initial full candidate | e3cde1a0 / [48097551413](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48097551413) | 418 host tests; 52 variants, 307 edits; native 448.44 s, host 468.25 s |
| Rename safety correction | e343e7c9 / [48112823312](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48112823312) | 420 host tests; 52 variants, 307 edits; native 366.03 s, host 392.25 s |
| Final exact full candidate | 4e8623e56cea581674e83c2c5684ef81035e2687 / [48115720023](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48115720023) | 420 host tests (9+250+111+18+32); 52/52 variants, 307 edits, zero failures; native 368.94 s, host 389.17 s; 3 workers, 6 sessions |
| Integration | #173 / 4fdedd45ac093457285b2bc81f0ef957512b06ea | Squash by repository /merge workflow; merged 17:23:58 UTC; identical candidate and merged tree 9335f8aa20e9ddc1fb3703525637d5b450660e1f |
| Permanent DEV build | [48117802480](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48117802480) | Passed 17:26:57 UTC; 420 host tests, 52 variants; native 115.40 s, host 135.41 s |
| Independent DEV full qualification | [48117821608](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48117821608) | Passed 17:30:14 UTC; 420 host tests, 52 variants, 307 edits, zero failures; native 310.25 s, host 327.32 s; 3 workers, 6 sessions |

Final candidate full artifact 16192923946, verification 16194295339, performance 16192548372. Permanent DEV full qualification artifact 16194432620, catalog qualification artifact 16194501176. Branch cleanup [48117806471](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48117806471) and Pages [48118385520](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48118385520) / deployment [48118594451](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48118594451) also passed. All implementation acceptance evidence is tied to the exact source SHA. Both permanent gates completed before this report was written.

Flange full coverage adds exactly one edit, one face query, one ray RPC and 18 rays over i002; the other 51 variants retained their counts. Full versus regression for Flange is 16 versus 1 edits; standalone regression took 1.77–2.15 s, the multi-model regression control 2.53 s for Flange, final full 6.65 s. Different runner environments and scope prohibit a controlled end-to-end speedup claim.

## Research, errors and decisions

Direct inspection of the published STEP with CadQuery/OCCT independently confirmed nominal geometry. Fifteen locally constructed edited geometries and seven deliberate defects were examined; these are supplementary geometry witnesses, not native edit qualification. A small unintended through hole or pocket could pass the proposed relaxed volume/expected-hole checks without extra boundary evidence. Existing strict limits caught all seven defects. The broader tolerance proposal and additional boundary check are deferred in #174; no approval inferred. Current limits are digital comparison epsilons, not manufacturing tolerances. The supplementary prototype cannot be substituted for native parametric qualification.

The first plan was too much a research report; the maintainer requested a standalone usable plan, clear calculations, preconditions, procedures and readable test docstrings. The corrected document reflects actual implemented evidence, not proposed criteria. Retain the original research in Change 0019. A temporary Python fixture with literal newline escapes caused regression CI [48095812991](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48095812991) to fail before native execution; corrected and requalified. Final review discovered a real rename-selection risk (a moved model path could be hidden by Git rename detection); fixed with real temporary Git history tests and conservative fallback. No change to acceptance limits to make CI green.

## Chronology and process deviations

The 13:51 UTC work request ended without a final response or commit. Work resumed at 14:43:32 UTC for the STEP experiments; subsequent review checkpoint 15:26:10, regression checkpoint 15:49:47. The 16:56:32 UTC resumed review reached full CI at 17:07:10 (10m38s elapsed, including CI). A redundant intermediate documentation push cancelled run 48112683763. Local clone/retrieval failed DNS; exact blobs were obtained through GitHub and checked, with one corrected manual formatting discrepancy. Batch changes before pushing, use actual Git-history tests for selection safety, and distinguish independent design approval from technical success.

Maintainer requested completion at 17:12 UTC. Final document alignment was pushed and qualified in run 48115720023, native completed 17:20:32. The response at 17:22 stopped before integration; a later turn marked the PR ready and requested /merge. At 17:24 the response again stopped with permanent CI pending, despite the request to complete the delivery. The maintainer had to repeat the completion request at 17:31:47. This is a reporting/continuity failure: completion includes integration, both gates, the retrospective and issue closure. Prepare the retrospective inputs during CI, finalize only after actual permanent acceptance, and continue the agreed delivery when the execution session permits; do not report pending CI as the completed task.

Merge to permanent qualification completion took 6m16s elapsed (parallel CI, not active labor). The requested uninterrupted 30-minute active-work blocks cannot be substantiated; active labor was not measured, and the interruptions above are retained rather than counting CI or time between user turns as work. No unattended work claimed.

## Follow-up

i003 is accepted on DEV with the agreed reduced regression structure. #174 tracks the unapproved numerical tolerance/boundary redesign separately. Remote #119 remains parked; no i004, functional step or MAIN promotion started. Further model rollout requires explicit agreement.

# i001 — Catalog stabilization and development governance

Accepted 2026-12-08. Change 0014, issue #165. The maintainer directed a stable MAIN boundary and the existing CBPF-style numbered document conventions, not a catalog step in CI.

## Scope and accepted revisions

- #163 independent HUB75 mount verification merged aa06d796fe4214837939a50e2c1d54627457e04b; no new grouping geometry.
- #166 governance merged 5bf70a41f0212b3f150732ca377e9be79fe97250, exact candidate tree 52a97b97301d4b4653a37e0c4fbb1c39ca41fc82. 13 historical change blobs retained, unique 0001–0014 IDs, 50 local links checked.
- #167 DEV → MAIN merged 1406306940079163fd1e4afed89d9a1b7fa65be8. Stable build plan names that exact source and retains 49 public variants; 52 native cases include three private real variants. All 42 retained STEP/STP source blobs and the root dependency/CI configuration are unchanged between prior MAIN and DEV.
- #124, #148, #164 closed unmerged; #69, #128, #129, #134, #136 parked with explicit restart conditions. Remote integration is deferred at maintainer direction pending stable release.
- No new CI step fields, step.txt or archive tags. Catalog stepNNNN and iNNN are documentary identifiers. Upstream S121 dependency remains unchanged.

## Qualification evidence

| Run | Scope | Native s | Host s | Result |
| --- | --- | ---: | ---: | --- |
| 48047752923 | #163 full candidate, 52 cases | 456.92 | 480.17 | passed |
| 48050683517 | aa06d796 DEV baseline, 52 cases | 136.34 | 150.65 | passed |
| 48050697469 | aa06d796 independent full, 52 cases | 442.76 | 463.13 | passed |
| 48051021931 | #166 full candidate, 52 cases | 381.76 | 399.44 | passed |
| 48052211190 / 48052227323 | 5bf70a41 permanent build / impacted regression | — | — | passed, no model output |
| 48052395079 | #167 full promotion, 52 cases | 370.31 | 388.25 | passed |
| 48053879993 | 14063069 permanent MAIN baseline, exact promotion receipt | 107.86 | 128.75 | passed |
| 48054355379 / 48054525117 | MAIN Pages generation and deployment | — | — | passed |

Promotion explicitly fell back to full verification because the final documentation-only DEV revision had no complete independent bundle. Permanent MAIN reused the exact promotion receipt; it did not claim a fresh full model run. Promotion also passed all five module suites (9 + 245 + 104 + 18 + 32 tests). No gate or tolerance was relaxed. The 90/240 s performance goals remain unmet; observed runner variation is not a controlled speedup.

## Work and process retrospective

The recorded i001 issue was created 11:32:15 UTC; accepted MAIN build finished 11:54:56 UTC. Earlier #163 merge preparation preceded the issue. Active labor duration was not measured; elapsed CI and work overlap and must not be added. MAIN Pages deployment was verified before this report. Prior agent turns returned after short intervals instead of using the requested approximately 30-minute productive work block. Intermediate reporting and repeated CI checks were avoidable where independent documentation review was available. A multiline /merge comment was ignored by the exact command predicate; a standalone /merge resolved it. No direct merge or CI restart was used. Historical change IDs were assigned alphabetically, not as invented chronology; legacy links preserve access.

## Follow-up

i002 (#168, Change 0015) addresses model verification information architecture, Python readability and traceability. The Bolted Flange draft was prepared on a separate branch without moving DEV during stable promotion. It is not part of this acceptance. Further functional work and performance experiments remain separate. This report is documentation-only, not a new step or publication milestone.

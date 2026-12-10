# i004 — CI, build and Pages integration

## Accepted scope

Change 0020 (EXP) and Change 0039 (DEV acceptance), issue #177, [PR #232](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/232).
Accepted DEV source: `1321a7d4eb9f36b74a3676ee290fd1a2d697d653`; base DEV `9d732dc18ef41a4458b87b2752346d783ada909c`.
Reviewed EXP source: `122ec9e2055ef0308813921fadf8a3e650f93757`.
The transfer used 67 module/site files, two frozen workflow definitions, and the existing production workflow tests extended by one test. All ten overlapping file pairs matched the earlier review. The complete model tree, root ci.yml, merge-policy and branch-cleanup module trees were unchanged. EXP-only tests and selection were not transferred. CBPF S128 remains pinned.

## Qualification

| Gate | Run | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | ---: | ---: |
| Full exact-head PR | [48264503867](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264503867) | 5.02 | 18.68 |
| Merge policy | [48264715601](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264715601) | — | — |
| Permanent DEV baseline | [48264747831](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264747831) | 0.94 | 13.55 |
| Independent DEV full verification | [48264767440](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264767440) | 4.26 | 16.86 |
| Branch cleanup | [48264752334](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264752334) | — | — |

Each CAD CI run passed 494 software tests: 9 cleanup, 287 build, 122 CI, 18 merge policy, 58 Pages. One EXP-only Pages test skipped. Each full CAD run passed the nine Bolted Flange design tests and 16 parameter edits. Independent full bundle artifact [16264312927](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264767440/artifacts/16264312927).
The actual Pages PR job was skipped by the existing freeze; previous disposable assembly evidence covered 146 historical pages, not live deployment.

## Chronology and lessons

Maintainer authorized integration at 08:46:04 UTC on 2026-12-09; PR opened at 08:49:08, exact-head CI completed at 08:49:58, policy merge at 08:50:39, permanent build completed at 08:51:25 and independent qualification at 08:51:54. Elapsed to permanent acceptance: 5 min 50 s. Active labor not separately measured. No acceptance run failed. No source merge API used; /merge performed the integration.

The previous experiment exposed old root-owned build output, corrected in the replacement. Paired one-model median pipeline time was 14.30 s versus 12.61 s, indicative only, not a catalog speedup. Production source size increased overall despite fewer execution paths. Prior failed experiment attempts and measurements remain in [Change 0020](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/122ec9e2055ef0308813921fadf8a3e650f93757/docs/dhf/changes/0020-i004-isolated-ci.md) and its [architecture review](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/122ec9e2055ef0308813921fadf8a3e650f93757/docs/dhf/architecture/i004-ci-comparison.md).

## Remaining work at original acceptance

Only Bolted Flange was active on DEV at the original acceptance. Full 52-case catalog qualification under the accepted infrastructure, model reactivation and TEST authorization/production activation remain separate. MAIN, build and gh-pages were unchanged at permanent acceptance; the repository-level MAIN freeze limitation in #178 remains. Publication from the reduced inventory was prohibited. No change to model requirements, tolerances or references.

## Subsequent restoration — 2026-12-10

The reduced inventory and publication freeze were superseded by Changes 0111–0115 and PRs #377, #379 and #385. The isolated EXP route was restored by #383, with Changes 0116–0117. The stable renderer and ordinary permanent build dispatcher are active; qualification never publishes. Rolling TEST publication remains separately disabled. See the [repository architecture](../../../../site/content/architecture.md) and [repository plan](../../../notes/plan.md). The latest exact DEV `5954a9e062d974c7092a69961d5b4a2565651950` passed ordinary run 48598212582 and independent full run 48598231523 (54 cases, 309 build tests). This later evidence does not alter the original one-model i004 qualification. Remaining performance and documentation-only CI selection are separately tracked in #10 and #259. Historical draft #233 is superseded by this reconciled record; no new milestone or source change.

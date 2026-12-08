# i002 — Engineering quality and verification documentation

Accepted on DEV on 2026-12-08. This documentation-only review is not a new numbered change or milestone.

## Scope and implementation

Maintainer approved #168 on 2026-12-08. Changes 0015–0018 and PR #169 cover Bolted Flange pilot, Basic owners, Component owners, Assemblies and Subassemblies. i001 permanent MAIN and Pages, and its retrospective #170, were completed before the i002 merge. Remote integration remains parked. No model geometry, toolchain pin, workflow architecture, expected numerical contract, verification mode or tolerance change.

- All 33 owners with independent expected contracts now have one current owner-root `verify/verification.md`. The five other model `ci.yml` files are directory groups, not physical owners.
- 40 superseded verification/qualification/requirements notes retained with identical original blob SHAs under DHF history, plus the original STL note. Compatibility pointers preserve old documentation locations.
- 27 behavioral Python entrypoints and four shared helpers improved; all 79 named tests retain names and order. Stepdown, descriptive docstrings, annotation-only probe imports and pilot diagnostics; shared reference-profile functions not rewritten solely for style.
- All 62 expected YAML blobs unchanged. No changed model files outside verify/. Independent reference assets and public IDs unchanged.
- Four specialized existing profile helpers remain unchanged: MFT worktop/rails, folded rail and corner-rail profile. This is not a claim that every internal function or every repository Python style issue is fully resolved.
- Numerical claims are limited to actual independently qualified states; no new manufacturing tolerance, continuous parameter-range, load or elastic-preload claim.

## Exact evidence

| Gate | Exact source/run | Result |
| --- | --- | --- |
| Bolted Flange full pilot | 7bea2de6 / [48053940439](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48053940439) | Pass: 245 build tests, 1 model, 15 native edits, 16 face observations, 248 rays. Native 4.66 s; host 25.91 s. |
| Full candidate | bcd3732b8dbb5a25b90b85e8b0ec21993f8daa1a / [48058467962](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48058467962) | Pass: 408 module tests (9 + 245 + 104 + 18 + 32), 52/52 cases, 306 native edit calls. Native 304.13 s; host 324.58 s. Three workers, six native sessions. |
| Integration | #169 / 238bf59f8cc6bf021f28bf5eacd240ec1c4bedc6 | Repository /merge policy, identical candidate and merged tree fa63eb2a4345f6de87ac183180affb143afb66cc. |
| Permanent DEV build | [48059617482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059617482) | Pass: all 52 native cases, native 97.52 s, host 115.99 s |
| Independent DEV qualification | [48059634223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059634223) | Pass: all 52 full cases, 306 native edit calls with zero failures, native 275.64 s, host 292.79 s |

DEV Pages generation [48060063425](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48060063425) and deployment [48060223525](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48060223525) also passed. All evidence belongs to the exact source SHA. Runner variation is not a controlled performance comparison. No performance improvement claimed. MAIN remains on the accepted i001 release; this package is a DEV integration.

## Execution and process deviations

The earlier response ended after the Bolted Flange pilot while useful catalog work remained, contrary to the maintainer's agreed uninterrupted active-work target. The maintainer explicitly corrected it, and the deviation was recorded on #168. Resume instruction: 11:56 UTC. Owner-group rollout continued through the entire catalog, candidate pushed 12:19:34 UTC, exact full gate passed 12:25:41 UTC and policy integration occurred around 12:26 UTC. Permanent baseline passed 12:29:01 UTC and independent full qualification passed 12:31:36 UTC. This is 35 min 36 s elapsed from the resume instruction, including the dependent CI gates; no intermediate user-facing status-only response was sent during this resumed work block. Elapsed time is not measured active labor; automated CI and any dependency wait are not counted as active work. Twelve superseded narrow pilot-selection runs were avoidable, and one full run was cancelled by the subsequent correction. The branch retained its pilot selection while owner-group commits were pushed; in future batch those commits before pushing where available. A mistaken annotation-only import path was caught during review and corrected to the actual model_probe module before final qualification. One bounded dependency wait for the permanent gate timed out in the execution tool; subsequent bounded waits were necessary for acceptance, not productive work. The separate report draft was prepared while the permanent gate ran and finalized only after both succeeded. No CI gate bypass.

## Follow-up

Retain the existing runner and the accepted verification gates. Keep further performance work, upstream upgrades and Remote integration separately numbered; no functional catalog step was introduced by i002. Both permanent DEV gates are verified. No new implementation work is included in this report.

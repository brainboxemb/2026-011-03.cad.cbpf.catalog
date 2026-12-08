# i003 follow-up — Explicit model test selection

Accepted on DEV on 2026-12-08. Change 0022, issue #180, PR #181.

## Result

Bolted Flange's owner-local ci.yml defines the nine model tests and the single regression test. The build plan retains both lists; the existing native test runner uses the chosen list and records actual function names. The combined test no longer needs a special name. Missing, unknown and duplicate names and invalid subsets are rejected. Unconfigured owners continue to run all tests; this explicit configuration is initially limited to single-source, single-body models. No geometry, test assertions, tolerance or toolchain change. Publication and the reduced DEV inventory remain unchanged.

## Acceptance

| Gate | Revision / run | Result | Native s | Host s |
| --- | --- | --- | ---: | ---: |
| Regression | 06859b7a / [48129231030](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129231030) | 253 build tests; one variant, one edit | 1.49 | 22.96 |
| Full | ffa04bdf / [48129508411](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129508411) | 253 build tests; one variant, 16 edits | 4.96 | 21.57 |
| DEV baseline | 7e2529e8 / [48129722851](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129722851) | Passed, one variant, publication skipped | 1.25 | 22.38 |
| DEV full | 7e2529e8 / [48129744712](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129744712) | Passed, one variant, 16 edits, zero failures | 6.35 | 20.69 |

Candidate and merged tree: c9ede1aeb7d482ebffdae8b34255d39fb15a0f11. CBPF S121 and SolidCraft 0.57.0 unchanged. MAIN, EXP, build and gh-pages branch heads unchanged. No promotion or publication.

## Work review

The explicit configuration replaces implicit regression naming, not the existing execution framework. Configuration and runner tests cover validation and default full coverage; native runs confirm both selections. An initial connector script had a JavaScript syntax error before execution and was corrected. No failed qualification runs. The request arrived at 18:17:59 UTC; implementation PR merged at 18:23:59 UTC; permanent native qualification completed at 18:24:55 UTC. Active labor was not measured; elapsed CI time is not labor. Retain the single-model scope until the maintainer approves expanding it. General CI redesign remains on exp (#177); MAIN publication freeze remains outstanding under #178.

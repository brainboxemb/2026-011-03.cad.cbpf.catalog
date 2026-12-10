# Step0002 — Temporary full catalog qualification on S128

Accepted on DEV on 2026-12-08. Issue #186, Change 0024, PR #187.

## Result

All 33 previously active model owners (52 native variants, including three qualification-only cases) passed full verification on CBPF S128, exact pin 18dfc7c33ce0191dc572619cb4c41fbc374efb17, SolidCraft 0.57.0 / v0.3.13. No geometry, test code, acceptance criteria, reference or dependency changes were needed.

The maintainer clarified at 19:05 UTC that activation was temporary. All 32 process flags were restored to their original DEV values before merging. Only Bolted Flange remains active. All model files and AGENTS.md match the pre-test DEV tree. Publication and promotion remain frozen.

## Acceptance

| Gate | Exact revision / run | Result | Native s | Host s |
| --- | --- | --- | ---: | ---: |
| Full temporary catalog | c8285b43 / [48137218892](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48137218892) | 424 software tests, 52 variants, 307 edits, zero failures | 483.34 | 499.20 |
| Restored single-model candidate | d8a066c9 / [48139912380](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48139912380) | 424 software tests, one variant, 16 edits, zero failures | 5.55 | 30.79 |
| Permanent DEV build | 3af822a3 / [48140193246](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48140193246) | Passed, no affected items | — | — |
| Permanent DEV qualification | 3af822a3 / [48140211603](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48140211603) | Passed, changed-impact selection empty | — | — |

The final candidate and accepted tree both equal 03e67a1a02f65979c1be5d60ba897250724fe775. Only build.yml and three Markdown files differ from the prior DEV. The automatic permanent gates correctly selected no new model or module work; they are not additional native test evidence. Native evidence comes from the two exact candidates above. The full-catalog evidence is not a promotion receipt for the single-model tree.

Full test artifacts: candidate 16204925355, verification 16204110371, performance 16202323255. Three workers, six native sessions.

## Work review

Request received 19:00:05 UTC. The first bulk connector call exceeded its tool-call limit before writing the candidate; the corrected tree-based operation restored exactly the intended 32 configurations. Full CI ran 19:01:56–19:10:38 UTC (8m42s). The PR was converted to draft following the maintainer correction so the temporary tree could not be integrated inadvertently. The restored candidate passed and governed merge completed at 19:16:52 UTC. Permanent qualification passed at 19:17:27 UTC. No failed qualification runs. Active labor was not measured; elapsed time includes CI and interruptions between requests. Native timings are not controlled comparative benchmarks.

MAIN, build and gh-pages refs remained unchanged. No writes to EXP by this delivery. Keep publication disabled and leave inactive models parked except for explicitly selected development or test work. The separate EXP infrastructure redesign remains outside this step.

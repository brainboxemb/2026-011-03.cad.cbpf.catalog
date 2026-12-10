# Step0003 — Bolted Flange verification specification

Accepted on DEV on 2026-12-08. Issue #189, Change 0025, PRs #190 and #191.

## Result

Bolted Flange is the reference for the individual basic-model reviews.
The specification starts with the model description, separates design
checks from procedures, and identifies the actual Python test functions
and SolidCraft operations. The final revision uses the maintainer-supplied
reviewed text as its basis. It retains the parameter and calculation tables,
adds the explicit BF-07 nominal operation check, distinguishes focused from
full mode, and explains evidence limitations. The document is 269 lines
(previous DEV revision: 324 lines). All twenty relative links resolve.
All sixteen nominal and changed volume entries were checked independently
against the design formula.

AGENTS.md and docs/verification.md now state the same specification convention.
The model source, YAML expectations, Python assertions, test groups,
numerical limits and dependency pins are unchanged.

## Acceptance

| Gate | Exact revision / run | Result | Native s | Host s |
| --- | --- | --- | ---: | ---: |
| Initial specification candidate | 2881a5be / [48145571876](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48145571876) | 1 variant, 16 edits, zero failures | 3.94 | 22.26 |
| Initial DEV baseline | 271670c3 / [48145760194](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48145760194) | 1 variant, passed | 1.59 | 16.14 |
| Initial DEV full | 271670c3 / [48145781376](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48145781376) | 1 variant, 16 edits, zero failures | 4.83 | 25.58 |
| Final candidate | c11b2347 / [48148276479](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148276479) | 1 variant, 16 edits, zero failures | 5.18 | 24.79 |
| Final DEV baseline | f0d01209 / [48148490983](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148490983) | 1 variant, passed, publication skipped | 1.09 | 19.56 |
| Final DEV full | f0d01209 / [48148510995](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148510995) | 1 variant, 16 edits, zero failures | 6.37 | 21.11 |

Final candidate and merged tree: 3d584d9b6bdd996a112dac34f36fcbcafa9a892b.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17 and SolidCraft
0.57.0 / v0.3.13 remain pinned. Only Bolted Flange is active.
MAIN, build and gh-pages remained unchanged. No writes to EXP.

## Work review

The maintainer redirected the basic-model review from Wall Hook to Bolted
Flange at 19:39 UTC. The unused Wall Hook-first reservation was superseded,
without integrating any Wall Hook source or verification changes.
The first specification was integrated at 19:45:12 UTC after full native
qualification. The user provided a shorter reviewed document and approved
its adoption at 19:55:52 UTC. The final PR merged at 19:59:19 UTC; both
permanent gates passed by 20:00:12 UTC. Active labor was not measured.
The elapsed periods include CI and separate user review intervals. There
were no failed required qualification runs. The first specification's
initial candidate was superseded by a clearer description of nominal
reopen checks and evidence retention; no executable code changed.

## Remaining work

The shared evidence report records expected cylinder radii and centres,
not their observed values, and lacks complete acceptance limits and
structured check IDs. PR artifacts omit some local evidence files.
These findings were added to issue #177 (i004) rather than changing the
DEV test framework. No manufacturing tolerance or boundary changes
were made; #174 remains deferred. Wall Hook is the next basic model,
including separation of the drawing declaration from the geometry.
Keep the single-model DEV inventory and publication freeze.

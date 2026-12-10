# Change 0039 — i004 DEV acceptance

Issue #177. Authorized by the maintainer on 2026-12-09.
Base DEV: `9d732dc18ef41a4458b87b2752346d783ada909c`. EXP source: `122ec9e2055ef0308813921fadf8a3e650f93757`.

## Objective

Integrate the reviewed i004 build, CI and website improvements into DEV. Keep the existing reduced catalog and publication freeze from Change 0021.

## Scope

- Transfer the 67 reviewed module and site files and the two frozen production workflow definitions. Preserve the existing production workflow tests and extend them to cover the new TEST request boundary.
- Keep the complete DEV model tree, references, verification contracts and root toolchain pins byte-identical.
- Keep one active owner (Bolted Flange). No model reactivation, MAIN promotion, generated branch writes or publication authorization change.
- Keep EXP-only fixtures and workflow separate. Retain the experiment evidence by exact source links.

## Acceptance checkpoints

1. Verify the ten overlapping DEV/EXP file pairs against the reviewed record; reject unreviewed overlap.
2. Run all five production software modules and full Bolted Flange verification at the current S128 pin. Require the nine model tests and 16 parameter edits, with no changed acceptance limits.
3. Preserve the exact-head CI gate, independent DEV qualification, and normal /merge policy. Both Pages jobs remain frozen. No direct source merge.
4. After integration verify permanent DEV build and independent qualification; confirm MAIN and generated branches unchanged.
5. Record the retrospective and close i004 integration after the permanent checks. Full 52-case catalog qualification and publication activation remain a separate change.

## Status

Accepted on DEV in PR #232 at `1321a7d4eb9f36b74a3676ee290fd1a2d697d653`. Exact-head CI 48264503867, permanent CI 48264747831 and independent qualification 48264767440 passed. See the [final review](../history/reviews/i004-ci-build-pages.md). Publication activation and full catalog qualification were outside Change 0039; later Changes 0111–0115 restore the complete inventory and publication. Previous experiment evidence: [Change 0020](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/122ec9e2055ef0308813921fadf8a3e650f93757/docs/dhf/changes/0020-i004-isolated-ci.md), [review](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/122ec9e2055ef0308813921fadf8a3e650f93757/docs/dhf/architecture/i004-ci-comparison.md).

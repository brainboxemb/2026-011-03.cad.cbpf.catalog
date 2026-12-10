# Change 0114 — Restore isolated EXP architecture

Issue #383, maintainer approved 2026-12-10. Base DEV a3a6c9861e654c6ae1b08b1bb604eb800ebb119d. Restore the explicit experimental branch in root ci.yml, the ordinary exact-source EXP CI route, read-only experimental PRs, governed temporary-to-EXP integration/cleanup and isolated complete EXP publication. Keep the existing one-active-owner experiment policy, explicit selection and full or regression verification; no EXP promotion into DEV/MAIN. Use the existing discovery, build pipeline, publisher and optional Pages scope, not a second implementation.

## Checkpoints and acceptance

1. Preserve existing EXP ref 122ec9e2055ef0308813921fadf8a3e650f93757 and its 85 commits not on DEV. Do not reset, merge or activate it during this DEV architecture change. Existing i004 experiment history stays intact.
2. Extend existing unit tests for exact source, explicit one-owner EXP selection, namespace and PR isolation, rejected cross-lane merges, eligible cleanup and full experimental publication. A real local Git remote test must show EXP output replaces its entire prior scope while MAIN, DEV and TEST trees and all other source refs are unchanged. No publication of independent qualification or stale source.
3. Full DEV PR qualification (modules: all, models: all, verification: full) because root configuration and shared CI/build policy change. No CAD source, verification requirements, pins, activation flags or DEV/MAIN policy relaxation. Normal permanent checks remain.
4. Activate the dispatcher by normal stable promotion (#178/#378) before using new EXP merge routing. Reconcile the existing divergent EXP branch with accepted infrastructure in a separate governed change; select one actual experimental owner and verify live build/exp and /exp/ website. Do not imply those are active from a DEV candidate.

## Status

Implemented candidate: explicit EXP configuration, one-owner persistent EXP selection and PR routing, exact ordinary source guard, isolated complete publisher, merge/cleanup policy, and existing module regressions including a real local Git publication test. The existing stable assembler consumes optional EXP scope without another renderer. Auto Pages dispatch and actual EXP reconciliation remain separate activation steps. Full candidate qualification pending.

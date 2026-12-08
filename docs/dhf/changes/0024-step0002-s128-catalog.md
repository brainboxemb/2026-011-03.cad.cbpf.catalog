# Change 0024 — Temporary full catalog test on S128

Catalog step0002, issue #186. Authorized 2026-12-08.

## Objective

Test S128 against every previously accepted model owner, without permanently
reactivating the catalog. Only Bolted Flange remains active on DEV.

## Scope and acceptance

- Temporarily restore the 32 process flags from fb2324e2 on the work branch.
- Full qualification of 33 owners and 52 native cases, including all existing
  independent checks and required parameter edits. All software tests pass.
- Keep all geometry, tests, expectations, references and dependency pins unchanged.
- Following the maintainer correction at 19:05 UTC, restore the original DEV
  process flags before integration; qualify the restored single-model candidate
  and verify the permanent DEV gates. Do not merge the all-enabled tree.
- Keep publication and promotion disabled. EXP and MAIN are outside scope.

## Full-catalog evidence

Exact temporary candidate c8285b43cc825841dafa4954fc6f8cb8f1eb95ac:
[CI 48137218892](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48137218892) passed.
424 software tests, 52/52 native variants, 307 parameter edits, zero failures.
Native 483.34 s; host pipeline 499.20 s; 3 workers, 6 native sessions.
Artifacts: full candidate 16204925355, verification 16204110371,
performance 16202323255. This is evidence for the tested inventory and S128,
not a promotion receipt for the restored DEV tree.

## Status

Accepted on DEV via PR #187 at 3af822a3fee023a67f3f29415df64f3ae1175427. All temporary process flags restored before merge; only Bolted Flange is active. Both permanent gates passed with no affected model or module items. See [final review](../history/reviews/step0002-s128-catalog.md).

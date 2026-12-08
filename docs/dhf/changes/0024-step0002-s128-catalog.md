# Change 0024 — Requalify the complete active catalog on S128

Catalog step0002, issue #186. Authorized 2026-12-08.

## Objective

Test the S128 dependency update against every previously accepted model owner.
Restore the 32 owners temporarily parked by Change 0021; keep Bolted Flange active.

## Scope and acceptance

- Restore the previous model process settings from fb2324e2, without changing
  model geometry, test code, expectations, references, or dependency pins.
- Full qualification of all 33 owners and 52 native cases (49 public variants
  and three qualification-only cases), including every existing independent
  verification and required parameter edit. All software tests must pass.
- Do not activate historically unqualified models or waive failing checks.
- Keep publication and promotion disabled. EXP and MAIN are outside scope.
- Integrate only after successful full PR qualification via /merge; verify
  the permanent DEV build and independent full qualification. Record a
  post-acceptance review with exact source and evidence.

## Status

In progress.

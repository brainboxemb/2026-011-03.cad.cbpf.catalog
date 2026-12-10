# Change 0022 — Explicit model test selection

Issue #180. Maintainer approved DEV-first delivery on 2026-12-08.

## Objective
Make the model's ci.yml the visible source of model and regression test membership. The regression selection must not depend on Python function names.

## Implementation and acceptance
- Bolted Flange declares all nine existing tests and the single combined regression test. Rename the combined function to an ordinary test name.
- Full and focused modes execute all declared model tests; regression executes the declared subset. Without a declaration, all discovered tests run, including for assemblies. Baseline runs no Python edits.
- Reject invalid schema, duplicate names, unknown tests, missing full tests and regression names outside the full set. Retain the existing nominal, saved-document and reference checks. Do not change geometry, tolerances or parameter edits.
- Verify full mode (16 edits) and regression (1 edit) on the work branch, then integrate through /merge and check permanent DEV. Publication stays frozen. MAIN and EXP remain untouched.

## Status
Accepted on DEV via PR #181 at `7e2529e8578fe7a909e55918d6559e2e537470ef`. Both permanent gates passed. See the [acceptance review](../history/reviews/i003-explicit-model-tests-follow-up.md).

Implementation: model-local ci.yml groups are validated during build discovery, retained in the build plan, and passed to the existing native model runner. The runner rejects missing or unknown function names. Explicit groups are initially limited to single-source, single-body owners; assemblies and variant owners retain all tests. No separate framework or change in numerical acceptance.

Regression candidate 06859b7a: [CI 48129231030](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129231030) passed 253 build software tests, one native variant and exactly one edit (`test_combined_parameters`). Native 1.49 s; host pipeline 22.96 s. Switch the branch selection to full for final acceptance; the implementation is unchanged.

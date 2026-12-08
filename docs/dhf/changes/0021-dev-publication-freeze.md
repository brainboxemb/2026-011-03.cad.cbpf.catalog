# Change 0021 — Temporary DEV model and publication freeze

Issue #178. Authorized 2026-12-08. Base DEV fb2324e27af00de5ee7b84dfe3324ea4589514b3. Change 0020 is reserved on exp.

## Objective

Keep CAD development available on DEV while the CI architecture is redesigned on exp. Preserve the existing published website and build outputs. Only Bolted Flange is active on DEV.

## Scope and acceptance

1. Freeze build and rolling-test publication, Pages dispatch and DEV's Pages assembly job. No writes to generated scopes during the reduced inventory.
2. Set process:false for the other 32 model owners; keep every source and reference unchanged.
3. Block DEV-to-MAIN promotion while the catalog is restricted; retain the normal model checks. No change to MAIN, toolchain pins or acceptance limits.
4. Clarify the current test selection in the Bolted Flange plan. No executable model verification changes.
5. Qualify the exact candidate and permanent DEV; verify only one active model and no publication. Existing generated branch heads remain intact.

The MAIN publication freeze is a separate administrative action or MAIN-only change: the existing merge policy permits only governance documentation PRs directly to MAIN, and the available connector has no workflow disable operation. Do not bypass the policy or promote the reduced DEV inventory. Preserve the existing website.

## Status

Candidate preparation. No production promotion permitted.

Candidate Pages run 48126516196 failed as expected for the reduced inventory: the previously published DEV scope still contains Benchdog Clamp and other parked owners. Disable the DEV Pages verification job for the duration of the publication freeze as well; do not modify the published website to make the check pass. Keep the Pages software tests. Also document the existing focused mode in the model plan.

Maintainer direction 2026-12-08: restore the previously active DEV model inventory for S128 requalification under Change 0024 / #186. This supersedes the temporary single-model restriction on DEV only. The publication and promotion freeze remains in force.

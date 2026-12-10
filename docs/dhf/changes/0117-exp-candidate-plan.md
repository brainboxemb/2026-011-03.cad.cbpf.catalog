# Change 0117 — Exact EXP candidate plan routing

Issue #383; actual EXP PR #387, run 48554462058. All five module suites passed and selected one active owner, but resolve_plan rejected the real temporary PR source ref before CAD. Correct the shared implementation on DEV, then transfer exactly those accepted source/test files to the EXP reconciliation candidate. No model or pin changes.

## Acceptance

- CI runner forwards the PR base identity to the existing build pipeline; the plan resolver accepts a temporary source for EXP only with an explicit EXP base, retains its actual source ref and SHA, and rejects missing/wrong base, permanent sources or cross-scope routes.
- Permanent EXP plans still require the EXP ref; publisher remains unchanged and rejects temporary source refs and mismatched plans. No PR publication or independent DEV qualification in EXP.
- Existing build and CI module suites pass; one full DEV Bolted Flange build verifies normal execution. Permanent DEV impact checks unchanged.
- Transfer identical shared changes to #387; verify actual EXP PR, then exact ordinary EXP and Pages publication under Change 0116.

## Status

Implemented shared optional PR base identity in the existing runner, pipeline and plan guard. Source identity remains the actual candidate, and publisher is unchanged. Existing module tests extended for valid EXP PR, missing/wrong base, permanent sources and cross-scope rejection. Candidate qualification pending.

Initial CI 48555171935 failed importing the new test due to an extra quote on the built_source_sha assertion; corrected before any merge, and made the runner's event selection explicit. Requalify exact head.

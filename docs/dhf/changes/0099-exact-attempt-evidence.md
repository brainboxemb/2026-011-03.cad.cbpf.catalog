# Change 0099 — Exact workflow attempt evidence

Issue #348. Existing history reader supports attempt-suffixed artifact names but the current three report archive types still use run ID only. The reader also scans only the latest attempt of each run, so a failed rerun can hide an earlier successful full attempt.

## Scope

Suffix the existing performance, PR verification and independent qualification artifact names with github.run_attempt. Preserve artifact contents, retention policy, all publication/promotion receipts and workflow gates. Extend the existing on-demand history reader to retrieve metadata for earlier completed attempts, require exact run/attempt identity and collect their exact archives. Legacy unsuffixed names are allowed only for a run that has never been rerun; an ambiguous prior legacy artifact remains unknown. No workflow job, scheduling change, storage service, CAD check or verification selection change.

## Checkpoints and acceptance

1. Review the existing CI workflow producers, history reader and existing workflow tests; verify promotion receipts use their separate exact-attempt names and remain unchanged.
2. Update the four existing artifact upload declarations (two performance, one PR verification, one independent qualification) and existing tests. No other orchestration changes.
3. Recover earlier completed attempts via their own metadata and exact artifact names. Test same-run failed attempt 2 with successful full attempt 1; retain both in latest-attempt and successful-full results. Reject mismatching prior attempt metadata and ambiguous legacy artifacts. Keep missing evidence visible and do not infer success.
4. Qualify CI module tests and full Bolted Flange; inspect actual candidate artifact names and permanent independent artifact names. No claim of live rerun recovery unless an actual rerun is exercised. Merge via /merge; verify permanent gates and cleanup.
5. Update existing manual and CI overview. Authenticated on-demand retrieval, automatic refresh and durable long-term history remain separate.

## Status

Four existing artifact upload names now include the attempt number. Existing history retrieval reads earlier attempts using their exact metadata, rejects ambiguous legacy names on rerun workflows and preserves prior successful full evidence. Existing CI fixtures extend artifact naming and rerun recovery checks. Exact-head tests and actual candidate artifact evidence accepted.

Initial CI 48514453426 failed one workflow test before CAD execution: the new lookup indexed `name` on an unnamed checkout/setup step. Corrected the test to use `get("name")`, matching existing workflow tests; no producer or CAD behavior changed.

Acceptance: PR #364; exact head dd42adc100aa6462987bb23e27c16fbe5393b8cc, run 48514803680 attempts 1 and 2, both 138 CI tests plus full Bolted Flange passed. Attempt-specific performance/verification artifacts coexist (1: 16388385552/16389100187; 2: 16388242044/16387264397). Permanent DEV 9aa995ae97f5f7e4a5004f8ec970227bf21e57d7: CI 48515244786, independent 48515263218 and cleanup 48515250595 passed; independent artifact 16388401078. Earlier-success/later-failure is unit-tested; actual rerun exercised success/success. No live failed rerun claim.

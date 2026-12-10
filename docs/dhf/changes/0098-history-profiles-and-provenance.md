# Change 0098 — Verification history profiles and run provenance

Issue #348. The accepted read-only history command collects latest per-profile results but renders only the overall attempt and latest full results. Its rows omit the exact CBPF pin, runtime identity and resolved plan digest. An independent record is currently identified by a matching selection source SHA alone.

## Scope

Expose latest recorded attempts for baseline, focused, regression and full in the existing report; retain the main overview and distinguish successful full and independent full. Provide one provenance row per displayed run/attempt, with exact source ref/SHA, CBPF pin/snapshot, SolidCraft version/image and observed runtime digest (or unknown), resolved plan digest and timestamp. Confirm that independent qualification selection matches the resolved model owners and per-owner verification profiles before labeling a result independent. Preserve the existing full-result criteria and build decisions. No new history store, automatic refresh, new workflow, model activation, promotion, publication or CAD checks.

## Checkpoints and acceptance

1. Review the existing history collector/rendering, plan digest, host completion and actual qualification-selection schema, including run 48513033803 artifacts and the retained promotion boundary.
2. Extend the existing collector and report with explicit profile columns and exact provenance; unknown identity is not inferred. Keep one row per displayed run/attempt and avoid replacing a successful full result with failed or reduced attempts. Independent evidence requires exact selected owner/profile match; mismatching or missing selection cannot establish independent qualification.
3. Extend existing unit fixtures for mixed profile/latest full, parked and unbuilt variants, unknown observed runtime digest, matching and mismatching selection and regression full-owner overrides. Run CI module tests on the exact candidate. No CAD selection needed for the report-only changes; permanent CI/qualification remain unchanged.
4. Review the exact-head tests and merge through /merge only. Report authenticated CLI retrieval and durable history as still open unless demonstrated. Do not equate history evidence with promotion receipts.

## Status

Existing report now renders per-profile attempts and one exact provenance row per displayed run/attempt. Independent selection checks compare selected owners and full-model overrides with the plan. Extended existing history fixtures; PR #363 exact head 6a726055ce307ce0781926a7a40780cc0ba293f5 passed 135 CI tests in run 48513809825. Integrated DEV e5c095417daf69806835d01ff54b331d80ec566d; permanent CI 48513976020, qualification 48513991585 and cleanup 48513980148 passed. No change to workflows, build decisions or CAD evidence.

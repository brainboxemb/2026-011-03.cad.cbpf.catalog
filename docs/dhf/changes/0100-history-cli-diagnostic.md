# Change 0100 — Authenticated verification history CLI diagnostic

Issue #348. Research only; this branch is not an integration candidate.

## Objective

Exercise the accepted on-demand history command against real retained GitHub Actions archives using the existing authenticated CI runner. The local execution environment has no GitHub CLI credentials. The normal history unit fixtures and actual attempt-suffixed producer evidence do not yet prove end-to-end authenticated retrieval.

## Scope

Use a temporary draft PR with the existing verify job and a second clean checkout of exact DEV 9aa995ae97f5f7e4a5004f8ec970227bf21e57d7 as branch dev. Grant read-only PR metadata access for the diagnostic, run the accepted history command with a 30-workflow search window and retain the generated Markdown as a diagnostic artifact. No modified CAD model, CAD build, qualification gate, permanent job, publication or promotion. Do not merge this diagnostic workflow.

## Acceptance and checkpoints

1. Confirm exact DEV checkout and clean branch; use the existing gh client and GitHub token in the runner, not copied credentials.
2. Run the existing history CLI; inspect the actual report and logged elapsed time. Check that configured parked variants appear, retained full candidate and independent results remain separate, per-profile rows and exact provenance are populated, and missing evidence is explicit. Check actual run 48514803680 attempts 1 and 2 can be retrieved without conflation.
3. Record limitations and any actual failures. Do not claim recovered archives unless the output demonstrates them. Close the draft without merging; record the result in issue #348 and the accepted change record separately.
4. Use the measured retrieval cost and evidence coverage to decide whether automatic refresh should be integrated in the existing pipeline. Durable retention and publication remain separate.

## Status

Read-only draft diagnostic prepared with separate exact DEV checkout, authenticated CLI invocation, logged report and one retained diagnostic artifact. No permanent workflow or model change; never merge.

### Diagnostic correction
Run 48515496844 was rejected by the existing workflow boundary tests before CLI execution: full history and pull-request read permissions do not belong in the PR verification job. Restore that job byte-for-byte from accepted DEV and isolate the research in a temporary read-only job. No tests or normal gates are changed. This draft must not be merged.

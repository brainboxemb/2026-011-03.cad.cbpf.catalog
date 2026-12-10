# Change 0131 — Refresh S128 scheduling weights

Issue #10. Starting DEV `5954a9e062d974c7092a69961d5b4a2565651950` (0130 permanently accepted).

## Objective and limits

Refresh only the existing measured scheduling hints for all 54 active cases using the successful ordinary baseline and independent full artifacts at the same exact source. No worker-count, partition algorithm, test selection, requirement, model, pin or workflow changes. No runtime improvement is assumed.

## Checkpoints and acceptance

1. Download exact workflow artifacts from 48598212582 (baseline, 54/54, 309 build tests, CAD 152.98 s / pipeline 165.02 s) and 48598231523 (full, 54/54, 309 build tests, CAD 364.37 s / pipeline 379.41 s). Verify the existing refresh tool's Git blob and use its validation of source, pins, status and case inventory. Both profiles must cover all 54 IDs with positive finite durations and no fallback weights.
2. Replace `modules/build/native-weights.json` with that tool's output. Preserve schema and evidence run IDs. Run all active models in full and the build module tests on the candidate. Check all 54 cases have weights, unchanged selection and three workers. Compare actual worker imbalance and CAD/pipeline timings with exact prior observations; runner variation and additional publication work prevent a controlled speed-up claim.
3. Governed integration only after successful candidate and current-base review. Require independent permanent full and ordinary DEV baseline. Review results and report any observed regression; never reduce verification to meet a timing target.

## Status

Reserved; implementation and candidate qualification pending. Documentation retrospective #403 is a separate accepted-model review and must not race this integration.

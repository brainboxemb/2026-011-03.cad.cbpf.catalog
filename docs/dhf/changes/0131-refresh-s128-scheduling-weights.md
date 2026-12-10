# Change 0131 — Refresh S128 scheduling weights

Issue #10. Starting DEV `5954a9e062d974c7092a69961d5b4a2565651950` (0130 permanently accepted).

## Objective and limits

Refresh only the existing measured scheduling hints for all 54 active cases using the successful ordinary baseline and independent full artifacts at the same exact source. No worker-count, partition algorithm, test selection, requirement, model, pin or workflow changes. No runtime improvement is assumed.

## Checkpoints and acceptance

1. Download exact workflow artifacts from 48598212582 (baseline, 54/54, 309 build tests, CAD 152.98 s / pipeline 165.02 s) and 48598231523 (full, 54/54, 309 build tests, CAD 364.37 s / pipeline 379.41 s). Verify the existing refresh tool's Git blob and use its validation of source, pins, status and case inventory. Both profiles must cover all 54 IDs with positive finite durations and no fallback weights.
2. Replace `modules/build/native-weights.json` with that tool's output. Preserve schema and evidence run IDs. Run all active models in full and the build module tests on the candidate. Check all 54 cases have weights, unchanged selection and three workers. Compare actual worker imbalance and CAD/pipeline timings with exact prior observations; runner variation and additional publication work prevent a controlled speed-up claim.
3. Governed integration only after successful candidate and current-base review. Require independent permanent full and ordinary DEV baseline. Review results and report any observed regression; never reduce verification to meet a timing target.

## Status

Implemented on the reserved branch; candidate qualification and integration pending. The retrieved baseline artifact 16429986969 and full artifact 16431166370 contain raw profiles with matching source/pins, 54/54 successful cases and the expected profile kinds. Executed the existing refresh tool, verified its source blob `4202778d217151329305bfce2b9adeb6f8917073`, and verified committed weight blob `2fc3944614f439157f1f4ae647eb254ac70edad5` is byte-identical to generated output. Detailed V1/V2 full hints are 58.601/85.645 s and baseline hints 15.422/11.777 s, rather than the old fallback of 1 s. The old full workers actually took 214.02/318.43/364.06 s; the old baseline workers 127.46/152.67/136.33 s. A schedule replay using the same observed per-case durations estimates full shard sums 298.64/298.29/298.69 s and baseline 138.77/138.72/138.63 s. These are replay estimates, not measured improvements; the two Detailed full cases can still share a shard when the rest balances. The full/baseline runners have different CPU models (EPYC 9V45/9V74). No speed-up claimed. Documentation-only retrospective #403 is in flight; hold the new PR until that integration completes or current base is explicitly reviewed.

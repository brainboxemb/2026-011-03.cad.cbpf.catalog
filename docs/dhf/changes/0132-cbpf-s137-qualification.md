# Change 0132 — Qualify CBPF S137

Issue #408. Starting DEV `761d853f61b611f89339483569d7bf55b702e864`, promoted to MAIN via #407.

## Objective and limits

Update the exact immutable CBPF dependency from S128 to S137, the latest archived accepted step on 2026-12-10. S137 resolves to `a85f37be275d3af4dd7a8292c718a80f94101e04` (accepted source `5d128adc37d4d71fe6cbc10d6d922ab1692ec295`). Upstream run 48580297262 passed qualification and archive jobs; its agent publication job failed with `Publication source moved`. Extended run 48581371439 passed. Both pins use SolidCraft 0.57.0 / v0.3.13; package remains cbpf. No CAD authoring, geometry, reference, verification limit, worker count, scheduling weights, infrastructure or publication-policy changes. MAIN remains S128. EXP and TEST retain their existing source and toolchain.

## Checkpoints and acceptance

1. Reserve this record before changing the pin. Verify the archived upstream SHA and accepted source/evidence, package and runtime identity.
2. Change only the two CBPF dependency fields in root ci.yml, select all existing catalog modules and all active models in full mode in the exact work-branch build.yml. No new tests or duplicated model list.
3. Require green module suites and 54/54 full CAD cases (51 public plus three internal), including existing independent reference comparisons, model-specific edits, persistence, assembly and drawing checks at their unchanged limits. Retain exact candidate artifacts and report failures by owner/check. Do not mask failures or lower limits.
4. Review the current DEV base and integrate via /merge only on green exact-head CI. Require the ordinary permanent DEV build and independent qualification under the existing pure-pin policy; record actual scope, results, published DEV manifest and timing. Do not claim speedup from different runners. Follow-up API adoption is separate.

## Status

Pin and explicit full catalog selection implemented. Candidate and permanent qualification pending.

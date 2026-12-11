# Change 0132 — Qualify CBPF and SolidCraft updates

Issue #408. Starting DEV `761d853f61b611f89339483569d7bf55b702e864`, promoted to MAIN via #407.

## Objective and limits

Update the exact immutable CBPF dependency from S128 to S137, the latest archived accepted step on 2026-12-10. S137 resolves to `a85f37be275d3af4dd7a8292c718a80f94101e04` (accepted source `5d128adc37d4d71fe6cbc10d6d922ab1692ec295`). Upstream run 48580297262 passed qualification and archive jobs; its agent publication job failed with `Publication source moved`. Extended run 48581371439 passed. Both pins use SolidCraft 0.57.0 / v0.3.13; package remains cbpf. No CAD authoring, geometry, reference, verification limit, worker count, scheduling weights, infrastructure or publication-policy changes. MAIN remains S128. EXP and TEST retain their existing source and toolchain.

## Checkpoints and acceptance

1. Reserve this record before changing the pin. Verify the archived upstream SHA and accepted source/evidence, package and runtime identity.
2. Change only the two CBPF dependency fields in root ci.yml, select all existing catalog modules and all active models in full mode in the exact work-branch build.yml. No new tests or duplicated model list.
3. Require green module suites and 54/54 full CAD cases (51 public plus three internal), including existing independent reference comparisons, model-specific edits, persistence, assembly and drawing checks at their unchanged limits. Retain exact candidate artifacts and report failures by owner/check. Do not mask failures or lower limits.
4. Review the current DEV base and integrate via /merge only on green exact-head CI. Require the ordinary permanent DEV build and independent qualification under the existing pure-pin policy; record actual scope, results, published DEV manifest and timing. Do not claim speedup from different runners. Follow-up API adoption is separate.

## S137 candidate result — 2026-12-10

Exact candidate `5245db7efd3bbc2691b3e221b3d68df042b8aa2e`, PR #409, run 48609224628: all five module suites (543 tests reported), 54/54 full CAD cases, 54/54 weight coverage; CAD build and verification 572.68 s, total build pipeline 585.12 s. Candidate passed but was not integrated before the next maintainer-approved dependency update.

## S138 / SolidCraft 0.61.0 — 2026-12-11

The maintainer requests the latest accepted CBPF and SolidCraft together. Continue the same workstream and PR rather than merge an already superseded S137 pin. Latest immutable snapshot `step0138` resolves to `7719327bfd2292f112d3172acc262825d6c08ccf`, accepted source `ce6a2b6ea9dc87e1b901057a7c6910fc013dd49e`, upstream primary 48778459949 and extended 48779268647 passed. The snapshot pins SolidCraft 0.61.0 / Docker v0.3.14; the Docker release was published 2026-12-11. The upstream runtime digest is `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`. Preserve the existing catalog configuration schema and verify the actual pulled image digest in CI. Update both CBPF fields and both SolidCraft fields. Repeat all five module suites and all 54 full cases; retain all existing checks and limits. Compare results with the green S137 candidate, but do not attribute any failure solely to the engine or CBPF without isolation. MAIN stays S128/0.57.0; EXP and TEST stay unchanged. No new CAD features or infrastructure changes.

## Status

S137 candidate passed, superseded without integration. S138 / SolidCraft 0.61.0 candidate qualification and permanent acceptance pending.

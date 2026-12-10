# Change 0086 — Build verification report

Issue #348; performance follow-up #10. This is an additive report to the
accepted build infrastructure, not a new verification or CI architecture.

## Objective

Every resolved CAD build writes a readable report with selected model
variants, independent expectations, observed results, verification coverage,
and individual timing evidence. Include failed and interrupted builds.

## Implementation scope

Render existing build-plan, verification-scope, measured geometry,
parameter, model-check, STEP, joint, assembly and performance evidence.
Use the existing host pipeline completion boundary and CI summary/artifacts.
The report must not change any CAD call, selection, independent criterion,
or qualification decision. A missing result is not a pass. Report an
unselected or unstarted case accurately, and never describe a focused
or baseline run as full qualification. Preserve current publication freeze.

The durable latest-attempt/latest-accepted-full index across runs is the
next separate slice of #348; this change does not invent a persistent
source branch or claim historical evidence is current. Existing evidence
retention and promotion receipts remain authoritative.

## Acceptance

- Unit fixtures for successful full, failed/partial, focused and no-contract
  builds; distinguish absent evidence from a check that was not requested.
- Report source/CBPF/SolidCraft identity and exact run/attempt if available;
  show nominal expected/observed aggregate values and limits, individual
  evidence results and per-model inclusive phase/RPC costs.
- Write report locally after resolved build completion or failure, expose
  the same report in CI and retain it with evidence, without adding CAD calls.
- Exercise existing build tests and one actual selected full CAD model.
  Preserve all reference and acceptance criteria. Governed integration only.

## Status

Implemented the current-attempt report, per-variant expected/observed aggregate geometry and individual phase/RPC tables. Existing pipeline writes the report at its completion boundary and CI exposes it with the original artifacts. Seven report fixture tests added. Exact-head test and full model qualification pending. Cross-run latest accepted evidence index remains open.

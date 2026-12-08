# Change 0019 — i003 independent verification specification pilot

Controlling issue #172. Corrective infrastructure package i003, authorized by the maintainer on 2026-12-08. Baseline DEV c70506a1; i002 review records its technical acceptance, not approval of the specification approach.

## Problem and objective

i002 reverse-documented existing Python/YAML assertions as design requirements and rolled the approach out after technical pilot qualification without a substantive maintainer review. Excessive numerical precision and engine-level observations were presented as product requirements. Correct the approach using one standalone Bolted Flange example.

## Scope and non-scope

Define the general verification strategy and its rationale in the catalog architecture documentation, consolidating the existing S123 comparison evidence. Bolted Flange is the sole model-level reference example; change its executable checks only if the maintainer accepts the proposed specification. Do not change CAD geometry, parameters, public API, pins, CI architecture, other model contracts or MAIN. Retain the i002 original and its evidence. No automatic catalog-wide rollout.

## Ordered checkpoints

1. First document the common verification strategy: native measurement and topology, image/silhouette, independent STEP parity and exchange verification, with their limitations, existing measured costs and selection rationale. Then author a standalone specification from the documented design intent and nominal product dimensions, not the existing expected YAML or Python assertions. Identify assumptions and unapproved numerical tolerances. Separate requirements, verification methods and results.
2. Present this one example for explicit maintainer review. No executable changes or rollout before acceptance. A green CI is not approval.
3. After review, map each accepted requirement to sufficient independent positive and negative evidence. Choose a proportionate geometric tolerance and a minimal justified set of parameter states; distinguish initial qualification from recurring checks. Record any removed, retained or added check and why. Do not reduce checks merely to meet performance targets.
4. Implement the accepted plan in the existing verification framework, qualify the exact owner and demonstrate detection of relevant geometric errors with appropriate controlled evidence. Preserve the existing gates; no unrelated engine qualification.
5. Integrate only after the reference example is accepted and exact CI passes via /merge; verify permanent DEV acceptance. Record final i003 retrospective, including the i002 procedural error and actual work/results. Any wider rollout is a separately approved delivery.

## Acceptance

- One general verification strategy that explains when and why to select native inspection, image/silhouette or STEP, using the existing controlled comparative research rather than inventing new performance claims. Link the model example to that strategy.
- One readable model-local specification understandable without CAD engine or test implementation knowledge, with measurable geometry, parameter relationships, explicit assumptions and pass/fail methods.
- No derived volume decimal, CAD command count or engine-internal test is a product requirement.
- A maintainer-approved numerical model-verification tolerance and justified test coverage; no implied manufacturing tolerance or unverified parameter range.
- Traceable proof of accepted requirements and final permanent DEV evidence. No change to other models.

## Status

Authorized; specification draft pending explicit review. Maintainer clarification 2026-12-08: the missing shared strategy must precede the model-specific selection, explicitly considering image and STEP alternatives and the prior performance experiments. No executable or acceptance changes authorized at this checkpoint.

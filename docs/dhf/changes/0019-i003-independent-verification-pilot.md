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

## Review checkpoint — 2026-12-08

The draft strategy and pilot are in PR #173. Review of the exact prior
candidate `26280ca4`, [CI 48073710072](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48073710072):
245 host tests passed; the unchanged existing Bolted Flange full check
passed (1/1 model, 3.49 s native wall, 20.86 s host wheel/runtime pipeline).
15 edits / 1.35 s, 16 face RPCs / 0.38 s, 16 ray RPCs / 248 rays /
0.18 s, nine reset/open phases / 0.05 s. Phase/RPC totals are inclusive
worker seconds, not additive wall time. This is the existing positive
baseline, not a new verification-method or performance comparison.

Existing generic host negatives passed, including
`test_partial_depth_wrong_position_or_axis_rejected`,
`test_through_bore_requires_clear_rays_in_both_directions`,
`test_exact_hole_inventory_shares_face_query_and_rejects_extra_hole`,
and `test_single_body_rejects_missing_extra_or_open_geometry`.
These verify host assertion logic with constructed observations/mocked
queries, not newly generated defective native Bolted Flange models.
Native positive tests include all seven individual edits and the eight
cumulative edits.

Review findings and resulting draft corrections:

- Explicitly distinguish direct inspection of the exported STEP from
  STEP-to-STEP comparison. The former can apply the same numeric oracle
  through a different reader; the prior benchmarks do not measure its
  complete pipeline cost. Manual/automated image evidence has a different
  scope.
- Reuse the existing final cumulative input state as the alternate case
  (rather than invent a new case). Independent arithmetic checks of all
  16 existing geometry states, including all 1,024 dimension-tolerance
  corner combinations (64 per state), agreed between the annular and
  separate-cylinder formulas within 1.5e-11 mm³. All nominal case geometries
  had positive radial and hole separation; smallest outer clearance
  7 mm, hub clearance 6.5 mm, adjacent-hole clearance 17.788 mm.
  This was a JavaScript arithmetic audit, not a CAD test. Final volume
  125,701.41 mm³ and proposed ±161 mm³ derived limit replace the prior
  alternate draft; nominal remains 87,289.15 mm³ and ±126 mm³.
- Current cylindrical area epsilon imposes a much tighter effective
  height limit than 0.01 mm even if the global tolerance changes:
  approximately 0.0000318 mm for the flange and 0.0000723 mm for the hub
  at exact radius. Radius versus diameter, per-axis versus Euclidean
  distances and dimensionless axis checks also differ. Describe the
  actual method and its assumptions; do not change executable tolerances
  before approval.
- Retain 15 edits at this review boundary. Eight isolated edits and one
  combined edit are a possible alternative, not proven equivalent to
  the existing intermediate states. No reason to manufacture a performance
  optimization for this already small example.
- Existing evidence does not directly record measured radii in every
  wall record; those identifiers are expected. The draft must not
  assert that all observed values are currently reported per requirement.

The preceding work turn (request at 13:51 UTC) ended without a final
response or a repository commit after inspecting CI and source. This was
an interruption/reporting failure; no uninterrupted 30-minute work block
or active labor duration can be substantiated. Record this in the final
retrospective. The later status query confirmed the same unchanged draft
head. No additional i003 deliverable was accepted at that time.

## Status

Authorized; specification draft pending explicit review. Maintainer clarification 2026-12-08: the missing shared strategy must precede the model-specific selection, explicitly considering image and STEP alternatives and the prior performance experiments. No executable or acceptance changes authorized at this checkpoint.

# Change 0019 — i003 independent verification specification pilot

Controlling issue #172. Corrective infrastructure package i003, authorized by the maintainer on 2026-12-08. Baseline DEV c70506a1; i002 review records its technical acceptance, not approval of the specification approach.

## Problem and objective

i002 reverse-documented existing Python/YAML assertions as design requirements and rolled the approach out after technical pilot qualification without a substantive maintainer review. Excessive numerical precision and engine-level observations were presented as product requirements. Correct the approach using one standalone Bolted Flange example.

## Scope and non-scope

Define the general verification strategy and its rationale in the catalog architecture documentation, consolidating the existing S123 comparison evidence. Bolted Flange is the sole model-level reference example; change its executable checks only if the maintainer accepts the proposed specification. Do not change CAD geometry, parameters, public API, pins, other model contracts or MAIN. The maintainer subsequently authorized the regression selection and corresponding CI changes (see below). Retain the i002 original and its evidence. No automatic catalog-wide rollout.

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

## Supplementary review experiment — actual published STEP

Work resumed 2026-12-08 14:43:32 UTC. The existing PR candidate
`63ab53fed` had passed [CI 48084083720](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48084083720):
245 host tests, one native case, 15 edits, 16 face and 16 ray RPCs,
248 rays, 6.55 s native wall and 25.40 s host wheel/runtime pipeline.
No executable changes; the previous 3.49 s run is runner variation,
not a measured code regression or speedup.

### Direct inspection of the existing exchange artifact

The independently defined nominal design was compared with the
actual published native export at
[build 1c72c239 / model.step](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c72c239cf3d3045a01d2febdd880218bccd86e1/dev/models/bolted-flange/model.step).
The exact 34,250-byte local copy was verified against Git blob
`a7b57f81e06465656c1de14715b504e2c719f717`.
The corresponding
[native body measurement](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c72c239cf3d3045a01d2febdd880218bccd86e1/dev/models/bolted-flange/measurements.json)
has blob `cc5bd955970a3543dc1c24df8aa254056be78fb8`.

CadQuery 2.8.0 / cadquery-ocp 7.9.3.1.1 read the candidate STEP:
one valid closed solid, bounds (-50,-50,0) to (50,50,26) within
floating point error, nine expected cylindrical walls (two outer,
central bore and six mounting bores), three horizontal plane faces,
all seven bore axes open. Volume measured 87289.15187999234 mm³;
independent expected 87289.15187999241 mm³; published native measurement
87289.15187999237 mm³. The exported candidate is not an independent
reference. Its comparison with the independently authored expectation
is the proof; the second reader is the observation method.

A temporary local script also constructed 15 independent edited-design
geometries from the prescribed inputs, exported and reimported each STEP,
and accepted all 15. These are local positive geometry witnesses,
not native parameter edits or native qualification.

Seven deliberate local modifications of the **actual imported native STEP**
were inspected with the proposed direct-dimension method and with the
existing model assertion code supplied actual OCCT geometric observations.
Two original source files in the replay were verified against their Git
blobs (model.verify.py `03a43f504270be53bb17d9b62f928ffddaed0018`,
cylindrical_verification.py `5ac98fbd5cd9ba2e02cfff3b26310700390da85d`).
The existing hole-centre function was copied from the same pinned revision.
The adapter is not SolidCraft; no claim of native negative qualification.

| Deliberate defect | Volume difference, mm³ | Existing complete assertions | Existing wall/ray/hole checks alone (linear limit 0.01) | Proposed direct inspection including extra-boundary check |
| --- | ---: | --- | --- | --- |
| Hub 1 mm short | -1068.14 | Reject | Reject | Reject |
| Missing mounting hole | +636.17 | Reject | Reject | Reject |
| Mounting hole moved 2 mm | ~0 | Reject | Reject | Reject |
| Blind mounting hole, 1 mm floor | +63.62 | Reject | Reject | Reject |
| Central bore blocked by 0.1 mm disc | +45.24 | Reject | Reject | Reject |
| Extra Ø1 through hole | -7.85 | Reject | **Accept** | Reject |
| Extra 2×2×1 pocket | -4.00 | Reject | **Accept** | Reject |

The last two are caught by the strict volume check in the existing complete
verifier. The extra pocket also passed the proposed broader dimensional,
expected-hole and volume checks **without** the additional boundary check.
Thus the proposed ±126 mm³ nominal volume limit is not a sufficient
replacement by itself. Retain the current executable volume criterion
until a qualified replacement is agreed. The model draft now proposes
targeted coverage of unintended geometry from the same face inventory.

A local geometry with +0.008 mm on six dimensional inputs was within
the proposed independent dimensions and derived volume limits (volume
+71.49 mm³) and passed the proposed direct-inspection prototype, but
failed the existing complete and existing geometry-only checks.
The current geometry-only helper also rejected an isolated +0.008 mm
thickness change even with a 0.01 mm linear tolerance: the central bore
area changed by about 0.603 mm², versus the 0.01 mm² fixed area epsilon.
A hub diameter +0.011 mm failed the proposed dimensional check. These
are useful positive/negative tolerance controls, not approval of the
proposed numerical values.

### Local timing and strategy decision

Seven warm repetitions, one actual published STEP file, same local
CadQuery/OCCT environment. Median and observed min–max; build/export
excluded.

| Operation | Median ms | Range ms |
| --- | ---: | ---: |
| STEP import | 11.000 | 10.158–14.237 |
| Direct geometry/axis inspection (including validity) | 11.125 | 9.196–15.877 |
| Import and inspection | 23.951 | 19.527–28.571 |
| Body measurement (including validity) | 4.087 | 3.607–5.694 |

The separate medians need not sum to the combined median.
Do not compare these local times directly to CI or SolidCraft RPC times.
This demonstrates that direct STEP inspection is an actual usable
alternative for this artifact, not that it is faster than native
measurement. Native remains the proposed default for this simple editable
example; STEP inspection adds evidence of the exported geometry but cannot
verify native parametric behavior.

The published native authoring
[trace](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c72c239cf3d3045a01d2febdd880218bccd86e1/dev/models/bolted-flange/session.json)
(blob de103685169d6094dd00f12e64777c230cf3be89) contains intermediate
`model.faces` observations. Its cylinder entries expose radius, axis,
origin, area and centroid; planar entries expose point and normal.
They do not expose a trimmed face bounding box in these responses.
The direct STEP prototype uses OCCT trimmed-face bounds and full-wrap
individual cylinders. It does not handle arbitrary split/trimmed faces;
it is not a drop-in native verifier. Reuse existing native observations,
with justified derived axial dimensions and targeted boundary evidence
rather than invent a new CAD runner. The proposed extra-boundary checks
have not been native-qualified.

Reproducible local scripts, input and results (not production test code):
[direct STEP witness and timings](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/172#issuecomment-7520997860),
[replay of existing assertions](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/172#issuecomment-7521170195).
The first retrieval attempt from the local network failed; the STEP was
subsequently retrieved through GitHub and transferred byte-exactly.
One manual source-transfer line formatting discrepancy was corrected and
both original source blobs verified before the replay. No production code,
dependency, verification criterion, CI selection or other model changed.

## Documentation correction requested by the maintainer

2026-12-08: the user rejected the model document as an analysis of
verification rather than a usable verification plan. First add a general
documentation rule to AGENTS.md: plain, accessible engineering language,
written for users, with concrete expectations and methods. Keep research,
benchmarking, implementation analysis and results separate. The subsequent
model document must be a concise standalone verification plan, not a
history of the development of its verifier. No executable acceptance
change is authorized by this clarification.

The rejected 261-line
[verification draft](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1ae0334fcf5c6350d7491a6d9eb52ca5d36d5387/models/basic/bolted_flange/verify/verification.md)
is preserved in Git history. Its useful investigation and numerical
rationale remain in this change record and the general strategy.
Replace the model document with a direct plan: specified inputs,
independent derived values, check IDs, inspection instructions,
acceptance limits, test cases and result recording. Retain the proposed
dimensional and derived volume limits for review, the extra-geometry
check and all 15 existing edits. The existing stricter executable limits
remain in force until the plan and an equivalent implementation are
accepted. No new experiments or executable changes are part of this
documentation correction.

The maintainer requested a self-contained model description, worked
calculations, context for inspection commands and written test cases
with preconditions, procedures, expected results and postconditions.
The plan now includes nominal and changed hole coordinates, component
volume arithmetic and numerical expectations for all 15 existing edits.
The commands are explicitly labelled as pseudocode, except for the
existing API names explained in their session context. No test cases,
executable criteria or code have changed; the proposed limits still
require acceptance.

The maintainer also pointed out unclear English and unexplained
`NativeModelProbe` terminology in the model test script. The module
docstring now explains that the test runner supplies a helper which
opens the saved SolidCraft model, changes parameters and returns
measured geometry. AGENTS.md extends the plain-language rule to code
comments and docstrings. The remainder of the test script is unchanged.

The maintainer accepted the improved language in the script and
asked to continue. Keep that module docstring unchanged. Apply the
same writing style to the individual test docstrings, comments,
general strategy and authoring guide. Link the eight Python tests to
their TC-02/TC-03 test cases and correct the bounds/volume diagnostic IDs
to BF-05. Explain document opening and session reuse in the guide.
The only executable string changes are two assertion messages; test
names, expressions, test cases, inputs, tolerances and call sequence
remain unchanged. The new numerical limits are still proposals; no
approval of a weaker limit is inferred from feedback on writing style.

## Full model tests and routine regression

The maintainer considers the 15 parameter edits acceptable for a full
model test, but not for routine regression. The model plan now specifies
TC-04: one transaction changing all eight inputs to the already specified
changed state, followed by the same geometry checks. Routine regression
would use TC-01 and TC-04 (two states, one edit); full model testing retains
TC-01–03 (16 states, 15 edits). Qualify the combined edit itself before
using it as regression evidence. The reduced selection does not prove
independent parameter behaviour. Run the full model test when that
behaviour changes, when relevant design changes occur, or when previous
qualification evidence is unavailable.

The current DEV regression dispatch selects affected owners and executes
their full verification; it has no separate model-test/regression case
selection. Implementation must make that distinction explicit, preserve
existing release acceptance rules until reviewed, and demonstrate the
actual selected cases and failure detection. No new runner or CI profile
is selected by this documentation change. Do not equate 14 fewer edit
transactions with a measured end-to-end speedup. Do not weaken tolerances
as part of the selection change.

## Implementation of model tests and regression — authorized 2026-12-08

The maintainer explicitly asked to implement the proposed TC-04 and CI
structure. Implement the distinction in the existing runner, not a second
test framework. Keep all current numeric tolerances and other model
contracts unchanged in this work; the proposed new limits are a separate
decision.

- Use the existing full mode for model qualification, with TC-01–03 and
  the new TC-04 included. This also qualifies the regression case itself.
- Add a regression mode that runs the normal nominal checks and the
  declared regression Python tests (named test_regression_*).
  For Bolted Flange this is one combined parameter change. An owner
  without an explicitly named regression test runs all its existing tests.
  Existing STEP, assembly, joint and legacy edit/reopen checks remain in
  force; no reduced coverage is inferred for those.
- Explicit full qualification and stable promotion remain full; regression
  evidence must never produce a full promotion receipt.
- Automatic impacted DEV regression uses a mixed plan: full tests for
  directly selected owners and regression tests for unchanged downstream
  consumers. A shared build or CI change, project configuration change,
  or missing/unsafe history retains full testing. Use an explicit
  development regression selection to qualify the pilot. Each row records
  its actual mode; mixed regression plans cannot produce full receipts.
- Record actual selected profile and executed tests. Test the selection,
  fallback and full-promotion guard with host tests; run real SolidCraft
  full and regression cases on Bolted Flange. Report timing with the
  same model/pin, without claiming a catalog-wide speedup.

## CI selection details and test correction

The shorter regression case is useful when an already qualified model
has not changed but its dependency has. The initial downstream-only
selection would not exercise the standalone Bolted Flange automatically
after a CBPF version update. Also recognize pure dependency pin updates
by comparing the actual ancestor and target ci.yml files: only Forge
version/snapshot and SolidCraft image/version may differ, with no changed
model, test, runner or other project configuration. Such a DEV job runs
catalog regression; an explicit full qualification and stable promotion
still require all tests. Unreadable history or other changes fall back to
full verification. This is a conservative selection, not a relaxation of
geometric criteria.

First native regression run 48095435259 passed (1 edit, 2 face calls,
32 rays, 1.77 s native; 24.01 s host pipeline). The next run 48095812991
failed before native execution because a new host test wrote literal
backslash-n characters instead of newlines into a temporary Python
test file. Correct the test fixture, retain the failure in the work log,
and re-run the regression case with the new selection tests.

The corrected host and native regression run 48096399440 passed
(107 CI tests, 249 build tests, 1 model edit, 2.15 s native wall).
Run 48096662328 additionally passed the pin comparison tests.
The next regression scope includes the unchanged Sample Plate and
Simple MFT Assembly as controls: no regression tests were authored for
either, so all their previously required checks must still run.
Full verification must subsequently cover the complete catalog because
shared CI and build modules changed. The temporary build.yml scope is
not the permanent CI policy.

The regression control run
[48097010291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48097010291)
passed on source `53cc2267`: 109 CI tests, 250 build tests, three models
and nine edits. Bolted Flange ran only TC-04 (one edit, two face queries,
32 rays, 2.53 s model time); Sample Plate ran its existing four edits
and Simple MFT Assembly retained its four edits and reference checks.
The native batch took 65.69 s with three workers; host pipeline 82.13 s.
This demonstrates actual regression selection and unchanged-model
fallback, not a catalog-wide speedup.

Restore the work-branch build selection to all modules and all models,
full mode, for the shared-runner qualification. The existing stricter
model acceptance limits are unchanged. No promotion or merge from a
reduced regression result.

## Full catalog candidate and final review

The complete candidate
[48097551413](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48097551413)
passed on source `e3cde1a0`: 418 host tests, 52/52 native variants,
307 parameter edits without failure. Bolted Flange ran 16 edits,
including TC-04; 17 face queries and 266 rays. Native wall time
448.44 s; host pipeline 468.25 s. Full candidate evidence artifact
16183649918, performance 16184193872, verification 16184597970.

Compared with i002's full candidate (304.13 s native), this run was
slower across otherwise unchanged models and RPC phases. The call
counts for the full catalog differ by one parameter edit, one face
query and one ray RPC (18 rays). Reference comparisons remained at 37.
There is no controlled evidence of a catalog-wide performance regression
or speedup; runner variation and contention are not measured separately.

Final review of the new pin-only selection found that Git's default
rename detection can hide a removed model path when a file is moved
into docs. Disable rename detection in changed-path collection and
return no usable diff if Git cannot read either revision. Test both
old/new paths using a real temporary Git repository, including the
pin-only classification. This is a conservative safety correction
before integration, not a new verification mode. Requalify the exact
candidate after this correction. Also reconcile the live plan with the
authorized regression implementation and distinguish the unchanged
executable criteria from the proposed dimensions and volume band.

## Completion scope — 2026-12-08

The maintainer requested completion after the exact full candidate
[e343e7c9 / 48112823312](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48112823312)
passed 420 host tests, 52 native variants and 307 edits (366.03 s
native, 392.25 s host). The regression structure and CI selection are
the accepted implementation scope. No explicit approval of the wider
geometric tolerance proposal was given. Retain all existing executable
limits and document them in the current plan; do not make a new
acceptance criterion appear active when it is not implemented.

Defer the 0.01 mm dimensional proposal and the associated volume band
and additional boundary checks as one separate design decision. The
local negative witness showed why merely increasing the volume band
is unsafe. This is a conservative scope decision, not a claim that the
existing numerical limits are optimal or a complete geometry proof.
The original proposed limits and investigation remain in this record
and its linked evidence. The final review must explicitly report the
deferred work. No automatic rollout to other models.

Correct the module docstring to include TC-04 and align the current
plan with the actual inspection operations and numerical comparisons.
No executable test logic, CAD source, pins or tolerances change in
this final correction.

## Status

Accepted on DEV on 2026-12-08 via PR #173 at `4fdedd45ac093457285b2bc81f0ef957512b06ea`. Exact final full candidate [48115720023](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48115720023), permanent DEV build [48117802480](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48117802480) and independent full qualification [48117821608](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48117821608) all passed. Numerical tolerance redesign and additional boundary evidence are deferred to #174, not approved. See [final retrospective](../history/reviews/i003-independent-verification.md). No MAIN promotion or wider rollout.

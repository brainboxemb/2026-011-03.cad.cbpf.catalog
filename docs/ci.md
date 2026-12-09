# CI and GitHub Actions

## Current EXP experiment

The experiment has one read-only CI job. Only Bolted Flange is enabled.
The workflow checks out the exact source commit, reads the requested work
from root `build.yml`, runs the selected software tests and, if requested,
builds and verifies the selected CAD model. It retains evidence as Actions
artifacts. It does not publish to the generated branch or Pages.

| File | Responsibility |
| --- | --- |
| Root ci.yml | Branch roles, toolchain pins and execution settings |
| Root build.yml | Requested tasks, modules, models and verification mode |
| Model ci.yml | Model sources, variants, dependencies, activation and test groups |
| Model verify/ | Independent expectations, executable checks and verification plan |

Run from the repository root with Python 3.12 and PyYAML 6.0.2:

```bash
PYTHONPATH=modules/ci/src:modules/build/src python -m cad_model_ci
```

For full CAD model qualification on EXP:

```yaml
schema: 1
branch: exp
modules: [ci, build, pages]
models: [bolted-flange]
tasks: [test, build]
verification: full
```

Use `verification: regression` for the shorter accepted regression group.
Both use the same SolidCraft build and verification runner. The model's own ci.yml lists
which functions run. A software-only infrastructure check needs no CAD
execution:

```yaml
schema: 1
branch: exp
modules: [ci, build]
models: []
tasks: [test]
```

EXP does not accept implicit all-model selection or parked owners. A task
must have explicit items; omit verification when not building. CI logs
the selected tasks, module IDs, model IDs and verification mode. A green
software-only run is not CAD model qualification. Local CAD output is
`build/exp`. Publication stays disabled.

The following production responsibilities are retained design constraints,
not active EXP workflows. See the [i004 comparison](dhf/architecture/i004-ci-comparison.md).

## Workflow responsibilities

| Workflow | Trigger | Responsibility | Writes |
| --- | --- | --- | --- |
| ci.yml / ci | PR to dev or main | Verify exact PR head using selected scope | Artifacts only |
| ci.yml / test-output (proposed) | Explicit MAIN dispatch for a successful same-repository DEV PR | Check and publish the selected review candidate | build/test, dispatch Pages |
| ci.yml / build | Permanent dev/main push or explicit ordinary dispatch | Build selected models and publish | build/dev or build/main, dispatch Pages |
| ci.yml / schedule-qualification | Permanent DEV build event | Dispatch independent impacted qualification, without waiting for publication | Actions dispatch only |
| ci.yml / catalog-qualification | Explicit qualification dispatch on DEV | Full or impacted regression verification at exact immutable source SHA | Artifacts only |
| pages.yml | Site PR or explicit dispatch | Build and verify website from prepared CAD output | gh-pages on dispatch only |
| merge-policy.yml | Maintainer merge command | Apply repository merge policy | Source branches as authorized |
| branch-cleanup.yml | Merge or explicit cleanup | Remove merged temporary branches | Temporary branches only |

The normal PR check remains named `ci`. Qualification has no dependency
on publication and never runs Pages. DEV builds can be superseded, but
qualifications of different immutable SHAs remain independent. MAIN promotion
can reuse only the exact complete independent qualification evidence; this is
implemented and tested in `cad_model_ci.promotion`, not guessed from a
successful build. The existing PR, build and qualification gates remain. Changes to TEST
authorization and Pages assembly are proposals; both remain frozen.

## Read the code by responsibility

| Module | Responsibility |
| --- | --- |
| modules/ci | Read config, choose items, history, qualification and promotion evidence |
| modules/build | Model configuration and inventory, CAD build and export, model verification, generated build publication |
| modules/pages | Website generation, validation and publication |
| modules/merge-policy | Source integration policy |
| modules/branch-cleanup | Temporary branch cleanup |

The build module owns project and model configuration. CI loads the project and inventory, selects the requested owners, runs software tests and passes the same configuration and selected models to the build pipeline. SolidCraft runs in its managed container. Standalone build CLI calls use the same pipeline and load configuration when it is not supplied. CI depends on build; build does not depend on CI.

`cad_model_ci.workflow` provides small CLI adapters for workflow outputs:
test output detection, Pages route, exact rolling source and readable
qualification scope. Their behavior is covered by ordinary unit tests.
`cad_model_build.publish --permanent` encapsulates the existing permanent
publication rule, including the stable receipt and no-plan case.
The workflow uses straightforward module commands, not inline programs.

## Local verification

From the repository root with Python 3.12 and PyYAML 6.0.2:

```bash
PYTHONPATH=modules/ci/src:modules/build/src python -m unittest discover -s modules/ci/tests
PYTHONPATH=modules/build/src python -m unittest discover -s modules/build/tests
PYTHONPATH=modules/pages/src python -m unittest discover -s modules/pages/tests
```

For CAD checks see [Model verification](verification.md).
CI prints readable scope and performance summaries, model assertion names,
status and edit counts. The model-phase table summarizes existing timed
operations (including reference import, comparison and parameter edits)
with call and failure counts. Phase and RPC sums are inclusive worker
seconds, not elapsed pipeline time; phases can nest and workers overlap.
Absent phase data is not a measured zero. Detailed machine evidence
is retained as downloadable artifacts, not dumped into authored YAML.
Full qualification evidence for a model with a `joint_motion` contract
includes both the nominal SolidCraft joint baseline and the complete saved-motion
report, including every declared drive state, the selected edited reopen,
initial reopen and stable identity. Missing or incomplete joint reports
invalidate the promotion bundle; older incomplete bundles fall back to full
qualification. No additional CAD operation is needed for evidence retention.
Investigate the failed job and assertion before changing selection or
tolerances. A qualification does not publish. A Pages failure is not a CAD
qualification failure. Integrations use the normal `/merge` rule.

Independent DEV qualification uses the existing full CAD verification
runner without duplicating ordinary publication-only model PNG previews.
The resolved plan records `publication_previews: false`; publication rejects
such a plan. STEP/STL exports, SolidCraft drawings, explicit exploded-view
snapshots and previews for generated-artifact dependencies remain enabled.
Ordinary PR, DEV and MAIN builds still create the complete publication
previews; promotion may reuse only full independent design evidence,
not publication artifacts.

## Model tests and regression

| Activity | Verification |
| --- | --- |
| Ordinary development build | Baseline: nominal geometry and parameters. |
| New or changed model | Full: nominal checks, all parameter tests, and other declared checks. |
| Unchanged affected downstream model | Regression: nominal checks and the model's named regression tests; full fallback for models without them. |
| CAD toolchain version update only | Regression for all active models; full tests for models without named regression cases. |
| Other project configuration or shared test infrastructure changes, missing history, stable promotion | Full qualification. |

The independent impacted DEV job builds directly changed owners in full
mode and unchanged downstream consumers in regression mode. A pure change
to the pinned CBPF/SolidCraft versions also runs catalog regression.
Changes to any other project settings, model or test files cannot use this
pin-only shortcut. Both groups
use the same SolidCraft build batch. The build plan records the actual mode for each
model. A mixed regression run cannot create a full promotion receipt.
Assembly, joint, reference and existing YAML edit/reopen checks are unchanged.

To try the shorter tests for a particular model on a development branch,
set `verification: regression` in its matching root `build.yml`, with the
desired model IDs. Use `verification: full` to qualify the complete model.
Full also runs the named regression tests. No additional workflow is needed.

## Maintenance standard

Keep job permissions visible in YAML. Prefer explicit, stable job names and
short, named steps. Put conditional domain logic in a tested module, not
shell heredocs or copied scripts. Do not introduce a second runner, generated
workflow files or a new job merely to reorganize code. Any further removal
of workflow jobs or qualification gates requires a demonstrated equivalent
policy, including exact-source evidence and independent qualification.

On the current EXP CBPF runner, `ci.yml` is the only dependency-pin source.
A matching `build.yml` must not contain legacy `qualification.forge.ref` overrides,
and the current build CLI does not offer `--forge-ref`. For historical SCPF
replay, use the historical checkout and its own runner instead.

Qualification reuse requires a completed full verification scope and the
complete selected Python test inventory. The model check report must contain
a passed result and at least one SolidCraft parameter edit for each selected test. Explicit
test groups must match the checked-out owner configuration and build plan.
A missing or inconsistent report falls back to fresh full verification.
A shared assembly report may list results in SolidCraft parameter-edit order.
This checks the completeness of the recorded CAD verification evidence; it does not
rerun the model's design assertions on the host.

## Publication isolation (EXP experiment)

The experiment has no publication jobs. Direct publication of EXP output
is also disabled. The offline scope tests check that full replacements of
main, dev or exp preserve all sibling scopes. A rolling test review candidate
requires an explicit matching temporary-branch build selection and a build
plan at the exact checked-out SHA. It never uses EXP as a temporary source.
A rolling scope combines the active public models from the durable dev
baseline and the candidate; it retains each model's actual build source.
Run-level reports describe only the latest candidate run, not the entire
mixed durable inventory. Qualification-only models and unrelated baseline
qualification reports do not become public review models.

The publisher also checks the completed host build report against the exact
candidate plan (SHA-256, source, pins, mode and variant count). A new build
invalidates the previous completion report before writing its plan. Missing,
failed or mismatched evidence cannot publish. This is a build-completion
check, not a substitute for the independent full qualification receipt.
The same completion check is used for qualification reuse, in addition to
all full model evidence checks. An older archive without a matching final-plan
digest is historical evidence only; it cannot satisfy the proposed reuse
contract. The normal fallback is a new full qualification, not acceptance of
an incomplete archive.

### Local EXP website check and durable assembly

The EXP job renders the one selected model and retains verified HTML as
an Actions artifact. Hugo mounts the build plan, command JSON and model
source files directly. The builder creates temporary configuration and
model history inputs only. It does not copy CAD files or write into
model source. Both source and renderer input paths must be clean at their
recorded Git revisions before and after rendering. Hugo runs without its
persistent source-directory lock file. The pinned Hextra module's
checksums are committed in `site/go.sum`. The Pages destination must not
overlap a source checkout, CAD scope or separate generated Git checkout.

To render an existing generated checkout without running CAD, use:

```bash
PYTHONPATH=modules/pages/src python -m cad_model_pages.assemble \
  --repo . --build-root /path/to/generated-checkout \
  --destination build/pages/assembly \
  --base-url https://example.test/catalog/
```

The assembler reads the MAIN and DEV plans and any committed EXP or TEST
plans. All committed public scopes must be materialized in the generated
checkout; a deleted or sparse-omitted scope is not treated as absent.
The assembler uses temporary Git worktrees at each plan's exact model
source and the current source checkout as the renderer. It never publishes.
No separate source clone is needed per scope.

For read-only PR presentation verification, use the same command with
`--scope dev` or `--scope main` to render only the relevant durable scope
into the requested destination. A rolling `--scope test` preview requires
`--expected-source-sha` matching the actual test plan; it rejects a stale
or unrelated review before rendering. The complete stable assembly does
not need an expected test SHA because it consumes the selected immutable
generated tree. Neither preview nor assembly performs publication.

Each site slice records the model source commit, renderer commit, generated
build commit and exact plan digest in `pages-build.json`. Durable artifact
links use the generated commit instead of a moving branch. The proposed
EXP publication preflight requires the renderer of every slice to equal
the exact current stable source. The accepted MAIN model
source must be an ancestor of that stable commit, but does not have to
equal it. Historical CAD remains identified by its own source and generated
build revision. This permits a website-only update without CAD rebuilding.
The experimental preflight is tested only with local Git remotes; actual
publication stays disabled until production acceptance. The stable workflow
must render from trusted source, not a PR checkout.

### Rolling review order (proposed)

A rolling test publication records the originating CI workflow run ID,
run number and attempt, plus the original candidate plan digest. A newer
run number wins even if an older run finishes later; attempts are ordered
within the same run. An identical attempt is a no-op. The first ordered
publication may replace legacy output without run metadata. A stale
candidate is rejected, including after a non-fast-forward push and retry.
This rule assumes the same CI workflow lineage; a workflow replacement
that resets run numbering requires an explicit migration. The future
authorized publication job must pass the trusted workflow's run metadata
using `--review-run-id`, `--review-run-number` and `--review-run-attempt`.
It must invoke the publisher from the separate exact stable checkout using
`--repo <candidate-checkout> --publisher-repo .`. The current frozen proposal uses
an explicit MAIN-only dispatch selecting the PR number, CI run ID, attempt and
source SHA. It verifies the open same-repository DEV PR, successful CI job and
build/output steps, resolves exactly one PR-number/run/attempt artifact ID, and
stages the downloaded files from a separate directory after checking the matching
committed build.yml. It resolves the expected model plan from the committed
configuration and compares it with the final artifact plan, including verified
drawing records. This is a read-only check, not a second CAD build.
The publisher checks both
origins, routing configuration, clean relevant inputs, current source refs
and regular artifact trees. This protects the Git write implementation from
candidate Python imports; the rolling review also refuses to remove any existing
DEV public model. Intentional removal requires an accepted DEV inventory change.
The proposal does not authorize PR-controlled workflows or
establish the trustworthiness of a candidate build. Publication remains frozen.

The proposed use is: request TEST output in a same-repository DEV PR's matching build.yml,
run ordinary PR CI, then let an authorized maintainer choose that PR number,
successful run ID, attempt and exact source SHA in the MAIN CI dispatch.
The publisher uses those existing artifacts; it does not build CAD again.
The Pages workflow is dispatched on MAIN only after successful publication.
The maintainer must approve the authorization policy before activation.
It must not cancel newer publication work when an older job finishes.
This does not make GitHub's pending-job queue an ordered delivery queue.

Runtime preparation creates the wheel from the exact CBPF pin and pulls the
configured Docker image concurrently. The SolidCraft container starts once, only
after both operations succeed. `prepare_runtime` records their combined elapsed
wall time; `forge_wheel` and `docker_pull` overlap and must not be added to it.
No cached wheel or skipped pull is used by this experiment. After the pull,
the local image ID and repository digests are recorded in the host report.
Docker runs that local ID rather than resolving the tag again. The configured
tag is unchanged; the recorded identity is evidence for the actual launch,
not a new remote digest pin. The host report also records final drawing
attachment and plan writing as `finalize_plan`; a failed host attempt identifies
its failed stage and exception type. The EXP job uses the existing performance summary command to display these
timings and identity in the Actions job summary. The CAD build and verification
time covers the timed batch inside the container. Total build pipeline time
also includes dependency and image preparation and final plan writing. Neither
is the complete CI job time; use the Actions job timestamps for that measurement.
Machine-readable field names and historical logs remain unchanged.

Local CAD output is disposable. Each invocation replaces only its selected
scope below `build/` after resolving the new plan. It does not reuse CAD
files or reports left by an earlier invocation. Other local scopes, source
files and separate generated Git checkouts are not touched. On POSIX the
SolidCraft container runs with the invoking user's UID/GID, so a later build
can replace its output without privileged cleanup. Old root-owned output
from earlier versions may need one-time cleanup by its owner. Durable model
reuse remains the responsibility of publication, not the CAD build.

## Opt-in integration checks

The ordinary EXP job runs only the selected Bolted Flange and selected
software modules. The historical integration tests are deliberately outside
ordinary unittest discovery. They require explicit immutable input checkouts:

| Input | Commit |
| --- | --- |
| Generated catalog (MAIN, DEV, TEST) | `5f554ef8d68e93474c6663d71ea52815833115d1` |
| Independent DEV source for historical plan replay | `9856b5a3c880cb039850f149281fb6d3caf9dbe1` |
| Independent DEV source for parked-owner plan replay | `2ddee79b05091d2bb91461cc24d6fbbff0084794` |
| Independent DEV source for actual model test discovery | `f41929111bd62beff149a3921c74a78173b0cb40` |
| Independent DEV source for all configured verification inputs | `9d732dc18ef41a4458b87b2752346d783ada909c` |
| Independent DEV source for combined production transfer | `41d850f0a32b5fb0a3006fbd186673ed7c092c8e` |
| Independent DEV source for paired build measurement | `cf7fd7694074147c6ec4749c6289e6832bd66332` |

With those separate checkouts at the paths below, run from EXP:

```bash
PYTHONPATH=modules/pages/src \
CAD_PAGES_DURABLE_CHECKOUT=/path/to/generated-checkout \
python -m unittest discover -s modules/pages/tests/integration -v

PYTHONPATH=modules/ci/src:modules/build/src \
CAD_CI_SOURCE_CHECKOUT=/path/to/dev-source \
python -m unittest discover -s modules/ci/tests/integration -p test_dev_replay.py -v

PYTHONPATH=modules/ci/src:modules/build/src:modules/pages/src \
CAD_PAGES_DURABLE_CHECKOUT=/path/to/generated-checkout \
python -m unittest discover -s modules/ci/tests/integration -p test_review_pipeline.py -v
```

The first requires Hugo 0.169.0 extended and uses a disposable local
publication remote. The second resolves plans and loads configured model test
functions without executing them or building CAD. The third additionally
requires Docker and builds exactly one Bolted Flange CAD model;
its fixture restores historical activation locally to verify a complete
rolling TEST overlay. It retains review evidence under
`build/compatibility/review-evidence`. None publishes to the real repository.
Use these pinned fixtures for historical reproduction, not as evidence
that the current independent DEV CAD models have been qualified with SolidCraft.

After an ordinary full EXP build at the current source, inspect its actual
JSON evidence and exercise the shared full-bundle validator without rerunning
CAD:

```bash
PYTHONPATH=modules/ci/src:modules/build/src \
python -m unittest discover -s modules/ci/tests/integration -p test_exp_evidence.py -v
```

The test stages only a temporary EXP receipt, verifies the real build plan
and complete model evidence, and rejects a deliberately mismatched completion
digest. It does not create a release qualification or publish anything.

The combined transfer rehearsal uses both the pinned DEV source and historical
generated checkouts above. It preserves DEV model files and pins, overlays the
reviewed infrastructure, and installs the two frozen workflow proposals in a
disposable checkout only:

```bash
PYTHONPATH=modules/ci/src:modules/build/src:modules/pages/src \
CAD_CI_SOURCE_CHECKOUT=/path/to/current-dev-fixture \
CAD_PAGES_DURABLE_CHECKOUT=/path/to/generated-checkout \
python -m unittest discover -s modules/ci/tests/integration -p test_dev_transfer.py -k test_combined_transfer -v
```

This requires Docker and the pinned Hugo extended executable. It runs the actual
full qualification CLI with the fixture's single active S128 Bolted Flange,
validates the resulting independent bundle and assembles all three historical
website scopes. It retains evidence in `build/compatibility/transfer-evidence`.
It neither changes DEV nor qualifies its entire catalog. Workflow proposals
are review inputs, not active workflows.

The separate paired build measurement is opt-in. Use its older exact DEV
fixture from the table, not the current transfer fixture:

```bash
PYTHONPATH=modules/ci/src:modules/build/src:modules/pages/src \
CAD_CI_SOURCE_CHECKOUT=/path/to/benchmark-dev-fixture \
python -m unittest discover -s modules/ci/tests/integration -p test_dev_transfer.py -k test_compare_build_pipeline -v
```

This Linux/Docker measurement builds one model four times on the same runner,
checks all nine model tests and 16 parameter edits in each run, and retains
the measured timings and output ownership in
`build/compatibility/benchmark-evidence`. The two implementations use the
same source geometry, CBPF pin and warmed runtime image. The benchmark does
not publish, set a speed threshold or qualify the complete catalog. Its
test-only cleanup of old root-owned files is confined to disposable output
and excluded from the timed build. Select one integration test explicitly
to avoid running unrelated CAD builds.

For the read-only replay of the current catalog's complete verification inputs,
use the exact current fixture above. Start in its checkout so owner-local
verification helpers resolve from that source. Point PYTHONPATH and test
discovery at the EXP checkout, not at the DEV implementation:

```bash
PYTHONPATH=/path/to/exp/modules/ci/src:/path/to/exp/modules/build/src \
PYTHONDONTWRITEBYTECODE=1 \
CAD_CI_SOURCE_CHECKOUT=/path/to/dev-source \
CAD_REPLAY_EVIDENCE=/path/to/exp/build/compatibility/replay-evidence \
python -m unittest discover -s /path/to/exp/modules/ci/tests/integration -p test_dev_replay.py -v
```

This reads the configured model plans, expected YAML, Python test functions,
shared assembly edit declarations and exact pinned STEP files. It does not
execute the model tests or compare CAD geometry. The fixture has 52 configured
cases; the expected counts belong only to that immutable checkout. The result
is an input compatibility check, not qualification or a maintained model inventory.

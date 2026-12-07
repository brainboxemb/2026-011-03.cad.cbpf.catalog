# Model project manual

## Stable configuration

Root `ci.yml` defines the source branches (`main`, `dev`), generated branches,
the exact CBPF source commit and SolidCraft runtime version, and repository
roots. `snapshot: stepXXXX` is the accepted milestone label, not a package
subdirectory. Install the root `cbpf` distribution at the immutable pin.

## Model import paths

The root `ci.yml` owns the ordered model module search directories:

```yaml
execution:
  native_workers: 3
  import_paths:
    - models/**/cbpf
```

These are repository-relative directory patterns, resolved by CBPF S110 in
the existing native worker (repository working directory). `*` and `**`
are supported. The build plan retains the patterns; each existing Forge
session receives them once. Do not modify PYTHONPATH or add package wrappers.
Reusable modules must have recognizable unique filenames. Ordinary model
entrypoints remain `model.py` and are not imported as a library.
For local CLI use from the repository root, pass
`--import-path "models/**/cbpf"`. Keep dependency IDs in the model-local
`ci.yml`; presentation-only `model.yml` is not a loader configuration.

## Remote projects

Each real CBPF owner commits `cbpf/proj.yml` alongside its source. Schema 1
contains `entry` (one existing public model/variant script) and ordered
`import_paths` relative to the descriptor. For a self-contained model use
`import_paths: []`. If any public variant imports project modules, translate
the existing root CI import path patterns into descriptor-relative paths,
preserving order; e.g. `../../../**/cbpf` from a normal owner directory.
Open the catalog root in Remote's local Explorer before opening a project
with cross-owner paths; the descriptor does not grant filesystem access.
Group configs, historical SCPF-only owners, helper files and qualification-only
entrypoints do not become independent projects.

The first registered public variant is the initial default for families.
Other public scripts remain unchanged. Current Remote requires the active
script to be the descriptor entry ([Remote #285](https://github.com/brainboxemb/tool.cad.forge.remote/issues/285)).
The shared Runtime preprocessor currently supports flat imports, not
legacy dotted catalog imports. Descriptor presence is not end-to-end CAD
qualification. See [change record](changes/issue-119-project-descriptors.md)
for the remaining catalog import and Remote acceptance work.

## Local bootstrap

Run after cloning or whenever the pinned CBPF source changes:

```powershell
.\bootstrap.ps1
python -m cbpf --help
```

Bootstrap checks the installed VCS commit; the native runtime is separately
verified in CI. Use the documented public API from the exact pinned CBPF
revision. Historical catalog commits retain their original SCPF or Forge DEV
distribution, source and verification.

## Qualifying a new CBPF pin

On a temporary dev-targeted branch, update `dependencies.forge.version` and
the accepted milestone in root `ci.yml`. Use the immutable accepted upstream
commit, not a moving branch. Select the complete catalog and full verification:

```yaml
schema: 1
branch: chore/cbpf-pin-qualification
modules: all
models: all
tasks: [test, build]
verification: full
```

Keep the independent geometry and parameter contracts unchanged unless an
approved model-design change explicitly requires different evidence. Record
the exact upstream and consumer qualification before integration. The older
SCPF release-only qualification override is not the active CBPF pin contract.

## Rolling test output

A temporary work branch can make its generated CAD result reviewable without
creating a permanent source branch or a per-PR output directory.

Add this to the matching root `build.yml`:

```yaml
output:
  scope: test
```

The request requires the `build` task. A successful PR build remains bounded
to its selected models. Publication then creates a fresh complete
`build/test` scope from the current durable `build/dev` catalog and overlays
the selected candidate model outputs before rebuilding Pages at `/test/`.

There is deliberately only one rolling test output. A later successful test
publication replaces the earlier one. Unselected active model artifacts and
their own `built_source_sha` evidence come from the durable dev baseline;
candidate rows replace only the models rebuilt by the PR. Nothing is retained
under a PR-specific directory, so no PR-close cleanup process exists.

The test `build-plan.json` records the exact source branch and source SHA plus
the exact CBPF source pin. This makes `/test/` suitable for visually
reviewing a CAD work branch before integration.

Ordinary PRs remain verification-only unless they explicitly request
`output.scope: test`. A matching same-repository rolling test request uses
the existing CI candidate publication and Pages dispatch to verify the exact
candidate source and build together. The standalone PR Pages check records
that route instead of rendering new model IDs against the previous durable
dev build. Before integration, require the central CI check and the actual
rolling Pages publication/verification to succeed for the exact PR head.

## Model verification layout

The model owner has sibling `cbpf/` (modeling source), `verify/` (expected
results, Python checks and reports), `reference/` (independent reference
assets) and, when retained, `scpf/` (historical source).

For `cbpf/model.py`, use `verify/model.expected.json` and
`verify/model.verify.py`. Mirror variant subdirectories exactly:
`cbpf/edge/tube.py` maps to `verify/edge/tube.expected.json` and
`verify/edge/tube.verify.py`. The loader rejects old source-adjacent
sidecars; no compatibility fallback or duplicate test execution.
Shared test helpers live in `verify/`, not the CAD import search path.
Qualification reports live in `verify/qualification.md`. Reference STEP
paths remain owner-relative and Git-blob pinned.

## Verification profiles

Ordinary development uses the native baseline; matching work-branch
`build.yml` may select `verification: focused` or `verification: full`
for explicit model qualification. After dev integration an independent regression
qualifies changed owners and declared downstream consumers using full model
verification. It selects from successful qualification history, not build
history; root/toolchain/CI or shared build changes expand to all active models.
No safe ancestor means full. Use workflow dispatch mode `qualification`,
exact `source_sha`, and `qualification_scope: full` (default) for an explicit
full catalog check. Each run retains `qualification-selection.json` with the
source SHA, baseline SHA, selection and fallback reason. The job does not
publish artifacts or advance the incremental baseline. An independent qualification covering every active owner and every declared
case retains a run-attempt-scoped full evidence bundle, even when the impacted
module-test selection is smaller. A same-repository work PR that already ran
full verification of every active owner retains a separate complete candidate
bundle (including qualification-only cases). The candidate is traceable source
evidence only; it does not yet replace the independent DEV regression after
squash integration.
Stable promotion reuses only the complete independent DEV bundle for the exact
same source/tree, pins and complete owner/variant inventory; otherwise it runs
full verification. The promotion still runs primary native baseline and all
module tests. The original module-test scope is preserved in the provenance,
rather than claimed to be complete independently. Promotion uploads a successful
`promotion-qualification.json` receipt. Main always rebuilds all active owners;
baseline verification is permitted only for an identical promoted tree with
an exact successful same-repository promotion receipt (source SHA, PR number,
CBPF pin, owner inventory). A missing or mismatched receipt, non-promotion
commit, or unavailable Actions history falls back to full verification.
The main publication decision is retained as a CI artifact and in the durable
`build/main/stable-publication-verification.json` scope. The successful promotion
artifact also contains the full build plan and model verification evidence,
archived under `build/main/qualification/` when reused, with exact declared
variant and qualification-case identities checked. Missing, invalid or
receipt-only evidence falls back to full verification. Fresh full main builds
archive their own evidence in the same location (no promotion PR receipt claim). The model-local
verification profile still truthfully describes the actual publication build. The former exp branch is historical and is not
a source or publication lane in this repository.

## Branch integration

All source-branch integrations are executed through the repository-local merge
policy. After the PR-specific central `ci` check is green, post:

```text
/merge
```

on the PR conversation. `.github/workflows/merge-policy.yml` then validates
the PR and selects the merge method.

Agents must never call GitHub's direct merge API, enable auto-merge, use the UI
merge button as a fallback, or manually choose squash/merge/rebase. If the
`/merge` path fails, fix that path instead of bypassing it.

The merge-policy owns:

- short-lived branch -> `dev`: squash;
- `dev` -> `main`: merge commit;
- exceptional `main` -> `dev`: merge commit.

Promote accepted development with a merge-commit PR from `dev` to `main`.

Do not routinely merge `main` back into `dev` after that promotion. The
promotion merge commit itself does not need to be copied back.

Use `main` -> `dev` only when `main` contains real content that `dev`
does not have, such as a stable-branch hotfix. That integration also uses a
merge commit.

## Model identity and legacy URLs

For a public model rename, change its model-local `ci.yml` id, dependent
owner ids, work-branch selections and native scheduling weights together.
Generated build plans and artifact directories use the new id automatically;
publication removes inactive ids from each rebuilt scope.

Declare old public page slugs in the corresponding presentation metadata
(`model.yml`, or its variant entry), for example:

```yaml
aliases: [old-model-id]
```

Aliases are sibling model slugs, not paths or build ids. Hugo creates a
redirect in each published website scope, and Pages verification checks its
target and rejects conflicting aliases. Historical commits and pinned
geometry references keep their original identifiers. Old direct links to
generated build-branch files are not redirects; use their immutable commit
URLs for historical evidence or the new model page for current artifacts.

## Independent STEP reference assets

Each owner stores all retained STEP files in `reference/` (variant
subdirectories are allowed). Its `reference/README.md` records the origin,
exact Git blob, source and artifact revision or oracle run, toolchain,
known timestamps and reproduction procedure. A model's
`*.expected.json` references the file with an owner-relative path such as
`reference/corner/left-reference.step`. The loader checks the path and
pinned Git blob; no fallback to source-adjacent STEP files exists.
Generated builds remain under `build/`.

For historical production output, use a separate checkout of the exact
historical catalog revision, Python 3.12 and Docker. Use the model-local
README's source and build revisions, model ID and pinned image digest.
A recorded digest alone does not pin the replay: in the disposable checkout,
set the historical runtime image to its original `tag@sha256:...` reference
if supported by that runner (the V1/V2 production runner accepts this form).
Where supported, pass the exact Forge commit via `--forge-ref` instead of
relying on a release tag. Keep the original checkout changes uncommitted.
If the runner does not support immutable references, verify the resolved
commit and pulled image digest before accepting any replay evidence.
Run the historical build runner (`PYTHONPATH=modules/build/src python -m
cad_model_build --repo . --namespace main --model <id>`) without
publishing. For diagnostic oracles, use the exact source revision and
historical run's selected build/entrypoint. Compare geometry against the
unchanged retained asset. Never copy candidate output over the reference.
Historical archive retrieval is distinct from a fresh native replay.

## CI modes

### Work branch / PR

A matching root `build.yml` controls exactly what runs:

```yaml
schema: 1
branch: issue/15-ci-change

modules:
  - ci
models: []
tasks:
  - test
  - build
```

If the branch field does not match the actual work branch, the file is ignored
and CI falls back to full.

### dev

`build.yml` is ignored on permanent dev.

CI finds the most recent successful push/workflow_dispatch run on the same lane
and uses its SHA as the baseline. The current lane SHA is the target.

```text
git diff --name-only <successful-baseline> <current-lane>
```

Only changed items plus declared impact run.

Because superseded runs are cancelled, an unfinished run never becomes the
baseline. A later dev run therefore automatically catches all changes since
the last successful one.

### main

`build.yml` is ignored and the complete repository runs.

## Item impact

Item-local `ci.yml` may declare:

```yaml
impact: self
```

or:

```yaml
impact: models
```

or:

```yaml
impact: full
```

Items can add extra watched paths:

```yaml
watch:
  - .github/workflows/ci.yml
```

Model ids are discovered from model roots; they are never centrally listed in
Python.

### Model group priority

A directory above one or more model roots may define build ordering:

```yaml
schema: 1
kind: group
priority: 20
```

Models inherit the nearest ancestor group. Lower values build first; equal
values are ordered by physical owner id. If no group exists, priority `1000`
is used.

Typical migration ordering is:

```text
basic / fundamentals   10
components             20
advanced / assemblies  30
```

Priority controls ordering only. It does not imply a model dependency and does
not propagate selection.

### Model dependencies

A model that consumes another physical model owner declares that relationship
explicitly in its own `ci.yml`:

```yaml
dependencies:
  - hub75-panel
  - corner-bracket
```

Dependencies name physical owner ids, not build-variant ids. Unknown, self and
cyclic dependencies are invalid.

An ordinary explicit model selection or automatic source/configuration change
is closed transitively over downstream dependents. A change to a reusable
component therefore also rebuilds every consuming assembly. An automatic
change to the owner-local `verify/` directory selects that owner without
propagating to consumers.
These are test-only inputs, not model source. External watches and unknown
inputs remain conservative; explicit focused/full work selections are exact. The build plan orders selected dependencies before
their consumers; directory priority and owner id remain the deterministic order
among models that are otherwise ready.

## Output

Generated artifacts remain below root `build/`.


## Model builds

Root `ci.yml` pins the complete qualified CAD toolchain:

- Forge repository and released version tag;
- released SolidCraft runtime image and exact SolidCraft version.

Model-local `ci.yml` owns build execution. A minimal processed model declares
its id and Forge source. The primary `model.png` uses the normal SolidCraft
snapshot view unless the model explicitly owns a primary review camera.

The primary camera is optional and separate from additional named snapshots:

```yaml
snapshot:
  camera:
    target: [0, 0, 160]
    yaw: -0.24
    pitch: 0.20
    distance: 920
    fov: 0
```

Only optional build extras belong in the model config, for example STL or
additional named snapshots:

```yaml
schema: 1
id: simple-box
builder: forge
source: cbpf/model.py
process: true

artifacts:
  - stl

snapshots:
  - name: top.png
    camera:
      target: [0, 0, 5]
      yaw: 0
      pitch: -1.55
      distance: 90
      fov: 0
```

If `snapshot` is omitted, the primary `model.png` uses SolidCraft's default
camera. If `snapshots` is omitted, no additional named PNGs are rendered.
Additional snapshots may provide their own camera independently of the primary
snapshot camera.

A physical model root may own multiple build variants. CI still selects the
physical owner once; the build plan expands all of its variants. Pages presents
a multi-variant root as one physical owner with the variants underneath it.
Existing variant detail URLs remain stable.

Owner-level `title`, `tagline` and `description` are optional presentation
metadata. `variant_groups` may group build-variant ids on the owner page:

```yaml
title: Guide Rail
tagline: Guide-rail family with multiple interface profiles
description: Shared guide-rail component family.
variant_groups:
  - title: Standard
    variants: [guide-rail]
  - title: Alternatives
    variants: [guide-rail-makita]

variants:
  guide-rail:
    title: Guide Rail
    tagline: Standard profile
    description: Standard guide-rail profile.
    parameters: 800 mm
  guide-rail-makita:
    title: Guide Rail — Makita
    tagline: Makita profile
    description: Makita-compatible profile.
    parameters: 800 mm
```

`variant_groups` is presentation-only and follows variant ids from `ci.yml`.
A variant may appear in at most one declared group. Variants not listed in a
group remain visible under `Other variants`. Without owner-level presentation
metadata, Pages falls back deterministically to the first declared variant.

The build configuration remains:

```yaml
schema: 1
id: guide-rail
builder: forge
process: true

variants:
  - id: guide-rail
    source: cbpf/model.py
  - id: guide-rail-makita
    source: cbpf/makita.py
```

`source` and `variants` are mutually exclusive. Owner-level `artifacts` and
`snapshots` apply to every variant. Variant output is stored by variant id,
while the plan also records the physical owner id.


CI selects physical model ids. The build module then performs one repository
scan and writes a deterministic `build-plan.json`.

For every selected model the normal build path is fixed:

```text
model.py
  -> pinned Forge on the CI runner
  -> solidcraft.json
  -> one shared SolidCraft Docker replay batch
  -> model.sc
  -> model.step
  -> model.png
  -> optional model.stl / extra PNG snapshots
  -> optional native drawings/*.pdf declared by Forge
```

Forge compilation and SolidCraft replay are separate visible phases. The
stored `solidcraft.json` is exactly the document replayed by SolidCraft.

During a run, generated output is written below the checkout:

```text
build/
  main/
    build-plan.json
    models/
  dev/
    build-plan.json
    models/
  test/
    build-plan.json
    models/
```

Successful permanent-branch runs then publish that scope to the generated
`build` branch. On that branch the repository root is:

```text
main/
  build-plan.json
  models/
dev/
  build-plan.json
  models/
test/
  build-plan.json
  models/
```

Ordinary PR/work-branch builds are verification-only. A PR that explicitly
requests `output.scope: test` publishes a fresh rolling `test/` scope by
copying the current durable `dev/` catalog and overlaying its selected
candidate model outputs. Incremental `dev` publication replaces only
selected model directories, preserve unselected active models, and remove model
directories that are no longer active. A full `main` build replaces the
complete `main/` scope.

Publication uses normal non-force pushes and checks that the source branch still
points at the source SHA being published.

Historical SCPF drawing artifacts follow the same ownership boundary. CBPF
native drawing consumer migration is tracked separately; retained historical
artifacts do not establish current CBPF drawing support. The SCPF compiler
compiles drawing intent and declares safe relative PDF artifacts in
`solidcraft.json`; the CAD build module projects those declarations into the
build plan, then the pinned SolidCraft runtime exports the vector PDF from the
saved native `.sc` design. Pages reads only the resulting durable build-plan
rows and never runs drawing export itself. A4 is Forge's default part sheet;
models may explicitly request `iso-a3-part` when a larger sheet is needed.

## Native performance and executor configuration

CBPF uses the root `ci.yml` setting:

```yaml
execution:
  native_workers: 3
```

The supported range is 1–4; omitting the setting defaults to 1.
More than one worker requires the Forge DEV snapshot adapter. All workers
share one pinned Docker runtime and version probe, but each has a persistent
build session and an independent verification session. Selected dependency-
connected variants stay in the same worker in topological order; independent
groups are allocated longest estimated duration first. Output paths remain
exclusive to each variant, and incomplete or failed batches cannot publish.

Every native run provides a CI job summary and a downloadable
`cad-performance-<run-id>` artifact containing current reports when available:

- `performance.json`: native elapsed time, requested/effective workers,
  CPU metadata, model phases and direct RPC counts/timing;
- `host-performance.json`: wheel, compile (release adapter), Docker pull/run
  and total host pipeline timing;
- `native-batch-sessions.json`: actual process starts and session evidence.

Phase/RPC times are inclusive; summed worker times overlap and must not be
interpreted as elapsed wall time. Compare exact pins, model inventories and
runner environments before attributing differences to implementation changes.
PR verification checks out the exact head at depth 1; permanent incremental
builds and rolling publication retain full history.

### Controlled S85 benchmark (#387)

[Run 47358801890](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47358801890)
used the same four-CPU runner, runtime and wheel, independent outputs and
the sequence 1/3/2/4/1 workers. All five runs passed 14 variants, 93 native
edits, 1274 verification rays and 30 native snapshots, with identical
verification inventory signatures and unchanged geometry criteria.

| Workers | Native elapsed (s) | Peak sampled cgroup memory (MB) |
| --- | ---: | ---: |
| 1 (mean of two) | 96.93 | 542 |
| 2 | 58.82 | 810 |
| 3 | 52.79 | 949 |
| 4 | 51.10 | 1156 |

Three workers reduce wall time by 45.5% relative to the serial mean.
Four workers gain only another 1.70 s at increased CPU and memory cost.
Therefore the CBPF catalog uses three workers, with the serial fallback retained.
Batching independently reduced full-catalog view.pick calls from 637 to 65
and model.faces calls from 163 to 96 without removing any rays or checks.
Different CI runner timings do not establish an isolated batching speedup.
STEP comparison tolerances and sampling remain unchanged.

## Pages

Stable Pages use Hugo 0.169.0 with Hextra v0.13.0.

The site consumes source metadata and reads durable build metadata without
rebuilding CAD. Generated CAD artifacts remain owned exclusively by the
generated `build` branch; Pages never republishes those files into
`gh-pages`.

One Pages deployment contains the permanent presentations plus the current
rolling review when present:

```text
/        <- main source + build/main
/dev/    <- dev source  + build/dev
/test/   <- exact source SHA recorded by build/test + build/test
```

All published scopes use the same Hugo/Hextra layouts. Each scope is verified against
its matching build plan before the combined generated site is published.

`model.yml` owns presentation text. `ci.yml` owns source/variant identity.
The generated `build/main` / `build/dev` / `build/test`
scopes own JSON, SC, STEP, PNG,
optional STL, model-owned snapshot images and native drawing PDFs declared by
Forge.

Model pages link directly to those durable artifacts:

- normal GitHub `blob/build/<scope>/...` URLs for inspection and downloads;
- raw GitHub build URLs for inline preview images and SolidCraft Web input;
- STL blob URLs open in GitHub's native 3D viewer;
- native drawing PDFs use the durable build branch for inline sheet preview,
  GitHub inspection and direct download.

Only source-owned presentation resources such as `page.md` and declared local
reference assets are copied into the generated site.

The primary model layout is shared. Model-specific additions use optional
`page.md` for background prose and declarative `extra_views` in metadata for
reference/build images. An optional `source_files` list displays supplementary
model-local Python files after the selected entry point from `ci.yml`:

```yaml
source_files:
  - cbpf/geometry.py
  - cbpf/helpers.py
```

Owner-level files apply to every variant; a variant's presentation metadata can
append its own list. The order is preserved and repeated paths (including the
entry point) are displayed only once. Paths are relative to the physical model
directory and must refer to existing Python files within it. Each file is shown
with its original path, syntax highlighting, copy button and GitHub link.
This is presentation-only; it does not change Forge execution or build identity.

Extra-view kinds distinguish ownership explicitly:
`url` renders a normal external provenance/reference link, `asset` renders a
source-owned local presentation asset, and `build` renders a durable generated
snapshot. Remote images used visually on a model page must be acquired once,
downscaled to an appropriate review size, stored beside the model source and
referenced through `asset`; the generated page must not depend on a remote
image URL. Do not add model-name branches to shared Hugo templates.

Pages runs in a separate workflow from CAD CI. After a successful permanent
build publishes its build scope, CI sends a `workflow_dispatch` for
`pages.yml` and then finishes. The Pages workflow independently rebuilds the stable root, `/dev/`
and current `/test/` when available, then publishes the complete tree atomically to the
generated `gh-pages` branch.

The explicit dispatch is intentional: GitHub suppresses most chained workflow
events created by `GITHUB_TOKEN`, while `workflow_dispatch` is allowed. CAD
CI never waits for Hugo or Pages deployment.

PRs that change the site or Pages implementation get a separate read-only
Pages check. Development-target PRs and dev-to-main promotions use the durable
`build/dev` scope; other main-target PRs use `build/main`. Model-only changes
are verified by CAD CI and receive their published pages after permanent build
publication. Keep new-model migrations separate from Pages implementation
changes, because unpublished model variants do not have durable build rows.

Repository Pages uses the generated `gh-pages` branch as its publication source.
The workflow itself updates that branch; no `github-pages` deployment environment
or `actions/deploy-pages` path is part of the template contract.

### Native scheduling weights

`modules/build/native-weights.json` contains scheduling hints, not cached
test results. Refresh both profiles using successful full and baseline
native performance JSON for the same exact source, toolchain and complete
case inventory. For example, from the downloaded Actions artifacts:

```sh
PYTHONPATH=modules/build/src python -m cad_model_build.native_weights \
  --full full/performance.json --baseline baseline/performance.json \
  --full-run 47802925845 --baseline-run 47805991295 \
  --output modules/build/native-weights.json
```

Qualification-only cases are included. Missing weights are reported in
parallel performance evidence; do not make a new variant's default weight
permanent. The combined S115 diagnostic refresh used complete 59-case profiles from the
same source. Installed MFT corners change the measured workload; these weights
are scheduling hints only and do not claim new exact-source performance proof.
Worker count and all verification gates stay unchanged.

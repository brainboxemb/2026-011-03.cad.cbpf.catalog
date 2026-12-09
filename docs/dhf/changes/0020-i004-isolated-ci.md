# Change 0020 — i004 isolated CI architecture experiment

Controlling issue #177. Authorized 2026-12-08. Experiment branch `exp`, from accepted DEV `fb2324e27af00de5ee7b84dfe3324ea4589514b3`.

## Objective

Provide an isolated, small working environment for CI redesign without interrupting CAD development on DEV. Disable all publication first. Keep only the existing standalone Bolted Flange model active; all other model owners remain in the tree with `process: false`.

## Setup and acceptance

1. Preserve DEV and MAIN and their published output. Do not change their workflows, model configs, pins, references or geometry.
2. On the experiment branch, replace the existing CI workflow with a single read-only job invoking the existing runner. No build-branch writes, Pages publication or independent DEV dispatch. Remove the Pages workflow from this branch only.
3. Select Bolted Flange in branch-local `build.yml`, with full model tests and CI/build module tests. Keep all other model files and expectations intact. The temporary process flags are experimental only.
4. Verify an actual experiment CI run selects exactly one model and exercises its full existing test contract. No experimental result qualifies a release.
5. Develop and review a genuinely simpler architecture here. Any later production integration starts from current DEV with normal model selection and gates; do not merge the experiment freeze or disabled model flags.

## Non-scope

No change to CAD geometry, references, tolerances, upstream dependencies, normal DEV CAD workflow or MAIN. No automatic promotion, new test framework or publication during the experiment. A compact experimental workflow is not by itself a finished production design.

## Status

Experiment setup in progress. Actual CI evidence and subsequent architecture decisions are recorded in #177.

Setup run [48124087494](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48124087494) failed before native execution: the old CI tests assert the five-job production layout, and one catalog replay test assumed enabled production owners. On feature/exp only, replace layout-specific checks with direct assertions of the read-only one-job experiment, exact checkout, single active model and evidence; replay the original production dependency test with its participants enabled in memory. All model tests and existing domain logic remain unchanged. Production workflow tests remain on DEV.

Second setup run [48124308910](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48124308910) passed the adjusted CI and build suites, but the Pages module's five production workflow tests correctly failed because Pages is disabled. Select only CI and build modules in this experiment; do not modify or skip individual Pages tests. The Pages, merge-policy and branch-cleanup modules are outside this initial experiment and unchanged. DEV retains their production qualification.

Maintainer correction: the original branch name is `exp`, not `feature/exp`. The green setup run 48124437691 at `feb1b3ba` remains historical evidence. Local output must be `build/exp` with source ref `exp`, not `build/dev`. When publication is explicitly restored, use only `exp/` on the generated `build` branch and `/exp/` on the website. Publication remains disabled during initial redesign. DEV, MAIN and their published scopes are untouched. The superseded `feature/exp` ref is not the active experiment.

First `exp` setup run 48125235605 passed 110 CI tests but failed one legacy build test requiring `exp` to be rejected. Replace that obsolete assertion with rejection of an unknown namespace; explicit positive `exp` and cross-scope negative tests remain. No CAD acceptance change.

## Iteration 1 — Explicit test groups

Carry the accepted Change 0022 (PR #181, DEV `d77174fb87fa8da996e9912b417c1304a8ca04be`) onto `exp` before redesign. Transfer only the model test configuration, verifier, build implementation, unit tests and relevant documentation. Preserve the EXP-only namespace checks, workflow, selection, geometry, expected values, pins and publication freeze. Require full (nine functions, 16 edits) and regression (one function, one edit) native evidence on EXP; unconfigured owners retain all tests. The original experiment baseline was green in [48125376161](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48125376161). No production acceptance is implied.

EXP full [48131719084](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48131719084) passed: 110 CI tests, 254 build tests, one native variant, 16 edits, native 6.34 s, host 23.76 s. Regression remains open. See [CI comparison and design direction](../architecture/i004-ci-comparison.md) for the four-repository review before any further refactoring.

Maintainer clarification: retain explicit PR review builds and publication to the isolated rolling test scope (local build/test, generated branch build directory test/, Pages /test/), as supported by the old SCPF catalog. This is a future architecture requirement; no publication is enabled now. See the publication scopes in the comparison.

## Iteration plan

Work in small qualified iterations on exp. Only Bolted Flange is active. No full catalog runs during redesign; later multi-owner evidence requires a separate agreed scope. Keep publication disabled.

| Iteration | Deliverable | Acceptance |
| --- | --- | --- |
| 1 | Carry explicit test selection from DEV | Full 16 edits; regression one edit; no geometry changes |
| 2 | Cross-repository comparison and common branch/config terms | Explicit experimental branch, fail-closed EXP scope, both native modes |
| 3 | One readable selection and build plan | Trace duplicate discovery and selection; preserve impacted dependency rules with software tests |
| 4 | Build and runtime | Measure actual setup/native cost; remove proven redundant work |
| 5 | Verification | Clear ownership and unchanged independent checks; compare library code before moving it |
| 6 | Qualification | Exact-source evidence and no unnecessary repeated build; preserve release gates |
| 7 | Publication | Separate main/dev/exp/test scopes, no cross-scope writes; enable only with permission |
| 8 | Final review | Measured results, limitations, final acceptance plan; no automatic reintegration |

Iteration 2 implementation: restore branches.experimental from the old SCPF catalog in both existing readers, keep the same namespace guard, and fail closed on missing, implicit or parked EXP selection. The existing build plan previously rejected regression for exp even when the CI selection accepted it; allow the same CBPF regression checks in the isolated exp namespace. Run regression first, then restore full as the default. No publication changes. No full catalog build.

### Iteration 2 checkpoint — 2026-12-08

Regression run [48133380005](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48133380005) at `0c66e65aa455f53d626bf68ba29617d188c10614` passed: 111 CI tests (1.787 s), 255 build tests (2.056 s), one native variant, one edit in test_combined_parameters, native batch 1.75 s, host pipeline 19.50 s. The full model was previously qualified at 0b0d58f0. Restore full in build.yml for the new configuration and requalify it. No failed qualification runs in this iteration. Runner CPU differs from the earlier full run; do not treat these timings as a controlled speed comparison. Active labor was not measured.

The old SCPF catalog's experimental branch role is now explicit, and the same existing regression path works in exp. The experiment rejects a missing build.yml selection, implicit all-model selection, disabled owners and test output. No extra execution framework, publication, model activation or new acceptance criteria. The current two configuration readers remain; their duplication is the next concrete simplification target.

Next iteration: audit CI and build discovery ownership. Both discover_models implementations read the same model ci.yml files twice (group pass and owner pass), validate owner IDs, sources, process flags, group priorities, and dependencies, then the CI runner starts build which discovers the models again. Consolidate only the genuinely common metadata and validation, retaining build-specific variant, artifact and verification checks and CI-specific watch/impact behavior. Before refactoring, decide the owning module and dependency direction; no new parallel discovery path. Retain the existing synthetic dependency/variant tests, then qualify Bolted Flange only.

### Iteration 2 final qualification

Full mode restored at `fe450892ede9f2cd6cf904eec964af5c14618397`; [48133614135](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48133614135) passed 111 CI tests, 255 build tests, one native variant and 16 edits. Native 5.17 s, host pipeline 23.52 s.

## Iteration 3 — One model inventory

First checkpoint: use the existing build configuration reader as the owner of model metadata. It already has the stricter variant and artifact contracts. Add the CI watch paths there, read group/owner files once per scan, return the same ModelConfig objects to CI and use the same validated variants for promotion checks. Remove the duplicate CI owner dataclass, dependency graph, group and source validation. Declare the local CI-to-build dependency. Keep the existing separate build subprocess for this checkpoint; it still scans the inventory a second time. No new module or framework. Preserve all synthetic CI/build tests and add an explicit single-read test. Later evaluate passing the inventory directly to build and unifying the root configuration. Qualify only Bolted Flange with full model tests; no publication.

### Iteration 3 checkpoint A — shared model reader

[48134499855](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48134499855) at `ece28f37aa7aa6af594aeb49045d5a5ad606d7df` passed 111 CI tests, 256 build tests, one native variant and 16 edits. Native 4.28 s, host pipeline 27.12 s. Runner CPU differs from earlier runs; no controlled speedup claim. Five changed implementation files dropped from 1,670 to 1,478 lines (192 fewer); no relocated module. The single-read test confirms every group and owner file is parsed once per inventory scan. No failed qualification runs.

### Iteration 3 checkpoint B — one project and execution path

Remove the duplicate CI project reader and use build's typed project configuration, including runtime pins and the modules root. Use the same typed runtime in promotion validation. The CI runner now calls the existing build pipeline with its already loaded project and selected model objects instead of starting another Python CLI that rescans every owner. The standalone build CLI retains the same pipeline and loads its own inputs when needed. Keep the existing software-test subprocesses and native managed container. Test exact forwarded selection, skipped empty selection and no second configuration/inventory read. No new framework, no changes to native checks, no publication. Qualify Bolted Flange only.

Checkpoint B full [48135134217](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48135134217) at `8c519bd0c7934439b9d216c5976f0dc2db9eb3ab` passed 111 CI tests, 257 build tests, one variant, 16 edits. Native 5.01 s, host pipeline 24.52 s. Across checkpoints A and B the seven affected implementation files decreased by 305 lines in total. CI now has one model inventory and one project reader, not two. The existing native container is unchanged.

### Iteration 3 checkpoint C — explicit work and readable selection

Permit the existing software-only task on exp without running CAD, but require a nonempty explicit selection for every enabled task, reject duplicate IDs/tasks and keep the active-model and no-publication guards. Log the actual scope. EXP must never enter the independent DEV qualification/promotion path. Correct the CI manual to distinguish active EXP behavior from retained production requirements. Prove a software-only run first, then regression and full on Bolted Flange with the same implementation. No all-catalog run.

Software-only [48135795380](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48135795380) at `d2390f26ec940c37767493a54245336e6751d8a4` passed 113 CI tests (0.658 s), 257 build tests (2.774 s), zero native variants. Logs explicitly recorded no model verification. The artifact step produced an expected but noisy missing-file warning. Skip the artifact upload when no build plan exists; preserve evidence on failed native builds where a plan was written. Also enforce the active-owner rule in standalone EXP build planning, test rejection of independent DEV qualification on EXP, and print the configured output path only when CAD work is selected. Restore the one-model selection in regression mode for the next checkpoint.

Regression [48136065503](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48136065503) at `b436bc4d2da2fae36f9daddc99512b099cdac661` passed 114 CI tests, 257 build tests, one native variant and one combined edit. Native 1.73 s, host pipeline 25.26 s (wheel 5.75 s, Docker pull 11.87 s, container 7.64 s). Native evidence upload passed. Restore full mode as the default. No failed qualification runs.

### Measured structural change

Compared with iteration 2's `fe450892`, the Git diff through `b436bc4d` adds 117 and removes 397 lines across nine production Python files: net reduction 280 lines. The CI owner data class and duplicate discovery/validation functions, separate root reader, and extra host build CLI invocation are gone. There are 38 model/group ci.yml files in the tree. Before, CI and build each scanned and read every file twice (152 reads on the normal build path); now CI reads each once (38), as confirmed by the synthetic single-read and supplied-inventory tests. Counts are derived from code paths, not measured filesystem latency, and exclude unit tests and separate promotion/Pages operations. Native verification, exact pins, model geometry and independent expectations have not changed.

### Runtime review for iteration 4

The old SCPF catalog and current catalog use pip wheel plus one native container pull/run. The CBPF library uses setup-python's pip cache and a job-local prepared-runtime cache across qualification steps; its runtime evidence records image ID, repo digests and CLI version. EXP already builds one wheel and pulls one image per native batch, so copying a job-local cache would not remove a second call. Explore whether the existing standard pip cache is useful across runs with an exact immutable CBPF pin, measuring total overhead including restore/save, not just wheel time. Do not skip runtime identity checks or introduce a second cache implementation. Baseline native runs show that wheel preparation and image pull dominate the one-model host pipeline; timings vary by runner. No cache change or claimed performance gain at this checkpoint.

### Iteration 3 final qualification

Full mode restored at `7b03e9759ccd27fccdd93c04093f874a968f1657`; [48136450477](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48136450477) passed 114 CI tests, 257 build tests, one variant, 16 edits. Native 6.23 s, host pipeline 26.14 s. The software-only, regression and full paths are qualified. No all-catalog run or publication. The 280-line net reduction is actual source removal; no speedup claimed from different runner timings.

## Iteration 4 — Retire the unused SCPF execution path

Audit at 7b03e975: all 38 model/group ci.yml files reviewed, 33 physical owners and 5 group configurations. Every configured source, variant and internal qualification case is under cbpf/. The old SCPF catalog remains separate and retains its SCPF pipeline. Historical SCPF sources/references and their revisions stay unchanged. Current CBPF model execution does not use host SCPF compilation, scpf.headless replay, its drawing metadata translation, or its separate native drawing/STL export adapters. Keeping those second implementations is unnecessary in this catalog.

First checkpoint: require an exact CBPF snapshot and SHA in the current root configuration; build only a CBPF wheel; remove host SCPF compilation and the SCPF runtime branch and exclusive adapters. Keep the existing CBPF native build, preview fallback, drawing manifest, STL options, verification and connector-version support. Replace obsolete SCPF execution tests with CBPF tests for immutable pin, single native batch, drawing output/path safety and native export defaults. Add a repository-wide configured-source check (software only). Preserve all accepted product assertions and historical sources; do not change the pin. The old optional work-branch qualification-ref field and historical plan-reading compatibility are not removed in this checkpoint; the current CBPF pipeline still rejects ref overrides. Qualify only Bolted Flange; other native owner coverage remains a later production acceptance requirement.

### Iteration 4 checkpoint A qualification

Full [48137773684](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48137773684) at `c88b6837805fb17faa49fc4d0e6ec1d6a2573af5` passed: 114 CI tests, 253 build tests, one native variant and all 16 parameter edits. Native 6.34 s; host pipeline 23.47 s (wheel 6.35 s, Docker pull 7.99 s, container 9.13 s). The build-test count reflects replacement of tests exclusive to the retired SCPF path, not removal of active model checks. The cumulative source diff from `fe450892` is 154 added and 904 deleted lines (net 750 fewer production Python lines).

### Iteration 4 checkpoint B — one immutable dependency pin

Remove the unused legacy `qualification.forge.ref` work-selection field, `--forge-ref` current build CLI option and corresponding propagation/evidence-generation code: CBPF builds have already rejected those overrides since the immutable pin was introduced. Reject old qualification fields explicitly on matching selections rather than ignoring them. Current plans record the one root pin. Historical plans and historical checkout replay instructions remain unchanged. Preserve output.scope=test and all actual qualification gates; this is not removal of independent verification. Qualify Bolted Flange only.

First checkpoint B run [48138528196](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48138528196) failed before native execution: while converting the general plan test fixture to the current CBPF pin, its explicit legacy-project negative case also became a valid CBPF project. Restore only that negative fixture to an unpinned legacy project. Keep the qualification rejection assertion and production guard unchanged.

Checkpoint B full [48138714563](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48138714563), source `84357d05c910f4ae977854cf1c3822742f4a9f66`, passed 112 CI tests and 253 build tests; one variant, 16 edits; native 6.33 s, host pipeline 21.10 s. The CI test count is two lower because three legacy-override tests became a single explicit rejection test with four subcases. No active geometry check was removed. The production Python diff from iteration 2 now totals 156 additions and 957 deletions (net 801 lines removed across 13 files), and no files under models/ changed. Run the existing Bolted Flange regression group on the same implementation, then restore full as the default. No all-catalog run.

## Iteration 5 preparation — verification ownership audit

The catalog's model probes, measurements, assembly/parameter/joint/reference/profile checks and verification-path resolver form a substantial domain layer. Their dependencies are not purely computational: many use snapshot_batch.query/reset_document, session lifetime and performance instrumentation. The snapshot execution entrypoint currently calls the model-owned tests and independent geometry checks while also producing native drawings. A blind move into modules/verification would create cross-module coupling or move rather than remove complexity. First identify pure expectation/measurement helpers versus native session-bound checks, retain model-owner contracts and historical reference guards, and compare the library verification APIs before deciding whether a separate module is worthwhile. Do not copy upstream API qualification checks into the product catalog. Preserve baseline/focused/regression/full semantics until equivalent evidence demonstrates an actual reduction.

Checkpoint B regression [48138981337](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48138981337), source `b551c0e4fa048a84fd876a137f3d5a0f27b3e1f0`, passed 112 CI tests, 253 build tests, one variant, one combined edit. Native 1.51 s; host pipeline 17.53 s. Full is restored for the final EXP checkpoint. Different runner CPUs and cold setup times prevent a controlled speedup claim.

Library comparison for iteration 5: CBPF's verification module at S128 primarily owns test discovery, qualification scope, verification linkage and published evidence, not product geometry checks. SCPF's verification module owns geometry/semantic/visual assertions and adapters selected via runtime entrypoints; copying it wholesale would introduce unused runtimes and dependencies. Keep the existing CBPF session-based model checks. The potential common boundary is verification input, result and expectation ownership, not identical package contents. No verification code has been moved in this work block.

### Work-block boundary

Iterations 3 and 4 have full and regression evidence at the isolated one-model scope; iteration 5 is prepared, not implemented. Runtime preparation is still the dominant cost (wheel plus Docker pull); no custom cache or pin change has been introduced. Before wider acceptance, qualify additional native owners (including assembly, drawing and reference cases) only with maintainer-approved scope, and assess production qualification reuse and publication separately. Publication remains frozen. The final restored-full commit's CI outcome is retained on issue #177 to avoid a documentation-only qualification loop.

## Iteration 5 — Resolve model verification once

The model test file was executed twice for assemblies without shared edits: once to discover whether shared edits are enabled and once to select tests. Selection and evidence were also split between snapshot.py and model_probe.py, with the selected names visible only after execution. Keep the existing modules, rather than introducing a verification framework. Resolve the independent contract, test group and exact callable list after saving the nominal model, before starting its verification checks. Load the Python test file at most once; baseline never imports it. Pass the selected tests to the existing independent or shared assembly executor. Preserve every nominal, parameter, reference, joint and native command check and the original full/regression coverage. Print the selected names before checks begin; write a pending scope with the same names, and mark it passed only after checks complete. Keep the existing evidence names and promotion scope fields. Correct the documentation for regression's saved-document and reference checks. Qualify Bolted Flange only; synthetic tests cover the assembly and failure paths. No model or tolerance changes.

### Iteration 5 checkpoint A

Full [48140724446](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48140724446) at `3d66410dbb7ea6aaf04ef8433545f72d6a8738fd` passed 112 CI tests, 254 build tests, one variant, nine functions and 16 native edits. The CI log lists all nine configured test names before execution. Native batch 4.37 s, host pipeline 24.96 s. No model sources or verification expectations changed.

### Iteration 5 checkpoint B

Separate nominal build/save from the verification procedure within the existing snapshot module. Create a not-started scope before the build so a previous successful scope cannot survive a failed rebuild; record verification exceptions explicitly, and only mark the scope passed after the checks and observed command evidence are written. Add synthetic coverage for ordinary assemblies, shared assembly edits in full/regression, focused independent execution and baseline's no-import behavior. Preserve the existing shared native observation checks. No extra CAD operation. Run full, then regression on the same one-model scope.

Checkpoint B full [48141241491](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48141241491) at `d261276098de4b047b4dbd62c36fc971f087d866` passed 112 CI tests, 256 build tests and Bolted Flange full (nine functions, 16 edits). Native 6.69 s, host pipeline 21.51 s. Synthetic shared and ordinary assembly paths, baseline, focused, and failed verification scope cases passed. No native assembly has been built in the experiment.

## Iteration 6 — Check complete reusable qualification evidence

The existing reuse path verifies exact source/tree, upstream pin, runtime configuration, model inventory and successful trusted run provenance. Do not weaken those gates or treat EXP evidence as release evidence. Audit found that a Python model report containing only a passed status could satisfy the evidence validator. Use the actual selected-name inventory introduced in iteration 5: validate the build-plan groups against checked-out owner configuration, match scope and report selection, require one passed result with native edits for every selected name, and reject incomplete scopes. Shared assembly tests may execute in a different order because they consume the declared edit observations. Reuse the existing owner-local sidecar path resolver rather than keeping a second mapping in promotion. No execution of model test source on the host; unconfigured test discovery is trusted only as recorded by an exact successful native run. Older incomplete evidence falls back to full. Preserve the existing source/merge/run checks and publication freeze. This is a conservative completeness check, not a new reuse policy. Qualify through CI unit tests and the existing one-model native run.

### Iteration 6 checkpoint A

Full [48141674149](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48141674149) at `2e0c21388819616c764244c8968af3c75fbf1413` passed 115 CI tests, 256 build tests and Bolted Flange full (nine functions, 16 edits). Native 4.05 s, host pipeline 22.69 s. The stricter receipt validator was tested through synthetic bundle fixtures; EXP itself does not enter the production promotion path.

### Iteration 6 checkpoint B

Use the actual verification mode consistently in both scope and model-test reports. Previously a full run was labelled focused in the test report, or labelled shared-assembly-edits for the shared execution path. Record the execution method separately, and check both fields during reuse. Preserve the existing test selection, edit counts and result fields. Include measurements, baseline parameter/joint observations and reference comparisons in the existing EXP evidence artifact; the original wildcard missed these files. No extra job or publication. Run regression before restoring full.

Checkpoint B regression [48142162569](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48142162569) at `607dfd88754535cbdcfb8d279f44327e481a49d6` passed 115 CI tests, 256 build tests and exactly one Bolted Flange function with one combined edit. Native 2.20 s, host pipeline 17.91 s. Full restored for the next checkpoint. No native assembly or production promotion was run.

## Iteration 7 — Publication scope isolation (offline)

Compare the existing CBPF publication helpers with the old SCPF catalog: separate source checkout and prepared model output for main, dev, exp and test are useful; rebuilding main/dev from the parked EXP inventory would be incorrect. The old Pages assembler has optional EXP and TEST scopes, but uses moving permanent refs and only rechecks main before its whole-site push. Do not copy that workflow into EXP or enable publication. Current scope helpers had several concrete gaps: a stale local test plan could be reported as a requested review candidate, EXP counted as a temporary test source, full replacement could copy unplanned model directories, and a rolling test scope copied the baseline's unrelated run-level evidence.

Resolve branch names and output root from the existing project configuration, accept rolling test candidates only for an explicit temporary branch selection at the checked-out source SHA, and route EXP separately without rolling test output. Keep direct EXP publication disabled. Validate candidate namespace, unique active public model IDs and exact model-directory inventory before replacing a scope. Full replacement needs every active public model. Rolling test materializes the complete active inventory using only required baseline model directories and candidate models; retain the candidate's actual run-level reports, not the baseline's qualification or timing reports. Incremental permanent output similarly refreshes candidate run reports. Test all of this using temporary directories and mocks; no Git remote writes or Pages jobs. This does not yet establish cross-branch rolling publication ordering or exact multi-scope website publication; those require a production acceptance design and explicit authorization.

### Iteration 7 checkpoint B — real Git, local only

Checkpoint A full [48143052720](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48143052720), source `efe9009d3bb3433d2cf4a111c106171229a466e8`, passed 115 CI and 259 build tests; one variant, nine functions, 16 edits; native 4.79 s, host pipeline 23.87 s.

Exercise the actual publisher, including fetch, worktree, commit and non-force push, against a temporary local bare Git repository. Compare sibling tree hashes and source refs for DEV incremental, MAIN full and rolling TEST updates. Reject a moved source and inject a concurrent sibling update before the first push to verify retry preserves it. Prevent generated build branch aliasing a source or review scope; reject malformed model inventory and prepare the report directory even for a private-only candidate. These tests use synthetic files, not a second CAD model or the real repository remote. Publication remains frozen.

### Iteration 7 checkpoint C — build completion guard

Checkpoint B full [48143744076](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48143744076), source `31312f12a2e394b053ff9e1a6aa217d3cc9a3904`, passed 115 CI and 263 build tests; one variant, nine functions, 16 edits; native 5.01 s, host pipeline 27.63 s. All three local Git tests passed, including a real rejected non-fast-forward push followed by successful sibling-preserving retry. No actual repository publication.

The production workflow already requires a successful build before publication, but a direct publisher call accepted a matching plan written before native execution even without a completion report. Bind the existing host report to the exact resolved plan with a digest and invalidate old completion evidence before a new build starts. Require the exact checked-out source and a passed report matching source, pins, mode, variant count and plan digest. Missing or failed reports and changed plans must leave the local generated Git ref unchanged. This adds no CAD operation, job or separate receipt; it is not an independent release qualification. Existing historical durable scopes are not subject to the new candidate report requirement.

Checkpoint C full [48144256514](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48144256514), source `db53a6779dc8e53b8860d4fa15ee5fcb00b792a1`, passed 115 CI and 265 build tests; one variant, nine functions, 16 edits; native 6.47 s, host pipeline 23.08 s. The actual host report contains the plan digest. Local Git tests rejected missing, failed and mismatched completion reports, and the failed-retry test verified prior completion invalidation. Add direct negative tests for a changed plan with the original passed report and a local checkout different from the still-current remote source.

## Iteration 8 — Integration review and acceptance boundary

Record the result and proposed production acceptance sequence in
[CI comparison](../architecture/i004-ci-comparison.md). At `db53a677`,
relative to `fe450892`, 433 production Python lines are added and 1,110
removed (net 677 fewer). Since the end of iteration 4, 278 lines are added
and 154 removed (net 124 added for evidence and publication safety).
No model files or root pin changes in either comparison. No new module,
runner or workflow job was introduced in this work block.

Current DEV `c10de074` has independent changes, including 35 model
files since the common ancestor. The experiment is not a production
integration branch. A separate DEV-based reviewed change must reconcile
the overlapping code, preserve the current model inventory and gates,
and explicitly qualify additional native owners and publication before
activation. This requires maintainer authorization under #177 and #178.
The final EXP checkpoint remains full Bolted Flange only. Retain the
last exact CI result in issue #177 rather than creating a documentation-only
qualification cycle. No merge or publication is authorized by this review.

## Iteration 9 — Render the actual EXP site without publication

Continue the experiment on EXP only. The previous checkpoint verified local
Git publication boundaries but never ran Hugo. Use the existing Pages
module and the same Bolted Flange native output, in the existing read-only
job. Select Pages software tests as well as CI and build. The experiment
has no production Pages workflow; keep the five production workflow
assertions, skip them only when that workflow is absent, and test the
local render command instead. No extra CAD execution, model activation,
source or generated remote writes.

The Pages verifier previously rejected the intended exp namespace. Accept
the four public scopes; reject qualification-only output and internal cases.
Require EXP's exact checked-out source SHA and matching scope before staging.
Use the normal Hugo adapter and Hextra pin, with the full Git history needed
for model dates. Render below build/pages/exp and retain HTML as an artifact.
The generated links describe the intended durable exp location; remote
files are intentionally not published and their availability is not asserted.
A successful render is local website verification, not production publication.

### Iteration 9 checkpoint A

[48145829026](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48145829026), source
`cc23c9cf55df294b8d1880a226374bc4b71b3b20`, passed 115 CI and 267 build tests, 30 Pages tests (five production
workflow tests skipped on EXP), and the actual one-variant Bolted Flange full
run. Native 4.44 s, host pipeline 19.07 s. Hugo 0.169.0 rendered and verified
the EXP site in the same read-only job; Hugo reports 277 ms for generation.
The site and verification artifacts were retained. No actual durable EXP
directory exists on the generated branch; the links are checked against local
native files, not a deployed website. Hugo emits the existing home JSON
layout warning; the HTML catalog is verified.

### Iteration 9 checkpoint B — do not copy native files for Hugo

Hugo reads the plan and each model's command JSON, but the existing staging
helper copies every CAD file to a second directory. The website links the
native output instead of embedding it. Stage only the JSON files used by
the templates and verify the actual CAD artifacts in the original scope.
Keep the fixed Hugo mount path and existing renderer. Validate the complete
input list before replacing the stage, and reject external/duplicate command
paths. Record staged byte and file counts. This saves an unnecessary copy,
not native execution or verification. Test that STEP/STL/SC/PNG files remain
in the source scope and do not enter the mount.

Checkpoint B [48146750282](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48146750282),
source `476522dbc9cd41889abe7830e1f7fdfe6684e898`: 115 CI, 267 build, 31 executed Pages tests (five skipped);
full Bolted Flange native 4.32 s, host pipeline 19.36 s. Hugo staged two
JSON files, 6,923 bytes, and generated HTML in 209 ms. The native files
remained in the original build directory. No controlled full-catalog
performance claim.

## Iteration 10 — Identify the exact site inputs

The actual generated branch currently has 49 MAIN and 49 DEV model
variants; the DEV build plan points to an earlier source revision than
current DEV, and TEST contains inherited variants from different source
SHAs. The old Pages assembler reads moving source branches and emits
moving build links. A site may then link geometry that has changed since
verification. Keep the existing renderer and model pages, but link source
files to the actual checkout and link native artifacts to the generated
checkout commit when a separate clean Git checkout exists. For local EXP
output the intended build branch links are not live; display that limitation.
Record the rendered scope, source commit, generated commit (null for local
output), original plan source and SHA-256 of that plan in pages-build.json
only after successful verification. Keep each variant's existing
built_source_sha; do not claim that inherited geometry was rebuilt. A
preview may use a newer presentation checkout than the build plan, and
that difference must remain visible. Add local Git and verifier tests.
The next checkpoint will test how the publisher consumes this record.
No actual publication.

Checkpoint [48147352356](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48147352356),
source `362b6ca8e20c5a5d7beeb5d6d10741fe930b6d52`, passed 115 CI, 267 build, 33 executed Pages tests
(five skipped), one native full variant (5.18 s native, 27.92 s host).
Hugo generation 308 ms, complete local Pages check 1.46 s. Actual local
EXP HTML identifies the checked-out source and unpublished artifact links.
The pinned durable link verifier and clean generated checkout tests are
synthetic/local Git tests, not production publication.

### Iteration 10 checkpoint B — verify a complete assembled site before push

Use the render input record as the preflight of the existing Pages publisher.
Require MAIN and DEV slices and exactly the optional EXP/TEST slices present
in a separate clean generated Git checkout. Every slice must identify that
same generated commit, its own build-plan digest and the source SHA recorded
in that plan. MAIN also retains its existing current-source requirement.
This conservative rule means an ordinary newer-source preview is not a
publishable site; website-only updates need an explicit production policy
rather than silently combining moving refs. It does not change model-level
inherited build SHAs. Validate before preparing the publication worktree,
and recheck both stable source and generated build refs before push. Never
force-push. A source/generated-ref race cannot be made atomic by this
check. Require the existing production Pages workflow to supply the
generated checkout on future acceptance; do not restore the workflow
or enable publication. Prove successful replacement, idempotency, missing
or mismatched evidence, dirty input and stale/moving build ref in local
bare Git fixtures only.

Checkpoint B [48147920095](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48147920095),
source `e5823a826dd43fca5a5c0f3a231e46f287d47b23`, passed 115 CI, 267 build, 38 executed Pages tests
(five skipped), all five local-Git Pages publication tests, and Bolted
Flange full. Native 4.90 s, host pipeline 24.32 s; Hugo 181 ms,
Pages total 1.26 s. Publication tests verified a complete four-scope
synthetic site, rejection of missing/wrong evidence and dirty checkout,
and rejection when the generated ref moved before or during assembly.

## Iteration 11 — Preserve the newest rolling review across unrelated branches

The current rolling test publisher checked only its own source freshness.
Two different branches could both have current source refs, allowing a slow
older PR run to replace a newer review. Propose ordering the single rolling
scope by the originating CI workflow's run number, then run attempt, with
run ID as the identity. Record the original candidate plan digest alongside
that metadata in the published test plan (never modify the candidate's
completion evidence). A repeated identical attempt is a no-op. Reject older
or inconsistent attempts and recheck after every fetched worktree, so a
non-fast-forward retry cannot overwrite a newer published review. Legacy
test output without ordering metadata may be replaced once.

This policy is not yet a production workflow change. Future authorized
publication must pass the trusted GitHub run fields, retain the workflow
lineage, and avoid canceling newer work because an older job completes.
A rejected stale review is a publication result, not a CAD test failure.
The GitHub queue itself is not guaranteed ordered; the local tests cover
the published state, not queue delivery. Keep all actual publication frozen.
Also correct the Pages configuration validation to read only named branch
roles; the real ci.yml includes a temporary_prefixes list, which must not
be treated as a branch string.

Iteration 11 [48148525919](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148525919),
source `0e4a46526cb801f2abf18234ddc1980e84c4b9c0`, passed 115 CI, 269 build and 38 executed Pages tests
(five skipped), including both new local Git review-order tests. Full
Bolted Flange: native 5.88 s, host pipeline 28.99 s; Hugo 265 ms and
Pages total 2.26 s. No generated remote branch was modified.

## Iteration 12 — Preserve runtime evidence for reused model output

Read the actual generated plans: MAIN and DEV each have 49 public variants
from one source SHA. The legacy TEST plan has 48 variants, 45 inherited
from an earlier source SHA. The existing model pages display the latest
batch's runtime as though every inherited model had been built with it.
That is not proven. When publishing a new or inherited model row, keep
its actual Forge/SolidCraft pins as generated model evidence. Infer them
from the older plan only when its source SHA matches the row's built source;
otherwise leave the toolchain unknown, not guessed. Preserve any already
recorded model pins across later publication. Local native plans still
use one root toolchain configuration; the extra row field is generated
provenance, not a new authored dependency or second runtime. Hugo and the
Pages verifier use the actual row evidence, or show that the runtime was
not recorded. No model geometry, runtime upgrade or native test change.

Iteration 12 [48149486580](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48149486580),
source `d8f496695a58b0f61d7eca26f1444d577f1e332a`, passed 115 CI, 270 build and 38 executed Pages tests
(five production workflow tests skipped). Native full 6.24 s, host pipeline
24.16 s; Hugo 233 ms, Pages total 2.47 s. No production publication.

## Iteration 13 — Separate local Pages staging from durable checkouts

Replace the inherited prepared-build/main Hugo staging directory with
build/pages-input. The mount is independent of branch role. Reject overlap
between the source CAD scope and the stage rather than silently accepting it.
Protect source directories and the entire separate generated checkout from
Pages destination replacement. Add sentinel-based negative tests. Update the
integration review with the remaining production compatibility and policy
requirements. No workflow activation or changes to the model selection.

The first iteration 13 run [48150232818](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48150232818) failed before native execution: the updated overlap test retained an obsolete `staged` variable. Correct the test to check preservation of the original scope. No gate or production implementation is relaxed.

Iteration 13 corrected [48150414516](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48150414516), source `56287721b31840472cff0164de659d771c3a5fd1`, passed 115 CI, 270 build and 39 Pages tests (five production-only workflow tests skipped). Native full 4.94 s; host pipeline 23.88 s; Hugo 332 ms; Pages total 1.86 s. The first run failed in the updated test fixture before CAD execution; the corrected run retained both artifacts.

## Iteration 14 — Make local build output disposable

The build pipeline invalidates the previous completion report but leaves old model directories and native files in the local scope. Repeated local builds can therefore contain files not produced by the current plan; the publisher subsequently rejects an unexpected directory, or an earlier native file can remain in a candidate. CI's fresh checkout masks this behavior. Replace the selected local scope after validating the new plan, before native execution. Keep sibling scopes intact; reject paths outside build/, symlinked paths and separate Git checkouts. Local generated-artifact reuse is not a supported qualification shortcut; durable incremental reuse stays in the publisher. Add tests for repeated output, failure and path isolation. Keep Bolted Flange as the only active owner; do not activate publication or modify other branches.

Iteration 14 [48152743491](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48152743491), source `7efa23653ecac85569e2f5ba2ad5a6dab74a1881`: 115 CI, 272 build, 39 executed Pages tests (five skipped); Bolted Flange full native 4.24 s, host pipeline 24.24 s; Hugo 181 ms, Pages total 2.31 s. Repeated local scope isolation is covered by filesystem tests; this CI run uses a clean checkout.

## Iteration 15 — Direct Hugo mounts and independent renderer compatibility

The prior JSON stage is unnecessary: Hugo supports project-relative or absolute mounts filtered to specific input files. Use the existing module configuration, a temporary config directory and the actual build scope. Remove the unused duplicate model data mount and the fixed input stage; keep exact path validation, source and durable checkout protection and verify the actual CAD files in place. Model history is now a temporary rendering input, not a file written into source. Make the model source checkout independent from the renderer checkout when explicitly requested, retaining both commit IDs. This is needed to test current templates against historical durable output without rebuilding CAD or modifying the historical checkout. The default uses the same checkout; actual publication still requires matching renderer/model source until the production policy is accepted. Test local EXP first, then use an existing historical durable scope in a separate read-only qualification. No source or generated remote writes other than EXP.

First iteration 15 run [48153887070](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48153887070) stopped before CAD execution: the overlap test tried to create the already existing site directory. Correct the fixture to preserve and test that directory. No production guard is changed.

Iteration 15 corrected [48154083818](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48154083818), source `6b009a16844f4bf7316ba4f603f89e7358b4367f`: 115 CI, 272 build and 39 Pages tests (five skipped); Bolted Flange full native 6.64 s, host pipeline 22.02 s, Hugo 209 ms, Pages total 1.76 s. The actual Hugo run mounted two JSON inputs directly and did not need the former stage.

## Iteration 16 — Read-only compatibility qualification of existing durable Pages scopes

Use the actual generated Git commit `5f554ef8d68e93474c6663d71ea52815833115d1` and the model source SHAs in its MAIN, DEV and TEST plans. The plans contain 49, 49 and 48 public variants respectively. Use EXP's current renderer against these immutable historical source checkouts and assemble the three local site scopes. The one-off experiment uses only Pages software tests and Hugo; no CAD execution, model activation, dependency change, remote publication or permanent workflow is introduced. Retain the site assembly as an Actions artifact. Restore the normal single-model EXP workflow and selection after the experiment. This tests actual historical data compatibility, not authorization to publish or acceptance of a different renderer in production.

Iteration 16 [48154402054](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48154402054), source `b87c1723f723f462d513dae74a49f02a4803913d`, passed 39 Pages tests (five skipped) and rendered all 146 existing public variants (MAIN 49, DEV 49, TEST 48), with no native CAD execution. MAIN: Hugo 820 ms, total 3.48 s; DEV: 799 ms, 1.32 s; TEST: 787 ms, 1.31 s. The actual complete HTML assembly was retained (2,718,777 bytes compressed). All scopes use their exact model source and the current EXP renderer. This proves historical input compatibility, not actual publication.

## Iteration 17 — One read-only Pages assembly command

The compatibility job needed three identical source checkout/render pairs. Replace those with one command in the existing Pages package. Read the required and optional durable plans once, validate their identities and resolve their source commits before rendering. Use the existing full source repository and temporary Git worktrees instead of cloning it for every scope. Keep one explicit renderer for this compatibility experiment. The same scope reader is used by the publication preflight. Remove the now unused generated-history writer. Test ordered actual local Git worktree selection and cleanup, invalid plans, and the real three-scope assembly without any CAD execution. Publication remains frozen; the production renderer choice is still an explicit decision, not inferred from a green run.

Iteration 17 [48155166509](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48155166509), source `80b3b760daa412052f2449cc42e12b0479980a37`, passed 42 Pages tests (five skipped). The single assembly command rendered all 146 existing public variants in 6.22 s including worktrees, with no native execution. MAIN/DEV/TEST render and verification totals: 2.55/0.98/0.98 s. Actual Hugo times: 684/578/565 ms. No separate source clone per scope. The historical multi-scope website output was retained. No production publication.

## Iteration 18 — Verify replacement of actual local native output

Restore the normal EXP workflow and selection, with one temporary regression step before the full selected-model run. Iteration 14 proved scope replacement with filesystem fixtures; a second build in the same runner is needed to exercise real files written by the managed Linux container. Its default image user may create files not owned by the host. The test must run the same Bolted Flange regression and full in the same build/exp, without privileged cleanup, a different output path or relaxed verification. Retain the first run's evidence before replacing it. Remove the temporary step after qualification.

Iteration 18 first run [48155512332](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48155512332) passed the first native regression but failed on the next local cleanup with PermissionError. The Linux container wrote root-owned model directories. Run the POSIX container as the host UID/GID with a writable temporary home, without sudo, a second output scope or changed toolchain. Test the actual repeated build again.

Corrected run [48155943854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48155943854), source `eba108658e4caf1b71e6dd1281d2e2d92fb1a115`, passed native regression (1.53 s native, 18.26 s host), then full (4.30 s native, 9.79 s host) in the same scope. 115 CI, 272 build and 42 executed Pages tests (five skipped); Hugo 296 ms, Pages total 1.77 s. The second Docker pull reused the image (0.24 s versus 6.63 s initially); the host timings are not a controlled optimization comparison. The first regression evidence and final full evidence were retained. No other source or generated branches changed through this work. Windows Docker behavior was not tested; pre-existing root-owned output may need one-time owner cleanup.

## Iteration 19 — Restore the normal experiment and prepare acceptance review

Remove the temporary two-build workflow steps. Retain the single selected Bolted Flange full run. Cover optional durable EXP/TEST scope combinations in the assembler's local Git tests. Consolidate the current Pages and output documentation, record historical assembly evidence and explicitly retain the unresolved production renderer policy. No actual publication, DEV merge or model change.

Iteration 19 [48156591496](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48156591496), source `cffde88be8a3dc23e9453eebd1645c4ecf1f6164`, passed 115 CI, 272 build and 43 executed Pages tests (five skipped). Bolted Flange full 6.81 s native, 26.26 s host; Pages 2.54 s. The work-block report is in #177.

## Iteration 20 — Align assembly and proposed publication renderer identity

The existing read-only assembler has one renderer but the publisher requires each scope's historical renderer. That prevents website-only updates. Experiment on EXP with one trusted stable renderer, exact accepted generated commit and exact per-scope model source. Require the stable CAD plan's source to be an ancestor of the stable renderer, not necessarily equal. Display historical CAD provenance unchanged. The production workflow must use stable code even when a PR requests rolling review output. Test the proposal with local bare Git remotes only; do not activate any publication, change branch policy, or merge into DEV. Select Pages software tests only; no CAD execution is needed for this change.

Iteration 20 [48157761268](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48157761268), source `e77afe7efe164b61d183ece8a363b2b8304ca2d2`, passed 46 Pages tests (five production-only workflow tests skipped) in 2.53 s. No native CAD execution. New tests cover stable website-only update without generated build changes, refusal of a PR renderer even when it claims MAIN, and unrelated MAIN model source refusal.

## Iteration 21 — Real historical site through the proposed publisher

Use the previously verified immutable generated MAIN/DEV/TEST output. Test the complete assembly and publication sequence against a temporary bare Git remote, not the repository's real remote. EXP diverges from MAIN; the test creates a local-only renderer commit from the EXP tree with accepted MAIN CAD as its parent to exercise the proposed ancestry rule. This is explicitly a synthetic stable renderer fixture, not a promotion or an actual accepted MAIN revision. The source and generated input checkouts must remain unchanged, and the local remote's MAIN and build refs must not move during publication. Render all 146 existing public variants with the current renderer; check the resulting Git tree, receipts and idempotent retry. No CAD build, no changes to real branch refs except EXP, no new production job.

Iteration 21 first run [48158252264](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48158252264) passed the 46 Pages unit/local Git tests, but the integration fixture did not contain the historical TEST source commit. The local bare remote intentionally has no external source fetch. Resolve any missing immutable model source objects through the original read-only checkout before cloning the fixture. The real renderer and publication checks are unchanged.

Iteration 21 corrected [48158550876](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48158550876), source `2bf59c48e552afdf31f95110091ed6cd7a84a870`, passed 46 Pages tests (five skipped) and the real integration test. MAIN/DEV/TEST render totals 1.93/0.79/0.78 s; complete assembly 4.50 s. All 146 actual variant pages and three source/build/renderer receipts were verified in the local published Git tree, and the second publication returned the same commit. No CAD or real remote publication. The local-only synthetic stable renderer fixture is not a real source promotion.

## Iteration 22 — Reuse one assembly path for PR presentation verification

A PR may need to verify just its base scope or an exact rolling TEST candidate. Reuse the same source-worktree/renderer path rather than duplicate it in workflow shell logic. Add optional scope selection; the one-scope destination is the requested directory itself. A TEST preview must explicitly match the requested source SHA, and must fail before rendering if another rolling review has replaced it. Keep full assembly behavior unchanged. Run the existing real historical local-remote integration and add a real TEST-only preview. Log whether the renderer checkout was modified by Hugo to inform the next exact-input check. No new workflow or CAD build.

Iteration 22 [48159049207](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48159049207), source `df6a845ec62a0f91a14b4d08742f82441d5d6819`, passed 48 Pages tests (five skipped) and the real local-remote integration. All three scopes assembled in 5.79 s; exact TEST-only preview 1.10 s. No native CAD. The diagnostic found one untracked `site/.hugo_build.lock` after rendering.

## Iteration 23 — Require clean source and renderer inputs

The generated checkout is already checked, but a dirty model-source or renderer checkout could produce an HTML receipt labeled with an unrelated HEAD. Check model input and site input paths before and after rendering; also require the trusted publication checkout's policy and renderer files to remain clean. Disable Hugo's persistent build lock file for these sequential one-shot renders, as measured in iteration 22. Test tracked and untracked modifications and moved revisions with real Git, refusal of dirty publication, and actual historical assembly plus TEST preview with a clean renderer checkout. No tolerance, model or runtime change.

Iteration 23 first run [48159447868](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48159447868) passed 50 Pages software tests (five skipped). Actual Hugo rendering stopped before creating the receipt: it generated an untracked `site/go.sum`. Do not ignore this file or relax the clean-source guard. Resolve the already pinned Hextra module with the actual Hugo executable, retain its generated checksums in source, and rerun the real integration. The next temporary run obtains that lock evidence only; it performs no CAD or publication.

Iteration 23 checksum discovery [48159836652](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48159836652), source `1ba31dbf29fb2c0de2313c4d512b4111b9c0f2c3`, succeeded. The actual Hugo module graph resolves Hextra v0.13.0 and produced the two Go checksums now recorded in `site/go.sum`. No dependency version change. Re-run the clean historical publication and preview test with this lockfile.

## Iteration 24 — Replay actual current DEV inventory and selection without native CAD

Use immutable independent DEV `9856b5a3c880cb039850f149281fb6d3caf9dbe1` (CBPF S128) as input to the EXP CI/build parser. Compare discovered owners, public/internal variants and explicit verification groups with the authored YAML. Resolve a plan for the complete inventory only to test configuration compatibility, not to execute or qualify parked models. Replay the actual matching temporary bracket selection, permanent activation, a real docs-only Git diff from `d6cece0d`, and hypothetical website/shared-build impacts. Retain the source checkout unchanged. This exposes integration incompatibilities while preserving EXP's single active owner and avoiding native catalog builds. The actual DEV workflow and release gates remain unmodified. Run the existing real Pages integration too, to finish iteration 23.

Iteration 23/24 [48160157615](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48160157615), source `1843ceda7766f69e367c9d5bbdd964d7b4847950`, passed 115 CI, 272 build and 50 Pages tests (five production-only workflow tests skipped). Real three-scope Pages assembly and local publication passed (4.66 s); exact TEST preview 1.00 s; renderer checkout remained clean after Hugo. All three DEV replay tests passed: independent DEV S128, 33 owners, one active; 52 planned variants (49 public, three internal); actual parked bracket selected explicitly for its work branch; docs-only diff selects no work; website-only selects Pages; shared build changes select active owners. No native CAD in this run. Neither DEV nor the historical generated checkout was changed.

## Iteration 25 — Native single-model rolling TEST review against the real baseline

The previous rolling publication tests used synthetic model files. Exercise the actual CI selection, native runner, generated publisher and Pages preview with the existing durable DEV output. Create a disposable local source fixture based on EXP; restore only the historical public-owner activation flags in that fixture (not EXP or DEV). Its explicit temporary-branch build.yml selects Bolted Flange full and requests TEST output. Build exactly one native variant, overlay it on the 49 public DEV variants, and publish only to a disposable local bare Git remote. Check all 48 inherited model directory tree hashes and the MAIN/DEV scope hashes, exact candidate provenance, idempotency, and the 49 generated TEST pages. Retain the native candidate evidence and merged plan as an Actions artifact. No actual repository publication or model activation, no full catalog native run. The fixture is synthetic production-shaped configuration, not actual DEV acceptance.

Iteration 25 [48160922931](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48160922931), source `65bc393ef57fe3319459a494af369941d734d045`, passed all 115 CI, 272 build and 50 Pages software tests (five skipped), the DEV plan replay, the real three-scope Pages local publication, and the native rolling review integration. The disposable fixture built only Bolted Flange full (4.31 s native, 21.64 s host); its TEST output contains all 49 public variants, 48 inherited directory trees byte-identical to durable DEV. MAIN and DEV scope tree hashes did not change. The exact TEST website preview verified 49 pages in 2.03 s including worktree handling (1.42 s Pages build). An identical review retry did not change the local build commit. The real repository's generated refs were not written. Retained [review evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48160922931/artifacts/16214904920) (18,897 bytes). The native fixture used S121, not the independent DEV S128 pin.

## Iteration 26 — Finish durable source identity and publication freshness checks

Require every durable permanent plan to name its actual permanent source ref; TEST requires a non-permanent source ref, in addition to the existing exact SHA and namespace. Check the stable renderer ref moving during local publication, not just the generated ref. Re-run the historical real Pages integration; no native review repetition is necessary for this Pages-only change. Record the concrete production transfer and workflow contract without enabling production workflows or changing DEV.

Iteration 26 [48161622519](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48161622519), source `b3d0f3815f46c7d51c3a6fc95f214612d8669e6a`, passed 52 Pages software tests (five skipped) and the historical integration. Three-scope assembly 6.76 s; exact TEST preview 1.23 s; clean renderer. Both stable-ref and generated-ref movement tests refuse stale publication.

## Iteration 27 — Define the public scope inventory from the committed Git tree

A complete site must not silently omit a committed optional scope when a local checkout deletes it or sparse-checkout excludes it. Read the actual generated HEAD tree to determine required and optional scopes, not just visible directories. Refuse missing materialization or an uncommitted scope before rendering or publishing. Add local Git deletion/sparse tests and a publication refusal test. Re-run the actual historical three-scope integration, without native CAD. This closes a scope completeness hole; it does not change public scope names or activate publication.

Iteration 27 [48161966151](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48161966151), source `43f98c0536c9a2d7675a00a7c4b7ccb5d0f3cce8`, passed 54 Pages software tests (five skipped) and the historical integration. Three-scope assembly 5.30 s; exact TEST preview 1.23 s; clean renderer. Both a physically deleted optional scope and a clean sparse-omitted scope are rejected, and the previous site remains unchanged.

## Iteration 28 — Restore the normal isolated qualification checkpoint

Remove all temporary historical checkout and local publication steps from the EXP workflow. Restore root build.yml to CI/build/Pages software tests and exactly one full native Bolted Flange. Retain the opt-in integration tests and their pinned reproduction instructions, current architecture comparison and production transfer map. No new native CAD model, root runtime pin change, production workflow activation or actual publication. Record the final qualified SHA, CI evidence and elapsed work-block report on #177 rather than retriggering CI solely to add historical results.

## Iteration 29 — Retain actual cylindrical observations and acceptance limits

Follow the generic evidence gap reported in #177 from the Bolted Flange review
(#189). Keep the existing shared verifier and existing test functions. Each
successful wall check must retain the actual face radius, transverse centre,
axis, area and centroid for every matching face, with the independent expected
wall and applicable tolerances. The wall-level radius and centre are area-weighted
observations, not copies of the expected values. Retain the requested bore rays
and their actual hits without issuing additional SolidCraft commands. Keep the
existing acceptance checks, including the area and axial centroid limits,
unchanged. Add a software test using deliberately different in-tolerance values
and split faces, and extend the bore batch tests to verify the retained results.
Include the selected model's solidcraft.json command record in the existing
compact EXP verification artifact; retain no additional native CAD files.

Acceptance: the existing CI/build/Pages software suites and exactly one full
Bolted Flange build pass; existing nine model test functions and 16 edits remain.
No change to geometry, reference, tolerances, toolchain, activation or publication.
Structured cross-model requirement IDs remain a separate design question; do not
invent a second specification or reporting framework.

Iteration 29 [48245104405](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245104405), source `2f92044358c787a14bc23fc3712f2a8bb6565a23`, passed 115 CI, 273 build and 54 executed Pages tests (five production-only tests skipped), one full Bolted Flange (nine test functions, 16 edits). Native batch 5.05 s; host pipeline 27.55 s. Verification artifact 16256605180 (46,508 bytes) uploaded successfully. Its ZIP contents have not been independently inspected in this work block.

## Iteration 30 — Overlap independent runtime preparation

The iteration 29 host report shows wheel creation 6.65 s, image pull 8.02 s,
container execution 12.87 s. The first two operations have independent inputs:
the immutable CBPF commit and the configured Docker image. Run image pull in
parallel with wheel creation, then start the single native container only when
both succeed. Retain the same pins, fresh wheel directory, explicit image pull,
and all native/model checks. Do not add a cache, workflow job or configuration
key. Report the preparation wall time separately from the overlapping phase
totals. Test overlap using an event rather than a timing threshold; ensure
failed wheel or image preparation prevents container execution and leaves a
failed host report. Compare the next actual one-model CI measurement with the
previous run, without claiming a controlled benchmark.

## Iteration 31 — Keep failure and edit evidence tied to the correct state

The existing snapshot runner marks verification failures but leaves earlier
session, import, build and save failures as not_started. Use one exception
boundary covering the entire attempt and retain the failing stage. Keep the
initial scope record and the available session trace; never mark an incomplete
attempt as qualified. In saved-parameter tests, clear per-edit report fields
before starting the next edit, so optional face evidence from a previous edit
cannot be attributed to an unmeasured state. Preserve the existing completed
edit list and top-level last-edit fields, add the requested change values and
explicit failure status. These changes do not alter any geometry assertion or
CAD command. Test each early failure and two distinct edit contracts with and
without a failure in the second edit. No new report framework or model changes.

Iteration 30 [48246154663](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246154663) passed 115 CI, 274 build and 54 executed Pages tests; full Bolted Flange nine functions/16 edits. Host pipeline 17.34 s; preparation wall time 8.13 s (wheel 7.95 s, pull 8.13 s), native batch 6.46 s. The overlapping operations occupy approximately 7.95 fewer seconds than their measured sum; the total host comparison is not a controlled benchmark.

Iteration 31 [48246443606](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246443606) passed 115 CI, 277 build and 54 executed Pages tests; nine functions/16 edits. Host pipeline 16.94 s; preparation wall time 7.51 s (wheel 7.45 s, pull 7.51 s), native batch 6.60 s. Early-failure and stale-evidence regression tests passed.

## Iteration 32 — Record the runtime actually launched and expose timing in CI

Keep the configured Docker tag and exact CBPF pin unchanged. Resolve the
local image ID and repository digests after the pull; use the full immutable
local ID for docker run so a subsequent retag cannot change the image launched.
Record that identity separately from the configured runtime in the existing
host report. This does not pin the remote tag for future builds or make the
pull/inspect pair atomic. Fail before launch if inspection is invalid. No
cache or additional runtime configuration. Reuse the existing performance
summary module in the EXP workflow; show measured runtime identity and clarify
that preparation phase and its child times overlap. Test a malformed image
inspection and a mutable image reference, and retain exact-version checks in
the container. Qualify only the single Bolted Flange, with publication disabled.

## Iteration 33 — One completion check for publication and qualification reuse

The existing candidate publisher checks the host completion report against the
exact final build plan; full qualification reuse currently only checks the
plan and per-model evidence, and can accept a missing or unrelated completion
report. Move the existing completion check to the build plan module and use it
at both boundaries. Preserve the independent full qualification checks; the
host report alone is not model qualification. A missing, failed or mismatched
report must reject reuse so the existing production fallback can run full.
Older reports without the exact plan digest remain historical evidence but do
not satisfy the proposed reuse contract. No production workflow is changed.
Test the actual staging and reuse roundtrip, missing/failed report, wrong
source, runtime, variant count and changed plan, plus existing publisher tests.

Iteration 32 [48246876110](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246876110) passed 116 CI, 280 build and 54 executed Pages tests. Full native batch 5.85 s, host pipeline 23.12 s on an Intel Xeon runner; preparation 10.37 s with wheel 8.90 s, pull 10.32 s and inspection 0.042 s. The actual resolved image ID and repo digest were retained in the host evidence and displayed in the job summary. The differing runner prevents attributing the total time difference to the new inspection.

Iteration 33 [48247262486](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247262486) passed 117 CI, 280 build and 54 executed Pages tests. Full native batch 7.04 s, host pipeline 17.78 s, preparation 7.90 s (wheel 7.78 s, pull 7.85 s, inspect 0.049 s). Exact completion guard and existing reuse roundtrip tests passed. No production publication.

## Iteration 34 — Inspect real EXP evidence and replay current DEV planning

Use the existing normal one-model full EXP build; inspect its actual JSON
reports without extra CAD queries or another model build. Check the observed
cylinder face records, area-weighted aggregates, limits, clear rays, nominal
command counts and complete nine-function/16-edit inventory. Stage an
experimental receipt in a temporary directory using the existing full-bundle
validator; reject a modified plan digest. This is a fixture, not a release
receipt. No new maintained model assertions or separate evidence schema.
Replay independent DEV S128 at `2ddee79b05091d2bb91461cc24d6fbbff0084794`:
its three newly reviewed basic owners remain parked; the explicit work-branch
selection is now Vent Plate. The real diff since the earlier replay must select
no automatic permanent-lane CAD work while the explicit parked selection remains
valid. Keep historical fixture support. The additional read-only checkout
and integration test step are temporary; remove them after successful evidence
and retain reproduction instructions. No additional native CAD build or writes
to the independent DEV branch or generated refs.

Iteration 34 first run [48247696031](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247696031): all software suites and the one native model passed, and the actual EXP evidence/bundle test passed. DEV replay failed on the expected module selection: changed parked-owner `ci.yml` files are explicitly watched by Pages. Correct the fixture to require Pages tests but no CAD, preserving selection policy. Native batch 4.38 s; host pipeline 14.93 s. No production changes.

Corrected iteration 34 [48248050755](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48248050755) passed 117 CI, 280 build, 54 executed Pages tests, actual EXP evidence/bundle inspection and all three DEV replay checks. Current fixture: 33 owners, 52 variants (49 public, three internal), one active owner; explicit parked Vent Plate selection works. Parked-owner metadata changes select Pages tests but no CAD, site-only changes select Pages, and shared build changes select active models. Native batch 6.88 s; host pipeline 17.85 s. Local EXP site and verification artifacts retained.

## Iteration 35 — Repeat real rolling review after runtime and completion changes

Use the existing disposable local Git integration with the historical generated commit. Run the normal software suites without a regular EXP native build, then build exactly one Bolted Flange in the local TEST fixture. Check the actual launched image ID and reject a corrupted host completion digest before allowing any local generated-ref update. Restore the original report, publish to the disposable remote, retain 48 unchanged model trees, verify all 49 TEST pages and unchanged MAIN/DEV tree identities, and retain the compact integration evidence. No writes to real generated or source branches other than EXP. Temporarily select software tests only and add the integration checkout/steps; restore the ordinary full EXP configuration afterwards.

Iteration 35 [48248362687](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48248362687) passed. The one-model local rolling review rejected an altered completion report without updating the local build ref, then published the restored candidate idempotently; the 48 inherited model trees and MAIN/DEV tree identities were unchanged, and 49 TEST model pages were verified. No actual publication. Compact integration evidence retained by the run.

## Iteration 36 — Replay explicit DEV test discovery and exercise regression mode

Independent DEV advanced to `f41929111bd62beff149a3921c74a78173b0cb40`, S128, with Sample Plate and Plastic Enclosure changes in addition to the prior fixture. Do not copy model changes into EXP. Load actual owner-local expectation and Python test files for every configured explicit model/regression group using the existing discovery function, without executing test bodies or CAD. Assert exact configured function order in both modes. Resolve the real impacted selection and the explicit Plastic Enclosure selection against that pinned source. Run the normal software suites and exactly one native Bolted Flange in regression mode, followed by local Pages generation. Restore full mode and remove temporary replay checkout after acceptance.

Iteration 36 [48248660520](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48248660520) passed 117 CI, 280 build, 54 executed Pages tests and all four real DEV replay checks. Eight explicit test groups loaded successfully: Bolted Flange, Bracket, CSG Cube, Plastic Enclosure, Plate, Sample Plate, Vent Plate and Wall Hook. The DEV catalog still has 33 owners, 52 variants (49 public, three internal), only Bolted Flange active. The actual Plastic Enclosure temporary selection resolves without activation. Changes to parked metadata select Pages, not CAD. Native EXP regression executed only `test_combined_parameters`, native batch 1.71 s, host pipeline 16.38 s. This is native EXP S121 evidence, not DEV S128 model qualification.

## Iteration 37 — Report host failure stages and restore ordinary EXP

Keep the original host elapsed-time definition. Measure final drawing attachment and final plan writing in one existing profile phase, and record the failing host stage and exception type when runtime preparation, native execution or finalization fails. A failed stage must not produce successful completion evidence; the existing shared completion guard remains unchanged. Show the failure stage in the existing summary. Test native and finalization exceptions and retain the runtime identity when already resolved. Remove all temporary integration workflow steps and restore full Bolted Flange selection for the ordinary EXP CI run. The historical integration tests remain opt-in.

Iteration 37 [48248999977](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48248999977) passed 117 CI, 281 build, 54 executed Pages tests, full Bolted Flange (9 functions/16 edits), actual SolidCraft batch 4.93 s, host pipeline 19.71 s. Runtime preparation 9.31 s, finalization 0.00045 s. Ordinary full EXP selection restored. Work-block report: issue #177, comment 7543289473.

## Iteration 38 — Rehearse the build and CI transfer on real DEV S128

Stay exclusively on EXP. Use DEV `80e12538171c9c90ad7b3f987cef6bb63ef186f4` as a read-only input. In a disposable local clone, transfer only the reviewed build/CI module changes from EXP relative to the original common ancestor `fb2324e27af00de5ee7b84dfe3324ea4589514b3`. Retain DEV model files, root toolchain and activation, documentation and frozen production workflow tests. Do not copy the EXP workflow or build.yml. Update only the two CI adapter import paths in the disposable workflow where the shared configuration now requires the build module. Run the existing build and CI software suites in that clone, including production workflow tests; execute the actual adapter commands. Build exactly one full Bolted Flange with DEV's S128 pin, not the EXP S121 pin. Check the actual final plan and full temporary qualification bundle. Retain the transfer inventory and results; no actual DEV branch, PR, publication, or release receipt. Temporarily select software tests on EXP itself to avoid a second CAD build. Pages transfer remains a separate checkpoint. Any overlap is reviewed against DEV's existing explicit model test-group changes; the rehearsal is not permission to replace production files wholesale.

Iteration 38 [48250034529](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250034529) passed. 47 reviewed module files transferred to disposable DEV S128 commit `c47e6909bce764f8fdbeb56a09b207a75ec9943a`; DEV model tree, ci.yml, build.yml, docs, site, Pages workflow and production CI tests unchanged. Two CI adapter import paths adjusted only in the local fixture. 119 production CI tests and 281 build tests passed, including frozen production workflow checks. Actual S128 Bolted Flange full 9 functions/16 edits; SolidCraft batch 4.40 s; host pipeline 15.66 s. Full temporary qualification bundle validated. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250034529/artifacts/16257528297). No release, no actual DEV branch changes.

## Iteration 39 — Rehearse simplified production Pages workflow

The existing frozen DEV workflow checks out MAIN, DEV and optional TEST renderers and builds each independently. Prepare one reviewed replacement under docs/dhf/architecture/i004-pages-workflow.yml, not an active workflow. Keep both production jobs frozen. The proposed dispatch is restricted to exact MAIN; one source renderer and one generated checkout feed the existing assembly and publisher commands. Read-only PR verification uses the exact PR renderer and matching historical durable scope, with output below build/. Rolling TEST remains deferred to stable assembly after accepted CI publication, preserving the existing ordering boundary; do not activate that publication or claim PR verification before its actual candidate exists. Update the existing five production Pages tests to check the replacement, not skip them in a disposable DEV fixture. Overlay only Pages/site and previously reviewed route-module changes, preserve model files and pins, run actual CLI assembly on the three historical generated scopes and actual DEV-scope preview. No CAD build or writes to repository publication branches. The proposal file is review input, not a second production workflow; remove it after authorized adoption.

Iteration 39 first run [48250669783](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250669783) passed the ordinary software suites and all 59 Pages tests in the disposable DEV fixture, including the five previously skipped production workflow tests. Actual assembly then failed because the local DEV clone did not contain historical rolling source `76b61b49c9307e8a74d539db6df419730c4ba3ef`. Its local origin cannot serve an unreachable object. The fixture must fetch any missing exact historical commits directly into its disposable clone from the original read-only remote before assembly, as in the earlier historical publication test. No production code, verification gate or generated reference is changed for this correction.

Corrected iteration 39 [48251014155](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251014155) passed. 59 Pages tests discovered in the DEV fixture; all five production-only checks executed, and the EXP-only check skipped. Real three-scope assembly 6.40 s (146 model pages), DEV preview 1.20 s (49 model pages). Exact renderer, generated and model source SHAs verified. No CAD or publication. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251014155/artifacts/16257629926).

## Iteration 40 — Separate TEST publisher and candidate checkouts

Prototype the reviewed trust boundary in the existing publisher only. TEST publication requires a separate exact stable checkout, uses its origin and Git worktrees for all writes, and compares candidate routing with stable configuration. Candidate source and stable publisher inputs must remain clean; recheck stable and candidate refs before each publication attempt. Reject symlinks, nested Git metadata and special files in copied artifact trees. No candidate Python is needed by the publisher; a future trusted workflow must invoke it from the stable checkout, not the PR checkout. This does not establish that an untrusted PR actually ran valid CAD checks or that a PR-authored write-enabled workflow is trusted; the authorization and event boundary remain undecided, and actual publication stays frozen. Preserve the existing one-model local rolling integration and full sibling-tree checks. No new module or configuration schema.

Iteration 40 [48251568856](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251568856) passed. 117 CI, 284 build and 54 executed Pages tests. Real local rolling review: one full model, 48 inherited variants unchanged, 49 TEST pages, sibling MAIN/DEV trees unchanged; SolidCraft batch 5.74 s, host pipeline 22.69 s. New stable publisher separation, routing, stale stable ref and unsafe artifact tests passed. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251568856/artifacts/16259215812).

## Iteration 41 — Rehearse the combined frozen production transfer

Prepare the frozen CI workflow proposal beside the Pages proposal in docs/dhf/architecture. Preserve exact PR gate, independent DEV qualification, permanent promotion freeze and publication freeze. Fix the two adapter import paths, name rolling artifacts by run and attempt, use separate stable publisher and candidate checkouts, pass the trusted workflow run identity, dispatch Pages on MAIN, and do not cancel a running publisher for an older queued candidate. The job remains disabled: the write-enabled event/author trust policy is not resolved by these checkout changes. Use pinned current DEV `765dea70ef0e53df4c77facd7d922fa33090ca0a` (newer model work preserved) as the disposable base. Apply reviewed build, CI, Pages and site changes, retain the original DEV production CI tests, leave models, ci.yml, build.yml and docs identical. Run the actual production qualification CLI for the one active S128 Bolted Flange; validate its real independent bundle; assemble the actual three historical generated scopes. No additional CAD owner, no release, no actual publication or source branch integration. The proposed YAML files are review material only, not active workflows.


Iteration 41 [48252225467](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48252225467) passed. Disposable fixture `ffdf8c566c91810a64ed31525a07d8f831b987a6` transferred 65 module/site files. Production suites: 9 branch cleanup, 284 build, 119 CI, 18 merge policy, 58 Pages passed (59 discovered, one EXP-only skip): 488 executed tests. Actual full qualification CLI, S128 Bolted Flange nine test functions / 16 parameter edits, independent receipt/bundle validation passed. SolidCraft 5.50 s, host pipeline 21.29 s. Three-scope assembly 146 pages in 5.32 s. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48252225467/artifacts/16259626782). No production writes.

## Iteration 42 — Verify stable publisher CLI and restore ordinary EXP

Exercise the proposed command from the actual stable package in a local bare Git fixture with a candidate package that fails if imported. Verify exact source refs and sibling trees after publication. Reject candidate ci.yml symlink before reading it. Document the combined rehearsal and remaining explicit trust/activation decisions. Remove temporary combined-rehearsal steps from active EXP CI and restore full single-model EXP selection at its unchanged S121 pin. No real publication, DEV merge or extra model activation.


Iteration 42 [48253028653](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253028653) passed. 117 CI, 286 build and 54 executed Pages tests; full Bolted Flange S121, nine test functions / 16 parameter edits. SolidCraft 5.16 s, host pipeline 19.25 s. Stable CLI isolation and pre-read symlink rejection passed.

## Iteration 43 — Explicit stable TEST publication request (proposal)

Replace the frozen PR-controlled write job in the proposed workflow with a frozen MAIN-only manual mode. Use the existing GitHub metadata reader to verify the exact open same-repository DEV PR, current successful CI run attempt and exact artifact ID. Read the candidate's committed build.yml with the stable module; reject a missing explicit TEST request, preexisting or linked output directory, or wrong source. Download to a separate directory first, then stage the verified source-bound artifact. Preserve the current review ordering by using the original PR run identity, not the manual dispatch identity. Exclude TEST dispatches from ordinary builds and incremental DEV baseline history. Reject a rolling TEST that removes existing DEV public variants; deliberate model removal belongs to accepted DEV publication first. These are conservative proposed rules, not an authorized production policy. The job remains disabled, and approval of the repository's maintainer authorization mechanism is still required. Test positive and negative metadata paths, the staging boundary and reduced inventory; no CAD needed for this change in the ordinary EXP job. Rehearse the combined proposal on a disposable current DEV checkout separately.

Iteration 43 software qualification [48254440421](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48254440421) passed (119 CI, 287 build, 54 executed Pages tests). No model build was requested. Actual public API responses confirm the selected run, workflow ID, artifact metadata and attempt-specific CI jobs expose the fields used by the proposal. This does not constitute a live authorized publication test.

## Iteration 44 — Rehearse stable command boundaries with real output

Review the proposed stable staging command against the actual relative paths used in the workflow; normalize the lexical path before checking for links. The first unit test used absolute paths and did not expose this mismatch. Require one successful CI job and the three successful build/output steps in the selected attempt; a successful overall run with the CAD job skipped is insufficient. Verify exact API field shapes against read-only GitHub responses. Run the existing actual rolling review with one model, a fresh candidate checkout, a separate local artifact directory, stable staging and publication CLIs, and the stable Pages renderer. Retain the corrupted completion rejection, idempotency, exact source and sibling-tree checks. Consolidate the DEV-only preview rehearsal into the combined transfer test and remove the now redundant historical Pages-only transfer test; its original evidence and commit remain available. No actual repository write except EXP.

Iteration 44 [48254994822](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48254994822) passed (119 CI, 287 build, 54 executed Pages tests). One actual S121 Bolted Flange review was built, staged in a fresh candidate checkout through the separate stable CLI, and published only to a disposable local remote. Corrupt completion rejected without a ref update; exact retry was a no-op; 48 inherited trees unchanged, MAIN/DEV trees unchanged; 49 TEST pages rendered using the stable checkout. SolidCraft 5.04 s, host pipeline 22.06 s. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48254994822/artifacts/16260910907).

## Iteration 45 — Match the requested PR and exact committed build plan

GitHub sometimes returns an empty pull_requests array for a successful PR run. Include the PR number in the attempt-specific artifact name to bind the artifact to the explicitly selected PR as well as its source SHA. Before moving a downloaded candidate, reuse the existing model inventory, downstream expansion and build plan resolver with its committed configuration; reconstruct only the drawing records using the existing drawing artifact reader. The observed final plan must equal the reconstructed plan. Check regular artifact and model trees and clean model inputs first; do not import candidate CAD Python. This prevents accidentally publishing a different model selection, verification level, pin or output path from the one requested. It still cannot establish the truth of arbitrary PR-produced measurements and does not authorize actual writes. Unit-test the real Git fixture and rerun the one-model rolling review; no full catalog build.

Iteration 45 [48255792053](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48255792053) passed (119 CI, 287 build, 54 executed Pages tests). The real Git staging test rejected the missing or uncommitted request, altered plan mode, model inventory, CBPF pin and output path; no candidate model code was executed. The actual one-model rolling review passed the reconstructed-plan check, preserved 48 inherited trees and MAIN/DEV scopes, and rendered 49 TEST pages. CAD build and verification 5.89 s, total build pipeline 26.30 s. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48255792053/artifacts/16260449475).

## Iteration 46 — Reconcile DEV terminology and rehearse the revised transfer

Retain current DEV's timing and Verification Specification guidance in EXP AGENTS.md. Make CI summaries distinguish CAD build and verification time, total build pipeline time, and CI job time; identify SolidCraft process starts and RPCs. Preserve machine-readable JSON fields and historical logs. Clarify the proposed MAIN-only TEST request and the unresolved author authorization decision. Rehearse the combined revised production workflows and 67 reviewed module/site files on disposable current DEV cf7fd7694074147c6ec4749c6289e6832bd66332, retain its root configuration, model tree, docs and production CI tests. Run one actual S128 full qualification, validate the independent bundle, render the 146 historical pages and the DEV-only preview. No actual publication. Remove temporary workflow steps after the result and restore the ordinary full single-model EXP checkpoint.

Iteration 46 [48256369606](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48256369606) passed. Disposable DEV transfer: 67 files; 493 production tests passed (9 branch cleanup, 287 build, 121 CI, 18 merge policy, 58 Pages; one EXP-only Pages test skipped). Actual S128 Bolted Flange full qualification and independent bundle validated, fixture c7fed0be126b992b7be110dd74eba2b170e83762. CAD build and verification 4.31 s, total build pipeline 15.35 s, 146 historical pages assembled in 4.45 s and DEV preview in 1.01 s. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48256369606/artifacts/16261211574). The transfer remained disposable; no actual DEV or publication update.

## Iteration 47 — Verify downloaded model outputs before staging

The exact plan and completion digest do not guarantee that every exported file survived artifact transport. Check nonempty command, model, preview and planned optional snapshot/export files from the independently resolved plan before moving a downloaded candidate. Drawing files already use the drawing artifact validation. Test absent and empty outputs and remove one actual STEP export from the real rolling-review fixture; require rejection without staging or ref changes, then restore and publish only to the disposable remote. This is a completeness check, not a proof of arbitrary candidate measurements or of content integrity beyond the existing checks.

Iteration 47 [48257108469](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257108469) passed (119 CI, 287 build, 54 executed Pages tests). Missing and empty outputs rejected before staging; the actual missing STEP export was rejected without moving the disposable build ref, then the restored artifact completed the rolling review. 48 inherited trees and MAIN/DEV scopes unchanged; 49 TEST pages rendered. CAD build and verification 5.07 s, total build pipeline 22.31 s. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257108469/artifacts/16260949648).

## Iteration 48 — Restore the ordinary EXP checkpoint

Remove the temporary rolling rehearsal steps, retain the integration tests for explicit use, and restore the ordinary full single-model EXP selection. Keep the two proposed production workflows frozen. End this experiment work block at an ordinary EXP qualification; actual production integration requires the explicit reviewed DEV-based configuration and authorization decision in #177. Full S128 catalog acceptance and live TEST publication remain unproven.

Iteration 48 [48257457835](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257457835) passed: 460 software tests, full S121 Bolted Flange and local website verification. CAD build and verification 4.99 s, total build pipeline 19.22 s. Normal read-only EXP workflow and original build.yml restored.

## Iteration 49 — Review the exact transfer boundary

The proposed TEST artifact upload and Pages preview route must agree with the same-repository DEV PR eligibility rule. A PR to MAIN must not skip Pages verification in anticipation of a review that cannot be published. Remove the unused PR job outputs left over from the previous automatic write job. Inspect the ten files changed on both DEV and EXP; record the exact reviewed blob pairs in the disposable transfer test. Fail if that overlap changes or if the resulting tree differs outside the reviewed module/site paths and two workflow proposals. Check all declared model test groups against the current DEV inventory, and the actual complete Bolted Flange group against the build plan and test report. Rehearse the combined final proposal at DEV cf7fd7694074147c6ec4749c6289e6832bd66332 with one S128 model, not the complete catalog. No production authorization or source integration.

Iteration 49 [48259053266](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259053266) passed. 460 ordinary EXP software tests and 493 production software tests on the disposable DEV fixture; exact 67 module/site file transfer and ten reviewed overlapping blobs checked; all declared model groups preserved; full S128 Bolted Flange evidence and receipt validated; 146 historical pages and DEV preview rendered. CAD build and verification 6.19 s, total build pipeline 17.95 s, Pages assembly 6.22 s. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259053266/artifacts/16262656725). No publication.

## Iteration 50 — Paired build comparison

Previous performance observations used different runners. Compare the current DEV build implementation with the reviewed replacement build source on the same runner and identical S128 project/model tree. Warm the configured Docker image once outside the samples, retain its ID before/after each run, execute two paired ordinary full single-model builds in DEV/EXP/EXP/DEV order with fresh output directories. Both still acquire the wheel and pull the image; no new cache policy. Check exact model and pin, all nine independently specified tests and 16 edits, nonempty CAD exports, and successful reports. Retain the raw plans and timings. Report total build pipeline, CAD build and verification, preparation and full CLI time separately. No performance threshold; two samples per implementation are indicative, not a catalog-wide or cold-cache benchmark. This uses the existing experimental integration test, not a new workflow or production gate.

Iteration 50 first run [48259837271](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259837271) reached three successful full builds (DEV once, replacement twice), each with nine tests and 16 edits. Before the final DEV sample the benchmark's Python cleanup failed on the old container's root-owned Bolted Flange output; temporary-directory cleanup also failed. The new implementation had already completed its second build. [Partial evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259837271/artifacts/16262985823). No paired conclusion from this incomplete run.

## Iteration 51 — Correct the benchmark cleanup, retain ownership evidence

Measure ownership of the disposable build output before any cleanup. Only when foreign-owned entries exist, use the same local Docker image with no network and an explicit bind mount of that output directory alone to restore the invoking user's ownership. Exclude this test-only normalization from the measured build interval. Require the replacement build to produce host-owned output without normalization. Do not patch the DEV implementation being measured or touch the source tree. Repeat the two paired samples; retain both successful measurements and the failed first attempt.

Iteration 51 [48260381691](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48260381691) passed all four ordinary full builds (S128, same runner/image, nine test functions and 16 edits per build). Both old DEV runs produced 17 foreign-owned output entries; both replacement runs produced zero. The normalization was outside all timings. DEV pipeline 16.09/12.50 s; replacement 12.51/12.70 s. Median total build pipeline 14.30/12.61 s, CAD build and verification 6.26/6.45 s, preparation 6.35/5.63 s, full CLI 14.51/12.77 s. The first DEV sample was slower; with only two samples each, wheel preparation and network variation prevent attributing the 11.8% observed median reduction solely to the implementation. No faster CAD calculation or catalog-wide speedup established. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48260381691/artifacts/16263180983).

## Iteration 52 — Reconcile current DEV model-contract work

While the paired measurement ran, DEV independently accepted Change 0038 (#229/#230), reusing expected YAML in ten basic-model Python verification files. DEV advanced from cf7fd769 to 41d850f0a32b5fb0a3006fbd186673ed7c092c8e; no reviewed infrastructure paths changed. Keep the benchmark's old source fixed for reproducibility. Rehearse the same 67-file production transfer on the newer exact DEV, retain all new model and documentation blobs, and qualify its active S128 Bolted Flange with the same nine declared tests. Do not copy model verification changes into EXP or activate the parked models. Reuse the existing combined test and select it explicitly so the paired measurement is not repeated.

Iteration 52 [48260960068](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48260960068) passed: 493 production software tests, 67 reviewed module/site files plus the two frozen workflow proposals, ten overlapping blob pairs and exact protected tree IDs. The actual S128 Bolted Flange full qualification and independent bundle validated with the current DEV expected-YAML test contract; fixture 03597ff67343a9d0ea9f62d1a79eea3128bf680b. CAD build and verification 6.48 s, total build pipeline 17.60 s, 146 historical pages 7.19 s, DEV preview 1.88 s. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48260960068/artifacts/16262926998). No other parked owner built; no publication.

## Iteration 53 — Restore the normal experiment and prepare handover

Remove the temporary transfer workflow steps and restore full one-model EXP selection. Clarify the experiment-only branch guidance, replace stale duplicated DEV planning with a link to the current DEV plan, and document distinct opt-in transfer/benchmark commands with their exact fixture revisions. Use plain engineering timing and model terminology in the CI manual. Keep the proposed production workflows frozen, and record the next authorization and inventory restoration steps. End with the ordinary EXP full qualification, not a production merge. No model or root pin changes.

Iteration 53 [48261457427](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261457427) passed: 460 software tests, full S121 Bolted Flange and local website. CAD build and verification 5.56 s, total build pipeline 21.23 s. Ordinary EXP checkpoint restored.

## Iteration 54 — Current catalog verification-input replay

DEV advanced independently to 9d732dc18ef41a4458b87b2752346d783ada909c after the Corner Bracket review. No reviewed infrastructure files changed. Extend the existing read-only DEV replay to load the configured expected YAML, discover all configured Python test functions, validate declared shared assembly edit mappings and read pinned STEP references. Use the actual DEV repository root for owner-local verification imports. Preserve parked flags, exact model source, references, test code and project pins. Check the real parked verification-only diff and exact Corner Bracket temporary selection. Record configured cases without an expected YAML separately. This does not execute CAD, design assertions or edited geometry; it is an input compatibility check before a separately authorized integration, not catalog qualification.

Iteration 54 [48262796404](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48262796404) loaded all 52 expected YAML files, 92 test functions across 28 configured cases, two shared assembly edit mappings and 26 pinned reference blobs. The replay failed one assertion: the new test expected the corner bracket variants in authoring order, but the existing planner deliberately sorts them by variant ID (fillet, chamfer, sharp). The observed inventory, verification input checks and parked-owner impact checks passed. [Partial evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48262796404/artifacts/16263737456).

## Iteration 55 — Correct the replay assertion

Preserve the established deterministic variant ordering rather than changing the planner for a test. Assert the exact observed input counts for this immutable fixture only. Repeat the software-only replay; no SolidCraft build or changes to model data.

Iteration 55 [48263085363](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48263085363) passed: 119 CI software tests and five opt-in replay tests. All 52 configured YAML contracts, 92 Python functions across 28 cases, ten explicit test groups, two shared assembly edit mappings and 26 reference blob checks passed. The complete configured inventory is 33 owners, 52 cases, 49 public and three qualification-only. Corner Bracket selects its three sorted variants on its explicit work branch; Bolted Flange remains the sole active permanent DEV owner. Input replay took 0.962 s after discovery; no CAD ran. [Evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48263085363/artifacts/16263517048).

## Iteration 56 — Restore normal EXP and retain input replay evidence

Remove the temporary read-only replay job steps and restore ordinary full Bolted Flange selection. Document the opt-in input replay with its exact source, and retain the distinction between input checks and executed CAD design checks. No change to production source, pins, model files or workflow proposals. The next step is still separately authorized DEV-based integration, not repeated redesign on EXP.

# i004 — CI comparison and design direction

Change 0020, issue #177. Review on 2026-12-08. EXP only; this is a proposal, not an accepted production contract.

## Repositories reviewed

| Repository | Source | ci.yml (root / workflow lines) | CI Python files | Build Python files |
| --- | --- | ---: | ---: | ---: |
| [SCPF library](https://github.com/brainboxemb/lib.py.solidcraft.forge/tree/92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9) | main, 92a32a8d | 39 / 155 | 14 | 3 |
| [SCPF catalog](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/02cda9b13966053e248c0cd2316a713636918cd5) | main, 02cda9b1 | 29 / 179 | 7 | 9 |
| [CBPF library](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/598d0b3dc234f2ecadc57196d584324e21b802e0) | dev, 598d0b3d (S128) | 5 / 425 | 4 | 17 |
| [CBPF catalog](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/0b0d58f0129067c62889c9cf80f618ef02559e1a) | exp, 0b0d58f0 | 37 / 49 | 9 | 28 |

Counts include package/CLI files under the respective modules' src directories; they exclude other modules and composite actions. They measure structure, not quality or total effort. SCPF library has 17 verification source files, CBPF library has 13, and the catalog implements verification within build. CBPF's short root ci.yml also relies on runtime.yml, qualification.yml and other inputs. These are not comparable total complexity scores.

## What to retain

| Subject | Existing example | Direction for EXP |
| --- | --- | --- |
| Branch naming | Old catalog root ci.yml has branches.experimental: exp | Restore the explicit experimental branch setting instead of hard-coding it throughout Python. Preserve exp output isolation. |
| Work selection | Both SCPF repositories and EXP use build.yml with branch, modules, models, tasks | Keep this familiar contract. CBPF library uses steps and layers because it qualifies an API, not a catalog. Do not copy step/layer selection to model owners. |
| Configuration ownership | All four use module ci.yml with id, kind, impact, watch; modules have pyproject.toml and tests | Keep owner-local metadata. Evaluate CBPF's dependency closure derived from package metadata, rather than duplicate dependencies. Keep model dependencies explicit where not Python package dependencies. |
| Model ownership | Old catalog plate ci.yml has id, builder, source, process | Keep this structure and the accepted explicit verification.model/regression groups. Do not introduce a central catalog or qualification inventory for individual model tests. |
| Execution | Old catalog CI entrypoint: discover, select, expand, execute (110 lines) | Use it as the reference for a short readable entrypoint. Keep new verification and exact-source obligations but separate their decisions. |
| Qualification reuse | SCPF library ci/reuse.py checks matching tree and reviewed PR parents, rejects targeted library tests; CBPF also supports exact qualification reuse | Reuse the principle, not the whole implementation. First prove one full run per selected source; later evaluate reuse against full coverage, toolchain, scope and trusted provenance. |
| Independent modules | CBPF ci/module_selection.py selects owner tests and reverse dependencies, uses conservative fallback and derives installation closure from pyproject.toml | Adopt the selection principles where useful. Do not automatically copy matrix jobs or the 425-line library workflow. |
| Verification | SCPF and CBPF libraries have modules/verification; catalog mixes CAD execution, product checks and verification helpers in modules/build | Evaluate a verification boundary after tracing dependencies and measuring existing behavior. Move only coherent reusable functions; do not create a module merely to move complexity. |
| Publication | Old catalog, SCPF library and CBPF library separate Pages work from CAD execution | Keep publication independent. Explicit PR previews may publish to the test scope after a successful build; qualification-only runs do not publish. All publication remains disabled on EXP for now. |
| Output | Old catalog recognizes exp as a permanent scope | Keep local build/exp, generated build branch exp/, website /exp/. No generated writes in this experiment. |

## Consistent terms and configuration

Use CI for selection and orchestration, build for CAD execution and artifacts, verification for checks against independent expectations, qualification for complete acceptance evidence at an exact source and runtime, publication for delivering accepted artifacts, and Pages for website generation.

Retain the module names ci, build, pages, merge-policy, branch-cleanup. Consider verification only after a dependency audit. Do not rename installed Python packages merely for cosmetic uniformity (cad_library_ci, cad_model_ci, forge_dev_ci differ today). No new shared runtime package or repository is proposed in this iteration.

Keep ci.yml (project or owner configuration), build.yml (requested work), model.yml (presentation), and verify/model.expected.yml, model.verify.py, verification.md. Use stable/development/experimental for branch roles, main/dev/exp for actual refs. A model test is the complete declared group; regression is the declared subset. Existing baseline/focused/full/regression modes must retain their current coverage until reviewed; consider reducing the number of modes only with equivalent evidence. Keep library primary/extended and catalog full/regression distinct because they represent different acceptance requirements.

Runtime naming differs: SCPF library uses runtimes, old/current catalogs use dependencies.forge and dependencies.solidcraft, CBPF library uses runtime.yml. Audit the consumers before changing keys. A future common runtime schema is worth considering but must not duplicate pins or require changes to the other repositories in this experiment.

## Publication scopes

Maintainer clarification: a pull request may build and publish a review candidate before merge. Retain the old SCPF catalog's rolling test output, rather than treating all PR output as private CI artifacts. Its existing build.yml uses `output.scope: test` to request this behavior. Evaluate that same explicit selection in the redesigned catalog.

| Source | Local output | Directory on generated build branch | Website |
| --- | --- | --- | --- |
| main | build/main | main/ | / |
| dev | build/dev | dev/ | /dev/ |
| exp | build/exp | exp/ | /exp/ |
| PR with test output requested | build/test | test/ | /test/ |

The test scope is a review candidate, not an accepted release. Publish only successful, explicitly requested and authorized PR build output with exact source evidence. A failed build or a qualification-only run must not publish. A PR preview must never overwrite main, dev or exp. The test scope is rolling, as in the old catalog; concurrency and stale-run handling must be checked before activation. Pages consumes prepared output and does not rebuild CAD.

This is a target design requirement, not authorization to enable publication during the initial EXP experiment. The publication freeze remains in place for all scopes.

## Next experiments

1. Confirm EXP full and regression evidence at the carried-forward test selection. Keep the same CBPF S121 and SolidCraft 0.57.0 pins.
2. Trace the existing path from build.yml to selected owners to resolved build plan. Identify duplicate parsing, selection and obsolete branches in the EXP path. Keep a single readable execution path, with explicit inputs and a recorded plan.
3. Review build/verification functions by actual responsibility, dependencies and call sites. Compare with library implementations and remove proven redundant work, not independent design evidence. Measure startup, CAD execution and verification separately.
4. Only after the local path is simple and qualified, review permanent-branch acceptance and independent publication. Do not bring historical workflow branches back automatically. Test cross-scope isolation before publication is proposed.

Acceptance requires unchanged nominal and full/regression design checks, deterministic selection, conservative fallback, exact source and toolchain evidence, no cross-scope writes, and measured before/after results. A reduction in file or workflow count alone is not acceptance.

## Current evidence

EXP full run [48131719084](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48131719084), source 0b0d58f0: 110 CI tests, 254 build tests, one native variant, 16 edits; native 6.34 s, host pipeline 23.76 s. Prior baseline 48125376161: 110/251 tests, one variant, native 4.32 s, host 21.94 s. Single-run timing difference is not a controlled performance conclusion. EXP regression passed independently in [48133380005](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48133380005): 111 CI tests, 255 build tests, one native variant, one combined edit, 1.75 s native and 19.50 s host. The subsequent full run at the restored selection is still to be checked.

This review covers live configuration, workflow structure, source inventory and selected implementation paths, not a line-by-line audit or comparative runtime benchmark. No other repository was changed; no new implementation or publication was authorized by this comparison.

## EXP outcome and proposed production acceptance

The experiment keeps the existing module names, the shared project and model
configuration, one native build pipeline and the existing model-owned tests.
Verification remains in the build module because the model assertions use its
native sessions and saved documents. There is no second verifier, runtime or
configuration inventory. The qualification validator checks complete full
model evidence rather than a successful status alone. The publisher checks
build completion separately from release qualification.

At checkpoint `db53a677`, compared with the iteration 2 baseline
`fe450892`, production Python source has 433 added and 1,110 deleted
lines (677 fewer); 124 net lines were added since the end of iteration 4
for verification evidence and publication guards. No model files or root
pins changed between these two checkpoints. Bolted Flange full and regression
were run natively; the publication tests use a disposable local Git remote.
This is evidence of a simpler implementation and safer scope replacement,
not evidence of a catalog-wide performance improvement.

The original accepted DEV `fb2324e2` is the merge base of EXP and the
current independent DEV `c10de074`. At the review checkpoint, DEV had seven
additional commits and changed 35 model files; EXP has its own temporary
model flags and single-job workflow. A direct merge would conflate the
experiment with independent product work and is not acceptable.

| Stage | Required work | Acceptance |
| --- | --- | --- |
| 1. Review and reconcile | Start a new numbered change from current DEV after approval; transfer reviewed shared Python infrastructure and tests only. Reconcile overlapping model-probe, plan, snapshot, configuration and CI changes. Keep the approved DEV model inventory, pins, model files and publication freeze. | Diff shows only approved infrastructure changes. Normal PR checks and independent qualification are not replaced with the EXP job. |
| 2. Workflow compatibility | Reuse the production job boundaries and current dispatch contracts. Every CI CLI invocation that imports build configuration needs both `modules/ci/src` and `modules/build/src` on PYTHONPATH, including test-output, qualification-summary and Pages routing. Keep all workflow conditions explicit. | Test ordinary PR selection, stale build.yml fallback, changed/impacted DEV selection, exact independent qualification and promotion fallback using the production configuration. |
| 3. Native acceptance | Agree an enabled owner selection that covers ordinary single-body, saved parameter/reopen, shared assembly edit, reference, joint and drawing paths where present. No experimental parked flags become production acceptance. | Required full/regression checks run with the actual expected test inventory. Before release, complete native evidence covers every active owner and variant, including internal qualification cases. |
| 4. Publication acceptance | Keep Pages separate. Verify successful same-repository PR review candidates, DEV incremental and MAIN complete output in a disposable generated repository first. EXP remains a separate source/scope. Use exact source checkouts and one immutable generated build tree for Pages; retain each inherited model's actual source revision. | No writes after failed builds, stale candidates or qualification-only runs. No change to sibling trees. Prove older PR runs cannot replace a newer rolling candidate across different source refs; test real Pages route and stale assembly rejection before enabling publication. |
| 5. Integrate and release | Only after explicit authorization restore the intended production inventory and publication policy in a reviewed change; use the normal PR gate and /merge command, then permanent qualification and review. | DEV/MAIN remain independently protected; no temporary EXP build.yml, disabled owners or workflow freeze are carried over by accident. |

The local non-fast-forward retry proves concurrent sibling preservation,
not ordering across unrelated review branches or an atomic transaction
between source and generated refs. A final source freshness check narrows
but cannot eliminate the race without an agreed release policy. Neither
real Pages assembly nor production promotion has been tested by EXP.
Publication remains disabled.

## Follow-up evidence — iterations 9–13

The existing read-only EXP job now renders the actual Bolted Flange site with
Hugo, checks the output and retains its local site artifact. No native CAD
artifacts are copied to the Hugo input stage. Pages records the actual source
checkout, generated checkout revision (when durable), and exact plan digest.
The local Git publisher tests reject incomplete or stale scope sets and older
rolling reviews across different source refs. The latter is a proposed policy
using run number and attempt within one trusted workflow lineage, not a proof
of GitHub queue ordering. The final freshness check still cannot make two
remote refs atomic.

The actual current generated MAIN and DEV plans each have 49 public variants;
TEST has 48, of which 45 originate from another source revision. Per-row runtime
provenance is retained for new output and not guessed for unknown historical
rows. The production integration must reconcile exact historical source
checkouts with the newer templates and receipt contract. A website-only change
needs an explicit source/metadata compatibility policy; do not silently relax
exact source checks. The production Pages workflow must be adapted and tested
with its full durable scope set before activation. Local single-model Hugo and
disposable Git tests do not constitute that production acceptance. The five
production workflow tests remain present but are skipped on EXP, where the
workflow is intentionally absent. Keep the publication freeze and native
multi-owner acceptance requirements from the table above.

## Follow-up evidence — iterations 14–18

The direct Hugo mounts replaced the temporary JSON stage. The Pages assembly
command reads one generated checkout, resolves each plan's model source,
and uses temporary Git worktrees. Run 48155166509 rendered and verified the
actual 49 MAIN, 49 DEV and 48 TEST public variants from generated commit
`5f554ef8` in 6.22 s, including worktrees, without native CAD. This closes
historical source/template compatibility for that exact generated tree;
it does not qualify every CAD model or enable production publication.

The native repeated-build experiment first found root-owned output from the
container, preventing the next host cleanup. Run 48155943854 then passed
regression and full Bolted Flange consecutively in the same scope using the
host UID/GID. No privileged cleanup, tolerances or toolchain changes.

### Production review decisions

Use a new DEV-based acceptance branch after approval. DEV has advanced to
`d6cece0d` (CBPF S128) while EXP remains on S121; preserve current DEV pins,
model activation and model verification work. Review shared changes to
configuration, model probe, plan, runtime, snapshot and CI selection against
the actual DEV head. Do not copy the temporary EXP workflow or build.yml.
Keep the existing DEV publication freeze and MAIN promotion guard until
separately accepted. Test the production workflow routing and qualification
reuse on the reconciled source; the five production-only Pages tests are
intentionally skipped on EXP.

Recommend one trusted renderer revision for a complete site assembly,
separate from each scope's exact model source and generated commit. This
would allow a website-only update without re-running unchanged CAD. The
current publisher still requires each renderer to match its plan source;
it does not accept a mixed-renderer assembly. Review which trusted source
may supply the renderer, how a PR preview can remain limited to TEST, and
how a stable website-only change is authorized before changing that gate.
Production must also retain the exact build revision, validate clean inputs,
reject stale assemblies and never let a PR overwrite MAIN, DEV or EXP.

Actual EXP evidence is now sufficient for reviewing the isolated approach.
It is not a substitute for the production workflow or multi-owner native
acceptance in the table above. No integration or publication is authorized
by this checkpoint.

## Candidate renderer policy — iteration 20

Propose current MAIN as the one trusted renderer for all public slices. A
PR may verify its proposed presentation separately, but must never supply
renderer code to a write-enabled workflow. The accepted generated build
commit identifies the public CAD inventory. Each plan retains its exact
model source. MAIN CAD may predate the renderer, provided that its source
is an ancestor of the stable renderer. This deliberately serves the last
accepted CAD output until a newer CAD build is published; it does not
represent a historical model as newly built. The assembler and proposed
publisher now use one receipt contract. Local Git tests cover website-only
updates, unrelated stable CAD, PR renderer refusal, and existing stale
source/build checks. Publication remains frozen. A future dispatch must
use MAIN's trusted workflow rather than dispatching Pages on a PR ref.

## Production acceptance transfer map (after iterations 20–25)

The EXP experiments now prove the actual rolling review chain using one native
Bolted Flange candidate, 48 unchanged inherited DEV variant trees, and 49 TEST
pages. All writes were to a disposable local bare Git remote. They also prove
actual historical three-scope Pages assembly and publication to a local remote
with a synthetic stable renderer. The independent DEV S128 source replay passed
configuration and plan checks for 33 owners, 52 total variants (49 public,
three internal), one currently active owner, the actual explicit bracket
selection, and docs/website/shared-build impacts. These are configuration and
publication tests, not native acceptance of the S128 catalog.

The independent DEV snapshot `9856b5a3` has 14 commits after the original
merge base `fb2324e2` and 42 changed model files. Do not merge EXP wholesale.
The following is the concrete transfer plan for a new authorized DEV-based
change, not instructions to activate production now.

| Area | Transfer rule |
| --- | --- |
| Model source, verification and activation | Keep current DEV's model files, owner flags, functional step reports and S128 pins; never copy EXP's single-model settings. |
| Build configuration and runtime | Reconcile shared config, plan, snapshot, model probe and runtime changes with DEV's explicit model test groups; carry the single inventory, scoped cleanup, POSIX UID/GID and complete verification evidence. |
| CI | Transfer selection/runner and evidence changes; retain normal PR, permanent build, independent qualification and promotion gates. Preserve the current publication freeze until acceptance. |
| Pages | Transfer direct mounts, pinned go.sum, clean input guards, assembly and preview, and the proposed one-stable-renderer publication contract. |
| Tests | Retain DEV production workflow tests and update their expected command paths, scope and permissions. Do not replace them with EXP boundary tests. Keep the opt-in local historical integration tests separate from ordinary software tests. |
| Documentation | Reconcile AGENTS.md, current plan and verification conventions; retain already accepted numbered changes and DEV functional reports. |

### Proposed production workflow contract

| Event | Read-only verification/build | Authorized write after acceptance |
| --- | --- | --- |
| Temporary PR | Exact head; matching build.yml selects modules/models. No implicit publication. | Explicit same-repository TEST request only; verify exact source, completion evidence and run ordering. Never overwrite MAIN/DEV/EXP. |
| DEV integration | Incremental selected build; independent qualification on exact immutable source. | Publish accepted DEV candidate; dispatch Pages on MAIN. Qualification itself never publishes. |
| DEV to MAIN | Complete full acceptance or exact valid reused qualification evidence. | Stable full build publication only after normal promotion gate. |
| Pages PR | Use PR renderer read-only with `assemble --scope <base>`; a rolling TEST preview requires the exact published candidate SHA. | None. |
| Pages dispatch | Check out exact current MAIN renderer and immutable generated build tree; run `cad_model_pages.assemble` once. | Only trusted MAIN workflow may run `cad_model_pages.publish`; recheck stable and generated refs, then publish the complete verified site. |

The current frozen DEV Pages workflow checks out three different renderer
sources and does not provide the new publisher's build-root argument. Its
PR routing also imports CI without the build source path. Replace those
steps in the authorized integration change, not by enabling the old workflow.
The old rolling CI job dispatches Pages on the PR ref; the proposed route
must dispatch on MAIN, regardless of which source requested TEST. For the
write-enabled CAD candidate job, decide explicitly whether same-repository
PR authors are trusted maintainers or require a separate stable-controlled
publisher that consumes the completed read-only run's artifact. A PR must
never supply untrusted executable code to a trusted publication job.

The proposed renderer policy can serve the last accepted stable CAD while
MAIN's website changes; it does not yet change the stable CI rule that a
MAIN build selects all active owners. A website-only skip must compare
against the exact accepted MAIN build source and conservatively fall back
if CAD-affecting changes are present. Do not weaken the existing promotion
qualification merely to accelerate a website-only change. The present DEV
reduced activation is deliberate: turning publication back on now would
replace the public inventory with the reduced active set. Explicit parked
model qualification remains possible, but a parked public variant cannot
enter a rolling review unless the activation/publication policy is revised.
These decisions remain part of production acceptance; no direct EXP merge,
production workflow activation or actual publication is authorized.

The final Pages guard also checks the generated HEAD tree itself, not just
visible checkout directories: a committed optional scope must be present
even under sparse checkout. Every permanent plan must name its matching
source ref; TEST must name a temporary source ref. Publication refuses a
moving stable or generated ref, dirty renderer or incomplete scope set.
The production checkout must materialize all committed public scopes.
The isolated test lane can now be reviewed with actual one-model rolling
publication and actual historical website evidence; the next step is a
separate authorized integration change, not further indiscriminate catalog
rebuilding.

## Runtime preparation and evidence follow-up — iterations 29–34

Retain the one native container and the exact CBPF pin. Independent wheel
creation and Docker image acquisition now overlap; the host report records
preparation wall time as well as the child phase times. Iteration 30 measured
8.13 s wall time versus 7.95 s wheel plus 8.13 s pull, a directly observed
overlap of about 7.95 s, not a controlled catalog-wide speed benchmark.
The local image ID resolved after pull is used for launch and retained with
repository digests. The configured tag is unchanged and the remote pull and
local inspect are not atomic. The existing CI performance summary displays
that identity and the non-additive timing. No cache or new configuration key.

The shared build plan completion check now protects both publication and
full qualification reuse. Older reports without the exact plan digest remain
historical; they cannot satisfy the proposed reuse contract. The production
integration must keep its normal full fallback. The per-model verification
reports retain measured cylinder faces and applied limits, requested bore
rays and observed hits. Failed build stages and per-edit observations are
reported without leaking a previous edit's optional checks into a later one.
No design tolerance, geometry or test selection has been weakened.

The independent DEV branch has advanced to `2ddee79b` (still S128), with
six commits since the prior planning fixture and three reviewed basic owners
remaining parked. Since `9856b5a3` the changed files are model/verification
records, docs and build.yml; no new shared Python infrastructure conflict
was found in that range. The production transfer still starts from the actual
current DEV, not from either fixture. These follow-ups are isolated EXP work,
not authorization to activate production publication or qualify all CAD owners.


## Combined production transfer evidence — iterations 38–42

The frozen [CI proposal](i004-ci-workflow.yml) and [Pages proposal](i004-pages-workflow.yml)
are separate review inputs. They are not active workflows. Run 48252225467
rehearsed both together on disposable DEV 765dea70, transferring 65 module/site
files while retaining DEV models, pins and production CI tests. All 488 executed
software tests passed (one EXP-only test skipped). Actual S128 Bolted Flange full
qualification and independent bundle validation passed, with 5.50 s SolidCraft
and 21.29 s host pipeline. Historical MAIN/DEV/TEST assembly rendered 146 model
pages in 5.32 s without rebuilding their CAD. See Change 0020 for exact evidence.
The ordinary EXP selection remains one S121 Bolted Flange; this is not a full
S128 catalog result.

The TEST proposal uses a separate exact stable publisher checkout and rejects
stale refs, differing routing, symlinks and unsafe artifact entries. This does
not itself solve authorization of PR-authored workflow definitions or validate
untrusted build evidence. Keep write jobs frozen until the maintainer explicitly
accepts the author/event trust boundary and activation policy. Integration must
start from then-current DEV, preserve newer model work, reconcile reviewed
infrastructure only, and use the normal PR gate. Remove proposal YAML copies
after adoption; never merge EXP configuration wholesale. Qualify the intended
public model inventory before enabling actual publication.


## Revised TEST authorization proposal — iterations 43–46

The proposed CI workflow keeps the existing jobs and adds a manual MAIN-only
TEST mode instead of allowing a PR job to publish directly. The request names
an open same-repository DEV PR, exact head SHA, successful CI run and attempt.
The stable code checks the CI job and output steps, selects the immutable
artifact ID, verifies the explicit build.yml selection, reconstructs the exact
plan from committed model configuration, and checks regular files. It does not
execute candidate Python or rebuild the CAD. The publisher preserves every
existing DEV public model, rejects stale run identities and uses the stable
checkout for Git writes. Pages uses one stable renderer.

This is a proposal, not a change to the authorized production policy. The
maintainer must decide who may approve the manual dispatch. The metadata and
plan checks do not prove the truth of PR-produced measurements. Both production
workflow proposals remain frozen, and no real generated branch was written.
If all write-capable PR authors are explicitly trusted, a simpler automatic
policy may be considered separately; do not silently assume that trust.

Compared with DEV cf7fd769, the proposed CI YAML has 429 lines versus
375, while Pages has 131 versus 188. This is a net reduction of three lines,
not a claim that the entire workflow is substantially shorter. The benefit is
one model inventory/build plan, one Pages assembly path, separate read/write
responsibilities and measurable checks. The extra CI lines express the explicit
review request rather than hiding authorization inside shell programs.

The reviewed module/site transfer currently contains 67 files, ten also changed
on DEV since the common ancestor. Preserve the DEV explicit model-test-group
changes and replay the production tests. Transfer only those reviewed files and
the two workflow proposals; preserve models, root ci.yml, build.yml and all
accepted DEV functional records. Reconcile AGENTS.md, docs/ci.md and
verification.md from current DEV rather than copying the EXP versions wholesale.
The DEV timing terminology and Verification Specification guidance are now
also retained on EXP. No new Python module, workflow file or root configuration
schema was introduced for the manual TEST proposal.

Iteration 46 (48256369606) confirmed the revised combined transfer on disposable
DEV cf7fd769: 493 software tests passed, S128 Bolted Flange full qualification
and independent bundle validated, 146 historical pages assembled and DEV preview
rendered. CAD build and verification 4.31 s; total build pipeline 15.35 s.
Iteration 47 (48257108469) additionally checks nonempty model exports and commands
from the resolved plan before staging; missing actual STEP output was rejected
and the restored artifact passed the local rolling rehearsal. This final
incremental transport guard was tested on EXP and the rolling fixture, not a
second combined DEV transfer. Completeness checks cannot prove arbitrary CAD
measurements or all file contents. See Change 0020 for exact evidence.

## Exact transfer review — iteration 49

The ten overlapping files in DEV cf7fd769 and EXP 21462978 were reviewed before the final rehearsal. The existing DEV model-test groups and historical dependency replay must not disappear during transfer. The fixed integration test records the reviewed DEV and EXP blob IDs and rejects unreviewed overlap; it also checks the entire actual changed-path set and exact protected tree IDs. It is not a permanent merge tool.

| Shared file | Reconciliation |
| --- | --- |
| build/config.py | Keep DEV explicit model/regression groups, validated during one inventory read. |
| build/model_probe.py | Keep configured group semantics and all-test fallback; use already resolved tests and retain actual selection. |
| build/plan.py | Retain model_tests in each planned row; add completion digest and EXP isolation. |
| build/runtime.py | Keep passing model_tests to the single CBPF runner; remove the historical SCPF execution branch only. |
| build/snapshot.py | Keep group validation and full/regression checks; resolve model functions once and preserve shared assembly edit checks. |
| build/test_config.py | Keep explicit group validation test; replace old DEV-only worker and backend assumptions with reviewed CBPF-only rules. |
| build/test_model_probe.py | Keep explicit group, fallback and negative cases; verify actual selected-test evidence. |
| build/test_plan.py | Keep test group propagation; replace historical pin override and EXP rejection with isolated EXP/root-pin tests. |
| build/test_snapshot.py | Keep full/regression group propagation and missing-sidecar tests; add early failure and shared assembly evidence checks. |
| ci/test_selection.py | Keep historical real catalog dependency replay, independent of temporary process flags. |

Only same-repository DEV PRs may produce the proposed rolling TEST artifact; MAIN-targeted or fork PRs use normal read-only Pages verification. The existing exact-source check remains. The PR verification job no longer exports unused inter-job outputs. Both production write proposals remain frozen.

Iteration 49 passed the exact combined transfer in run 48259053266. Relative to
DEV cf7fd769, the 67-file transfer has 117 fewer build source lines and 68
fewer CI source lines, but 370 more Pages source lines (net **185 additional**
production Python lines). Test source grows by 1,635 lines across those modules.
These are net line counts from both branches' deltas against their common
ancestor, excluding EXP integration-only tests. The revised CI/Pages proposals
are 427/131 lines versus 375/188 (net five fewer YAML lines). The improvement
is a single CBPF path and shared plan/verification/publication boundaries, not
an overall reduction in source size. The added Pages code implements previously
missing exact-source assembly and checks. No full-catalog speedup is established.

## Paired performance measurement — iterations 50–51

Four ordinary full S128 Bolted Flange builds ran on one Actions runner with
identical model tree, configuration and warmed Docker image. The order was
DEV, replacement, replacement, DEV. All nine tests and 16 parameter edits
passed in each build. The replacement fixture changed only the reviewed
build module source files; no CI or Pages timing is included in the build
pipeline measurements.

| Metric | DEV median (s) | Replacement median (s) |
| --- | ---: | ---: |
| Total build pipeline | 14.30 | 12.61 |
| CAD build and verification | 6.26 | 6.45 |
| Runtime preparation | 6.35 | 5.63 |
| Full build CLI | 14.51 | 12.77 |

DEV individual pipeline samples were 16.09 and 12.50 s; replacement samples
12.51 and 12.70 s. The observed median reduction of 11.8% is indicative only:
two samples per implementation, warmed image, variation in wheel preparation,
and no faster CAD batch. Image pull overlap in the replacement was about
0.31 and 0.78 s in these warm samples. Earlier cold-run overlap is recorded
separately; this is not a controlled cold-cache or full-catalog comparison.

The first benchmark attempt exposed a concrete repeatability fault: old DEV
container output prevented normal user cleanup. The corrected test recorded
17 foreign-owned entries after each old build and zero after each replacement
build. The old output alone was normalized in its disposable directory outside
the timings. The replacement needs no such cleanup workaround. See Change 0020
and run 48260381691 for complete evidence. No new cache or performance gate.

## Current acceptance checkpoint — iteration 52

The complete reviewed transfer was repeated on DEV 41d850f0 after
Change 0038 changed ten model verification files. All 493 executed production
software tests passed; the actual one-model S128 full qualification passed
with the declared group and the new expected-YAML contract usage. The complete
model and documentation trees, root pins and work selection were unchanged.
The 67 transferred module/site files and two frozen workflow proposals were the
only changes in the disposable checkout. CAD build and verification 6.48 s,
total build pipeline 17.60 s, historical three-scope assembly 7.19 s,
DEV-only preview 1.88 s. Run 48260960068 retains the exact fixture and evidence.
The other nine changed model tests remain parked; they were not run in SolidCraft.

The EXP experiment can now stop at its ordinary full Bolted Flange checkpoint.
The next action is the explicitly authorized DEV-based acceptance change,
not another EXP redesign. Keep the actual current DEV inventory and root pins;
review any later shared-file changes against the recorded blob pairs. Use the
32 process changes in PR #179 and the temporary full inventory in #186 when
reactivation is separately approved, not the experimental flags. The previous
full S128 catalog evidence predates this infrastructure and later model changes.
Do not enable publication from a one-model DEV inventory. Resolve the MAIN-only
publisher/renderer deployment order and author authorization before enabling
TEST and Pages. The connected tools could not globally disable the existing
MAIN workflow (#178); no global freeze is claimed.

## Current catalog input compatibility — iterations 54–55

On independent DEV 9d732dc1, the software-only replay read all 33 model
owners and 52 configured cases (49 public, three internal), without changing
any parked flag. All 52 cases have a readable independent expected YAML;
28 cases provide 92 discovered Python test functions, two shared assembly
edit mappings match their declared parameter edits, and 26 STEP reference
blob checks passed. The ten explicitly configured model/regression groups
match their actual functions. The current Corner Bracket work selection
resolves all three variants; its accepted verification-only changes do not
activate a parked owner on permanent DEV. The initial replay assertion used
the wrong variant order; the planner's existing alphabetical ID order was
retained and the corrected replay passed. See run 48263085363 and Change 0020.

This checks compatibility of the reviewed infrastructure with the complete
configured input inventory, including parked owners, not the measured CAD
results. It does not replace full qualification. No additional production
code, configuration schema or authorization decision was introduced.

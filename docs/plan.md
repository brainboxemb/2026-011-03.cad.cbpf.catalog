# Repository plan

This file contains unfinished work only. Historical migration evidence is in
[migration-history.md](migration-history.md); model-local verification files
and exact CI/PR records remain the source of acceptance evidence.

## Now — standalone CBPF catalog (#1)

The exact CBPF/runtime pins and managed font access policy are in root `ci.yml`. PR #73
qualified 43 published variants and made Wood LED Display V1 and V2
independent designs. PR #76 moved retained STEP assets into their model
owners' `reference/` directories without changing their bytes.
See [manual.md](manual.md) for import paths and reference ownership;
do not duplicate those contracts here.

The S110 stable promotion is complete; see [migration-history.md](migration-history.md)
for the exact acceptance evidence. Issue #72 remains open for
historical native reproduction: distinguish byte retrieval, independent
oracle replay and fresh historical SolidCraft geometry regeneration.
Keep the historical SCPF catalog unchanged.

Unmerged historical PRs and issues are linked in #1.

### Current delivery order

1. Complete #72: reproduce retained references with their exact historical
   toolchain where feasible. Archived bytes and historical native evidence
   are verified; fresh full native regeneration remains open.
   Never overwrite an independent reference with candidate output.
2. Continue remaining catalog owners by actual source dependency, not by
   adding placeholder geometry.
   MFT assembly requires native MountingRailM8 sheet metal (Forge #413).
   Hinge needs native revolute joint parity (#412); do not substitute a
   static pose as a qualified joint. Plastic enclosure needs associative
   native Lip/SnapFit/Boss/Rest positions for width/length/wall edits
   (existing #210 placement scope); the current S100 plastic feature API
   documents literal support positions. Verify actual consumer before
   requesting a further upstream change.
3. Remaining HUB75 design decisions: #11 Small Center and #12 Small/
   Large Edge/Corner tangent-domain corrections need explicit changed
   geometry/fit approval before new STEP reference or tolerance. Keep
   Installed/elastic preload and Small/Large tube configurations parked.
   Issue #39 tracks mechanically sourced rear/electrical integration (migrated from the original SCPF catalog).
4. Native drawing generation parity for SamplePlate and Wall Hook remains
   a separate capability; retained production drawing references are not
   newly generated drawings.

### Scope and acceptance

- Keep the original model-owner directory structure and canonical public
  variant IDs; no parallel duplicate owners.
- The model owns reusable geometry, creation wrappers choose representation
  and physical material when applicable; ordinary Python enum options do
  not need new Forge APIs. Use documented public instance() for linked occurrences
  and immutable factory presentation variants where appropriate.
- Use independent retained source geometry, native parameter/edit/reopen
  and ownership/fit checks; no tolerance relaxation or private CBPF
  imports. Qualification-only cases never appear as published products.
- Work on dev-targeted branches, using the exact accepted CBPF pin. Keep
  the historical SCPF catalog unchanged. Review genuine upstream blockers in
  existing issues before creating new ones. Do not activate unqualified owners.

## CI follow-up (#10)

- S119 regression: compare accepted S115 (59 cases, 417.41 s) with S119
  (63 cases, 546.19 s) on a single runner, exact source and native pins.
  Record per-model/RPC counts, durations, inventory differences, CPU and worker
  constraints. Treat #109 scheduling as maintenance, not a performance fix.
- Proposed budgets: full native <300 s (stretch <240 s); baseline <120 s
  (stretch <90 s). Keep all independent design assertions, tolerances,
  edit/reopen coverage and reference assets intact. First isolate compare and
  recomputation costs; then qualify specific improvements with comparable runs.
- Disposable paired benchmark branch is diagnostic only; no release proof or
  production workflow changes may be inferred from its results.

- Complete permanent dev qualification of model-local shared edit assertions
  and representative assembly persistence. Keep independent STEP evidence
  unchanged; investigate repeated definition comparisons only after the
  qualification architecture is accepted.

## Mandatory integration rule

Every source-branch integration uses a PR conversation comment:

```text
/merge
```

Direct merge API calls, auto-merge and UI/manual merge fallback are forbidden.

## Accepted architecture

- work branch selection from matching `build.yml`;
- incremental `dev` CI from the last successful integration baseline;
- independent changed/impacted dev regression, with full fallback for shared
  infrastructure/toolchain changes or missing qualification ancestry;
- `dev` -> `main` promotion requires complete full evidence; reuse only an
  exact independent full-model DEV bundle after a successful primary build and
  all module tests, else perform full verification. Keep the actual independent
  module selection in the origin; partial model evidence is insufficient.
  Main publication builds all active owners and
  reuses only an exact successful promotion receipt, else runs full verification;
- `process: false` keeps a model owner discoverable and explicitly selectable
  on a matching work branch while excluding it from automatic/full permanent-lane
  model selection and automatic dependent expansion;
- the CBPF source and CAD runtime pins are owned by root ci.yml;
- generated `build` branch with permanent source scopes;
- Basic / Components / Sub Assemblies / Assemblies taxonomy;
- metadata-driven Display / MFT grouping.

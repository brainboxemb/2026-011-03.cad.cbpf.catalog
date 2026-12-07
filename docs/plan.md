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

The S121 DEV candidate is completely qualified (64 native cases); stable
promotion #125 is tracked separately. See [migration-history.md](migration-history.md)
for exact acceptance evidence. Issue #72 remains open for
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
   Native MFT rail/assembly and Hinge are accepted on S121; their historical
   blockers are no longer delivery tasks. The remaining plastic enclosure needs associative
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

## CI follow-up (#10) — after S121 stable release

- Preserve the accepted independent complete profiles, retained STEP blobs,
  model-local edit/reopen assertions and exact qualification receipts.
- S121 DEV measured 164.04 s baseline and 309.81 s full, with 64/64 cases
  covered by the refreshed scheduling hints. Goals remain <90 s baseline
  and <240 s full, not correctness waivers or release blockers.
- After stable publication, review actual native creation and parameter
  recomputation costs. Keep HUB75 grouping experiment #124 parked until
  independent bore-location/depth and affected-consumer evidence passes.
  Use controlled timing before claiming speedup; do not skip design checks.
- #69 remains a separate Pages layout issue, not a CAD qualification task.
- Do not integrate S122 or further optimization into the S121 promotion.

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

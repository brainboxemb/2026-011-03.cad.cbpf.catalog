# Repository plan

This file contains unfinished work only. Historical migration evidence is in
[migration-history.md](../migration-history.md); model-local verification files
and exact CI/PR records remain the source of acceptance evidence.

## Delivery boundary


Infrastructure redesign i004 (#177, Change 0020) has completed its EXP checks. DEV acceptance is authorized and tracked by [Change 0039](../dhf/changes/0039-i004-dev-acceptance.md).
The temporary reduced inventory (#178, Change 0021) ended with Change 0111.
All 33 owners / 52 cases passed exact full qualification in #377 and #379.
The complete inventory and ordinary DEV build publication are restored.
Change 0112 addresses #378 with exact merge-result dispatch and permanent
source validation, and restores stable publication and the trusted MAIN
Pages workflow through normal promotion. Keep automatic DEV Pages dispatch
disabled until that stable renderer is live. Rolling TEST authorization
remains separate. Inspect permanent qualification and actual generated
source provenance before closing #178 or #378.
The accepted S128 qualification and owner reviews are recorded in the
[accepted reviews](../dhf/history/reviews/README.md) and numbered change records.
Continue the source-first #133 review using the mandatory Forge model-authoring
skill and four distinct aspects: geometry, idiomatic public CBPF construction,
readable source ownership/documentation, and independent efficient verification.

Current development priorities:

- #383: restore the isolated EXP route with explicit root branch configuration, read-only experimental PRs, governed integration and isolated complete EXP publication (Change 0114). Preserve existing divergent EXP history. Activate the accepted stable dispatcher/renderer first and then reconcile EXP through a controlled change; no automatic experiment activation or merging EXP into DEV/MAIN.

- #381: maintain the single [Repository and CI Architecture](../../site/content/architecture.md) with workflow and selection diagrams, code/test links and performance rationale. Full work-branch requests use discovered `all`, not duplicated IDs. Change 0113 adds website navigation and documentation; verify Pages rendering and publish through normal stable renderer activation. Review finer CI impact only as a separate qualified change.

- Resume new CAD model authoring as the primary model work. #133 remains a separate owner-specific source review, not a catalog-wide development freeze. Initial screen covered all 98 model Python files; the Center guide, Edge rounded-end and tube interface profiles were corrected in Changes 0103–0104.
- #372: targeted source screen of all 98 maintained CBPF Python files across 33 owners found 14 Polygon2D sites in eight files. Complete per-owner dispositions, including primitive choice, local frames, symmetry, patterns and consistent Stepdown Rule. Flex Bench Dog cross and construction sequence accepted (0107); independently editable heights accepted (0108, #373 closed). Sheet blank, Wall Hook and V2 glazing direct profiles accepted in 0109. Symmetric logo and panel trim accepted in 0110. Retain genuine point-defined contours. Continue remaining owner-specific review separately from new model delivery; distinguish actual geometry/qualification blockers from deferred design improvements.
- Return to productive model development: exact full #377 qualification passed 52/52 cases; maintainer approved resumption and DEV publication restoration. Change 0111 restores the inventory. Treat the remaining owner-specific source review, historical replay and performance work as separate tasks, not a blanket model-development freeze. Complete publication verification and stable workflow review under #178; keep #378 open until the active dispatcher is corrected.
- #348: per-build report (Change 0086) and read-only cross-run catalog overview (Change 0087) accepted. Direct RPC scope corrected (Change 0096). Latest attempts per profile and exact run provenance accepted (Change 0098). Exact workflow attempts retained and recovered (Change 0099). Authenticated 30-record CLI scan demonstrated (Change 0100, 39.5 s, 58 recovered variant results). Planned/recorded check coverage and source links (Change 0101). Controlled retrieval research (Change 0105) demonstrated 42.38 to 11.33 s mean retrieval time with identical evidence; bounded retrieval adopted (Change 0106). Automatic refresh, durable retention and complete historical coverage remain open; keep the history scan off the normal PR critical path. Keep evidence scoped to exact revisions and verification profiles.
- #351: lowercase reusable module naming rule, Latch and MFT groups accepted (Changes 0088–0089). Wood-display/Corner Bracket accepted (Change 0091). HUB75 frame tube accepted (Change 0092). Clamp/display frame accepted (Change 0093). Coupler accepted (Change 0094). Panel accepted (Change 0095); all 98 maintained CBPF Python filenames now match lowercase snake_case. All three remaining owner directories normalized and current selection test paths updated (Change 0097, full candidate and permanent gates passed). Human-readable catalog display titles normalized (Change 0102); physical acronym policy and Windows execution remain open. Preserve physical names, public IDs and independent verification.
- #10: profile and reduce individual model build and verification cost. Investigate long-running variants instead of accepting elapsed time as an explanation; retain independent checks and use controlled comparisons.

Separate follow-up decisions and owner-specific limitations:

- HUB75 Panel mounting-bore investigation (#254): construction approval pending.
- Clamp curved ring and entry-edge selection: CBPF #791/#752.
- Frame tube: CBPF #793 controlled performance review; retain the simpler annular extrusion.
- Latch spring (#329): CBPF #138. Corner Bracket local seat (#331): CBPF #840.
- Flex Bench Dog (#260, draft #328): rounded root changes physical geometry; park pending approval and full qualification. The new dog-hole chamfer (#286) is separate and parked pending CBPF #475.
- Bolted Flange tolerance and boundary redesign (#174): defer pending explicit agreement.
- Remote #119: defer until infrastructure cleanup and a stable release.

## Now — standalone CBPF catalog (#1)

The exact CBPF/runtime pins and managed font access policy are in root `ci.yml`. PR #73
qualified 43 published variants and made Wood LED Display V1 and V2
independent designs. PR #76 moved retained STEP assets into their model
owners' `reference/` directories without changing their bytes.
See [manual.md](../manual.md) for import paths and reference ownership;
do not duplicate those contracts here.

S121 remains the published MAIN and DEV catalog baseline (52 native cases, 49 public variants).
The 52 active native cases comprise the same 49 public variants and three real
internal geometry variants (short M8 stock and two patterned HUB75 representations).
Latch diagnostic roots and obsolete MFT diagnostic roots have been retired.
See [migration-history.md](../migration-history.md) for exact acceptance evidence. Issue #72 remains open for
historical native reproduction: distinguish byte retrieval, independent
oracle replay and fresh historical SolidCraft geometry regeneration.
Keep the historical SCPF catalog unchanged.

Unmerged historical PRs and issues are linked in #1.

### Current delivery order

1. Consolidate maintainable test infrastructure (#10; #117 closed). Finish reducing
   repetitive product expectations without losing independent geometry or native
   edit/reopen checks. Review remaining workflow complexity against
   [ci.md](../ci.md) and [verification.md](../verification.md); keep one orchestration
   architecture. No new diagnostic model roots for generic library tests.
2. #119: adopt owner-local Remote project descriptors, retain canonical variants,
   and qualify actual cross-owner execution. Draft #128 adds descriptors; #129
   migrates the MFT consumer to flat imports. Both are parked until infrastructure cleanup
   is complete and must be reconciled with current DEV. Remote #285 tracks alternate-entry
   execution. Remaining HUB75 legacy imports require the same audit.
3. Adopt the accepted S128-or-later APIs in affected consumers when explicitly selected; #5 applies
   semantic sheet-metal selectors and #176 adopts native diagonal mirrors without changing independent references. The previously active owners passed S128 full qualification in step0002; any later changes require normal affected-owner qualification before reactivation.
4. Complete #72: reproduce retained references with their exact historical
   toolchain where feasible. Archived bytes and historical native evidence
   are verified; fresh full native regeneration remains open.
   Never overwrite an independent reference with candidate output.
5. Continue remaining catalog owners by actual source dependency, not by
   adding placeholder geometry.
   Native MFT rail/assembly and Hinge are accepted on S121; their historical
   blockers are no longer delivery tasks. Plastic Enclosure retains its qualified fixed XY feature positions. Broader associative placement (#210) is explicitly deferred, not a migration blocker. Verify a new physical design requirement before requesting upstream work.
6. Remaining HUB75 design decisions: #11/#12 supported discrete tangent-domain
   corrections are accepted in step0040, with independent replay and original
   reference bytes retained. Continuous ranges and manufacturing/installed fit
   are separate; no new STEP reference or tolerance. Keep
   Installed/elastic preload and Small/Large tube configurations parked.
   Issue #39 tracks mechanically sourced rear/electrical integration (migrated from the original SCPF catalog).
7. Native drawing generation parity for SamplePlate and Wall Hook remains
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
  and ownership/fit checks. Justify changes to acceptance criteria by design
  requirements, never CI cost or failures; no private CBPF imports or CAD
  workarounds. Qualification-only cases never appear as published products.
- Work on dev-targeted branches, using the exact accepted CBPF pin. Keep
  the historical SCPF catalog unchanged. Review genuine upstream blockers in
  existing issues before creating new ones. Do not activate unqualified owners.

## CI follow-up (#10)

- Define SMART design requirements and distinguish initial qualification from
  recurring requalification. Review the necessary evidence by risk and change
  impact, not historical test count; retain independent reference provenance
  and exact qualification receipts. Improve or replace test infrastructure if
  demonstrably simpler or more effective. No gate or selection change without
  sufficient equivalent evidence; see [verification.md](../verification.md).
- S121 DEV measured 164.04 s baseline and 309.81 s full; MAIN measured
  91.33 s baseline, all with 64/64 cases. Runner variation is significant. Goals remain <90 s baseline
  and <240 s full, not correctness waivers or release blockers.
- Review actual native creation and parameter
  recomputation costs. HUB75 grouping experiment #124/#164 is not accepted: prior controlled timing did not demonstrate a speedup. Any future experiment requires a new numbered change and equivalent independent design proof; do not skip design checks.
- #69 remains a separate Pages layout issue, not a CAD qualification task.
- Keep further API adoption and optimization in independent dev-targeted changes.

## Mandatory integration rule

Every source-branch integration uses a PR conversation comment:

```text
/merge
```

Direct merge API calls, auto-merge and UI/manual merge fallback are forbidden.

## Accepted architecture

- work branch selection from matching `build.yml`;
- incremental `dev` CI from the last successful integration baseline;
- independent changed/impacted DEV verification: full for directly changed
  owners, regression for unchanged affected consumers and pure toolchain pin
  updates. Models without separate regression tests keep their existing tests.
  Shared infrastructure, other configuration changes or missing history
  require full verification;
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

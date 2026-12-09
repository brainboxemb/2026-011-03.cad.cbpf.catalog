# Repository plan

This file contains unfinished work only. Historical migration evidence is in
[migration-history.md](../migration-history.md); model-local verification files
and exact CI/PR records remain the source of acceptance evidence.

## Delivery boundary


Infrastructure redesign i004 (#177, Change 0020) has completed its EXP checks. DEV acceptance is authorized and tracked by [Change 0039](../dhf/changes/0039-i004-dev-acceptance.md).
DEV remains restricted to Bolted Flange (#178, Change 0021). The previously active catalog passed temporary full S128 qualification (#186, Change 0024); all temporary flags were restored before integration.
DEV publication and promotion are frozen until the complete model inventory
and publication gates are restored. MAIN publication freeze requires an
administrative action or an authorized MAIN-only policy change.
The basic-model verification review is complete (all eleven owners, step0003–step0013). HUB75 Panel (step0018) is accepted; see its review. HUB75 Panel mounting-bore investigation (Change 0045, #254) is complete; construction approval is pending. HUB75 Frame Coupler (step0019) is accepted; HUB75 Tube Clamp (step0020) is accepted; Latch (step0021) is accepted; Latch Hook (step0022) and Latch source quality (step0023, #272, Change 0050) are accepted. MFT rail corner bracket and insert (step0024, #275, Change 0051; related #176) are accepted. Mounting Rail M8 (step0025, #278, Change 0052) is accepted, including its shared dimensional interface. Simple MFT worktop (step0026, #281, Change 0053) is accepted. Simple MFT assembly (step0027, #284, Change 0054) is accepted. MFT rail corner subassembly (step0028, #288, Change 0055) is accepted. Guide Rail Festool/Makita (step0029, #291, Change 0056) is accepted. Retained replay tooling (step0030, #133 A01, Change 0057; reconciles #134) is accepted. Curved clamp slot (step0031, #296, Change 0058; #133 A02 / #136) investigated; adoption blocked by CBPF #791, original source retained and strengthened verification accepted. Frame tube (step0032, #299, Change 0059) retains single annular extrusion; public Tube performance review CBPF #793. MFT physical model names (step0034, #303, Change 0061) accepted. Free tube clamp source structure (step0033, #302, Change 0060) accepted. M8 automatic suppression (step0035, #305, Change 0062) and HUB75 coupler names/tube-interface ownership (step0036, #310, Change 0063) accepted. Steps0037–0042 accepted: common coupler geometry, semantic sheet bracket picks, Wood V2 ownership, short HUB75 imports and corrected supported tangent domains, panel source structure, and rounded Wall Hook window. Continue the source-first #133 review using the mandatory Forge model-authoring skill. Latch spring authoring (#329) remains blocked by CBPF #138; the rivet, bail, foot and handle corrections are accepted. Corner Bracket local seat authoring (#331) remains blocked by CBPF #840. The Flex Bench Dog rounded slot-root diagnostic (#260, draft #328) passed focused checks but changes the physical geometry; keep it parked pending approval and full qualification. Do not treat diagnostic evidence as original STEP parity. The new dog-hole chamfer design (#286) is separate and parked pending CBPF #475. Continue the component-owner review using four distinct aspects: geometry, idiomatic public CBPF construction, readable source ownership/documentation, and independent efficient verification. See the accepted reviews. The Corner Bracket construction follow-up is accepted; see Change 0040 and the step0014 review. See the accepted reviews for evidence. DEV pins accepted S128; all 52 previously active native variants passed on the temporary test candidate. Bolted Flange tolerance and boundary redesign
(#174) is deferred pending explicit agreement. Remote #119 remains deferred
until a stable release is available. See the [accepted reviews](../dhf/history/reviews/README.md)
for completed work rather than duplicating their evidence here.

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
The Latch and obsolete MFT diagnostic roots have been retired.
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
   blockers are no longer delivery tasks. The remaining plastic enclosure needs associative
   native Lip/SnapFit/Boss/Rest positions for width/length/wall edits
   (existing #210 placement scope); the current S100 plastic feature API
   documents literal support positions. Verify actual consumer before
   requesting a further upstream change.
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

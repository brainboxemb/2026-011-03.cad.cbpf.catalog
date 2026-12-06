# Repository plan

This file contains unfinished work only. Historical migration evidence is in
[migration-history.md](migration-history.md); model-local verification files
and exact CI/PR records remain the source of acceptance evidence.

## Now — standalone CBPF catalog (#1)

The source SCPF catalog's PR #499 was qualified against accepted S107 source
`bfc300f6c6aced8dbbc8c9f28967f5ee1e4928d0` (library primary run 47639554392,
snapshot/step0107). Consumer full qualification
[47640885711](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47640885711)
passed 42 variants. Imported source `4b5288eb8c54f0a6b47a20b4704e11a11d3142be`
has the identical qualified tree `c79b71bfd163224102e1dc818c4cf8497c00ae42`.

Repository identity was integrated in PR #2. Complete qualification of the
normal main/dev policy, CI and Pages bootstrap before declaring the first
stable catalog release. Independent
permanent source and destination qualification evidence must be retained.
The upstream extended SimpleMFT old-namespace failure is tracked in
[CBPF #530](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/530).
The S107 pin, independent references and model activation remain unchanged.
Model-local CBPF sources move from `forge/` to `cbpf/` under #22; retained
SCPF source stays historical.

Unmerged historical PRs and issues are linked in #1. Finish native sheet metal
and drawing consumers in this repository, not in the original exp lane.

### Current delivery order

1. Wooden HUB75 cabinet #471: corrected thickness binding and all 24 native
   edit/restore states pass 47568537585, 23/23 independent STEP bodies and
   four local bore axes per bracket verified at baseline, edits and reopen.
   V1 is already active. Finish cabinet v2 using common subassemblies and
   independently retained geometry; model-local full checks precede activation,
   with separate changed/impacted dev regression.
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
  not need new Forge APIs. Use S100 public instance() for linked occurrences
  and immutable factory presentation variants where appropriate.
- Use independent retained source geometry, native parameter/edit/reopen
  and ownership/fit checks; no tolerance relaxation or private Forge
  imports. Qualification-only cases never appear as published products.
- Work on dev-targeted branches, using the exact accepted CBPF pin. Keep
  the historical SCPF catalog unchanged. Review genuine upstream blockers in
  existing issues before creating new ones. Do not activate unqualified owners.

## CI follow-up (#10)

- Validate exact promotion receipt reuse through the next real dev-to-main
  promotion; until then do not claim a main publication speedup.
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
- full `dev` -> `main` promotion qualification; main publication builds all
  active owners and reuses only an exact successful promotion receipt, else
  runs full verification;
- `process: false` keeps a model owner discoverable and explicitly selectable
  on a matching work branch while excluding it from automatic/full permanent-lane
  model selection and automatic dependent expansion;
- the CBPF source and CAD runtime pins are owned by root ci.yml;
- generated `build` branch with permanent source scopes;
- Basic / Components / Sub Assemblies / Assemblies taxonomy;
- metadata-driven Display / MFT grouping.

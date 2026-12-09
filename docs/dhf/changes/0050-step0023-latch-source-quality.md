# Change 0050 — Latch model source quality

Step0023, [issue #272](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/272), follow-up to step0021 and related to #133.

## Objective

Make the Latch a readable example of CBPF model authoring. Keep the public assembly and three existing rigid component definitions. Place body construction with its owning component, put build methods first, explain the datums and manufacturing sequence, and remove avoidable duplicate geometry.

## Scope and design impact

Source refactoring only. Preserve the public Latch constructor, group names and transforms, sheet operation order, physical bodies, material choices and fixed geometry. No editable inputs, new component definitions, changed reference files, verification tolerances, upstream pin, process flags, shared CI or publication. Keep the original source-derived coordinates unless equivalent construction is demonstrated.

## Checkpoints

1. Inspect accepted source, exact S128 decorator implementation, ownership and consumer dependencies.
2. Refactor private methods and duplicated rivet profile. Explain developed coordinates and named shared dimensions. Review the diff against the previous authoring operations.
3. Full focused Latch qualification against LA-01–LA-05, including eight independent STEP matches, four flat developments and saved reopen. Qualify affected consumers if identified.
4. Review the source as an engineer unfamiliar with the implementation, then integrate only through the established merge policy and retain exact evidence.

## Acceptance

- Three original group definitions, eight physical bodies, unchanged group frames and materials, four flat developments, zero editable inputs; all existing LA-01–LA-05 limits in the owner verification specification must pass.
- Each physical body constructor belongs to its functional group; high-level methods precede implementation details; one shared rivet profile; no new public helper API.
- Code documents local frames, sheet dimensions, bend sequence and source-derived coordinates. No unverified geometry simplification.
- Independent expected YAML and reference blobs remain byte-identical. Full selected owner qualification and applicable DEV gates succeed at the exact candidate revision.

## Status

Reserved before implementation. Baseline DEV 01c35a9ac6f13a42ea0c32f8d352390ac1737523; step0022 integration qualification and primary CI completed successfully (48289418203, 48289395359); its retrospective remains separate.

Source candidate: S128 decorator instantiates the original Python class and invokes model.build(); private methods do not become component fields. All assembly and subassembly owner dependency lists checked: no declared Latch consumer. Refactoring moves the body builders into their groups, keeps the original developed numeric coordinates (named where shared), uses a signed radial section for both rivets, and keeps sheet cut/fold order. No change to expected YAML or reference assets. Native qualification pending.

First candidate d9f0532: full Latch verification passed in run 48291608887 (CAD build and verification 10.06 s, total build pipeline 22.21 s). A source comparison confirmed all six unchanged body constructors after substitution of aliases and both signed 10-point rivet sections exactly. The second candidate derives the front/rear hinge and bail-hole development from the retained assembled design dimensions and bend allowances, shares the actual pivot datums and pin clearance, and uses the public Rectangle2D for the rectangular opening. Evaluated developed stations and opening boundaries agree with the prior values within 7.105427357601002e-15 mm (floating-point arithmetic); independent native qualification is still required. Preserve the explicitly source-derived 25-degree fold and lobe coordinates rather than introducing an unsupported construction formula. No shared API or infrastructure change.

Accepted on DEV through PR #273. Exact full head 11e6f743bb83544b8ab132085b2afcb669f28c28 passed run 48292271476; merged DEV 8705c653fdf986b98a5517333c721608aa4ce502 has the identical tree. Permanent primary 48292564297, independent scheduler 48292582954 and cleanup 48292568822 passed with no automatically selected model, as required by the existing process-disabled owner policy. See the [final review](../history/reviews/step0023-latch-source-quality.md).

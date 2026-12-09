# Step0023 — Latch model source quality

Accepted on DEV on 2026-12-09. Issue #272, Change 0050, PR #273.

## Result

Latch remains one public assembly with the original three rigid groups
and eight bodies. Base owns its mounting foot, spring and rivet; Handle
owns the folded handle and hinge pin; Bail owns its folded bail and
both pivot rivets. Each class reads from build to private geometry
methods. The shared material helper is last. The two ten-point rivet
profiles now share a single signed radial section.

The second candidate derives the developed pin stations from the
assembled pivot heights, sheet thickness, bend radius and K-factor.
The pin centers, diameters and clearance are shared where the source
design relates them. The rectangular locking opening uses Rectangle2D.
The first candidate's six other body construction methods compare
identically after substituting named aliases; both signed rivet profiles
match the original exactly. The second candidate's calculated stations
and opening boundaries differ from the original by at most 7.11e-15 mm
in numerical arithmetic. Independent CAD qualification is the actual
geometry gate, not these source comparisons.

All LA-01–LA-05 expectations and the independent STEP bytes are
unchanged. No consumer dependency on Latch was declared by assembly or
subassembly owners. The accepted S128 decorator instantiates the
original model class and calls its build; private methods are not
parameter fields. No additional components or parameters are introduced.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline |
| --- | --- | --- | ---: | ---: |
| Structural candidate full | d9f0532d / [48291608887](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48291608887) | Passed | 10.06 s | 22.21 s |
| Design-dimension candidate full | 11e6f743 / [48292271476](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292271476) | Passed, geometry, nominal reopen, eight-body STEP | 10.06 s | 20.26 s |
| DEV primary | [48292564297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292564297) | Passed; no automatically selected owner | — | — |
| DEV independent qualification | [48292582954](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292582954) | Passed; no automatically selected owner | — | — |
| Cleanup | [48292568822](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292568822) | Passed | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact full head 11e6f743bb83544b8ab132085b2afcb669f28c28 and merged DEV
8705c653fdf986b98a5517333c721608aa4ce502 have identical tree
57237c601892be55a83d3c2f0cc5162c7d20b3ac. The full PR run checks all
eight bodies, original group frames, materials, four sheet developments
and nominal saved reopen (zero user edits) against the unchanged contract.
The existing process-disabled flag excludes Latch from automatic DEV
CAD runs; the permanent jobs therefore do not repeat the model build.

## Work review and limits

Issue #272 opened 11:22:54 UTC; implementation request 11:23:38.
Draft PR 11:27:42; first candidate full passed at 11:28:29 (verification
artifact finalized); second full run 11:31:39–11:32:18. Merge policy
comment 11:33:07; DEV merge 11:33:20; permanent qualification completed
11:33:53 and branch cleanup 11:34:02. Elapsed from implementation
request to completed cleanup: 10 min 24 s, including CI and connector
calls; active labor was not independently timed. Two distinct source
candidates, both passed; no failure-driven rerun and no performance
improvement claim. Pipeline differences include runner variation.

The continuous closed outlines and source-specific 25-degree fold
stations and spring curl coordinates were retained. Native sketch
mirror supports copying earlier geometry, but a seam-free equivalent
closed half-outline was not independently demonstrated here. Do not
change sketch topology merely to reduce lines. The retained auxiliary
latch.json ends mid-object at line 1000 and fails JSON parsing; the
immutable blob and original .sc and STEP remain untouched. Recorded
under #72 for a separate provenance correction. This is not a failure
of the STEP-based geometry gate.

## Improvement for subsequent model reviews

The step0021 verification review did not evaluate maintainability
adequately. Review four distinct aspects before accepting subsequent
owners: independent geometry, idiomatic public CBPF construction,
readable source ownership and documentation, and independent efficient
verification. A green build is not sufficient evidence of code quality.
Apply the existing shared Python style and Stepdown Rule, not a second
coding standard. Track real API gaps in #133/upstream. Avoid broad
rewrites, extra model roots, or reference/tolerance changes without
design evidence.

The catalog publication freeze and all process flags remain unchanged.

## Mechanical authoring follow-up — 2026-12-09

Issue #329 exposed shortcomings in the original review. Read the mandatory
Forge authoring skill and the pinned S128 API records and examples before
changing each construction. Replace the signed coordinate-list rivets with
local physical half-sections, principal-axis revolves and public copy,
rotation and placement. Define bail forming from physical straight lengths,
bend radii, angles, K-factor and the inferred 1.3 mm ear offset. Keep the
measured mounting-foot taper station because its independent formed design
dimension is not known. Use named foot/handle dimensions, explicit folds and
Axis.Z for underside drilling. Preserve the existing fixed hole entry and
combined cut rather than inventing unsupported selection or pattern semantics.

| Change / PR | Full run | CAD build and verification | Total build pipeline |
| --- | --- | ---: | ---: |
| 0075 / #335 | 48387643445 | 14.48 s | 25.17 s |
| 0076 / #336 | 48388555814 | 13.01 s | 31.89 s |
| 0077 / #337 | 48389530137 | 13.26 s | 27.86 s |

All three full candidates passed LA-01–LA-05 and the independent original
STEP with the original three groups, eight bodies, four developments and
zero editable parameters. See each change record for the merged revision
and permanent CI, qualification and cleanup receipts; all passed. No
performance improvement is claimed from the separate runner timings.
The locking-spring authoring remains blocked by CBPF #138, now supplemented
with the actual consumer dimensions and desired open-path semantics. The
qualified original spring source remains unchanged. No new milestone, pin,
reference, tolerance, publication or process activation change.

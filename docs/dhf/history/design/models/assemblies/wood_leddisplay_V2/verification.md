# V2 migration verification

Status: maintainer accepted source correction and requested activation on
2026-12-06. Historical STEP remains 25/26 passed; the independently pinned
rear-board correction is required. S108 activation qualification pending.

## Independent design contract

The original SCPF rear board explicitly specifies two open 50 mm deep
R20 rounded recesses aligned to the side handles. Shared V1 geometry is
integrated by #471 / 013517b3. V2 preserves 14 root dimensions, 26 physical
bodies, 30/40/30 lower compartment clear bay proportions, and all eight
thickness-dependent CornerBracket instances. Side handles remain fixed at
local Y=85, Z=162..364, width 30. Only the source's fixed hand-slot constants
are evaluated using num(); editable input expressions are preserved.
The source-derived contract checks bounds, volumes, component identity,
material, interference and local cylinder axes at all 28 edit/restore
states and reopens. Independent CadQuery oracle source is
reference/hand_opening_oracle.py.

## Native results

- 47572942984: isolated unconstrained hand slot (one DOF).
- 47573052835: corrected numeric design constants, 26 closed native bodies;
  first edit passed geometry but reported zero counters (Forge DEV #494).
- 47573184350: all 28 edits and reopened assembly states pass independently
  with observed physical changes. Twenty states report zero counters; four
  parameter pairs report nonzero counters. Remove exceptions from those
  eight states; the other twenty retain the existing #494 tracking.

## Original production artifact mismatch — no reference replacement

Pinned build/main/models/hub75-display2/model.step blob
065d5cdc5837b798c5f762ad589c09982b2a584c has a rectangular RearBoard with
six STEP faces (CLOSED_SHELL #1815, MANIFOLD_SOLID_BREP #1816).
Its SCPF source in main explicitly cuts the two open rounded recesses.
The candidate independently matches the intended cutouts: nominal rear
board 844 x 9 x 374 mm, cutout centers at local X=±392, Z=112/274;
volume 2662194.266447077 mm³ versus 2840904 mm³ for the uncut rectangle.
The expected removed volume is 178709.733552923 mm³. The source and
published artifact therefore disagree; no tolerance change, reference
replacement or activation is authorized by this evidence alone.

The strict comparator now records all independently identifiable
world-space pairs and continues comparisons after a failed match for
diagnostic purposes; the same original gate still fails. Use the resulting
report to confirm whether the discrepancy is limited to the rear board.

## Exact historical discrepancy and independent correction candidate

Run 47573712942 confirmed 25/26 physical body comparisons pass at the
original 0.05 mm / 0.05 mm³ tolerances. Maximum passing deviation is
0.010313716250117167 mm. RearBoard alone differs by exactly 50 mm and
178709.73355292343 mm³, zero regions only in the candidate and two only
in the original reference. The actual original build-plan pins source
02cda9b13966053e248c0cd2316a713636918cd5, production Forge v0.27.0 and
SolidCraft 0.50.0; the archived solidcraft.json includes both rounded
rectangles and the symmetric extrude cut. The exact source rear_board.py
blob is f71fa5277cebc368e5d85b71545f97caaa08a936.

The supplemental rear-board-source-correction.step is a single closed
world-space body reconstructed independently in CadQuery 2.8.0 using
primitive CSG (not exported from the Forge model). It has 18 faces,
volume 2662194.2664470766 mm³ and world bounds [-422,111,82]..[422,120,456].
STEP export/reimport locally preserved volume, face count and validity.
Pinned blob 1ed9ff932287b1ec4dd885362351bff08e37a3ef. The historical STEP
is preserved byte-for-byte; the historical 25/26 result stays separately
visible. A proposed correction contract requires exactly the historical
defect signature, all 25 other pairs unchanged, and an additional strict
native STEP comparison with the independent rear board using the same
tolerances. Unexpected discrepancies are rejected. No activation or
publication until candidate verification and review of this correction.

Focused native candidate 4e559d8a / 47575064430 passed: all 28 saved
edit/restore states, 25/26 unchanged historical pairs, separate strict
rear reference comparison 1.1789325071731582e-10 mm maximum deviation
and zero volume difference, 26 accepted physical body pairs. Historical
status remains failed; corrected source status passed. The independent
CadQuery CSG reimport check found two removed regions of
89354.8667764616 mm³ each, no added material, and zero symmetric difference
between the pinned supplemental STEP and a freshly built oracle. All
nine source-derived side/rear checks passed. The original source- and
artifact-provenance record remains mandatory. This candidate enables
process only on the draft branch to exercise the full catalog gate;
no exp merge or publication is implied.

## Standalone CBPF catalog transfer

Retained model-only candidate from brainboxemb/2026-011-02.cad.solidcraft#472 (head 11dd5160876f528491e144a8425f8764b6a31dad). The new branch is parked. First establish baseline native ownership and geometry at S107. The old PR also changed generic assembly and reference comparators; those changes are not part of this model-only transfer and require separate reconciliation/review before full acceptance. The historical STEP and supplemental independently reconstructed rear reference remain byte-identical. No correction policy or activation is approved by this transfer.

## S107 full diagnostic and current-dev reconciliation

Run 47650884943 at 72168294670fe333894953ac062cc17693627879 passed the full selected V2 native build, all 166 build-module tests, the 28 existing edit/restore states and the historical discrepancy/correction contract. Native time 400.69 s; host pipeline 418.84 s. This run includes the separately transferred generic comparator/assembly checks, not just the model-only baseline. The original historical reference remains discrepant; the supplemental source correction is diagnostic until reviewed. The current dev qualification architecture is now incorporated without changing model geometry, parameters, tolerances or any STEP reference. All existing 28 edited reopens are retained for this reconciliation; process:false remains mandatory pending acceptance.

Current-dev full native reconciliation run 47660502386 at a6005fa0 passed
170 build-module tests, all 28 physical edit/restore states and all 28
edited reopens, 26 closed bodies and 14 native root parameters. Native
442.77 s, host pipeline 457.99 s. The historical STEP still has exactly
25/26 passing pairs (worst passing deviation 0.010313716250117167 mm).
Rear body alone: 50 mm deviation, 178709.73355292343 mm³ missing material;
independent supplemental STEP strict comparison passed at
1.1789325071731582e-10 mm. No geometry, pin, tolerance or reference changed.
The original SCPF rear_board.py blob f71fa5277cebc368e5d85b71545f97caaa08a936
was fetched directly from Git and independently reviewed: opening_depth=50,
opening_radius=20, opening_bottom=92, opening_top=294, two rounded rectangle
cuts extending past each side, then subtraction. This establishes that the
missing recesses are a historical artifact discrepancy, not an invented new
geometry feature. The original reference remains visibly failed; no
publication until explicit correction acceptance and integration review.

Following the accepted representative persistence policy, retain all 28
physical state assertions, but exercise seven distinct edited reopens:
wood thickness (coupled board/bracket bores), corner radius (fillets),
opening width (rear opening axes), panel recess (placement), rear board
thickness, lower compartment height (V2-specific layout), and final restored
side panel depth. Previous full 28/28 persistence runs are retained as
historical evidence. The new selection is a separate focused candidate;
no reduction of STEP comparisons or geometry checks is proposed here.

## Maintainer acceptance — 2026-12-06

The maintainer explicitly accepted the source-backed rear-board correction
and requested publication. Preserve both immutable STEP blobs, original
failure signature, and strict corrected comparison. S107 run 47661448082
passed all 28 physical edit/restore states and seven representative edited
reopens (365.01 s native, 379.83 s host). Reconcile on accepted S108 dev
without geometry or tolerance changes; activate only via successful full
selected-owner qualification and permanent dev regression. Generic verifier
changes retain existing strict default behavior. Report actual completion
and timings only after integration.

## Linked definition comparison prototype (#10; not yet accepted)

S115 direct diagnostic run 47798027798 passed all 26 physical reference
pairs through the existing 25 strict matches plus the independent
rear-board source correction. It observed 11 linked definition pairs
and constant relative rigid transforms, including a singleton rear-board
defect. The prototype preserves the exact historical mismatch and separate
source correction as direct comparisons. Reuse for other groups requires
unique strict world bounds/volume matching after removing only the known
defect, native linked identity and constant rigid pose; any ambiguity,
additional mismatch or non-singleton correction falls back to all direct.
Tolerances, sample spacing, original reference and correction blobs remain
unchanged. Qualification and sampling invariance review are still required.

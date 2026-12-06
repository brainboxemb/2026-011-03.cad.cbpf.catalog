# FlexBenchDog — S100 first native candidate

The production source and camera metadata remain authoritative. The existing
main STEP blob `cc7f2b938d999d4d460faeb823d158f07a5512b9` is retained
byte-for-byte as an independent geometric reference, not generated from the
candidate.

Preserve the worktop datum Z=0, 20 mm insertion and working heights,
native joined cone, three chamfers, two intersecting flex slots, four
material-side fillets and nine independently recessed logo strips. Five
editable dimensions retain the original nominal values and use the mm suffix.
No physical material or fit claim is added.

This is a focused execution probe only: `process: false` remains. Before
activation, require independent STEP comparison, closed-body measurements
and saved edit/reopen/restoration checks for the five input dimensions,
including slot edge persistence. Derive volume from the retained production
reference, not the candidate. Keep physical elastic preload/print behavior
outside geometric parity. No new upstream issue or private API workaround.

## First probe and independent edit oracle

Run 47562930385 failed during native execution: the composite TOP selector
requires one exact top face. Restore the original public point selection for
that circular chamfer; no geometry substitution. The initial cross fillet
uses the original four coordinate picks. Parameter persistence remains to be
proven, especially the slot width and head diameter edits.

The expected default and ten single-edit/restoration states are derived
independently from the production source using CadQuery 2.8.0 / OCCT, not
from the Forge candidate. The source reconstruction gives one valid closed
solid, bounds ±11 mm in X/Y and ±20 mm in Z, and default volume
11711.202666879943 mm³. Reference STEP comparison is a separate strict
requirement (0.05 mm / 0.05 mm³). If this source-derived oracle disagrees
with the original STEP, investigate the source chamfer/fillet semantics;
do not relax the tolerance. The candidate remains process-disabled.

Focused run 47563235919 passed on 9d4032f4: all five native inputs,
ten edit/restore states, two cylinders, native cone, three chamfers,
one fillet and eleven extrusions. Native volume 11711.202666878050 mm³;
independent production STEP volume 11711.202666878047 mm³. Local
CadQuery source oracle differs by less than 0.000000002 mm³. Native
9.27 s; host 28.05 s. The exact source STEP comparison passed without
a relaxed tolerance. Enable only in the candidate and run the complete
active catalog after reconciling the Wall Hook integration. Preserve STL
and underside camera requirements. Name the initial body FlexBenchDog
rather than the generic primitive name Cylinder; no geometry change.

The independent source reconstruction is reproducible with optional
CadQuery 2.8.0 via `python reference/independent_oracle.py` from the model
owner directory. It is not imported by the Forge model or required by CI.

## Issue #74 — authoring refactor candidate

The Free model uses one symbolic cross contour in place of two rectangular
cuts. The six outer logo strokes and three spokes are explicit native
profiles rather than a segment table and procedural vector helper. The
three vertical strokes are rectangles; the six diagonal strokes retain
exact square-ended coordinates. Existing independent STEP, volume, five
inputs and edit/restore assertions remain unchanged. The expected extrusion
count changes from eleven to ten. Native qualification is pending.

Installed is not yet a qualified representation: the stem must deflect
inward while preserving material and the unsplit root. A smaller cone or
bore cut is not elastic deformation. No Installed STL or claimed fit is
introduced by this Free-only candidate. General nested polygon regions
are outside the documented S108 native extrusion contract; keep the nine
individual logo cuts until a simpler equivalent is demonstrated.

## Issue #74 — single-logo-sketch candidate (second revision)

The first revision's CI 47675937445 reported success, but the nine separate
logo sketches do not satisfy the maintainer's authoring requirement. This
revision replaces them with one explicit sketch containing the outer artwork
boundary and three inner islands; one region point selects the engraved
wireframe. The fixed contours were obtained by planar union of the original
nine square-ended 0.6 mm strips (Shapely, 1e-9 mm precision; area
21.00493213396 mm²). No artwork design change is intended. Existing STEP
and volume assertions remain mandatory. Expected extrusions: cross and logo,
two total. General nested polygon regions are not currently documented as
qualified, so this is a native feasibility candidate, not an accepted model.

The global Free/Installed state must use a final suppressible deformation
operation with material conservation and continuous roots. CBPF #572 tracks
this missing public operation. The production Free model remains the sole
root and STL source until the Installed feature is proven. No nominal cone
substitution and no material-removing cut are introduced.

## Maintainer decision — simple Installed representation

Supersedes the previous deformation requirement in this file. Installed is
an assembly-fit representation, not elastic mechanics. Drive the existing
native Cone base diameter with `hole_diameter_mm + interference_mm * (1 - installed)`.
Free=0 retains the original manufacturing geometry and reference; Installed=1
makes the stem nominally cylindrical. The five manufacturing dimensions
remain independently editable. Use one native configuration row Normal and the independent Installed
checkbox drive, disabled by default (Free for STL). No new CBPF morph API is required. Native switching, chamfer
persistence at equal cone diameters, and save/reopen still require evidence.

The maintainer clarified that Installed is a checkbox, not a second row.
Use the already qualified CBPF `drives={"Installed": (installed, 1)}`
contract, as in `test_public_free_installed_clamp_ring`. The default Normal
row always contains zero; the enabled drive overrides it with one. Verify
unchecked → checked → unchecked and save/reopen, not row switching.

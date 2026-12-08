# Bolted Flange — Verification plan

*Draft for review. The acceptance limits are proposed; the existing tests still use their current, stricter limits.*

## 1. Model description

The model is a round mounting flange with a raised cylindrical hub in
its centre. The flange is a circular plate, 100 mm in diameter and
10 mm thick. The hub is 44 mm in diameter and projects 16 mm above the
plate. A 24 mm bore runs through the centre of both. Six 9 mm mounting
holes pass through the plate on a 70 mm bolt circle.

The plate and hub form one solid. The model has eight adjustable
parameters. This plan checks the nominal geometry and its response to
parameter changes.

## 2. Expected geometry

The flange is centred at X=Y=0 with its bottom at Z=0. The hub sits
on top of the flange. The first mounting hole lies on +X.

| Design parameter | Symbol | Nominal | Changed |
| --- | --- | ---: | ---: |
| Flange diameter | D | 100 mm | 110 mm |
| Flange thickness | t | 10 mm | 12 mm |
| Hub diameter | H | 44 mm | 48 mm |
| Hub height | h | 16 mm | 20 mm |
| Central bore diameter | B | 24 mm | 26 mm |
| Mounting hole diameter | d | 9 mm | 10 mm |
| Bolt circle diameter | P | 70 mm | 76 mm |
| Number of mounting holes | n | 6 | 8 |

### Overall dimensions

The overall height is t + h: nominal 10 + 16 = 26 mm; changed
12 + 20 = 32 mm.

| Expected measurement | Nominal | Changed |
| --- | --- | --- |
| Bounding box (X × Y × Z) | 100 × 100 × 26 mm | 110 × 110 × 32 mm |
| Bottom Z | 0 mm | 0 mm |
| Flange top Z | 10 mm | 12 mm |
| Hub top Z | 26 mm | 32 mm |

### Mounting hole positions

The bolt circle radius is P/2. The angular spacing is 360°/n.
For the nominal model these are 35 mm and 60°. For example, the
second hole centre is:

- X = 35 × cos(60°) = 17.5 mm.
- Y = 35 × sin(60°) = 30.31089 mm.

Use the same calculation at angles 0°, 60°, 120° and so on. For the
changed model use radius 38 mm and angular spacing 45°.

| Hole | Nominal centre (X, Y), mm | Changed centre (X, Y), mm |
| --- | --- | --- |
| 1 | (35, 0) | (38, 0) |
| 2 | (17.5, 30.31089) | (26.87006, 26.87006) |
| 3 | (−17.5, 30.31089) | (0, 38) |
| 4 | (−35, 0) | (−26.87006, 26.87006) |
| 5 | (−17.5, −30.31089) | (−38, 0) |
| 6 | (17.5, −30.31089) | (−26.87006, −26.87006) |
| 7 | — | (0, −38) |
| 8 | — | (26.87006, −26.87006) |

### Material volume

Calculate the volume from the design dimensions using the cylinder
formula V = π × radius² × height. Add the flange and hub volumes,
then subtract the central bore and mounting holes.

| Volume component | Nominal calculation | Nominal mm³ | Changed calculation | Changed mm³ |
| --- | --- | ---: | --- | ---: |
| Flange | π × 50² × 10 | 78,539.82 | π × 55² × 12 | 114,039.81 |
| Hub | π × 22² × 16 | 24,328.49 | π × 24² × 20 | 36,191.15 |
| Central bore | −π × 12² × 26 | −11,762.12 | −π × 13² × 32 | −16,989.73 |
| Mounting holes | −6 × π × 4.5² × 10 | −3,817.04 | −8 × π × 5² × 12 | −7,539.82 |
| **Material volume** | **27785 × π** | **87,289.15** | **40012 × π** | **125,701.41** |

For other parameter values use:

`V = π/4 × [(D² − B² − n × d²) × t + (H² − B²) × h]`

Use the unrounded calculated values for comparisons. All expected
values come from the specified inputs, not the generated CAD geometry.

## 3. Verification method

Inspect the native SolidCraft document. Body and face measurements
give the dimensions directly without exporting a STEP file.
A top-view image cannot establish hole depth.
See the [general verification strategy](../../../../docs/dhf/architecture/verification-strategy.md).

The build system opens a CBPF Forge session connected to SolidCraft.
In this session, `engine` is the Forge instance. Its
`engine.measure()` method measures the bodies in the active document.
Face and ray inspection commands are sent to the same SolidCraft
document through the backend connection. No second CAD model is needed
for inspection.

| Check | How to verify | Pass criterion |
| --- | --- | --- |
| BF-01 Flange | Inspect the outer cylinder and bottom and flange-top planes. | Diameter D, thickness t, centre (0,0) and bottom/top Z=0/t within 0.01 mm. |
| BF-02 Hub | Inspect the hub cylinder and its base and top. | Diameter H, height h, centre (0,0) and base Z=t within 0.01 mm; top Z=t+h within 0.02 mm. |
| BF-03 Central bore | Measure the bore cylinder and check its passage along the Z axis. | Diameter B and centre (0,0) within 0.01 mm; bottom Z=0 within 0.01 mm; top Z=t+h and length within 0.02 mm; open through. |
| BF-04 Mounting holes | Count the holes, measure their diameters, check their centres and passages. | Exactly n holes; diameter d, centre positions, bolt circle diameter P, end Z positions and length t within 0.01 mm; all open through. |
| BF-05 Solid and volume | Measure the body and inspect the boundary for unwanted geometry. | One closed solid; X and Y bounds −D/2 to +D/2 within 0.01 mm; bottom Z=0 within 0.01 mm; top Z=t+h within 0.02 mm; no unintended cuts or additions; volume within the specified limit. |
| BF-06 Parameter changes | Change the native parameters and rebuild. Read back their values and units, then repeat BF-01–05. | Requested values applied, unchanged parameters retained, all geometry checks pass. |

For cylinder axes, compare XY positions at both end planes using
the distance to the expected position.

### Inspection commands

The following pseudocode describes one inspection of the active model.
The names in parentheses are the corresponding existing inspection
operations, not a new programming interface.

```text
Measure bodies (engine.measure())
Inspect faces of the measured body (model.faces)
Compare bounds, volume, cylinder diameters, axes and lengths
Check for unexpected boundary geometry
Check the central bore and each mounting hole (view.pick)
Record BF-01 through BF-05
```

For a complete cylindrical wall, its length is surface area divided by
circumference. Its ends are the axial centroid ± half that length.
Use boundary measurements if the wall is not known to be complete.
The expected boundary consists of two outer cylinders, the central bore,
n mounting bores and horizontal planes at Z=0, t and t+h. Multiple faces
on the same surface are allowed. Check each bore axis from both ends
with rays; there must be no obstruction. The wall inspection also
checks the dimensions of each passage.

### Acceptance limits

The proposed volume limits are ±126 mm³ nominal and ±161 mm³ changed.
For each intermediate case, calculate the largest volume change
when the six volume-related dimensions vary by ±0.01 mm, keeping
the hole count fixed, and round up to a whole mm³.
Use volume together with the shape checks. These are digital CAD
verification limits, not manufacturing tolerances.

## 4. Test cases

### TC-01 — Nominal geometry

**Precondition:** a fresh CAD document, with the model source available.

**Procedure:**

1. Set the eight parameters to the nominal values in section 2.
2. Build the model and save the nominal native document for the edit tests.
3. Inspect the active document using BF-01–05 in section 3.

**Expected result:** one closed solid, the specified flange and hub,
one central through bore and six through mounting holes.
Overall height 26 mm; volume 87,289.15 mm³ within ±126 mm³.
All measurements and positions meet section 3.

**Postcondition:** retain the nominal document unchanged as the starting
point for TC-02, TC-03 and TC-04.

### TC-02 — Cumulative parameter changes

**Precondition:** open the saved nominal document from TC-01. The eight
native parameters have the nominal values.

**Procedure:** change one parameter per row, retaining all changes
from previous rows. After each change, rebuild and perform BF-06,
including BF-01–05. Use the complete requested input state to calculate
all expected dimensions and positions from section 2.

| Case | Change | Height mm | PCD mm / holes | Volume mm³ | Volume limit mm³ |
| --- | --- | ---: | ---: | ---: | ---: |
| TC-02.01 | Flange thickness (t) → 12 mm | 28 | 70 / 6 | 101,328.93 | ±132 |
| TC-02.02 | Hub height (h) → 20 mm | 32 | 70 / 6 | 105,601.50 | ±136 |
| TC-02.03 | Bolt circle diameter (P) → 76 mm | 32 | 76 / 6 | 105,601.50 | ±136 |
| TC-02.04 | Mounting-hole count (n) → 8 | 32 | 76 / 8 | 104,074.68 | ±138 |
| TC-02.05 | Mounting-hole diameter (d) → 10 mm | 32 | 76 / 8 | 102,642.12 | ±139 |
| TC-02.06 | Central bore diameter (B) → 26 mm | 32 | 76 / 8 | 100,128.84 | ±138 |
| TC-02.07 | Hub diameter (H) → 48 mm | 32 | 76 / 8 | 105,909.37 | ±142 |
| TC-02.08 | Flange diameter (D) → 110 mm | 32 | 76 / 8 | 125,701.41 | ±161 |

**Expected result:** all eight steps pass. The final model has the
changed dimensions from section 2, including eight mounting holes,
32 mm overall height and 125,701.41 mm³ volume.

**Postcondition:** the saved nominal document is unchanged. The next test
opens it again; the edited state is not saved.

### TC-03 — Individual parameter changes

**Precondition:** before each row, reopen the saved nominal document
from TC-01. All parameters start at their nominal values.

**Procedure:** change only the listed parameter, rebuild and perform
BF-06, including BF-01–05. All other parameters must remain nominal.
The flange-thickness-only case is already covered by TC-02.01.

| Case | Change | Height mm | PCD mm / holes | Volume mm³ | Volume limit mm³ |
| --- | --- | ---: | ---: | ---: | ---: |
| TC-03.01 | Hub height (h) → 20 mm | 30 | 70 / 6 | 91,561.72 | ±131 |
| TC-03.02 | Bolt circle diameter (P) → 76 mm | 26 | 76 / 6 | 87,289.15 | ±126 |
| TC-03.03 | Mounting-hole count (n) → 8 | 26 | 70 / 8 | 86,016.81 | ±128 |
| TC-03.04 | Mounting-hole diameter (d) → 10 mm | 26 | 70 / 6 | 86,393.80 | ±127 |
| TC-03.05 | Central bore diameter (B) → 26 mm | 26 | 70 / 6 | 85,247.12 | ±126 |
| TC-03.06 | Hub diameter (H) → 48 mm | 26 | 70 / 6 | 91,913.58 | ±130 |
| TC-03.07 | Flange diameter (D) → 110 mm | 26 | 70 / 6 | 103,782.51 | ±145 |

**Expected result:** each of the seven independent edits passes the
geometry and parameter checks. Use section 2 to calculate any remaining
expected dimensions and hole positions for each case.

**Postcondition:** the saved nominal document is unchanged. The next row
opens it again; the edited state is not saved.

For both edit tests, the procedure can be expressed as pseudocode:

```text
Open nominal document
For each specified change:
    Change native parameter (parameters.change)
    Check the updated parameter values (parameters.list)
    Calculate expectations from the requested values
    Inspect the updated model as in section 3
    Record BF-01 through BF-06
```

For TC-03, reopen the nominal document before every change.
The edit tests use the same running SolidCraft session. They open the
nominal document once for TC-02 and once for each row in TC-03.
The changed geometry is checked in memory; the edited documents are
not saved or reopened.

### TC-04 — Regression test

**Precondition:** open the saved nominal document from TC-01.

**Procedure:** change all eight parameters to the Changed column in
section 2 in a single native parameter transaction. Rebuild once and
perform BF-06, including BF-01–05.

```text
Open nominal document
Change all eight parameters together (parameters.change)
Read back the eight parameter values (parameters.list)
Inspect the changed geometry as in section 3
Record BF-01 through BF-06
```

**Expected result:** the changed geometry in section 2, including eight
10 mm through holes on a 76 mm bolt circle, a 26 mm central through bore,
32 mm overall height and 125,701.41 mm³ volume within ±161 mm³.
All applicable checks in section 3 must pass.

**Postcondition:** the saved nominal document is unchanged. The edited
state is not saved.

## 5. When to run each test

The full model test checks independent parameter changes and their
interaction. Routine regression checks that the already qualified
model still builds and can be edited. It does not need to repeat every
individual parameter change.

| Activity | Test cases | Inspected states | Edit transactions |
| --- | --- | ---: | ---: |
| Normal build | TC-01 | 1 | 0 |
| Full model test | TC-01, TC-02, TC-03, TC-04 | 17 | 16 |
| Routine regression | TC-01, TC-04 | 2 | 1 |

Run the full model test for a new model, when its design or tests change,
or when previous qualification evidence is missing. The full test also
runs TC-04 so the shorter regression case is qualified. The final geometry
is checked twice: once after the sequential changes and once after the
combined change.
A combined edit does not prove that every parameter can be changed
independently; that is the purpose of the full model test.

The routine DEV regression runs full tests for directly changed model
owners and the shorter regression tests for unchanged affected consumers.
Models without a separate regression case keep their full tests.
A CAD toolchain version update without other changes runs regression.
Changes to shared test infrastructure or other project settings require
full qualification. Stable promotion still requires full qualification.
The proposed numerical limits in this plan are not yet in use.

## 6. Results

Record the test case, check ID, expected value, measured value,
acceptance limit and PASS/FAIL. The model passes when all checks
required for the selected activity pass.

Design dimensions: [model description](../model.yml).

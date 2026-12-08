# Bolted Flange — Verification plan

*Draft for review. The acceptance limits below are proposed.*

## 1. Purpose

Verify that the flange has the specified dimensions, hole pattern and
material volume, and that changing its parameters produces the correct
geometry. The flange and hub form one closed solid without unintended
cuts or additions.

## 2. Expected geometry

The flange is centred at X=Y=0 with its bottom at Z=0.
The hub sits on top of the flange. The central bore passes through both.
The mounting holes pass through the flange, with the first hole on +X.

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

| Derived quantity | Nominal | Changed |
| --- | ---: | ---: |
| Overall height | 26 mm | 32 mm |
| Hole spacing angle | 60° | 45° |
| Material volume | 87,289.15 mm³ | 125,701.41 mm³ |

Calculate the expected values from the specified dimensions, not from
the generated CAD model:

- Overall height: t + h.
- Hole centre i: (P/2 × cos(360° × i/n), P/2 × sin(360° × i/n)), for i = 0 to n−1.
- Volume: π/4 × [(D² − B² − n × d²) × t + (H² − B²) × h].

The volume formula adds the flange and hub and subtracts the central
bore and mounting holes. Use the formula for comparisons, not the
rounded values in the table.

## 3. Verification method

Inspect the native SolidCraft model. Direct measurements and face
inspection can check the dimensions and hole positions without exporting
a STEP file. A picture alone cannot establish hole depth. See the
[general verification strategy](../../../../docs/dhf/architecture/verification-strategy.md).

| ID | Check | How to verify | Pass criterion |
| --- | --- | --- | --- |
| BF-01 | Flange | Measure the outer cylinder diameter and the bottom and top planes. Check that the cylinder is centred at the origin and spans Z=0 to t. | Diameter, thickness and positions within 0.01 mm. |
| BF-02 | Hub | Measure the outer cylinder diameter, axis and height above the flange. | Diameter, height and positions within 0.01 mm; top Z within 0.02 mm. |
| BF-03 | Central bore | Measure the inner cylinder and check its axis and full length from Z=0 to t+h. Check that the bore is open through the part. | Diameter and axis position within 0.01 mm; length within 0.02 mm; open through. |
| BF-04 | Mounting holes | Count the holes, measure each diameter and compare its axis with the calculated XY centre. Check each bolt circle diameter and through passage from Z=0 to t. | Exact count; diameters, lengths and positions within 0.01 mm; every hole open through. |
| BF-05 | Solid and volume | Measure body count, closure, bounding box and material volume. Check the faces for unexpected holes, cuts or additions. | One closed solid; XY bounds ±D/2 within 0.01 mm; bottom Z=0 within 0.01 mm; top Z=t+h within 0.02 mm; no unexpected geometry; volume within the limit below. |
| BF-06 | Parameter changes | Change the native parameters, rebuild and repeat BF-01–05. Check the parameter values and units against the requested inputs. | All requested values applied; all geometry checks pass. |

Use three native inspection commands for each model state:

1. `engine.measure()`: measure body count, closure, bounds and volume.
2. `model.faces`: inspect cylinders and planes. Check the cylinder axes
   at both end planes, and compare hole centres by XY distance.
   For a complete cylindrical wall, calculate its length from
   surface area / circumference and locate its ends using its axial
   centroid. Check the actual boundaries where this calculation is
   insufficient. Expect two outer cylinders, one central bore, n
   mounting bores and horizontal planes at Z=0, t and t+h. Reject
   unexpected boundary geometry; split faces on the same surface are allowed.
3. `view.pick`: check the bore axes from both ends for obstructions.
   Combine this with the wall measurements to check the through passages.

The proposed volume limits are ±126 mm³ nominal and ±161 mm³ changed.
For any other test state, calculate the maximum volume difference
when each specified diameter and height varies by ±0.01 mm; round up
to a whole mm³. Volume is an additional check, not a substitute for
checking the actual shape. These limits are for CAD verification,
not manufacturing tolerances.

## 4. Test cases

| Case | Procedure |
| --- | --- |
| Nominal | Build with the nominal inputs and perform BF-01–05. |
| Cumulative edits | Open the nominal native document. Change t, h, P, n, d, B, H and D in that order to the changed values. Check BF-06 after each edit, retaining preceding changes. |
| Individual edits | Reopen the nominal document for each of the seven other inputs (h, P, n, d, B, H and D). Change only that input and check BF-06. The first cumulative edit already covers t alone. |

Calculate the expected dimensions, hole positions and volume for each
requested state using section 2. Run the nominal checks in baseline
verification; include the edit cases in focused/full verification.

## 5. Results

Record the case, check ID, expected result, measured result, acceptance
limit and PASS/FAIL. The model passes when all applicable checks pass.

Design dimensions: [model description](../model.yml).

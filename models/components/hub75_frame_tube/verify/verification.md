# HUB75 Frame Tube — design verification

## Design intent and independent basis

Annular aluminium tube along world X, centered on the origin. Independent cross-sectional area π(5²−4²), extruded symmetrically; outer/inner radii 5/4 mm and an open bore throughout the length.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| HT-01 | One closed solid, nominal bounds (−180,−5,−5)..(180,5,5), volume 10178.760197630929 mm³; errors ≤0.0001 mm and ≤0.01 mm³. | Nominal and edited measurement. |
| HT-02 | Both full-sweep coaxial cylindrical walls span ±length/2, radii 5 and 4, inner bore clear along X. | Nominal and each edited wall/ray check. |
| HT-03 | One public length_mm=360; Aluminium 2.7 g/cm³, #C4C8CB and one nominal extrusion. | Parameter table, presentation and nominal commands. |

## Coverage and limitations

Three cumulative length transactions 300,500,360 mm. Exact bounds, annular volume, walls, through-axis and presentation checked each time; no edited save/reopen asserted.

Exact current expectations reside in the adjacent expected YAML and behavioral Python files. Baseline verifies nominal geometry; focused/full run behavioral checks; full includes declared references. Numeric tolerances are verification limits, not manufacturing tolerances. See [verification guide](../../../../docs/verification.md).

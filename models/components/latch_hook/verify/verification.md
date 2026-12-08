# Latch Hook — design verification

## Design intent and independent basis

The original native contour fixes R5 arcs and tangent endpoints. Independent formed volume derives from the outline plus two circular segments, minus mounting circles, times thickness, with bend mid-surface/neutral-axis allowance correction. Original production STEP is the independent geometric reference.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| LH-01 | One closed body, min (0,−12,0), max (20,12,10.5), volume 966.4232651134778 mm³; errors ≤0.0001 mm and ≤0.05 mm³. | Nominal YAML. |
| LH-02 | Two mounting holes radius 2.15 mm at (5,−7),(5,7). One sheet base, physical two-profile cut, one fold; no annotation-only perforate or combine. | Native hole-center and command checks. |
| LH-03 | Galvanized steel, density 7.85, #B7BDC2. | Native presentation. |
| LH-04 | Production STEP ddba3a5ee6ced117a103a03bdf0045e853c694e3; ≤0.05 mm and ≤0.05 mm³, spacing 0.25 mm. | Full nominal reference comparison. |

## Coverage and limitations

Fixed geometry. No declared parameter-edit or joint test. Existing standalone reusable component evidence does not establish a moving latch assembly or fabricated-part fit.

[Executable nominal contract](model.expected.yml) owns exact numeric expectations. Numeric tolerances are verification limits, not manufacturing tolerances. See [verification guide](../../../../docs/verification.md).

## Historical evidence

[Original record](../../../../docs/dhf/history/design/models/components/latch_hook/qualification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/latch_hook/verify/qualification.md)), retained unchanged.

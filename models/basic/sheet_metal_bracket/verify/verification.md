# Sheet Metal Bracket — design verification

## Design intent and independent basis

Original independent production STEP and retained native sheet rule/recording establish blank, flanges and inward hem. Coupled long-flange intersection moves by 5/tan(60°) for a 5 mm height change; hem adds 60×2×2 mm³. Angle tests establish changed volume and restore, not complete changed-solid parity. Bend allowance follows radians(angle)×(radius+2K).

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| SM-01 | One closed body, min (−2.005,0,−2.01), max (133.378113837,60,30), volume 30855.259738563425 mm³; errors ≤0.0001 mm, ≤0.05 mm³. | Nominal and edited restores. |
| SM-02 | Production STEP blob c6323c6ebe53cfcdc5f5af10e0578235ab646326; ≤0.05 mm and ≤0.05 mm³, spacing 0.5 mm. | Full nominal reference comparison. |
| SM-03 | Width/depth extension moves corresponding maximum by added dimension; long flange +5 gives Z=35 and X extension 5/tan(60°). Volume grows; hem +2 adds 240 mm³ with unchanged bounds; end flange +2 retains minima and Y max. | Paired edits. |
| SM-04 | Thickness 2→2.5 grows volume and negative Z, edited reopen retains parameters and geometry; bend radius 2→2.5 exposes 2.5/4.5 mm cylinders; angle changes alter volume and restore. | Native edit and persistence checks. |
| SM-05 | K=0.44→0.45→0.44, four bends 90°,90°,60° up and 180° down; radii 2,2,2,0.005 mm; 2 mm material; bend allowance as above within 0.0001 mm; K error ≤1e−8. | Native rules and flat pattern. |
| SM-06 | Ten public inputs and nominal three flange, one hem, zero fold/perforate, one rule. | Native table and YAML. |

## Edit coverage and limitations

Ten independent edit/restore pairs (20 transactions): width 125/120, depth 65/60, long height 35/30, hem 10/8, end height 22/20, thickness 2.5/2, end angle 65/60°, long angle 85/90°, radius 2.5/2, K 0.45/0.44. Only thickness includes an edited reopen. Flat-pattern assertions are not a manufacturing drawing.

[Nominal executable contract](model.expected.yml) and [behavioral tests](model.verify.py) define exact current numeric expectations. Baseline checks nominal conditions; focused/full run behavioral checks; full includes declared reference comparisons. Numeric tolerances are inherited verification limits, not manufacturing tolerances.

## Historical evidence

[qualification.md (retained original)](../../../../docs/dhf/history/design/models/basic/sheet_metal_bracket/qualification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/sheet_metal_bracket/verify/qualification.md)). These are historical evidence, not current requirements. See the [verification guide](../../../../docs/verification.md).

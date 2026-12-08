# Rounded Plate — design verification

## Design intent and independent basis

Area = length × width − (4−π) × fillet² − 4π(d/2)². Multiply by thickness for volume. The independent formula and hole coordinates express the accepted production shape; positions and volume both matter because a shifted bore does not alter volume.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| PL-01 | Single closed plate centered in XY on Z=0; nominal 100×60×10 mm; coordinate error ≤0.0001 mm. | YAML and each edit. |
| PL-02 | Four R2 vertical fillets and four Ø8 holes; nominal volume 57955.04440784613 mm³, error ≤0.01 mm³. | Independent analytic volume. |
| PL-03 | Four hole centers at (±35, ±15) mm; edited centers follow half the X/Y spacing, with radius d/2 and clear axial through paths over the full thickness. | Nominal hole-center map, edited wall and center checks. |
| PL-04 | Seven named mm inputs; one native box, fillet, hole and rectangular pattern at nominal. | YAML and parameter-table checks. |

## Edit coverage and limitations

Three cumulative edits: thickness 12 mm, X spacing 60 mm, Y spacing 40 mm. Six independent edits: length 110, width 70, fillet 3, hole diameter 10, X spacing 60 and Y spacing 40 mm. All nine states check bounds, volume and bore geometry. The initial cumulative edit isolates thickness.

[Nominal executable contract](model.expected.yml) and [behavioral tests](model.verify.py) define the exact current numeric expectations. Baseline checks nominal conditions; focused/full run the behavioral suite. Numeric tolerances are inherited verification limits, not manufacturing tolerances. The native probe opens the saved nominal state for each independent sequence and retains cumulative edits in memory; no edited persistence check is claimed unless explicitly implemented.

## Historical evidence

[Original qualification note](../../../../docs/dhf/history/design/models/basic/plate/verification.md) (unchanged); its original relative paths and historical claims refer to [the pre-i002 revision](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/plate/verify/verification.md). Current runner semantics: [verification guide](../../../../docs/verification.md).

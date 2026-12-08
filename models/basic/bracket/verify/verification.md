# L Bracket — design verification

## Design intent and independent basis

The flange and vertical leg share a thickness; the extrusion spans the total width about Y=0. The independent section area is t × (length + height − t) − (1 − π/4) × fillet². Volume is width × section area minus two cylindrical holes of radius d/2 through thickness t. The nominal dimensions and accepted centered geometry come from the retained production model and the maintainer-approved Y translation.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| LB-01 | Single closed L-section centered on Y; nominal bounds (0,−30,−30) to (40,30,0), coordinate error ≤0.0001 mm. | YAML and all edited states. |
| LB-02 | Extruded L-section with R2 outer fillet and two Ø8 through holes. Nominal volume 22385.309769726144 mm³, error ≤0.01 mm³. | Analytic volume, nominal and edits. |
| LB-03 | Hole centers at X=25, Y=±15; symmetric edge offset remains width/2 minus hole_offset_mm. Edited bores span −thickness to 0 along Z; radius is half the input diameter, with clear through axes. | Nominal hole centers; edited cylindrical walls and hole-center checks. |
| LB-04 | Eight mm user parameters, no independent derived Y input; one extrusion, one fillet and two holes in nominal native history. | YAML and native parameter probe. |

## Edit coverage and limitations

Seven cumulative native edits: length 45, width 70, thickness 8, hole diameter 10, edge offset 20, hole X 28 and fillet 3 (mm). Each state is checked against the formula, bounds and holes. Height is a nominal parameter but has no dedicated edit in the current suite.

[Nominal executable contract](model.expected.yml) and [behavioral tests](model.verify.py) define the exact current numeric expectations. Baseline checks nominal conditions; focused/full run the behavioral suite. Numeric tolerances are inherited verification limits, not manufacturing tolerances. The native probe opens the saved nominal state for each independent sequence and retains cumulative edits in memory; no edited persistence check is claimed unless explicitly implemented.

## Historical evidence

[Original qualification note](../../../../docs/dhf/history/design/models/basic/bracket/verification.md) (unchanged); its original relative paths and historical claims refer to [the pre-i002 revision](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/bracket/verify/verification.md). Current runner semantics: [verification guide](../../../../docs/verification.md).

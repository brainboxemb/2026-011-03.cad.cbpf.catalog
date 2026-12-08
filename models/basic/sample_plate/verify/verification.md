# Sample Plate — design verification

## Design intent and independent basis

Original production STEP and drawing/replay define the 80×50×8 mm R6 plate, two Ø8 through holes spaced width−24, Ø24×14 boss and Ø12 central through bore. Independent volume = (w×d − (4−π)×6² − 2π×4² − π×6²)×t + 14π×(12²−6²).

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| SP-01 | One closed body; nominal bounds (−40,−25,0) to (40,25,22), coordinate error ≤0.0001 mm. | YAML and all edits. |
| SP-02 | Two plate bores at X=±(w−24)/2, Y=0, Z=0..t, and central bore Z=0..t+14; boss outer radius 12 at Z=t..t+14. Clear through axes, radii 4 and 6. | Cylindrical walls at nominal and all edits. |
| SP-03 | Nominal volume 34793.84037290878 mm³, error ≤0.05 mm³; edited volume follows formula. | YAML and Python. |
| SP-04 | Three native mm parameters, original STEP blob ef6bb8323241da2d0eea0094c936f425990e53c0; comparison limits 0.05 mm and 0.05 mm³, spacing 0.25 mm. | Native table and full nominal comparison. |

## Edit coverage and limitations

Four cumulative transactions: width 90, depth 60, thickness 10 mm, then atomic restore to 80,50,8. All check bounds, volume and walls. Native command witnesses retained. Current Python tests do not save/reopen each edited state. Drawing generation remains separate.

[Nominal executable contract](model.expected.yml) and [behavioral tests](model.verify.py) define exact current numeric expectations. Baseline checks nominal conditions; focused/full run behavioral checks; full includes declared reference comparisons. Numeric tolerances are inherited verification limits, not manufacturing tolerances.

## Historical evidence

[verification.md (retained original)](../../../../docs/dhf/history/design/models/basic/sample_plate/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/sample_plate/verify/verification.md)); [qualification.md (retained original)](../../../../docs/dhf/history/design/models/basic/sample_plate/qualification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/sample_plate/verify/qualification.md)). These are historical evidence, not current requirements. See the [verification guide](../../../../docs/verification.md).

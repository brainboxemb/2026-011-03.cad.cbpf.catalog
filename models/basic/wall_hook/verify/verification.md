# Wall Hook — design verification

## Design intent and independent basis

Independent original STEP provides nominal profile and BRep volume. For each 6 mm spine bore of radius r and 90° front/rear countersinks with radial depths f,b, removed volume is π×(6r²+r(f²+b²)+(f³+b³)/3). Subtract both hole-volume deltas from the independent nominal volume. The retained Python volume table corresponds to these edits, not candidate measurements. Straight cylindrical interval [b,6−f] along X.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| WH-01 | One closed hook, nominal bounds (0,−7.5,0) to (32,7.5,57), error ≤0.0001 mm; volume 10142.262488640554 mm³, error ≤0.05 mm³. | YAML and edits. |
| WH-02 | Two X-axis Ø4.2 through bores at (Y,Z)=(0,47),(0,17), interval [0.3,5]; radius, interval and upper offset follow inputs; clear through axes, centroid error ≤0.01 mm. | Nominal and edited walls. |
| WH-03 | Original STEP blob 21eb544aef8ff4e80de28eb5db09ba4c9ea92eed, surface/volume limits 0.05 mm and 0.05 mm³, spacing 0.25 mm. | Full nominal comparison. |
| WH-04 | Sixteen native parameters, yellow #FFD21A, retained nominal command witnesses. | Native table, YAML and edit appearance. |

## Edit coverage and limitations

Eight transactions: diameter 4.4→4.2, front chamfer 0.8→1, rear relief 0.4→0.3, upper hole offset 11→10 mm. Every state checks bounds, independent volume, both cylindrical bores and color. Other profile inputs are nominal-only; current Python does not assert edited STEP/reopen comparison. Native drawing generation parity remains separate.

[Nominal executable contract](model.expected.yml) and [behavioral tests](model.verify.py) define exact current numeric expectations. Baseline checks nominal conditions; focused/full run behavioral checks; full includes declared reference comparisons. Numeric tolerances are inherited verification limits, not manufacturing tolerances.

## Historical evidence

[verification.md (retained original)](../../../../docs/dhf/history/design/models/basic/wall_hook/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/wall_hook/verify/verification.md)); [qualification.md (retained original)](../../../../docs/dhf/history/design/models/basic/wall_hook/qualification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/wall_hook/verify/qualification.md)). These are historical evidence, not current requirements. See the [verification guide](../../../../docs/verification.md).

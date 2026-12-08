# Vent Plate — design verification

## Design intent and independent basis

Centered rectangular plate with rounded outer corners and regularly spaced rectangular through openings. Seed center = edge offsets minus half the plate dimensions; subsequent centers add pitch. Independent volume = thickness × (length×width − (4−π)×fillet² − columns×rows×vent_length×vent_width). Wall coordinate multiplicities detect translations even when volume remains unchanged.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| VP-01 | Closed 120×80×4 mm plate, R8, bounds (−60,−40,0) to (60,40,4), error ≤0.0001 mm. | YAML and edited bounds. |
| VP-02 | Nominal 6×3 openings of 6×14 mm, volume 32132.247719318984 mm³; error ≤0.01 mm³. | Analytic volume. |
| VP-03 | Seed (−39,−21), pitch 16×22; X/Y plane coordinates and multiplicities for all 18 openings at nominal, computed from changed dimensions at edits. | Nominal and edited planar-face checks. |
| VP-04 | Twelve named native inputs and retained one-cut/one-feature-pattern witness. | Native table and YAML. |

## Edit coverage and limitations

Nine cumulative edits: columns 5, X pitch 18, rows 2, thickness 6, vent length 8, vent width 12, X offset 23, Y offset 21, Y pitch 24. Three independent edits: rows 2, X pitch 18, thickness 6. All 12 states check envelope, volume and internal planes. No separate open-ray check for each rectangle or edited save/reopen is asserted.

[Nominal executable contract](model.expected.yml) and [behavioral tests](model.verify.py) define exact current numeric expectations. Baseline checks nominal conditions; focused/full run behavioral checks; full includes declared reference comparisons. Numeric tolerances are inherited verification limits, not manufacturing tolerances.

## Historical evidence

[verification.md (retained original)](../../../../docs/dhf/history/design/models/basic/vent_plate/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/vent_plate/verify/verification.md)). These are historical evidence, not current requirements. See the [verification guide](../../../../docs/verification.md).

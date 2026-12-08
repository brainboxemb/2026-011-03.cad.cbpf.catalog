# HUB75 Tube Clamp — Free — design verification

## Design intent and independent basis

Female and Male Free dovetail interfaces share an independently replayed 270° tube seat. Original retained source expressions and the independent source replay define each volume, not the current CBPF output. The earlier recovered assembly source lacks a verified original-upload digest; do not make a stronger provenance claim. No Installed/elastic, print-fit or material assumption.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| TC-01 | Each variant one closed body; r=(tube_d−interference)/2, bounds (−r−4.05,−8,−6)..((r+1)/√2+1,8,6), coordinate error ≤0.0001 mm. | Nominal and all edits. |
| TC-02 | Female nominal volume 1064.3148626078569, Male 1217.3311350184908 mm³; error ≤0.05 mm³. Edited volumes are independent source replay values. | [Female YAML](female.expected.yml), [Male YAML](male.expected.yml) and respective Python volumes. |
| TC-03 | Complete 270° cylindrical seat radius r (nominal 4.8), axial interval −6..6 along Z, clear axial passage. Two public inputs tube_d=10 and interference=0.4 mm. | Native table and cylindrical walls/rays, every checked state. |
| TC-04 | Pinned nominal Female STEP ae29af7116eeab3f93a8fd2235d64115cbe2d098 and Male 5be75eb0da0f84723f413cdab84cdb99e9614bd9; limits 0.05 mm and 0.05 mm³, spacing 0.25 mm. | Full nominal reference comparison. |

## Coverage and limitations

Each variant runs four cumulative transactions: interference 0.3, 0.5, atomic tube diameter 11/interference 0.4, tube diameter 10 restore. Eight total; no current edited save/reopen or full edited STEP comparison is asserted. Historical STEP and mesh qualification are retained; the 0.01 mm STL chord was selected historically to meet the 0.1% relative mesh volume and 0.05 mm sampled surface/bounds targets. Physical Installed behavior is not qualified.

Exact current numeric expectations are in the variant YAML; inherited tolerances are verification limits, not manufacturing tolerances. See the [verification guide](../../../../docs/verification.md).

## Historical evidence

[verification.md](../../../../docs/dhf/history/design/models/components/hub75_tube_clamp/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/hub75_tube_clamp/verify/verification.md))

Historical source and evidence remain unchanged; old paths refer to their pinned original context.

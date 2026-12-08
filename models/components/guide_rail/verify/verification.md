# Guide Rail — design verification

## Design intent and independent basis

Retained measured source polygons (59 Festool points and 99 Makita points) define the XZ profiles; independently compute shoelace area times extrusion length. No third-party original STEP is available, so this is not an official manufacturing profile qualification.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| GR-01 | Festool at 600 mm: bounds (0,−300,0)..(184.2,300,10.5), area 446.7737 mm², volume 268064.22 mm³. Makita: (0,−300,0)..(182.5,300,10.28), area 461.2817955 mm², volume 276769.0773 mm³. One closed body each. | Variant YAML and length tests; geometry error ≤0.0001 mm, volume ≤0.05 mm³. |
| GR-02 | Only length_mm=600 is a user input. At 400,1000,600 mm, X/Z cross-section stays fixed, Y spans ±length/2, volume equals profile area×length. | Native table and three cumulative edits per variant. |
| GR-03 | Aluminium 2.7 g/cm³, #C4C8CB; one native extrusion at nominal. | Nominal presentation and edited presentation checks. |

## Coverage and limitations

Both [Festool](festool.expected.yml) and [Makita](makita.expected.yml) use the same [length verifier](verification.py); six total transactions. Bounds and volume do not prove every vertex of an edited profile, and no edited save/reopen is asserted by the current Python tests.

Exact current expectations reside in the adjacent expected YAML and behavioral Python files. Baseline verifies nominal geometry; focused/full run behavioral checks; full includes declared references. Numeric tolerances are verification limits, not manufacturing tolerances. See [verification guide](../../../../docs/verification.md).

## Historical evidence

[Original note](../../../../docs/dhf/history/design/models/components/guide_rail/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/guide_rail/verify/verification.md)), retained unchanged.

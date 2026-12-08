# Simple MFT — verification requirements

| ID | Requirement and acceptance | Evidence |
| --- | --- | --- |
| MFT-01 | Closed board centered in XY, 805 × 555 × 18 mm nominal; bounds within 0.0001 mm and volume 7397527.729135619 mm³ within 0.05 mm³. | Nominal YAML and independent changed-state formula. |
| MFT-02 | 51 circular dog holes on the 76 mm grid and eight 80 mm straight-length slots with radius 12 mm ends. Twelve diagonal grid sites are excluded from the circular-hole count. | Full nominal profile contract, cylindrical walls and through-hole evidence; changed-state analytical wall geometry. |
| MFT-03 | Independent board volume is (width × depth − 2 × chamfer² − 51π(diameter/2)² − 8(80 × 24 + π × 12²)) × thickness. | Cumulative and independent pitch edit tests. |
| MFT-04 | MDF, density 0.70 g/cm³, color #C8A46A. | Nominal and changed-state presentation checks. |
| MFT-05 | Retain pinned reference STEP and independent nominal profile comparison with the existing 0.05 mm / mm³ tolerances. | YAML reference contract, including all loops. |

Six cumulative edits change width, depth, thickness, hole diameter, corner chamfer and hole pitch in that order. A separate pitch-only edit starts from nominal. All cylindrical walls retain the existing 0.02 mm sampled axial-centroid allowance. No edited-save/reopen claim is made for this Python sequence.

## Executable evidence

`model.expected.yml` holds nominal geometry, presentation and reference evidence; `model.verify.py` derives the changed-state relationships without importing model geometry. [Historical verification](../../../../docs/dhf/history/design/models/components/simple_mft/verification.md) is retained unchanged.

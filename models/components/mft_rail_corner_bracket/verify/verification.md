# MFT Rail Corner Bracket — design verification

## Design intent and independent basis

L wall, triangular gussets and rounded R18 foot at local bottom Z=0. The independent historic volume formula accounts for wall L section, gussets, quarter-circle foot, rail bores, screw core and countersink. Approved driver access removes π×7²×5 mm³ from the earlier 50452.76362585045 mm³ baseline; historical STEP predates the access and local datum change. Current edited volumes are the retained analytic table, not candidate output.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| MB-01 | One closed body, nominal bounds (−18,−18,0)..(75,75,33), top Z=27+foot thickness, volume 49683.07342572093 mm³. Errors ≤0.0001 mm/0.01 mm³. | Nominal and all edits. |
| MB-02 | Four rail bores Ø8.5 at stations 12.5/62.5 on X/Y axes, Z=foot+13.5, through wall thickness; R18 foot quarter-cylinder oriented toward −X/−Y. | Nominal and edited cylindrical geometry/rays. |
| MB-03 | Screw at (20,20): core Ø5.5, 45° half-angle countersink, Ø10.5 head, lower Ø14 driver access. All follow edited screw/gusset dimensions; short axial-centroid allowance 0.01 mm. | Nominal/edited walls and cone. |
| MB-04 | Fifteen native mm inputs, PETG prototype 1.27 g/cm³ #30343B and retained nominal operation witnesses. | Native parameters and presentation. |

## Coverage and limitations

Ten cumulative edits: arm 80, foot 7, wall 6, rail bolt 9, second station 65, top gusset 6, clearance 15, screw X19/Y19, bottom gusset 6 mm. Each checks analytic volume, bounds, seven walls, cone and material. Historical unmodified STEP is not a current exact full comparison of this intentionally changed part; no edited persistence assertion in Python.

[Executable nominal contract](model.expected.yml) owns exact numeric expectations. Numeric tolerances are verification limits, not manufacturing tolerances. See [verification guide](../../../../docs/verification.md).

## Historical evidence

[Original record](../../../../docs/dhf/history/design/models/components/mft_rail_corner_bracket/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/mft_rail_corner_bracket/verify/verification.md)), retained unchanged.

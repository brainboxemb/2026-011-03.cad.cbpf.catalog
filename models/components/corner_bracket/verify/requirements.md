# CornerBracket — design verification requirements

Scope: the actual Sharp, Fillet and Chamfer variants. Numerical values and
derivations originate from the accepted S70/S75 design verification
([history](verification.md)) and the [pinned production reference](../reference/README.md).
The tolerances are geometric verification tolerances, not manufacturing tolerances.

| ID | Product requirement and acceptance | Current evidence |
| --- | --- | --- |
| CB-01 | Each variant is one closed body; nominal world bounds (-12,-12,-60) to (60,12,12) mm; changed arm lengths/width retain the expected bounds within 0.0001 mm. | Nominal YAML; native edit measurements. |
| CB-02 | Nominal volume sharp 35053.328422281185, fillet 35136.38448349045, chamfer 35246.196661245405 mm³; qualified edit states agree with the independent delta oracle within 0.01 mm³. | Nominal YAML; analytical length/width, corner and seat volume deltas. |
| CB-03 | Two fixing seats per arm: nominal stations 24 and 42 mm from the inner origin, lateral offset 0; through diameter 5.4 mm, head diameter 10.4 mm, recess 1 mm and edge relief 0.2 mm. Changed stations follow the specified stock thickness + bolt offset and spacing; all four seats retain their specified radii and axial sections. | 16 cylindrical walls, four conical surfaces, open-axis ray pairs per checked state; existing 0.0001 mm geometry and 0.02 mm sampled axial-centroid allowance. |
| CB-04 | Fillet nominal geometry agrees with the independent production STEP: 0.05 mm surface and 0.05 mm³ volume tolerance, 0.25 mm sampling spacing. | Full pinned STEP comparison; no change to reference bytes. |
| CB-05 | Sharp exposes no unused inner-corner-size parameter; Fillet/Chamfer expose it. The documented native construction uses no corrective combine/mirror solids. | Nominal parameter and operation-count contracts; the latter specifically protects the maintainer's native-construction decision. |
| CB-06 | At mid-width Y=0, the inside XZ corner has the declared shape. At Z=-r/4 and -3r/4 (r=4 or changed 5 mm; Sharp uses fixed sampling datum r=4), the surface X is 0 for Sharp, r-sqrt(r²-(Z+r)²) for Fillet, and r+Z for Chamfer; at Z=-r-1 it is 0 for all. Coordinate tolerance 0.0001 mm. | Three exact native `view.pick` intersections in each nominal-size, changed-corner-size and changed-envelope checkpoint. |

The inner profile checks add local shape evidence that total volume and
screw-seat checks alone do not provide. They use the actual B-rep ray
intersections in SolidCraft 0.57.0, not mesh pixels. At nominal r=4 the
first two X coordinates are 0/0 (Sharp), approximately 1.35425/0.12702
(Fillet), and 3/1 (Chamfer). They distinguish the three variants; three
sampled points are not a proof of the complete corner surface, and the
independent Fillet STEP comparison remains required.

## Development versus recurring verification

The existing 35 edits (12 fillet, 11 sharp, 12 chamfer) are a cumulative
qualification sequence. They do not prove the entire supported parameter
domain or each input's independent effect. In particular arm height, outer
corner chamfer, arm-end chamfer, side bevel, elephant-foot relief, bolt
diameter and head diameter have nominal evidence but are not changed in
this sequence. Do not claim those ranges are qualified. The delta oracle
deliberately rejects changes to these seven dimensions; independent
expectations are needed when extending the test domain.

## Controlled recurring pilot (not an accepted gate)

Retain all 12 individual Fillet edits. The alternate roots share the
same authored screw-seat and outer profile construction: group their
four seat-location and four seat-section changes, retain the separate
Chamfer size edit, and group arm envelope changes. Sharp has 3 and
Chamfer 4 transactions: 19 rather than 35. Every input exercised in the
original sequence remains individually exercised on the canonical root.
Each alternative retains the nominal checks and the exact previously
qualified end-of-group states, including all CB-06 corner checkpoints.

Atomic changes can conceal intermediate behavior. For example, a faulty
seat placement using twice material thickness in place of thickness plus
offset could match the nominal and final grouped positions because both
inputs change from 12 to 13. The canonical individual offset edit detects
that fault in the shared code. This does not exclude a variant-specific
kernel failure at an unobserved intermediate state. Do not equate 19
passing edits with full evidence for every formerly checked state.

The existing runner has an experimental explicit work-branch profile
`verification: initial` that selects all 35 edits and retains the other
full native gates. `verification: full` selects the 19-edit candidate
only on the two opted-in alternate variants; focused retains the longer
sequence. Both profiles record the actual selection in evidence.
The initial profile cannot replace exact full permanent/promotion
evidence. The narrower recurring suite remains draft until the risk
assessment, negative witnesses and paired performance results are
reviewed. No change to product geometry, tolerances or reference bytes.

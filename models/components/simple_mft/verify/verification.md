# Simple MFT — Verification Specification

The 805 × 555 × 18 mm board is centered in XY, underside at Z=0. The approved construction uses one subtractive revolve and one 9 × 7 rectangular feature pattern with twelve omitted diagonal positions and five omitted central cross positions. Each of the 46 finished Ø20 mm through holes has a 0.5 mm × 45 degree top lead-in (Ø21 mm entry). Eight 80 mm straight-length slots with radius 12 mm ends and the 20 mm external corner chamfer remain unchanged. No underside bevel or slot bevel.

| ID | Requirement and acceptance | Evidence |
| --- | --- | --- |
| MFT-01 | Closed board, unchanged envelope within 0.0001 mm; nominal volume 7425434.758476845 mm³ within 0.05 mm³. | Nominal YAML, independent formula and full boundary proof. |
| MFT-02 | Exactly 46 open cylindrical holes at the independent 76 mm grid stations, 46 top cones, 16 unchanged half-cylinder slot ends. Cylinder extends Z=0..17.5, cone half-angle 45 degrees and top diameter 21 mm. | Nominal and every edited state, exact centers, axial extent, cone angle/area, no extra cylinders/cones. |
| MFT-03 | Board volume = (width × depth − 2 × corner_chamfer² − 46πr² − 8(80 × 24 + π × 12²)) × thickness − 46πc²(r+c/3). Here r is bore radius and c is the lead-in size. | Six existing cumulative edits plus bevel edit, independent pitch edit and final edited save/reopen. |
| MFT-04 | MDF, density 0.70 g/cm³, color #C8A46A. | Nominal and changed-state presentation checks. |
| MFT-05 | Historical STEP remains unchanged. Its complete unchamfered boundary matches the original independent profile. Current complete boundary matches the independent historical expectations adjusted for the five restored circular stations and the 46 bevels. | Pinned reference bytes, full face/edge inventory (including cones and their seams), unchanged tolerances. Nominal net restored volume 27907.029341226 mm³; not a claim of geometric equivalence to the original STEP. |
| MFT-06 | One SolidCraft subtractive revolve and one rectangular feature pattern, unchanged slot extrusion and corner chamfer. | Command inventory; no per-hole Python cuts or extra bodies. |

The historical profile and reference pin are retained in [historical-worktop.yml](historical-worktop.yml); current nominal expectations in [model.expected.yml](model.expected.yml). The shared independent worktop geometry checks are also used by the assembly. The established sampled axial-centroid allowance of 0.02 mm is retained. The change is a deliberate design delta, not a physical fabrication or load test. See Changes 0134/0135 and the immutable [historical verification](../../../../docs/dhf/history/design/models/components/simple_mft/verification.md).

# Plastic Enclosure — design verification

## Design intent and independent basis

Current approved migration parity is the original native recording, including literal XY feature positions. Four parameters: 80×50×30 mm outer dimensions before lip and 2 mm wall. Independent nominal material volume is shell 22112 + lip 496 + snap 132 + two annular bosses 2π(3.5²−1.25²)×12 + rest 1152 mm³. The original source intent of XY feature association is deferred upstream; do not silently substitute it for the accepted native replay.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| PE-01 | Closed body, nominal bounds (−40,−25,0) to (40,25,32), volume 24697.81851564578 mm³; errors ≤0.0001 mm and ≤0.05 mm³. | Nominal and each edited YAML state. |
| PE-02 | Boss bores radius 1.25 mm, outer radii 3.5 mm, centers (−30,−15),(30,15), nominal axial interval 2..14; wall 3 moves it to 3..15. Snap planes Y=19,20.5 mm. | Nominal and edited hole, wall and planar-face checks. |
| PE-03 | Four named mm parameters; one box, shell, lip, snap fit, two bosses and rest. | Native table and nominal command witnesses. |
| PE-04 | Original STEP blob 6c3474b65b3d9c53359abd4927536806415b256d, tolerance 0.05 mm and 0.05 mm³, spacing 0.25 mm. | Full nominal reference comparison. |

## Coverage and limitations

Eight YAML edit/restore states: height 32/30, wall 3/2, length 84/80, width 54/50 mm. The independent expected bounds and volumes are authored per state. XY bore and snap positions stay fixed during length/width edits; support-normal association is checked. Full associative in-plane placement remains CBPF #210, not a current parity claim. No new Python suite.

[Executable contract](model.expected.yml) owns exact numeric expectations. Numeric tolerances are inherited verification limits, not manufacturing tolerances. See the [verification guide](../../../../docs/verification.md).

## Historical evidence

[verification.md (retained original)](../../../../docs/dhf/history/design/models/basic/plastic_enclosure/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/plastic_enclosure/verify/verification.md)). These are historical evidence, not current requirements.

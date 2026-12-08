# Hinge — design verification

## Design intent and independent basis

Fixed two-leaf native revolute hinge, using the supplied original native JSON/SC and independent rigid plate/cylinder geometry. The original source fixes the 60° transform and has no authored user dimensions. Joint frame origin (0,33,4), axis −X, local X direction −Z.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| HG-01 | Two separate closed bodies, each 5576.40676623066 mm³, error ≤0.01 mm³; nominal fixed and moving bounds match the YAML to ≤0.0001 mm. | Unordered nominal body match and every motion state. |
| HG-02 | One native revolute Hinge with limits 0..180°, grounded parent, distinct definitions, original 60° pose. | Native joint identity, frame and physical pose checks. |
| HG-03 | Drives 0,90,180,181,−1,60° yield 0,90,180,180,0,60°; transforms and independent world bounds match each state; fixed leaf unchanged. | Full joint motion contract. |
| HG-04 | Save/reopen at 90° retains joint/pose and independent geometry; return to original 60°. | YAML reopen checkpoint and restore. |

## Coverage and limitations

The YAML joint_motion contract owns exact matrices, body bounds and reopen checkpoint. No artificial editable dimensions or separate Python edit suite. Historical leaf diagnostic is not evidence of the actual joint. Full mode exercises native motion; nominal baseline also checks its declared baseline evidence.

[Executable contract](model.expected.yml) owns exact numeric expectations. Numeric tolerances are inherited verification limits, not manufacturing tolerances. See the [verification guide](../../../../docs/verification.md).

## Historical evidence

[qualification.md (retained original)](../../../../docs/dhf/history/design/models/basic/hinge/qualification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/hinge/verify/qualification.md)). These are historical evidence, not current requirements.

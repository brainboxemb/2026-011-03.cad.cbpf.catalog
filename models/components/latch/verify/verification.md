# Latch — design verification

## Design intent and independent basis

Fixed bought-in eight-body native assembly, independent original production STEP. Three rigid functional groups: Base (foot, spring, rivet), Handle (handle and hinge pin), Bail (bail and two pivot rivets). Grouping is not a qualified moving joint.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| LA-01 | Eight closed bodies with exact independent world bounds and volumes, three named group frames and correct definition/parent ownership. Base 3, Handle 2, Bail 3. | Unordered assembly YAML; 0.0001 mm, 0.05 mm³. |
| LA-02 | Galvanized/spring steel 7.85 g/cm³, body colors #B7BDC2/#9EA5AB, no unintended interference. | Physical body material/pose/contact checks. |
| LA-03 | Body-owned sheet patterns: mounting foot t=2,K=0.4, four R0.6 90° bends, seven cuts and one pocket; spring t=0.7,K=0.42, two rolls 90°/262°, one cut; handle t=1.6,K=0.4, two bends/seven cuts; bail t=2,K=0.4, six bends/two cuts. Exact cut/pocket geometry as specified. | Native flat-pattern observations on independently matched bodies. |
| LA-04 | Original STEP e0e1f05b2071a966fbcdfdae24a2d72f7726f58f, eight bodies, comparison limits 0.05 mm and 0.05 mm³, spacing 0.25 mm. | Full nominal reference comparison. |

## Coverage and limitations

No authored user parameters. Direct product verification replaced the prior synthetic part and linked-instance diagnostics; those historical tests are not current product requirements. Verify actual nominal product and declared native reopen evidence. No moving joint, load or independent artificial edit claim.

[Executable nominal contract](model.expected.yml) owns exact numeric expectations. Numeric tolerances are verification limits, not manufacturing tolerances. See [verification guide](../../../../docs/verification.md).

## Historical evidence

[Original record](../../../../docs/dhf/history/design/models/components/latch/qualification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/latch/verify/qualification.md)), retained unchanged.

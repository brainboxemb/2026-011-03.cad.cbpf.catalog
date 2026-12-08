# HUB75 2-panel screen — verification requirements

| ID | Requirement and acceptance | Evidence |
| --- | --- | --- |
| HS-01 | 2 physical placements of one linked eight-body panel definition with no child components; 16 closed bodies. | Independent nominal assembly YAML. |
| HS-02 | Original fixed grid and alternating data-chain orientation; transform local source geometry using upright X=local X, Y=−local Z, Z=160+local Y or reversed X=−local X, Y=−local Z, Z=160−local Y, plus the original column center. | Source-derived world bounds, volumes and occurrence frames. |
| HS-03 | Original body appearances (10 checks), no unintended or unchecked interferences; preserve linked identities after saved reopen. | Native assembly and reopen contract. |
| HS-04 | Fixed layout, no native editable parameters. | Nominal native parameter contract. |

Exact dimensions, volumes and tolerance acceptance remain in `model.expected.yml`. This is a fixed geometry check, not an electrical or dynamic data-chain test.

[Historical verification record](../../../../docs/dhf/history/design/models/subassemblies/hub75_screen_2panel/verification.md) is retained unchanged.

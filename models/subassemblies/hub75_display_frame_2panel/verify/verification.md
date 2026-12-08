# HUB75 two-panel display frame — verification requirements

The independent source oracle retains original panel and mechanical placement transforms and source-derived body geometry; no expectations are derived from the candidate.

| ID | Requirement and acceptance | Evidence |
| --- | --- | --- |
| DF-01 | Standard variant: 23 closed bodies, five body definitions, nine physical placements, no interference. | Standard YAML and saved/reopened assembly. |
| DF-02 | Rail and Receiver interfaces, with/without markings: 33 closed bodies, seven body definitions, 19 physical placements; exactly eight intended Free ring/tube contacts, each 57.22517029727 mm³. | Four tube contracts, full occurrence path contact matching and reopen. |
| DF-03 | Two panels share one eight-body Hub75Panel definition without children; handed corner definitions remain distinct; independent poses, bounds, volumes, materials and appearances match. | All five native assembly contracts. |
| DF-04 | Only Standard, Rail and Receiver are published; two patterned cases are internal qualification cases. | Existing owner variant configuration and catalog qualification. |

The exact numerical tolerance, geometry and contact expectations remain in the five YAML contracts. Fixed Medium Free geometry does not demonstrate Small/Large, Installed fit or elastic preload.

## Executable evidence

`standard.expected.yml`, `rail.expected.yml`, `receiver.expected.yml`, `rail_patterned.expected.yml` and `receiver_patterned.expected.yml` are the current contracts.

[Historical verification record](../../../../docs/dhf/history/design/models/subassemblies/hub75_display_frame_2panel/verification.md) is retained unchanged.

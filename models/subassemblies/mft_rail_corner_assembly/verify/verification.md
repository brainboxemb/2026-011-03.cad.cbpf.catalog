# MFT rail corner assembly — verification requirements

| ID | Requirement and acceptance | Evidence |
| --- | --- | --- |
| MC-01 | Four closed physical bodies: linked X/Y rails, bracket and insert; original occurrence frames, material and fit. Nominal rails 150 mm, Z −27..0; bracket Z −33..0, volume 49683.07342572093 mm³; insert min Z −26.8, volume 6544.030830062914 mm³. | Independent nominal YAML and native edits (0.0001 mm / 0.05 mm³). |
| MC-02 | Native linked rail length sequence 150 → 85 → 175 → 150 mm. Both rails follow length; complete openings fit physical end boundaries; transverse slot absent at 85 mm with stable shared switch. | Independent folded section/volume, local bore axes and native switch inspection. |
| MC-03 | Save/reopen the 85 mm state and preserve all four physical envelopes, volumes and absent shared cut. | Native edited reopen, then restore nominal. |
| MC-04 | Pinned original assembly STEP: both rails retain original complete profiles plus exactly two added openings; bracket retains approved Ø14 × 5 driver-clearance difference; insert remains identical within existing comparison limits. | Owner-local rail profile proof, explicit bracket volume delta and insert comparison at 0.05 mm / mm³. |

The obsolete explicit-repeat case was retired separately (#131). The current contract is the actual linked length-driven example, not duplicate geometry or physical load evidence.

## Executable evidence

`model.expected.yml`, `model.verify.py` and `corner_rail_profiles.py` retain the existing checks and original STEP bytes.

[Historical verification record](../../../../docs/dhf/history/design/models/subassemblies/mft_rail_corner_assembly/qualification.md) is retained unchanged.

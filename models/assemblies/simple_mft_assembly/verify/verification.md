# Simple MFT assembly — verification requirements

| ID | Requirement and acceptance | Evidence |
| --- | --- | --- |
| MA-01 | Eleven closed bodies with the prescribed occurrence poses, linked upper/lower rails and linked inserts; no unintended interference. | Independent assembly YAML at nominal and all four edited states. |
| MA-02 | Guide rail 800 → 820 → 800 mm; worktop thickness 18 → 20 → 18 mm. Guide and installed dog follow top datum, worktop and extension volume follow thickness. | Native edit sequence and independent dimensions/volumes. |
| MA-03 | Upper/lower rail length 1000 mm, left rail 519 mm; respective opening counts 40/40/21, envelope Z −27..0, independent folded area minus complete opening areas. | Local cylindrical axes and analytic volume for each edited state. |
| MA-04 | Two left corner bracket/insert sets fit at the original rail ends; lower stations 12.5/62.5 mm and upper 31.5/56.5 mm, with specified bore radii. | Native occurrence, geometry and bore checks; nominal M8 slot half-width arithmetic, not physical load proof. |
| MA-05 | Original seven-body STEP remains immutable; complete independent profiles verify worktop, extension, guide and three rails, including the left rail's 17 added openings. Current installed dog is independently checked by volume and eleven logo rays; its historical difference is intentional. | Pinned STEP and owner-local profile checks, with explicit differences. |

The full YAML defines exact geometry, material, appearance, placement, contact and existing tolerance acceptance (0.0001 mm and 0.05 mm³ for the Python geometric comparisons). No new physical fit or load certification is claimed. The four edit transactions remain unchanged. The current reference checks are independent profile observations, not the superseded sampled assembly comparison.

## Executable evidence

`model.expected.yml`, `model.verify.py`, `mft_profiles.py` and `rail_profiles.py` are the current contract and checks.

[Historical verification record](../../../../docs/dhf/history/design/models/assemblies/simple_mft_assembly/qualification.md) is retained unchanged.

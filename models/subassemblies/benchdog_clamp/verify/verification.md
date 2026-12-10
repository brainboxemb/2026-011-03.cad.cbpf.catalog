# Benchdog Clamp — verification requirements

| ID | Requirement and acceptance | Evidence |
| --- | --- | --- |
| BC-01 | Six closed bodies (slide, two linked arms, pin, rail, dog), five body definitions; exact world bounds, volumes and occurrence transforms, no unintended interference. | Independent CadQuery reconstruction and nominal YAML, 0.0001 mm and 0.05 mm³. |
| BC-02 | Pin diameter 3 → 3.5 → 3 mm; dog along position 19.5 → 22 → 19.5 mm; profile length 40 → 44 → 40 mm; rail top 6 → 7 → 6 mm. | All eight existing native edits with independent placement and volume expectations. |
| BC-03 | Compensated rail-top changes retain physical geometry while moving occurrence frames; only these two edits retain the explicit upstream #494 zero-counter exception with physical evidence. | Native edit and reopen gates. |
| BC-04 | Reopen changed pin, changed dog position, changed rail top and final restored rail top; preserve occurrence identity and geometry. | Four selected edited reopens plus nominal saved design. |
| BC-05 | Six pinned historical STEP bodies: rail entire independent XZ profile and remaining five sampled surface comparisons. | Existing reference contract, 0.05 mm / mm³ and 0.25 mm spacing. |

The original production WIP geometry is retained; no functional joint or physical clamp-load qualification is claimed. Only the discrete native edit states are covered.

## Executable evidence

`model.expected.yml` holds the nominal, changed and restored state contracts and reference profile.

[Historical verification record](../../../../docs/dhf/history/design/models/subassemblies/benchdog_clamp/qualification.md) is retained unchanged.

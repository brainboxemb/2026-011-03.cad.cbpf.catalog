# Mounting Rail M8 — verification requirements

The folded rail is length-driven; the historic explicit-repeat STEP is retained as independent evidence of the original design, not as the exact output of the new length-driven model.

| ID | Requirement and acceptance | Evidence |
| --- | --- | --- |
| MR-01 | Closed body, X ±13.5 mm, Y 0 to length, Z 0 to 18 mm; 0.0001 mm dimensional and 0.05 mm³ volume tolerances. Nominal 250 mm volume 19617.882103061558 mm³; 50 mm volume 3951.400313430594 mm³. | Both nominal YAML contracts and analytical changed-state checks. |
| MR-02 | 1.25 mm sheet, K-factor 0.4, four 90° bends of radius 1.25 mm; each bend follows the rail length. Flat width is 55 + 2π(1.25 + 0.4 × 1.25) mm. | Native flat-pattern evidence at each checked length. |
| MR-03 | Openings are included only when their physical boundary fits: round centers 12.5 + 50i, longitudinal centers 37.5 + 100i, transverse centers 87.5 + 100i mm, with respective end extents 6.25, 5 and 4.2 mm. Volume is section area × length minus cut area × thickness. | Independent station enumeration, cylindrical face locations and analytical volume. |
| MR-04 | Transverse cut suppression follows the absence of transverse openings; the same native feature identity persists. | Configuration and timeline inspection at each state and selected reopen. |
| MR-05 | At 250 mm the original eight-opening STEP and current ten-opening rail share the envelope and folded profile; only the round station at 212.5 mm and longitudinal station at 237.5 mm are added. | Pinned historical STEP, full independent profile observation and analytical volume delta. |
| MR-06 | Only length is editable; no repeat-count or pitch parameters exposed. Nominal material and appearance match the YAML. | Nominal native parameter and presentation contracts. |

The primary test preserves 28 cumulative length transactions, including both sides of the fit thresholds, 50 to 2000 mm and restoration to 250 mm. Selected 50 and 2000 mm states are saved and reopened. The short case independently transitions 50 → 100 → 50 mm and reopens both edited states. These discrete samples do not establish continuous qualification of every possible length.

## Executable evidence

`model.expected.yml`, `variants/short.expected.yml`, both native test entrypoints, `length_driven_checks.py` and `folded_rail_profile.py` contain the numerical contracts. The [historical qualification](../../../../docs/dhf/history/design/models/components/mounting_rail_m8/qualification.md) is retained unchanged.

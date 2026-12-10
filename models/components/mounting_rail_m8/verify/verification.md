# Mounting Rail M8 — verification specification

The rail is a native folded steel C-profile with a perforated back web
and two inward lips. Local +Y follows the stock length from its fixed
start, local X spans the 27 mm width and the C-opening faces +Z.
Only stock length is an editable dimension.

## Design dimensions and opening pattern

| Dimension | Nominal |
| --- | ---: |
| Standard length / internal short qualification | 250 / 50 mm |
| Formed width / height / opening | 27 / 18 / 15 mm |
| Sheet thickness / inside bend radius / K-factor | 1.25 / 1.25 mm / 0.40 |
| Round hole | Ø12.5 mm |
| Longitudinal slot | 10 × 6.4 mm |
| Transverse slot | 15 × 8.4 mm |

A 100 mm product repeat contains a round hole, a longitudinal slot,
a round hole and a transverse slot. Include only complete profiles:
the far edge must lie at or before the selected stock end.

| Profile | Center stations along Y | First complete length |
| --- | --- | ---: |
| Round | 12.5 + 50i mm | 18.75 mm |
| Longitudinal | 37.5 + 100i mm | 42.5 mm |
| Transverse | 87.5 + 100i mm | 91.7 mm |

The model is qualified at discrete edited lengths from 50 to 2000 mm,
not below 50 mm. Construct it first at a length that fits all three
patterns (the default is 250 mm); only then shorten it. The transverse
cut is automatically suppressed below 91.7 mm and restored when its
pattern count becomes positive. Its native feature identity must remain
stable. An opening tangent
to the stock edge has no manufacturing ligament.

## Requirements and inspection

| ID | Expected result | Inspection and acceptance |
| --- | --- | --- |
| MR-01 | One closed body, X ±13.5 mm, Y 0 to length, Z 0 to 18 mm. At 250 mm volume 19617.882103061558 mm³; at 50 mm 3951.400313430594 mm³. | Measure bounds and independent volume in both nominal cases and all edited states; ≤0.0001 mm and ≤0.05 mm³. |
| MR-02 | 1.25 mm sheet; K=0.4; four 90° bends R1.25, each following the actual rail length. Flat width 55 + 2π(1.25 + 0.4 × 1.25) mm. | Inspect native flat pattern, rule, bend count, radius, angle, length, sheet thickness, K-factor and flat size at each checked length; absolute numeric limit 0.0001 in the respective units. |
| MR-03 | Complete opening centers and radii at the stated stations. Slot semicircle centers are ±1.8 mm along Y (longitudinal) or ±3.3 mm along X (transverse). | Enumerate required stations independently, compare the cylindrical face-origin/radius sets and volume. Face station observations are rounded to 0.00001 mm for set comparison; radius matching uses ≤0.0001 mm. |
| MR-04 | Transverse cut present iff at least one complete transverse slot fits, with stable native switch identity. | Inspect the configuration table and timeline at each state and selected save/reopen. No feature error. |
| MR-05 | Historical 250 mm reference has eight openings; current model has ten. Only a round hole at 212.5 mm and longitudinal slot at 237.5 mm are added. | Match the pinned original STEP envelope, independently observed folded profiles and opening stations; volume delta equals the two additional cut areas × thickness within 0.05 mm³. No exact full STEP identity claim. |
| MR-06 | One editable length, no repeat count or pitch; galvanized steel, 7.85 g/cm³, #9EA6AA. | Native parameter table and physical presentation according to the nominal contracts. |

The independent volume is formed section area × length, minus total
complete opening area × 1.25 mm. The formed section area is
55 × 1.25 + π(2.5² − 1.25²) mm². A round cut area is πr²;
slot area is straight-center distance × width + πr².

## Edited states and persistence

The 250 mm case executes the original 28 cumulative changes. It
checks both sides of the second-round threshold (68.75 mm), the first
transverse threshold (91.7 mm) and second longitudinal threshold
(142.5 mm), increasing and decreasing length. It also checks 50,
100, 150, 350, 1000 and 2000 mm and restores 250 mm. Selected 50 and
2000 mm states are saved and reopened. The separate short-stock entry constructs the same 250 mm model and
sets its length to 50 mm before saving. From that saved suppressed state,
it changes 50 → 100 → 50 mm and reopens both edited states.

Both actual consumer assemblies retain their independent rail profile,
placement, fit and linked-definition checks. The structural bracket
shares the rail's authoring dimensions but the independent verification
continues to use its own design contract.

## References and limits

- [Nominal contract](model.expected.yml) and [short-stock contract](variants/short.expected.yml).
- [Independent production reference](../reference/README.md).
- [Historical qualification](../../../../docs/dhf/history/design/models/components/mounting_rail_m8/qualification.md).

The retained original STEP is evidence of the original explicit-repeat
design, not exact output of the length-driven model. Discrete geometric
checks do not establish continuous qualification, physical load capacity
or manufacturer fabrication tolerances.

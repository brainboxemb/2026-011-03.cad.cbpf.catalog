# MFT Rail Corner Bracket — design verification

The bracket supports two perpendicular 27 × 18 mm M8 mounting rails
beneath an MFT worktop. Two vertical fixing walls, an upper and lower
triangular gusset, and a continuous rounded support foot form one
printable body. The bracket is a prototype, not a certified load-bearing
part.

## Design dimensions

| Dimension | Nominal |
| --- | ---: |
| Arms / wall | 75 / 5 mm |
| Upper and lower gusset leg / thickness | 55 / 5 mm |
| Support foot thickness / outside corner radius | 6 / 18 mm |
| Rail hole diameter / stations | Ø8.5 / 12.5 and 62.5 mm |
| Rail hole height from local bottom | 19.5 mm |
| Worktop screw / countersink | Ø5.5 / Ø10.5, 90° included angle |
| Driver access / shared screw center | Ø14 / (20, 20) mm |

Local Z=0 is the support-foot underside. The rail sits at Z=6..33 mm;
the upper gusset occupies Z=28..33, the lower Z=6..11. The countersink
opens toward the foot, aligned with the lower driver access. The actual
Simple MFT upper-left bracket overrides its X-arm stations to 31.5 and
56.5 mm; its other arm retains 12.5 and 62.5 mm.

## Requirements and inspection

| ID | Expected result | Inspection and acceptance |
| --- | --- | --- |
| MB-01 | One closed body, nominal bounds (−18, −18, 0)..(75, 75, 33) mm; volume 49683.07342572093 mm³. | Measure bounds and volume at nominal and all edited states; ≤0.0001 mm and ≤0.01 mm³ error. Top Z is 27 + foot thickness. |
| MB-02 | Four rail bores R4.25 at the stated stations, Z=foot+13.5, through the corresponding wall. Foot R18 quarter cylinder centered at (0,0), directed toward −X/−Y. | Inspect cylinder axes, radii, surface areas, axial intervals and through-bore rays; compare axial centroids and dimensions at ≤0.0001 mm. Verify quarter-cylinder direction rather than sampled radial centroid magnitude. |
| MB-03 | Coaxial screw and driver access at (20,20). Nominal core R2.75, Z=30.5..33; lower access R7, Z=6..11; countersink apex (20,20,33.25), axis −Z, half-angle 45°, cone area 88.85765876316732 mm². | Inspect cylinder and cone geometry, screw bore clearance rays and signed cone axis. Same dimensional limits except ≤0.01 mm for the two short axial-centroid observations. |
| MB-04 | Fifteen native mm inputs; PETG prototype, density 1.27 g/cm³, #30343B; one final material assignment. | Native parameter table and physical presentation; nominal and after edits. Retain four extrusions, one foot fillet, four hole operations and two native patterns as construction witnesses. |
| MB-05 | Standard and asymmetric rail-hole positions fit the actual catalog rail interfaces. | Both consumer assemblies must pass their existing independent geometry and fit checks, including upper-left overridden bore stations and absence of unintended interference. |

The exact nominal measurements, radius/axis and tolerance fields are
in [model.expected.yml](model.expected.yml).

## Independent volume calculation

The edited volume is calculated independently using the dimensions in
the expected YAML and the requested edits, not candidate measurements.
The following terms apply to the tested states:

- L-shaped wall area: 2 × arm × wall − wall², multiplied by total height.
- Each gusset adds (leg − 2 × wall)² / 2 × thickness outside the walls.
- Support foot adds (2 × arm × 18 + π × 18² / 4) × foot thickness.
- Subtract four cylindrical rail bores, the upper screw bore and excess
  countersink frustum, and the lower driver-access cylinder.

The analytic result reproduces all previously retained volume values.
The ten cumulative edit states change arm to 80, foot to 7, wall to 6,
rail bolt diameter to 9, second station to 65, upper gusset thickness to 6,
driver access to 15, screw X to 19, screw Y to 19 and lower gusset
thickness to 6 mm. Each state checks envelope, volume, seven cylinder
walls, cone and material. Existing nominal reopen checks remain;
the Python sequence does not independently reopen every edited state.

## Reference and limitations

The [independent production STEP](../reference/README.md) predates the
approved Ø14 × 5 driver-access hole and local bottom datum. Its original
volume is 50452.76362585045 mm³; removing π × 7² × 5 mm³ gives the current
nominal volume. The retained original is not an exact full comparison
of the intentionally revised part. The actual corner assembly checks
the documented difference separately. No physical load, fabricated-part
fit or strength is established.

[Historical record](../../../../docs/dhf/history/design/models/components/mft_rail_corner_bracket/verification.md)
and [verification guide](../../../../docs/verification.md).

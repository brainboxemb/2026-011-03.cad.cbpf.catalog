# Bolted Flange — design and verification specification

**Review draft — i003.** This is an example CAD part, not a pressure-rated
or production-qualified flange. All lengths are in millimetres.

## 1. Design requirements

A round flange with a concentric raised hub, a central through bore and
a circular pattern of mounting holes. The hub and flange form one solid.
The eight design inputs are independently adjustable.

| ID | Requirement |
| --- | --- |
| BF-01 | A circular flange has the specified diameter and thickness. Its centre is at the model origin and its bottom is at Z=0. |
| BF-02 | The circular hub is concentric with the flange, sits on its top, and has the specified diameter and height. |
| BF-03 | A concentric bore of the specified diameter passes through the entire part. |
| BF-04 | The specified number of equally spaced mounting holes of the specified diameter lie on the bolt circle and pass through the flange. |
| BF-05 | The part is one closed solid. |
| BF-06 | The geometry follows changes to the eight design inputs while retaining BF-01–05. |

Overall height is flange thickness plus hub height. Mounting holes must
fit inside the flange, outside the hub, without overlapping one another.
The central bore must fit inside the hub. These conditions describe the
intended geometry; enforcement of all invalid or boundary inputs is not assumed.

## 2. Verification matrix

The nominal and alternate columns specify the independent expected
geometry. The eight rows marked *input* also define the design inputs
for the two test cases. The alternate case is proposed, not yet approved.

| Check | Requirement | Quantity | Nominal | Alternate | Proposed acceptance |
| --- | --- | --- | ---: | ---: | --- |
| V01 | BF-01 | Flange diameter (input) | 100 | 120 | ±0.01 mm |
| V02 | BF-01 | Flange thickness (input) | 10 | 12 | ±0.01 mm |
| V03 | BF-01 | Flange centre XY / bottom Z | (0,0) / 0 | (0,0) / 0 | 0.01 mm positional error |
| V04 | BF-02 | Hub diameter (input) | 44 | 50 | ±0.01 mm |
| V05 | BF-02 | Hub height (input) | 16 | 20 | ±0.01 mm |
| V06 | BF-02 | Hub centre XY / bottom Z | (0,0) / 10 | (0,0) / 12 | 0.01 mm positional error |
| V07 | BF-01,02 | Overall height | 26 | 32 | ±0.02 mm (sum of two height tolerances) |
| V08 | BF-03 | Central bore diameter (input) | 24 | 28 | ±0.01 mm |
| V09 | BF-03 | Bore centre XY / through height | (0,0) / 26 | (0,0) / 32 | 0.01 mm positional error; through |
| V10 | BF-04 | Number of mounting holes (input) | 6 | 8 | Exact |
| V11 | BF-04 | Mounting hole diameter (input) | 9 | 10 | ±0.01 mm |
| V12 | BF-04 | Bolt circle diameter (input) | 70 | 84 | ±0.01 mm |
| V13 | BF-04 | Hole angular spacing | 60° | 45° | See centre-position comparison below |
| V14 | BF-04 | Mounting holes open through flange | All 6 | All 8 | Exact |
| V15 | BF-05 | Closed solids | 1 | 1 | Exact |
| V16 | BF-01–05 | Material volume (derived), mm³ | 87,289.15 | 147,742.82 | Proposed ±126 / ±182 mm³ |

The 0.01 mm limit applies to the actual dimension (for example diameter,
not radius) or Euclidean positional error as specified. Through-opening
and body-count checks are pass/fail. These are digital verification
tolerances, not manufacturing tolerances.

### Independent volume calculation (V16)

Let D, t be flange diameter and thickness; H, h be hub diameter and
height; B be central bore diameter; d and n be mounting-hole diameter and
count. The solid consists of two cylinders less the bore and mounting holes:

```text
V = pi/4 * ((D² - B² - n*d²)*t + (H² - B²)*h)
```

Nominal: V = 27785*pi mm³, approximately 87,289.15 mm³.
Alternate: V = 47028*pi mm³, approximately 147,742.82 mm³.

The displayed values are rounded for readability; the formula defines the
expectation. Volume supplements the dimensional and hole checks, rather
than replacing them (a displaced hole can preserve volume).

Proposed volume tolerance is derived, not inherited from the old tests:
evaluate the formula at the extreme permitted input dimensions, increasing
outer diameters and thicknesses by 0.01 mm and decreasing bore/hole diameters
by 0.01 mm for maximum volume; reverse those changes for minimum volume.
Keep hole count exact. For these valid designs the formula is monotonic
over that interval. The resulting deviations are approximately
−125.90/+125.96 mm³ (nominal) and −181.57/+181.66 mm³ (alternate).
Round outward to the proposed symmetric limits in V16. This is a conservative
dimensional-consistency check, not an engine precision requirement.

## 3. Method selection

Apply the [catalog verification strategy](../../../../docs/dhf/architecture/verification-strategy.md).
This example is analytically defined and has no independent retained STEP
reference in its owner. Native measurement is sufficient for body count,
closure, envelope and volume, but not for a displaced hole with unchanged
volume. Native face inspection supplies radii, axes and plane locations;
targeted boundary/access evidence supplies the missing extent and bore
opening information. This is the existing inspection approach, not a new
CAD verification mechanism.

A top silhouette or image can reveal a missing or displaced visible hole,
but cannot prove flange/hub height or the internal passage independently.
A screenshot is useful as visual evidence, not as the numerical oracle.
STEP export/reimport would add an exchange check; a self-export is not an
independent design reference. No new STEP comparison is justified for this
example's stated design requirements. Retain existing numerical and
through-bore checks until an equivalent simpler implementation is proven.
The general comparative evidence is from S123; no new performance
measurement has been made for Bolted Flange in i003.

### Current implementation versus proposed verification

The existing nominal and changed-state checks use `engine.measure()` for
body count/closure, bounds and volume; `model.faces` for cylinder radius
and axis, hole centres, cylindrical wall area and axial centroid; and
batched `view.pick` rays along the bore axes from both directions.
Changed-state verification currently performs 15 native edits. The area
and axial centroid checks are the existing means of establishing wall
geometry, not separate product requirements. Do not assume that merely
dropping them proves the same geometry. The proposed procedure below is
the intended evidence, not yet an implemented or qualified replacement.

### Verification procedure

1. **Prepare the test case.** Build the nominal part using the eight
   specified inputs in the nominal column. Expected values come from this
   specification, not from parameters read back from the candidate or
   from its measured geometry.
2. **Inspect solid count and outer geometry (V01–V07, V15).** Identify the
   flange and hub outer circular surfaces in the resulting solid. Measure
   their diameters, axis locations and axial extents; determine the bottom,
   joining plane and top. Compare against the specified values and check
   that the surfaces are coaxial along Z. Check one closed solid. Use
   direct geometric inspection rather than construction-command counts.
3. **Inspect the central bore (V08–V09).** Measure the internal cylindrical
   diameter and axis; confirm that the cylindrical passage extends between
   the bottom and top planes. Check both ends are openings and that the
   passage is unobstructed. A blind or blocked bore must fail, even if its
   visible entrance has the correct diameter.
4. **Inspect the bolt circle (V10–V14).** Identify the distinct mounting
   passages; count them, measure their diameters and XY centres, and check
   that each opens at both flange faces with an unobstructed passage.
   Calculate the expected centres independently using radius PCD/2 and
   angular increment 360°/n. Match measured centres one-to-one to those
   points with at most 0.01 mm Euclidean error. Also verify the specified
   bolt-circle diameter. For this draft, propose retaining the existing
   +X starting position as the coordinate convention; if it is not
   required, compare the regular pattern up to a common rotation instead.
   No separate angle tolerance is necessary with the centre comparison.
5. **Compare material volume (V16).** Measure the solid's volume once and
   compare it with the independently calculated expectation and limit.
   Do not derive the expected volume from a saved copy of the candidate.
6. **Verify changed geometry (BF-06).** Change the eight inputs to the
   alternate column in the existing parametric document; recompute, inspect
   and repeat the same applicable comparisons against that column. Do not
   replace the edited document with a newly authored independent candidate.
7. **Record results.** For each check and test case record its ID, expected
   value, measured value (or observed pass/fail condition), acceptance
   limit and pass/fail result. A failed check must identify the discrepancy.
   Qualification evidence is separate from this specification.

The geometric observations above specify what must be established, not a
particular CAD engine API. Choose the simplest sufficient measurement
implementation after review; no duplicate surface-area, centroid or
bidirectional ray checks are prescribed as mandatory. An isolated centre
ray alone is not proof of the complete cylindrical passage.

## 4. Qualification and recurring verification

Initial positive evidence consists of the nominal and alternate cases.
The second case changes all eight inputs; it is not by itself proof of
independent parameter behavior over a continuous range. Determine any
necessary isolated edits from specific parameter-independence risks before
replacing the existing suite.

Demonstrate the verification method rejects representative incorrect
geometry: a wrong hub height (V05), a shifted mounting hole with unchanged
volume (V12–V13), a missing hole (V10), and a blind/blocked hole (V09 or V14).
Select suitable controlled negative evidence without changing the product
geometry or introducing permanent synthetic catalog model roots.

Recurring verification should exercise the accepted requirements and
relevant changed-state risks. The proposed two cases are not authorization
to remove any existing tests; final coverage, numerical acceptance limits
and implementation require review.

## 5. Provenance and review

The nominal design intent and dimensions are documented in the published
[model description](../model.yml). The coordinate convention is consistent
with the existing example design. No numerical verification expectation was
derived from measured CAD output.

The alternate case, proposed tolerances (including the derived volume
limits), angular convention and recurring coverage remain review proposals.
Existing executable verification remains unchanged pending approval.
[Previous i002 specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c70506a1c4d87b0efca32adec714230805e8cd3b/models/basic/bolted_flange/verify/verification.md)
and [historical evidence](../../../../docs/dhf/history/design/bolted-flange-pre-i002.md)
are retained separately.

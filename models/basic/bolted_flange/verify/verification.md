# Bolted Flange — design and verification specification

**Review draft — i003.** A round flange with a concentric raised hub,
a central through bore and a circular pattern of mounting holes.
This is a parametrically editable CAD example, not a production-qualified
pressure flange. Lengths are in mm.

## 1. Design requirements

| ID | Requirement |
| --- | --- |
| BF-01 | Circular flange of the specified diameter and thickness, centred at X=Y=0 and resting at Z=0. |
| BF-02 | Circular hub of the specified diameter and height, concentric with the flange and joined to its top. |
| BF-03 | Concentric central bore of the specified diameter through the complete part. |
| BF-04 | Specified number of equal-diameter through holes in the flange, equally spaced on the specified bolt circle. |
| BF-05 | One closed solid with the specified geometry only; no unintended cuts or additions. |
| BF-06 | The eight design inputs can be edited independently; the resulting geometry continues to satisfy BF-01–05. |

The bolt pattern starts at +X as a model coordinate convention (proposed
retention of the existing convention, not a functional requirement).
Mounting holes must remain within the flange, outside the hub and separate
from one another. The central bore must fit within the hub.
No arbitrary input-range or invalid-input handling is asserted.

## 2. Expected values and verification method

The nominal values are the independent design specification. The changed
column uses the final state of the existing cumulative test, so that a
new arbitrary alternate design is not needed. The eight input rows also
define the values used for single-input edits.

| Requirement | Quantity | Nominal | Changed | Inspect using |
| --- | --- | ---: | ---: | --- |
| BF-01 | Flange diameter (input) | 100 | 110 | Outer cylindrical face diameter |
| BF-01 | Flange thickness (input) | 10 | 12 | Flange axial extent |
| BF-01 | Flange centre / bottom | (0,0) / 0 | (0,0) / 0 | Cylinder axis and bottom datum |
| BF-02 | Hub diameter (input) | 44 | 48 | Outer cylindrical face diameter |
| BF-02 | Hub height (input) | 16 | 20 | Hub axial extent |
| BF-02 | Hub centre / bottom | (0,0) / 10 | (0,0) / 12 | Cylinder axis and joining plane |
| BF-01,02 | Overall height | 26 | 32 | Body bounds |
| BF-01,02 | Bounding box min / max | (-50,-50,0) / (50,50,26) | (-55,-55,0) / (55,55,32) | Body bounds |
| BF-03 | Central bore diameter (input) | 24 | 26 | Internal cylindrical face diameter |
| BF-03 | Bore centre / through interval | (0,0) / 0–26 | (0,0) / 0–32 | Cylinder axis, extent and access |
| BF-04 | Mounting-hole count (input) | 6 | 8 | Distinct mounting passages |
| BF-04 | Mounting-hole diameter (input) | 9 | 10 | Internal cylindrical face diameters |
| BF-04 | Bolt circle diameter (input) | 70 | 76 | Hole-axis XY positions |
| BF-04 | Angular increment | 60° | 45° | Compare hole centres with calculated positions |
| BF-04 | Through interval | 0–10 | 0–12 | Extent and access of each mounting passage |
| BF-05 | Closed solids | 1 | 1 | Body inventory and closed flag |
| BF-01–05 | Material volume (derived), mm³ | 87,289.15 | 125,701.41 | Body volume |

**Proposed acceptance:** diameter and thickness/height differences
≤ 0.01 mm; centre/axis positional error ≤ 0.01 mm at the relevant end
planes; bolt circle diameter difference ≤ 0.01 mm; hole centre matching
≤ 0.01 mm Euclidean distance. Bottom datum and absolute joining-plane
position within 0.01 mm. Overall height and top Z within 0.02 mm of
nominal (separate direct bottom-datum check remains mandatory); compare
XY bounding coordinates within 0.01 mm. Count and closed flag are exact;
each specified passage must be through. These are digital verification
limits, not manufacturing tolerances. Volume limits are derived below.
All proposed limits require review; they are not yet the executable limits.

### Independent calculations

Use D, t for flange diameter and thickness; H, h for hub diameter and
height; B for central bore diameter; d, P, n for mounting-hole diameter,
bolt-circle diameter and count. For any specified valid state:

```text
overall height = t + h
bounds = (-D/2, -D/2, 0) to (D/2, D/2, t+h)
hole centre i = (P/2*cos(2*pi*i/n), P/2*sin(2*pi*i/n)), i = 0..n-1
volume = pi/4 * ((D²-B²-n*d²)*t + (H²-B²)*h)
```

The nominal six centres in XY are (35,0), (17.5,30.31089),
(-17.5,30.31089), (-35,0), (-17.5,-30.31089), (17.5,-30.31089).
The changed centres use radius 38 and angles 0°,45°,...,315°.
The formula, not the rounded example, governs the expected result.

Volume is the sum of the two outer cylinders minus the central bore and
the mounting holes. Nominal volume is 27785*pi mm³; final cumulative
volume is 40012*pi mm³. Neither is measured from the candidate.

The proposed volume check allows the combined dimensional variation:
evaluate the volume formula at the extreme permitted dimensions
(outer diameters and heights +0.01, hole diameters -0.01, and vice versa;
count exact), and round the largest absolute deviation outward to a whole
mm³. This yields ±126 mm³ nominal and ±161 mm³ in the final changed state.
Use the same calculation for intermediate/isolated states. This is a
conservative consistency check; a small missing or extra volume could
pass it. The separate dimension, position and passage checks remain
necessary. The volume limit must not be used in isolation. A local negative witness
based on the actual exported part demonstrated that an unintended 4 mm³
pocket can pass the expected-dimension and broad volume checks. Therefore
retain the existing 0.01 mm³ executable limit until a replacement also
checks for unintended geometry. A tighter independent volume criterion
is an alternative, but would reject some otherwise allowed dimensional
variations. The derived limits remain proposals, not accepted criteria.

## 3. Strategy and actual inspection

Follow the [catalog verification strategy](../../../../docs/dhf/architecture/verification-strategy.md).
This model has an analytic design and no independently retained STEP
reference. Native measurements plus targeted face/access checks are
appropriate: a moved hole leaves the envelope and volume unchanged.
A top image or silhouette may detect it but does not establish depth.
Inspecting the exported STEP is an alternative if the exchange artifact
or cross-kernel verification is required; it adds an export/read boundary.
Comparing a STEP self-export to the same native model does not provide an
independent design oracle. No additional image or STEP comparison is
proposed for these design requirements.

The current implementation uses the following three observations for
each inspected state; the proposal is to reuse them, not invent new APIs.

| Observation | Existing implementation | Intended use |
| --- | --- | --- |
| `engine.measure()` | Native body count, closure, bounds, volume | BF-01,02,05 and volume |
| `model.faces` | Cylinder radius, axis/origin, face area and centroid; planar point/normal and surface type | BF-01–04 dimensions and locations; proposed BF-05 extra-geometry check |
| `view.pick` | One batch of rays, two directions per bore axis | BF-03,04 accessibility |

### How dimensions and passages are inspected

- Read body measurements, require one closed body and compare actual bounds
  and volume with the independent values.
- Match the flange, hub and bore cylinder axes/radii from the native face
  inventory. The current wall helper sums matched cylindrical face areas
  and computes their area-weighted axial centroid. For a full cylindrical
  wall, axial length = area / (pi * diameter); the endpoints are the
  axial centroid ± half the length. This is the reason for the existing
  area and centroid checks: they are measurement intermediates, not
  independent product requirements.
- The current helper compares area computed from **expected** radius and
  length, plus expected axial centroid. To apply the proposed dimensional
  acceptance consistently, compare observed diameter and inferred axial
  extent using the **measured** diameter, rather than impose an unrelated
  fixed area epsilon. Only infer length for a complete full-wrap wall
  (including legitimate split faces). Area and centroid alone do not prove
  continuity of an arbitrary trimmed or disconnected surface. If that
  assumption is not established by the current geometry, use targeted
  boundary/edge evidence or retain the existing checks until adequate
  proof is established. This is a proposed adjustment, not an implemented
  verifier.
- Identify the distinct bolt-hole axes, match them one-to-one against the
  independently calculated centres and verify their diameter and extent.
  Do not simply count faces: one cylinder can be split into several faces.
- For BF-05, use the same face inventory to identify unexpected boundary
  groups: the expected outer cylinders and all internal passages (not just
  holes of the nominal bolt radius), and horizontal planar boundaries at
  Z=0, t and t+h. Reject additional cylindrical groups, unexpected plane
  levels/orientations or other surface types for this simple design. Do not
  depend on raw face counts or native face IDs. This targeted extra-geometry
  check is proposed for this part, not a universal topology contract.
- Check every bore axis for unobstructed access using the existing batched
  rays. A clear centre ray alone cannot prove a complete through-cylinder;
  use it with the wall checks. Retain the current bidirectional batch unless
  a sufficient cheaper alternative is demonstrated.
- Change native inputs in the saved document and inspect the changed
  geometry. Verify the actual native parameter table against the requested
  values and units; parameter readback is not a geometry substitute.

Existing implementation: [body measurements](../../../../modules/build/src/cad_model_build/measurements.py),
[cylindrical walls and access](../../../../modules/build/src/cad_model_build/cylindrical_verification.py),
[parameter and hole checks](../../../../modules/build/src/cad_model_build/parameter_verification.py),
[model probe](../../../../modules/build/src/cad_model_build/model_probe.py).
Use the existing evidence files; do not require a separate native session,
new runner or redundant query per assertion.

### Why changing only the YAML tolerance is insufficient

The current global tolerance is 0.0001 mm for coordinate/radius checks
(and the same numerical value for dimensionless axis components); volume
uses 0.01 mm³. The wall helper also compares area with 0.01 mm² absolute
or 1e-7 relative tolerance, whichever is larger. At exact nominal
diameter this corresponds to a flange length difference of only
0.0000318 mm and a hub length difference of 0.0000723 mm.
A 0.01 mm flange thickness difference would change its outer area by
3.14 mm². Simply changing the YAML linear tolerance would therefore
leave much stricter implicit dimensional checks in place. The existing
hole-centre comparison is per-coordinate, not the proposed Euclidean
comparison. These are real implementation differences to resolve
after approval, not current acceptance claims.
The current native face response supplies area, centroid, cylinder radius,
axis/origin, surface type, planar point and normal. It does not expose a
trimmed face bounding box in the observed response. An independent STEP
reader can measure the trimmed extents directly; native inspection must
use its available geometry or targeted edge evidence. Do not equate the
STEP prototype implementation with a native API.

## 4. Parameter cases and verification coverage

Current nominal verification uses the first column and runs in all
verification modes. Full/focused behavioral checks execute one cumulative
sequence and seven separate edits from the nominal saved document.
The sequence changes t, h, P, n, d, B, H, D in that order to the changed
column. Each cumulative state retains the preceding changes. The first
edit also serves as the independent thickness test.

For an isolated test, replace only one input in the nominal column; for
a cumulative state, replace the indicated input and all preceding ones.
Apply the formulas in section 2 to each state. There is no need to store
16 independently duplicated geometry tables.

**Proposal for review:** keep existing coverage for now. Consider eight
single-input edits from nominal plus one atomic combined edit only if
independent-input and interaction proof is sufficient and the intermediate
sequence is not a requirement. A cumulative-only sequence can miss a
defect that occurs only with other inputs still at nominal; an atomic
combined edit cannot prove independent response. A nine-edit alternative
does not prove every existing intermediate state. No edit is removed
until the coverage decision is accepted and representative errors are
demonstrably rejected.

The normal full gate reopens the nominal document and verifies its
geometry; the edited states in the Python probe are in-memory states,
not save/reopen checks of each changed design. There is no changed-state
persistence claim here. Baseline does not execute the Python edits.
Current command-count witnesses describe the authoring implementation,
not BF-01–06; propose removing these only after acceptance.

## 5. Evidence and review

Qualification records expected/observed geometry, parameter values and
pass/fail evidence separately from this document. The current reports
retain measured body geometry, actual hole centres, wall area/centroid
and edit status; a wall report's radius and centre fields are the
**expected** matching identifiers, not raw measured values. Do not call
them observed values. Any revised checks must give useful actual-versus-
expected diagnostics without duplicating all raw trace data.

For a proposed replacement, show that wrong hub height, shifted or
missing mounting hole and blocked/blind bore are rejected; distinguish
host observation tests from native negative geometry. Existing positive
qualification and generic host negatives are useful, but do not by
themselves qualify new acceptance limits or reduced edit coverage.

Supplementary independent inspection of the actual published SolidCraft
STEP succeeded with CadQuery/OCCT: one valid closed solid, nine expected
cylinder groups, clear bore axes, volume 87,289.15 mm³. Seven locally
mutated bodies were rejected by the existing assertion logic when fed
OCCT observations, and by the proposed local direct-inspection method
when its unexpected-boundary check was enabled. The existing face/ray/
expected-radius-hole checks alone accepted an extra 1 mm hole and a
2×2×1 mm pocket. The old volume limit rejected them. Merely relaxing
that limit would lose evidence. A +0.008 mm thickness change was rejected
by the existing fixed surface-area epsilon even with 0.01 mm linear
comparison; the proposed direct-inspection method accepted a valid
within-limit six-dimension witness. These are local review experiments,
not new SolidCraft qualification or proof of arbitrary topology.
The detailed results and reproduction scripts are linked from the change
record. Existing code assertion IDs still refer to the i002 contract;
update them to the accepted specification during implementation.
See [Change 0019](../../../../docs/dhf/changes/0019-i003-independent-verification-pilot.md)
for the current review evidence and decisions.

Nominal design provenance: [model description](../model.yml).
[Prior i002 specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c70506a1c4d87b0efca32adec714230805e8cd3b/models/basic/bolted_flange/verify/verification.md);
[historical model record](../../../../docs/dhf/history/design/bolted-flange-pre-i002.md).
The proposed tolerances, coordinate convention and any test reduction
remain pending maintainer acceptance. Executable verification is unchanged.

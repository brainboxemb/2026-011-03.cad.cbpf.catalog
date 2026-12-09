# Mounting Rail M8

Reusable generic galvanized-steel M8 installation rail in native sheet-metal
fabrication order. Owner `models/components/mounting_rail_m8`, public ID
`mounting-rail-m8`. Manufacturer names are reference provenance only.

## Geometry

- 27 × 18 mm outer section, 15 mm C-opening, thickness 1.25 mm.
- Bend rule R1.25, K=0.40, four 90° folds (lips first, then sides).
- Local +Y starts at the fixed product end, C-opening toward +Z.
- Rounds Ø12.5, centres 12.5 + 50n mm.
- Longitudinal slots 10 × 6.4, centres 37.5 + 100n mm.
- Transverse slots 15 × 8.4, centres 87.5 + 100n mm.

The developed flat blank uses BA = π/2 × (R + K × T) and projection =
(R + T) − BA/2. The model calculates the flat width and two fold
datums from the fixed section dimensions, then creates a rectangular
sheet from Y=0 to the selected length. All openings are physically cut
before the folds. The fixed-direction fold datums cover the full
actual sheet; the independent checks measure each bend length after
edits. The bracket imports the rail's fixed section dimensions.

## Length-only authoring

`MountingRailLengthDriven(length_mm=250)` is the canonical standalone
source. Only length is editable; qualify 50–2000 mm. Independent positive
original-inclusive native sketch patterns count complete profiles. Mandatory
round and longitudinal profiles share a cut; the transverse cut has an
explicit automatic switch below 91.7 mm, not a zero-count pattern. Exact
profile-end thresholds are inclusive; a tangent profile at the edge has no
manufacturing ligament. The geometric model does not assert such a part is
suitable for load-bearing use.

The corner and full Simple MFT assemblies both use the same length-driven
component. The obsolete explicit-repeat implementation and its diagnostic
entrypoints are retired; the original STEP and historical source remain
independent reference evidence. The 50 mm short-stock variant verifies direct
construction with the transverse opening initially absent, not a second rail
implementation. It does not create an additional public product listing.

The 250 mm length-only default has 10 openings, rather than the historical
eight. The two exact additional complete cuts are checked against the
unchanged original STEP and independently enumerated physical opening axes.

## Verification scope

See [verification specification](verify/verification.md) and
[retained reference](reference/README.md). Generic geometry
comes from the published 27/18 reference section; the supplied retail source
establishes 1000 mm length, galvanized steel, thickness and M8 application.
Actual manufacturer dimensions, manufacturing minimum edge clearance and
physical loading still require measurement/approval.

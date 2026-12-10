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

The canonical standalone component starts at 250 mm. Only length is
editable; discrete edited lengths from 50 to 2000 mm are qualified.
All patterns must fit at the initial length. The mandatory round and
longitudinal profiles share a cut. The separate transverse pattern uses
`auto_suppress=True`: an edited count of zero suppresses its cut below
91.7 mm; a later positive count restores it. Exact
profile-end thresholds are inclusive; a tangent profile at the edge has no
manufacturing ligament. The geometric model does not assert such a part is
suitable for load-bearing use.

The corner and full Simple MFT assemblies both use the same length-driven
component. The obsolete explicit-repeat implementation and its diagnostic
entrypoints are retired; the original STEP and historical source remain
independent reference evidence. For 50 mm stock, construct a valid rail
first and then change the length:

```python
model = MountingRailM8()
model.set(length_mm=50)
```

The initial pattern must have at least one complete profile. Constructing
with an initial length of 50 mm is not supported by this automatic pattern.
The internal short-stock qualification uses the same component, not a
second rail implementation or public product listing.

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

# Issue #10 — Direct curved profiles for rounded and slotted boards

## Purpose
Extend the accepted direct profile method to the actual six remaining simple
extrusions with circular boundaries: four rounded bottom/roof boards and two
V2 side boards with hand slots. Do not compare millions of surface samples
when the complete profile is independently defined by lines and circular arcs.

## Change
- Keep the existing polygon form; add an explicit axis, extrusion interval,
  oriented outer loop and optional clockwise internal cut loops.
- Each segment is a line or circular arc with endpoint, center and signed
  sweep (maximum 180 degrees). Compute expected area, bounds, edge lengths,
  arc midpoints and plane/cylinder face locations and areas independently.
- Verify complete native face and edge inventory, closure and volume using
  the same strict tolerances. An unexpected face/edge, wrong radius, moved
  slot or invalid boundary fails; no fallback to sampling on mismatch.
- Scope only four R4 boards and two V2 side boards (R15 × 172 mm center
  spacing slot, 30 × 202 overall cut). Maintain every existing reference,
  parameter edit and reopen obligation. Retain all bracket comparisons and
  both V2 historical/corrected rear checks.
- Not a general arbitrary B-rep equivalence algorithm; support only the
  declared straight/circular extrusions. No SolidCraft or CBPF changes.

## Local verification
All nine isolated Python tests passed (five original, four new), including
invalid loops, wrong arc/cylinder geometry and a moved slot with equal bounds
and volume. Independent CadQuery 2.8 constructed rounded boxes by real fillets
and slotted boxes by boolean cuts, then STEP-exported/reimported each:
six generated and six reimported solids passed. A real shifted slot with the
same bounds/volume failed. These checks are not native SolidCraft evidence.

## Acceptance
- [ ] Build tests and exact focused full native qualification of both owners.
- [ ] 32 physical profiles accepted, all 49 bodies, existing 52 edits and
  12 reopen checkpoints, historical correction passes unchanged.
- [ ] Remaining sampled calls expected 4 (two bracket, two rear).
- [ ] Record measured profiles, samples and compare phase; merge only by policy.

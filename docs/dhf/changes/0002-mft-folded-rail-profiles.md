# Issue #10 — Direct folded rail profile verification

## Design and verification change

The three remaining Simple MFT comparisons are the two identical 1000 mm
rails and the 519 mm left rail with a known historical pattern discrepancy.
The accepted S121 run 47884948464 measured 27.14 s of sampled comparisons:
two times 11,216,646 sample points, plus 6,726,993 for the left rail.

Replace all three by an independently drawn finished C-section
(27 x 18 mm, 1.25 wall, 15 opening, R1.25 inside), extruded along length,
and a separate independent through-opening drawing on the back web.
Compare full analytic plane/cylinder inventories, line/arc/circle edges,
bounds, closed volume and exact placement, for both native and immutable
STEP bodies. The old left rail contains only four seed openings; require
its complete distinct drawing and the exact 17-opening subset/delta.
No modeled geometry, historical reference bytes, edit sequence or
tolerances are changed. Seam-free versus fully exposed circular seams
are explicit representation alternatives, not ignored edges.

## Acceptance

- Full targeted Simple MFT assembly qualification on the S121 pin.
- Verify all three physical occurrences and both sides of each pair.
- Actual native upper-rail observation rejects an equal-volume displaced
  round opening. Existing edits and other profile checks remain unchanged.
- Verify exact 40/40/21 current openings, 4 historical left openings and
  expected volume discrepancy; no sampled compare calls for this assembly.
- Record native measured time and compare-call counts; do not merge on a
  failed or incomplete qualification. No fallback to a weaker test.

## Raw sheet topology diagnostic

Runs 47890147498 and 47890584071 failed closed on the native upper rail:
model.faces/model.edges expose 158 faces and 436 edges rather than the
logical 122/340 reported by inspect.compare. Raw evidence confirms 70
planes, 88 cylinders, nine separate end regions per end (five straight
sections and four annular quadrants), and two half-cylinders per round
opening. This exactly explains +16 planes, +20 cylinders, +16 cap seam
edges and +80 round seam/half-arc edges. Verify each partition against
independent physical section/holes; accept only an independently proved
complete topology, never drop actual edges. Arbitrary split azimuth is a
representation detail; hole center/radius/area/depth remain independent.

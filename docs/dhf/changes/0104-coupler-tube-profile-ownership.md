# Change 0104 — Tube interface profile ownership

Issue #133. Remove the catalog-specific closed_path/line_segment/arc_segment tuple interpreter. It obscures the actual rail, female groove and Edge reinforcing profiles behind another geometry vocabulary.

## Design intent

Male and female slide sections are straight-edged, fixed at the existing axial stations and depths. Retain the shared eight rail vertices because the existing edge chamfer depends on those exact points. Express each receiver's twelve-edge section directly in its owning sketch. The Edge rear support and center plate are one continuous closed symmetric outline each, without an interior seam; explicitly describe the original right and reversed reflected left arc/line chain. Left/right outer plates are independent profiles and can use the documented Path2D.mirror(Axis.Y) operation; keep the left-first join order, exact section and depth. Preserve all original dimensions, tangent points, chamfer selection, rear marking, reference pattern choices and physical names. No acceptance or public ID changes; no performance gain claimed.

## Dependencies and review

Exact CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; same runtime as Change 0103. Read the actual shared interface and Edge rear support sources, Corner/Edge consumer classes and independent specification. Public Path2D, ArcTo, Sketch, extrude and contour mirror records read; the latter explicitly preserves exact arcs, radii and symbolic dimensions on independent Path2D. Read contour_copy_mirror example. All 98 maintained sources were screened at DEV d4884286 for the three wrappers: only the two tube interface files use them. The 0103 integration did not modify those files. Current two-panel frame is the only declared dependent owner.

## Checkpoints

1. Preserve exact rail vertex data and chamfer behavior; construct direct Path2D in the extrusion sketch. Author the female groove directly from its half-width and neck dimensions at each station.
2. Keep the rear support, middle plate and two outer plates in their own sketch/extrusion steps. Keep exact reflected point calculations for the single continuous symmetric outlines; use the supported independent contour mirror for the separate left wing. No new helper mini-language.
3. Review all changed source and unchanged reference, expectation, entrypoint and owner-config blobs. Compare the explicit support/center contour against the old generated ordered boundary. Qualify ten couplers and all five direct frame variants at full verification, including both patterned frames; retain 21 edits and nine independent STEP comparisons. If a mirror change fails, investigate and retain the established geometry rather than relaxing limits.
4. Integrate with /merge only on exact successful evidence and check permanent CI, qualification and cleanup.

## Status

Removed tuple interpreter and generic rear profile dispatch. Rail uses existing shared vertices, receiver uses direct dimensions, rear support and middle plate are explicit seamless Path2D chains, and separate wings use the documented independent contour reflection. Read-only ordered boundary comparison evaluated the old symmetric-chain generator and new explicit calls from both source blobs: all 21 support elements and 11 middle-plate elements match exactly, including each arc through-point and endpoint. Accepted: PR #369 exact head 2cd25a574c55a5f96e465fa72a142fa5c57dc319, run 48522723094 passed all 15 full variants, 21 edits and nine independent STEP comparisons. CAD build and verification 100.41 s; total build pipeline 117.06 s. DEV be93d482fef5d5ff3eb48cd72fd9cdd29d58dc97, permanent CI 48523420195, qualification 48523435558 and cleanup 48523423984 passed. The two candidate durations are observational and not controlled speed comparisons.

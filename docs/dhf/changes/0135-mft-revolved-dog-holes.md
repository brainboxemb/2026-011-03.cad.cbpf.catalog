# Change 0135 — Simple MFT revolved dog-hole lead-in

Issue #286. Starting S139 DEV `a4ba8459b17ab1061321df5b056b274dc8884da1`, CBPF snapshot `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Maintainer approved the revolve approach on 2026-12-11 following Change 0134 / #413. Retain the tested 0.5 mm × 45 degree top lead-in as the assumed design dimension; no bottom bevel, slot bevel or other physical change. This is a new intended design delta, not a geometry-equivalent refactor. Historical STEP bytes remain immutable.

## Scope and design

One dimensioned radial section on XZ, one subtractive revolve around Z, one centered 9 × 7 rectangular feature pattern with twelve omitted diagonal stations. Preserve all 51 finished cylindrical bores, eight slots, external contour, material, assembly definition, independent parameters and layout. Expose one additional hole_chamfer_mm parameter on the standalone model; the assembly retains its existing two root parameters and default lead-in. No alternative methods or probe variants in production.

## Checkpoints

1. Reserve this record before implementation; retain exact diagnostic result and reviewed API records (features.revolve, features.shape-rectangular-pattern and primitives2d.path).
2. Transfer only the accepted revolve approach. Keep the historical unchamfered profile and reference pin in an owner-local verification asset. Do not compare the chamfered board as an unchanged prism. Independently prove the complete nominal current boundary (outer perimeter and slot faces/edges unchanged, bottom loops unchanged, smaller cylindrical extent and top mouth radius, conical surfaces and seams) and the old reference against its original independent profile. Preserve existing tolerances and imported reference hash.
3. Reuse the passed trial edited-state bore, cone, slot and volume checks, add nominal and final edited saved reopen; verify existing six dimension edits, independent pitch edit and new bevel edit. Independent volume delta = 51πc²(r+c/3), nominal 407.228947722 mm³. Full standalone and affected assembly verification, including all eleven placements, guide and dog fit, interference, existing root edits, reference profiles of unchanged members and exploded view. No new framework.
4. Green candidate with no scope/pin change, then use normal DEV merge policy and permanent acceptance. Record actual performance against S139 diagnostic without causal claims. Close #413 as superseded only after durable evidence is retained. Coupler experiments are separate geometry-preserving diagnostics.

## Status

Transferred the selected revolve construction and independent edited-state checks; retained the complete historical profile and reference pin. Added current complete boundary proof with verified cones and cone seams and updated the actual assembly's worktop verification. Candidate full worktop and assembly qualification pending.


First candidate `06c1688f5dc204b69990fed826c9c5c2fab76af0`, run 48847052516: 309 build tests passed; complete standalone Simple MFT passed (including all eight edits, edited reopen and both exact boundaries) in 28.55 s. Assembly nominal geometry and parameter checks passed, but the first root edit called a standalone one-body presentation assertion against the eleven-body material inventory. Separate geometry verification from standalone presentation; retain all standalone material checks and the established complete assembly material checks at nominal/baseline reopen. Repeat full qualification; no geometry or tolerance change.

## Accepted DEV result

Final candidate `2f82a0ee37a084bbea0b2d380672144ba6c38608`, run 48847435882: 309 build tests, both full cases passed (standalone 30.03 s, assembly 64.12 s; CAD 64.66 s, total 76.80 s). PR #414 merged at `13b9e35792441980583ccb35f6c6faf907d19339`. Permanent baseline 48847950190 and independent full 48847990948 passed; full CAD 48.70 s, pipeline 65.83 s, standalone 22.55 s and assembly 48.25 s. Pages 48848162620 passed; deployment 48848333793 attempt 2 passed after an initial deployment-only failure. Issue #286 completed; diagnostic #413 closed unmerged. See [step0044 review](../history/reviews/step0044-mft-revolve-lead-in.md). MAIN unchanged.

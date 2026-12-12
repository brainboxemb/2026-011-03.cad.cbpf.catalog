# Change 0139 — Revolved coupler mounting seats (diagnostic)

Status: diagnostic, #415; never merge this branch. Based on Stage B accepted DEV `1cb22786ff24250295e1e7c599400460f6d554d6`. CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. No geometry, parameter, independent reference, tolerance, publication or pin changes.

## Design and source review
A panel screw passes through the base from Y=0 to Y=-base_depth_mm. At the panel datum the screw tube recess radius is 4.7 mm for 0.9 mm depth. The middle screw passage uses screw_d_mm/2; the rear relief radius adds 0.4 mm and is 0.2 mm deep. The Small/Medium/Large base thicknesses 2/3/4 mm keep these sections disjoint. Replace the three existing coaxial holes with one closed dimension-driven XY radial section at each actual XZ station and one direct subtractive revolve around Axis.Y. Retain the mounting station datums, order relative to locators, and all locator and reference features. Read the pinned authoring guide and Hole, Hole composition, revolve, Plane.move and positioned revolve example. No transformed cutter, hidden backend command or new CAD API.

## Checkpoints
1. Reuse the same 25-case scope as diagnostic #417, restoring its temporary internal case declarations only on this branch. Keep ten public variants and five consumer cases unchanged.
2. Compare the candidate to exact Stage B diagnostic `c3b1a3b705f9615bb0e4f0bee0cba10dd69a3d58` (run 48848776650). All full independent geometry, STEP and size/fit edits must pass without any relaxation. Preserve all unrelated command witnesses. Expected mounting operation change: 6 holes -> 2 revolves on Center/Edge; 3 -> 1 on each Corner. Reference-hole revolve counts remain additive to these counts.
3. Record per-case timing and CPU, no causal speedup claim across different runners. Investigate actual failures, do not relax requirements. Separate locator experiment only after assessing this result. No MAIN/DEV integration or new public products from this diagnostic.

## Result
Exact diagnostic `1caaad5881e5144b4efd624364a9a91fc9bfdd66`, PR #422, run 48889550867: 309 build tests, 25/25 full cases, 19 independent STEP comparisons and 42 declared parameter transactions passed. CAD 115.46 s / pipeline 130.51 s versus Stage B 122.43 / 138.24 s on separate runners both reporting EPYC 9V74, same toolchain and worker count. This is a descriptive observation, not a controlled same-host causal measurement. Mounting command counts passed; proceed to normal acceptance Change 0140. Locators unchanged.

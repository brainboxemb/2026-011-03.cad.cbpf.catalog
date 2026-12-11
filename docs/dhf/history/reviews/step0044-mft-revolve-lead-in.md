# Step0044 — Simple MFT revolved dog-hole lead-in

Accepted Change 0135 / #286 / PR #414 on DEV `13b9e35792441980583ccb35f6c6faf907d19339`, CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Maintainer selected revolve after diagnostic #413. Retained the trial 0.5 mm × 45° upper bevel as the implementation assumption, not a separately specified dimension. One revolved cut and a centered 9 × 7 rectangular feature pattern with twelve omissions; 51 Ø20 bores, eight slots, outer contour and assembly placements retained. New nominal volume 7397120.500187897 mm³, deliberate removal 407.228947722 mm³. Historical STEP and original independent profile unchanged.

## Evidence

| Run | Result | CAD / pipeline |
|---|---|---|
| 48841135312 | Four diagnostic approaches passed; grouped 118.24 s, countersink 77.03 s, revolve 22.16 s, original 27.08 s per case | Concurrent, not controlled |
| 48847052516 | 309 build tests and standalone passed; assembly failed first edit on one-body material assertion | Standalone 28.55 s |
| 48847435882 | 309 tests, both full cases passed, exact candidate 2f82a0ee37a084bbea0b2d380672144ba6c38608 | 64.66 / 76.80 s |
| 48847950190 | Permanent baseline both passed | 17.31 / 28.62 s |
| 48847990948 | Independent full both passed | 48.70 / 65.83 s |
| 48848162620 / 48848333793 | Pages assembly and deployment passed (deployment attempt 2) | Not measured |

Standalone eight edits including independent pitch and bevel, nominal and edited reopen, exact cones, bores, slots and both boundaries. Assembly four edits, eleven placements, guide/dog fit, interference, material at nominal, historical references and exploded view. First candidate verification error corrected by separating geometry from standalone presentation without reducing established assembly checks or tolerances. No geometry change between failed and passing candidate. Diagnostic alternatives closed without merge. Issue closed after permanent acceptance. No claim of physical fabrication or isolated performance gain. Active work duration not measured. MAIN, EXP and TEST unchanged. Coupler performance comparison remains separate in #415.

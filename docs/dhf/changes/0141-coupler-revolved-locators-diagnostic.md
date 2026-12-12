# Change 0141 — Revolved stepped locators (diagnostic)

Status: diagnostic, #415; never merge this branch. Current DEV base `e5026b3cab2d4b29d1f8a7240ae6d934fb383267`. Transfer exact C1 source/command witness blobs from `1caaad5881e5144b4efd624364a9a91fc9bfdd66` and compare against that successful 25-case diagnostic. CBPF S139 / SolidCraft 0.61.0 unchanged.

## Design intent
A stepped locator consists of R4.7 pad ending at Y=2.4 mm and an R1.05 pin extending to Y=4.4 mm, at the established XZ bushing datum. Center starts the pad at Y=0; Edge/Corner at Y=-0.05 mm, preserving their overlap. A single dimension-driven XY radial profile and direct additive revolve around Axis.Y per station replace the existing two coaxial cylinders and subsequent tool placement/join. Keep the existing mounting seat, reference pattern, clearance, parameter and mirror order. No independent geometry, reference, tolerance, variant, or upstream pin change.

## Checkpoints
1. Same full 25-case diagnostic inventory as C1, no new public variants; keep the exact C1 screw and rear hole changes.
2. Center/Edge add two revolved locator features; Corner adds one. Center solid.cylinder count decreases from four to two (remaining bushing clearance cylinders); all other existing counts preserved except the intended revolves.
3. All 19 independent STEP comparisons and 42 parameter edits, every variant and consumer must pass unchanged. Check nominal/edited geometry and actual CAD history. Compare CAD timing and per-case timing versus C1, no causal speedup claim without controlled repeated measurements. Do not merge this diagnostic.

## Result

Exact head `f69a94dde2a9c514afbc59cf4aac2e678507a4ed`, run 48890596522: 25/25 full cases, 19 independent STEP comparisons and 42 parameter edits passed. CAD 143.51 s versus 115.46 s for C1, on different hosts. All individual model durations increased, including unrelated phases. Change 0143 resolves this timing ambiguity on one host. No design requirements changed.

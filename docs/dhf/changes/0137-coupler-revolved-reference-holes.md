# Change 0137 — Revolved HUB75 coupler reference holes

Catalog step0045, issue #415, starting DEV `0992e93de867239b3b758db9a1d73fc091c5ac9c`. Maintainer approval 2026-12-11. Adopt the geometry-equivalent rear reference-hole construction already fully qualified in diagnostic #417 / Change 0136. CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0, Docker v0.3.14 unchanged.

## Scope and checkpoints

1. Read the model authoring skill, pinned guide and public revolve, rectangular-pattern and Path2D contracts. Preserve local XZ mounting datum and +Y blind-hole depth. Shared rear hole profile has Ø3 entry, Ø2 flat floor, 0.5 mm tapered lower section and total depth min(2, base_depth-0.7). One positioned XY section and one direct subtractive revolve per seed; keep original lane, pitch, count, reversals and handedness. Center reuses the same physical cutter helper as Edge and Corner.
2. Transfer the two exact qualified model source files and four independent command-count updates from #417. No physical design change, STEP replacement, parameter or tolerance change, mounting screw seat or locator change. Preserve ten public coupler variants, all existing consumer cases and existing verification policy. Do not retain diagnostic-only CI inventory changes. Retained patterned standalone contracts were explicitly exercised in the exact 25-case diagnostic; require the full normal 15-case coupler/display-frame selection on the acceptance branch. No additional public or permanent internal variants.
3. Full build tests, all ten ordinary couplers and five actual frame cases, including both patterned assemblies. All existing nominal, parameter, independent reference and consumer checks must pass. Confirm exact source equivalence to diagnostic and reference bytes unchanged. No causal performance claim from different runners.
4. Green candidate via repository /merge, permanent DEV ordinary and independent impacted gates and exact published DEV scope. No MAIN promotion. Record final review after acceptance. Mounting seats and locator revolutions remain separate tests, not assumed qualified.

## Status

Transferred the exact six qualified source/command-expectation blobs from diagnostic #417. Normal inventory unchanged. Full acceptance qualification pending.

# Change 0066 — Wood LED Display V2 source quality

Step0039; #316, #133 A08/A14/A16. Base DEV 603e3b9b; S128.

## Objective and limits

Keep the final entrypoint as the final cabinet assembly. Place physical
SideBoard/RearBoard definitions and their fixed geometry in the existing
V2Parts module, WoodFrameV2 in V2Assemblies, and the shelf/divider
material values in V2Materials. Remove redundant numeric evaluation
of fixed uppercase slot constants. Explain the physical stack, clear
bays, depth datums and hand-slot alignment with source diagrams.

No cross-design sharing with V1, changed geometry, feature sequence,
occurrence/definition names, public parameters, material properties,
independent verification, reference or process/publication changes.

## Checkpoints

1. Inspect actual V2 source and S128 numeric conversion contract.
2. Relocate existing classes and materials; split frame build into
   physical construction stages with original placement expressions.
3. Review exact source diff, named assembly/part ownership and diagrams.
4. Full existing V2 acceptance: 26 bodies, 14 parameters, 28 edit/restore
   states, seven edited reopens, nominal independent reference and fit.
5. Integrate via /merge; permanent gates and review.

Implemented owner-local part/frame/material placement, explicit three-stage frame build, fixed slot constants without num(), and diagrams in the actual parts and assembly modules. Original named occurrences, parameter formulas and material values retained. Exact full qualification pending.

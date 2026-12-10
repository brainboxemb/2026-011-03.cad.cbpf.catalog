# Change 0109 — Direct dimensioned profiles

Issue #372, parent #133. Replace avoidable dimension-driven coordinate polygons in Sheet Metal Bracket, Wall Hook and the Wood LED Display V2 glazing strip with direct public CBPF operations. Preserve nominal geometry, parameter values, associations, drawing/assembly checks, references and existing tolerances. No physical design change, activation, publication, MAIN, pin or performance-policy changes.

## Design and dependencies

- Sheet blank is a rectangle with fixed lower-left XY datum. A centered Rectangle2D moved by half the width/depth expresses the same rectangle and keeps the existing flange/hem cardinal skin selections.
- Wall Hook outer profile consists of the wall rib, one diagonal reinforcement, short tip, crossbar and upright. Use a single directional Path2D and a rounded triangular window Path2D; leave extrusion direction, fillet, holes, appearance and drawing unchanged.
- Wood Display V2 glazing strip is a trapezoid with two 45-degree mitres. Use a single local Path2D (base length, diagonal rise/inset, upper length, closure) and retain original XZ frame and signed extrusion.
- Read actual owner sources and verification specifications, pinned CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17 authoring guide and Rectangle2D, move2d, Path2D, Start, directional/LineBy/LineTo/Close, sheet_metal, flange, hem and Sketch/extrude contracts. Public wildcard import convention for changed modeling sources. Local symbolic algebra checked ordered vertices for all four profiles (4, 9, 3, 4), including the triangular corner radii; all match the old expressions exactly. This is not SolidCraft geometry proof.

## Checkpoints

1. Change only the three model source files; no helper element lists or new model roots.
2. Explicit full qualification of sheet-metal-bracket, wall-hook, wood-leddisplay-v2. Preserve 20 sheet edits/restore including thickness reopen and flat bend checks; 11 Wall Hook edits and drawing; 28 V2 edits and seven edited reopens with all assembly and retained reference evidence. Stop and investigate any regression, never relax criteria.
3. Record the previous two Flex Bench Dog changes' exact acceptance results, and update the existing audit/live plan, distinguishing true release blockers from deferred design/performance work. Permanent DEV remains restricted to Bolted Flange.
4. Integrate with /merge only on exact successful evidence and check permanent DEV qualification and cleanup.

## Status

Implemented all four direct profiles and preserved original operations, parameter and verification sources. Full qualification passed on exact head ae412a5e2c231c9bf04dafa766ffc4f4f786d95a, run 48531440257: 3/3 variants, 59 edits, 7/7 V2 edited reopens, all independent comparisons and Wall Hook drawing. CAD build and verification 61.30 s, total pipeline 73.46 s. PR #376 merged to DEV 9e98719794ba19261527ee5715f1df7e28237a6a.

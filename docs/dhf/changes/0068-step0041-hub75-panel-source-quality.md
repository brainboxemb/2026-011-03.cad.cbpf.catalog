# Change 0068 — HUB75 Panel source quality

Step0041; #133 A12/A14. Base DEV 16faa15ba7234446fd4e538e7ee4db55e02d209c; CBPF S128.

## Objective and limits

Make the actual purchased panel readable as a physical assembly: separate rear bay cut, mounting tube creation, reinforcement bosses, locator pins, mounting bores and side trim in their existing operation order. Separate connectors and orientation marks in build(). Explain the local XY/Z datum, asymmetric boss offsets and rear bay outline in source. Use the existing public CBPF wildcard import. Apply the same import and physical placement documentation to the two screen consumers without renaming their public definitions.

No change to the original dimensions, operation sequence, symbolic parameter expressions, body count, component ownership, appearance, public parameters, independent references, expected values, tolerances or process flags. Retain the explicit original bay arcs and entry-level hole datums; alternate primitives, grouped bores and generated-face selectors need independent separate evidence. No library change.

## Checkpoints

1. Review actual panel and both screen sources and dependency declarations.
2. Refactor method boundaries and add source diagrams; preserve expressions and feature sequence.
3. Review exact diff; full panel qualification (both variants, eleven Detailed inputs, ten edit/restore states and four edited reopens) and all actual consumers: two screens, five Display Frame cases and both wooden cabinets.
4. Exact-head green CI, /merge policy, record permanent gate and disposition in #133. No activation or publication.

Implemented physical method boundaries, descriptive profile dimensions and source diagrams, retaining the original alternating relief/tube and boss/counterbore operations. Both screen entries use named fixed placement constants and public wildcard imports; their orientations and instance count are unchanged. Full qualification pending.

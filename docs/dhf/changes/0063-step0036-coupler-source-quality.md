# Change 0063 — HUB75 coupler source quality

Step0036; #310, #133. Base DEV 619b93da; CBPF S128.

## Objective and limits

Make complete coupler names, shared tube geometry ownership and construction
sequence clear to a model author. Document the actual local mounting frame,
rail and receiver sections, clearances and stations in source. Preserve geometry,
feature order, parameter contracts, variant IDs and physical presentation.
No new CAD API, changed reference, tolerance, activation or publication.

## Checkpoints

1. Inventory source and consumers, native name witnesses and metadata.
2. Rename four physical component classes; no compatibility alias.
3. Move shared tube construction to the coupler owner root; keep rear support
   and corner-specific work in their respective modules. Remove unused fit
   argument on male rail path and dispatch by explicit physical construction.
4. Review exact formulas, order and diagrams; retain numerical entry picks
   pending semantic selector capability.
5. Full existing ten coupler and five Display Frame cases; independent geometry
   and all declared edits must pass, unchanged except exact class-name witnesses.
6. Integrate via /merge; check permanent DEV gates before retrospective.

Implemented the four class names and corresponding entry/assembly imports, model metadata and native definition-name witnesses. Shared interface geometry now lives at the coupler root, with explicit Edge and Corner constructions. Added source diagrams for rail section, groove, stations, corner stock and frame layout; split frame build into coupler and optional tube/clamp stages. Existing CAD operations and dimensions are retained. The source readability rule is recorded in AGENTS.md. Exact full qualification pending.

Accepted via #311, DEV c4c234e2. Exact full 48341120482 passed all 15 cases and 21 edits. Permanent gates 48341844824, 48341875733 and 48341850049 passed (no active model selection). See [review](../history/reviews/step0036-coupler-source-quality.md).

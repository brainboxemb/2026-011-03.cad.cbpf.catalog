# Change 0064 — Common HUB75 coupler source ownership

Step0037; #313, #133. Base DEV 89e57c5f, CBPF S128.

## Objective and limits

Make Center, Edge and Corner equal consumers of shared panel interface
dimensions and optional rear reference geometry, rather than coupling
component families through their implementation modules. Remove duplicated
rounded stock expressions in Center and clarify Edge physical build stages.
Add concise diagrams and docstrings directly in the model source.

Keep all fixed values, symbolic expressions, feature sequence, reference
bytes, physical parameters, component names, variant IDs and tolerances.
No new CAD API, alternative tangent geometry, activation or publication.

## Checkpoints

1. Inspect common dimensions, reference module and actual import consumers.
2. Extract pure owner-root dimensions and relocate shared reference features.
3. Reuse Center dimension calculation; split Edge stock and screw support
   construction into readable physical stages. Document actual geometry.
4. Review unchanged numerical expressions and independent verification files.
5. Full existing ten coupler and five frame cases, same pin.
6. Merge policy and permanent gates; final review.

Status: reserved; implementation pending.

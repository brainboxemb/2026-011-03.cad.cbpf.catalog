# Change 0124 — MFT assembly view composition

Follow-up to #45 and Change 0119/0120, in the same presentation workstream as #40. DEV base `32811c118a575a00fd900fdaeb5229db68178425`. Exact CBPF S128 `18dfc7c33ce0191dc572619cb4c41fbc374efb17`, SolidCraft 0.57.0. The pinned model-authoring guide, components.with-exploded-view, executable exploded_views example and backend presentation specification establish fixed world offsets on the final assembly.

## Objective and limits

The actual first MFT exploded PNG shows the worktop and extension separation but hides the far corner set and overlaps the guide/dog with the top. Improve visibility by spreading the rails and corner hardware laterally, placing the guide to the right above the extension and the dog forward, and using a lower camera elevation. Keep the existing eleven exact occurrence targets and one named presentation. Physical geometry, parameters, references, materials, BOM, ordinary cameras and renderer remain unchanged.

## Acceptance

- Full MFT MA-01–MA-06, all four existing edits, independent profiles and original references. Check the exact eleven updated displacements and every displayed/restored body envelope, physical transforms, BOM and complete interference. No new parameter transaction.
- Existing four ordinary PNG and physical STEP blob identities remain unchanged if deterministic. Actual exploded image must improve visibility of both corner sets and guide/dog; inspect generated durable output and gallery provenance before claiming visual acceptance.
- Exact candidate green, predecessor 0123 permanent gates pass before governed integration. No PR publication, new API or infrastructure.

## Status

Technical qualification passed via #395: exact candidate `062d922ec7cd8908990ccb251e8b3edacc1d7bf5`, full 48581037223 (44.59 s CAD / 60.27 s pipeline). DEV `911c4311d2ecc9827bad7b8ea129cd51af598c7b`; ordinary 48581468677, full 48581491049 (53.37 s / 68.63 s) and cleanup 48581473860 passed. Build c53389723d8d82169da1e88cfe877ed34118d48b; actual PNG 7d80523b123db3ada8f69d826cdfb50aee678340 and exact gallery inspected. All four ordinary PNG/STEP blobs unchanged. Visual objective only partly achieved: far corner set occluded, dog projected over top. No final visual acceptance claimed for this candidate; targeted follow-up 0125.

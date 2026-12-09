# Change 0080 — Latch hook blank

Source review #133 A12; step0022 follow-up. No new milestone.

## Design intent

The fixed keeper has a 24 mm mounting width, two R5 lobes concentric with mounting holes (14 mm pitch, 5 mm from the front), and a 15 mm wide neck. The straight transition from the lobes to the neck is tangent. The single fold has a 20 mm outer projection, 10.5 mm height, 2 mm thickness, inside R2.1, K=0.44 and the original measured 138.7667505744678-degree fold angle. Use these physical dimensions to derive the flat blank. Preserve the actual 15.3 mm neck start and original fold angle; do not infer a new design requirement.

## Construction

Read the mandatory Forge skill, pinned S128 model-authoring guide, Path2D and native corner radius, fold and extrude contracts/examples, actual source and independent hook.json, README and STEP verification. The desired sketch consists of a six-corner profile with two R5 tangent fillets. Derive the theoretical sharp corners from the known circle and tangent to the neck start. Use the same dimensions for mounting hole placement. Derive fold X from the formed outer projection and outer bend radius. Derive developed tip X from the formed height, straight tip length and neutral-axis bend allowance. Keep original one base, one pre-fold physical cut and one fold. Use plain English source comments and a small plan/side view.

## Acceptance

- Analytic tangent, bend and tip reconstruction matches the retained source coordinates and original outer/inner tip geometry within 1e-10 mm. No substituted approximate arcs or extra features.
- Full independent LH-01–LH-05, original STEP, native history, hole centers, material and nominal reopen. No change to references, acceptance, parameters, pin, process flags or publication.
- If the native corner radius is not equivalent, retain exact source and document the cause rather than alter the design.

## Status

Reserved; implementation pending.

# Change 0083 — Raspberry Pi enclosure construction

Source audit #133 A12/A16; step0011 follow-up.

## Design intent

The case is a rounded open shell sized from the board footprint. Form the rim, join one annular mounting post and pattern its four positions, then cut the front USB-C/two HDMI openings and right USB/Ethernet opening, floor vent row and shallow engraving. Keep the original fixed connector and post locations; changing fit or moving PCB datums is a different design. Define the distinct fixed dimensions and make the operation sequence readable from build(). Separate PETG presentation from reusable geometry through the public component factory material variant.

## Scope and dependencies

Read the mandatory Forge skill, pinned S128 model-authoring guide, component material/appearance contracts, actual ComponentFactory source, face-attached sketch/extrude, feature rectangular pattern and sketch linear pattern records. The accepted SimpleMFT entrypoint already demonstrates factory.with_material(Material(...))(). Keep the five original editable parameters, name, reference, exact shell/fillet/cut order and command counts. Keep wall-only connector cuts rather than drilling the opposite wall; keep the rim-based engraving because inner floor is divided by posts. No declared assembly/subassembly dependency on this basic owner was found in the eight CI declarations. No private API, pin, process or publication change.

## Acceptance

Full PI-01–PI-06, all seven saved-model edits, nominal reopen, restored independent STEP and material mass/colour verification. Preserve both native patterns and all existing command counts. No altered reference/tolerance or new parameters. Review exact-head source and results before governed merge; record permanent DEV results. No claim of separately measured connector or board fit at each edited state.

## Status

Implemented a short build sequence with model-local shell, mounting-post, front/right connector, floor vent and engraving operations. Named fixed geometry dimensions and kept the original face supports and direct pattern sources. The geometry class no longer accepts material or appearance; the standalone entrypoint selects PETG with the public immutable factory variant. The exact existing operation order and dimensions are retained. Full qualification passed.


Accepted in #345 at DEV `a3513211c4fb706d946c2fdf87a6235868455fcb`. Exact-head full run 48395339114 passed seven edits, nominal reopen, restored independent STEP and material checks. CAD build and verification 11.39 s; total build pipeline 22.87 s. Permanent DEV CI 48395763022, qualification 48395794020 and branch cleanup 48395767205 passed under the restricted owner selection.

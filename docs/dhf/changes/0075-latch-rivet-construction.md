# Change 0075 — Latch rivet construction

Issue #329, source review #133; follow-up to step0023 / Change 0050. No new functional step for this source-only correction.

## Design intent

The purchased latch contains one locking-spring rivet and two identical bail rivets. Define the turned axial half-sections from measured head diameters, shank diameters, axial lengths and end chamfers. Construct the bail rivet on its own X axis once, copy it, turn the copy 180 degrees and place both bodies at the bail pivot in its local frame. Keep the three rigid groups and eight physical bodies.

## Required reading and API

Read the Forge model-authoring skill, pinned S128 model-authoring.md, api/modeling/primitives2d/path.yml, features/revolve.yml, body/copy.yml, transformations/rotate.yml, relevant examples (path_mixed, revolve_cylinder, body_copy), and source path_elements.py. Path2D relative segments and full principal-axis revolves express the measured sections; copy and rotate use the authored origin. Preserve fixed design dimensions; no new visible parameters or geometry.

## Scope and limits

Only the two rivet construction methods and their placements change. The locking spring open-path API gap and bail sheet-fold readability remain separate tasks within #329. Do not mix in new geometry, material, reference bytes, test tolerances, pin or activation changes.

## Independent checks

The retained measured sections give bail axial length 4.87 mm, volume 68.3069683885946 mm³ per rivet, and locking rivet length 3.24 mm, volume 29.32205503228034 mm³ (sum of cylindrical and conical-frustum volumes). Keep exact existing LA-01–LA-05 geometry, material, sheet development and saved reopen checks, including independent eight-body STEP. Inspect the final source and actual SolidCraft copy/placement behavior; no bypass of qualification.

## Status

Reserved; implementation pending.

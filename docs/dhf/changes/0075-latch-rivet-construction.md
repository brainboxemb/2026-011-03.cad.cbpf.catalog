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

Implemented named dimensions and connected relative Path2D sections for both rivet types. The bail rivet is revolved about Axis.X at its local datum, copied and turned 180 degrees before placing the two bodies at X=±6.25 and the original pivot. Locking rivet uses Axis.Z. Analytic cylinder/frustum volume sums match both retained independent values exactly at double precision. No sheet geometry or verification changes.

Accepted on DEV on 2026-12-09 via PR #335. Exact-head run 48387643445 passed; merged revision `919d2a4397849be26cf9296ba5a348a4803eed4a`. Permanent DEV CI 48387952896, independent qualification 48387975777 and branch cleanup 48387958593 passed. Full latch verification and original STEP passed. CAD build and verification 14.48 s; total build pipeline 25.17 s. Parked model owners are not additional permanent CAD runs.

# Change 0077 — Latch mounting foot and handle

Issue #329, source review #133; follow-up to step0023.

## Design intent

The fixed purchased latch has a 43 x 16.5 mm mounting foot with front and rear hinge tabs and two Ø4.2 mm mounting holes at 14 mm pitch. The handle is a 16.5 mm folded channel with two side cheeks, six pivot holes and one spring opening. Use the actual physical datums and named dimensions for the closed blank profiles and their fold lines; explain the fixed web and bend directions with small source diagrams. The retained production source defines foot start 15.5 mm, length 43 mm, width 16.5 mm, first hole offset 23 mm, pitch 14 mm and diameter 4.2 mm. Keep the exact front taper station as a documented measured source value because the independent formed taper dimension is not established.

## API review and scope

Read the Forge model-authoring skill, pinned S128 model-authoring guide, path and fold contracts/examples, counterbore-hole, hole-on, hole-at and sketch linear-pattern records. Use Axis.Z for the underside drill; the positive principal axis is already supported. Face-relative placement on a flat sheet body has not been demonstrated by the pinned hole-on contract; retain the qualified fixed entry rather than invent a face workaround. Keep the combined flat cut with several distinct holes: the S128 linear sketch pattern contract rejects mixed sketches, and fixed symmetric holes do not justify splitting the cut merely to introduce a pattern.

Keep a single closed blank profile for each sheet, fixed web witness and existing fold sequence. No private API, arbitrary point transformations, new dimensions exposed, or altered geometry.

## Acceptance

Full existing LA-01–LA-05, independent original STEP, three rigid groups/eight bodies, four developments, no editable inputs. All references, expectations, tolerances, material, pin and process flags unchanged. Source review confirms each repeated station is expressed from a physical datum or retained measured value and every fold remains the original operation.

## Status

Implemented named foot outline dimensions, developed hinge and corner stations, mounting-hole offset/pitch, explicit four foot and two handle folds, physical handle cutout names and source diagrams. The measured taper station is retained. The underside drill uses Axis.Z. No verification or reference changes.

Accepted on DEV on 2026-12-09 via PR #337. Exact-head run 48389530137 passed; merged revision `eacbe4c357d34ca9d947b2f12824b41650da5777`. Permanent DEV CI 48389975479, independent qualification 48389997676 and branch cleanup 48389980045 passed. Full latch verification and original STEP passed. CAD build and verification 13.26 s; total build pipeline 27.86 s. Parked model owners are not additional permanent CAD runs.

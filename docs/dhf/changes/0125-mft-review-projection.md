# Change 0125 — Separate occluded MFT review members

Follow-up to 0124/#395 and #45; exact DEV `911c4311d2ecc9827bad7b8ea129cd51af598c7b`. The previous full candidate and permanent gates passed, and physical artifacts are unchanged, but actual PNG `7d80523b123db3ada8f69d826cdfb50aee678340` still projects the far corner behind the worktop and the dog over its surface. Correct the specific visual defect rather than changing the renderer. Same S128/SolidCraft 0.57.0 API and named native view.

## Objective and limits

Use the existing orthographic camera. Approximate the screen projection from the visible 805 mm worktop and rail spans: world X projects right/down, world Y right/up, and Z mainly vertical (roughly 0.44 px/mm). Move guide and dog further upwards to clear the worktop projection; stagger the far bracket and insert downwards to clear its lower silhouette. Move the far long rail further out and down to distinguish it from the extension. These are review offsets only, not a physical disassembly path or mechanical clearance dimension. No change to ordinary cameras, physical design, parameter table, reference, renderer or infrastructure.

## Acceptance

- Full existing MA-01–MA-06, all four edits and exact updated eleven view displacements. Verify displayed/restored envelopes, BOM, physical transforms and complete interference. No new parameter transaction.
- Inspect actual durable PNG; identify both brackets and inserts, guide, dog, three rails, worktop and extension. Compare four ordinary PNG and STEP blob identities with the previous build. If the projection still hides parts, record the remaining visual limitation rather than silently accepting it or endlessly repeating presentation trials.
- Exact candidate and permanent gates required; no PR publication. Record image and generated gallery provenance and consolidate the presentation review after qualification.

## Status

Accepted via #396, exact candidate `768efa3152530251b98b04a6a0d907db5ea6f4b8`, full 48582297251 (48.87 s CAD / 60.26 s pipeline). DEV `74c13685a4a1894152b892d3371105f0b7f019c4`; ordinary 48582746898 and independent full 48582771403 (67.38 s / 79.70 s) passed. Actual durable build 8e1d84e1c2e67db73b7c5c3d6768111aa4c68e0a; PNG 6590ad7861b45dd2ea692a6835dd5a1bcad77f3e and exact generated gallery inspected. All eleven members identifiable; left cross rail partly hidden and far bracket close to the front rail in projection. Ordinary four PNGs and physical STEP blob IDs unchanged. Assembly overview accepted, not a physical disassembly instruction. Public HTTP independently unverified.

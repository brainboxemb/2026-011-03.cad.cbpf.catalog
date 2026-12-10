# Change 0108 — Flex Bench Dog working height and insertion depth

Issue #373. Expose `above_worktop_mm` and `insertion_length_mm` independently, both default 20 mm. Retain the datum Z=0, 4 mm solid slot root, current collar/head/leg geometry, Free/Installed behaviour and nominal independent reference. The root thickness remains a fixed physical design choice; an editable third dimension and rounding the flat root (#260) are out of scope. Use the existing source Stepdown from Change 0107 and the pinned CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17, SolidCraft 0.57.0. No other owner, pin, activation, publication or tolerance changes.

## Design and verification

Head height controls the upper cylinder and engraving plane. Insertion length controls cone/cylinder extent, bottom chamfer, slot sketch plane and derived cut depth (insertion length minus 4 mm). Chamfer the independent head cylinder before joining the stop collar; its unique top face gives the direct semantic selection instead of a fixed XYZ pick on a composite with multiple upward faces. This is a history order change, not a physical shape change. Read pinned authoring and API contracts for dimensions, cylinder/Sketch/extrusion, chamfer, Edges/Faces and configuration. Existing independent CadQuery reconstruction was adapted locally to the proposed two dimensions while retaining its separate two-box cross, solid fillets and independent logo. Nominal Free/Installed volumes reproduced exactly; all eight height/configuration combinations valid; moving the top chamfer before the collar join yielded zero symmetric solid difference in all eight CadQuery cases. Values and probe in #373.

## Checkpoints

1. Add two independent inputs and the derived slot length. No redundant exposed dimensions. Keep fixed root 4 mm and all other original defaults. No claimed validated continuous range; sampled head heights 20/25 mm, insertion lengths 15/20 mm.
2. Extend the independent oracle without replacing any reference STEP bytes. Add saved edit checks for independent upper/lower and combined heights, edited reopen, return to nominal, and Free/Installed with changed dimensions. Verify seating collar and slot termination/engraving positions by independent geometry observations; preserve all FB-01–FB-05.
3. Full exact-head qualification of Flex Bench Dog and Simple MFT assembly including original STEP, six original inputs, all original tests and new height cases. No changed-state expected value measured from candidate; preserve limits. Document source and geometry evidence independently.
4. Integrate with /merge only after successful candidate checks and inspect permanent DEV gates. Record actual timing and any gaps.

## Status

Implemented candidate with two independent inputs, fixed 4 mm root, semantic head chamfer and new independent height edit/reopen/configuration checks. Original STEP and existing acceptance limits retained. Candidate qualification pending.

Accepted: PR #375 exact head 5bd2b824b5b76bdb060e3f9d2921345b968dd9ac, full run 48530537592 passed both models, 10 original dimension edits, two original configuration transitions, five height transactions, combined edited reopen and two changed-height configuration transitions, nine height surface picks per observed state, original dog STEP and four MFT edits. CAD build and verification 65.00 s, total pipeline 82.85 s; dog 9.56 s, MFT assembly 64.50 s. Different runner and added checks; no controlled performance comparison. DEV c9aac5c7cffe9943e33630b67cbb3929bf3e5a92, permanent CI 48530945009, qualification 48530963808 and cleanup 48530950309 all passed. #373 closed. Necessary (not sufficient) design conditions: upper height >1.5+0.6 mm and insertion >4 mm. No continuous valid range, root rounding, activation or publication claim.

# Change 0138 — MFT corner chamfer first

Status: candidate; #420. Follow-up to Change 0135 / #414, independent of coupler #415.

## Objective and scope
Move the existing 20 mm external corner chamfer immediately after the stock Box. Edges.VERTICAL then selects only the four stock corners, before the cylindrical seams and slot boundaries exist. The reported failure on opening the saved document is not yet reproduced; the exact diagnostic is unavailable. No geometry, parameters, references, acceptance limits, pin or publication policy changes.

## Authoring review
CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Read catalog authoring skill, pinned model-authoring guide, Box, chamfer, Edges, face and rectangular feature pattern API records and linked examples. Retain the revolve, 51 finished dog holes, 12 excluded grid stations and eight slots. The top planar face remains unique by design.

## Checkpoints and acceptance
1. Apply stock corner chamfer before dog-hole and slot cuts; review source and unchanged parameter relationships.
2. Full existing independent MFT and assembly checks: 51 cones and bores, eight slots, nominal worktop volume 7397120.500187897 mm³ within 0.05 mm³, unchanged envelope and corner geometry, saved parameter edits and reopen, assembly interference and placement.
3. Inspect saved SolidCraft timeline and reproduce opening the document without the reported error. A successful batch alone is not proof of GUI behavior.
4. Exact-head full CI and permanent DEV gates before acceptance; no MAIN promotion. Record actual timing and remaining limitations.

## Candidate evidence and reconciliation

PR #421 exact head `8011cffa87f799c2724bde18e4e9a189026b8c0e`, full run 48888619126: 2/2 cases, eight worktop edits and four assembly edits passed. CAD build and verification 48.89 s; total build pipeline 64.26 s. After #419 merged, only shared build selection and change index conflict. Recreated on current DEV, preserving the identical model blob `c42f5aae329cfa72144609ce97bc0e45512f9eab` and independent checks. Require exact new-head CI. The desktop-specific timeline symptom remains unverified; publishing a passing DEV candidate enables the maintainer to check the original symptom, not a claim that it is fixed. Keep #420 open until that check is confirmed.

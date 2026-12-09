# Change 0082 — Basic plate authoring

Source audit #133 A15; follow-up to the accepted Sample Plate and Vent Plate owners. No new milestone.

## Design intent

Sample Plate demonstrates three sketches, rounded corners, two mounting holes, one native cut pattern, a central raised boss and a drawing. The mounting centers are 12 mm from the plate ends; the 24 mm boss diameter is a separate dimension. Name these design dimensions independently and make the three-sketch sequence explicit. Retain the central bore's qualified finite cut from the boss top: the S128 exact face selector requires one planar normal match, while the finished plate and boss have two upward faces. The bounded through-all datum contract does not establish this compound union case. Do not remove the demonstration sketches or replace them with a different native history.

Vent Plate has one rectangular through cut repeated as a grid. Pass the original cut tool explicitly to rectangular_pattern rather than relying on inference from the current body. Preserve count/pitch and the first opening's left/front edge datum.

## API and retained models

Read the mandatory Forge skill, pinned S128 model-authoring guide, shape-rectangular-pattern, extrude-sketch, body.face, sketch and Hole.on contracts and examples. Bracket keeps two exact through-all Hole.at operations: XZ extrusion side-face association remains unqualified (CBPF #302). The MFT corner insert already uses semantic edge selection, one exact diagonal notch contour and public mirrored lips/lugs; retain rather than manufacture a source change. Plastic Enclosure #210 is explicitly deferred by maintainer; fixed XY positions match the independent production contract, while the floor and rim already follow the saved shell edits.

## Acceptance

Full Sample Plate SP-01–SP-07 (three sketches, five edits, original STEP and drawing PDF/PNG) and Vent Plate VP-01–VP-05 (sixteen edits, nominal reopen). No changes to geometry, parameter inventory, reference, acceptance, pin, process or publication. Record source dispositions separately from qualification. Governed integration only after full exact-head checks.

## Status

Implemented named Sample Plate mounting/boss dimensions and explicit Vent Plate cut pattern source. Both profiles, extents, seed placement and patterns remain equivalent; three Sample Plate sketches and the declared drawing are retained. The other reviewed owners are retained for the reasons above. Full qualification passed.


Accepted in #344 at DEV `d1130bcf65b8bdfc42d2936fd6a59b576dfe11c2`. Exact-head full run 48394683576: Two owners, 21 edits, nominal reopens, Sample Plate STEP and drawing checks. CAD build and verification 6.55 s; total build pipeline 19.79 s. Permanent DEV CI 48394918627, qualification 48394936470 and branch cleanup 48394924007 passed. The permanent gates respect the current restricted owner selection; they are not additional full CAD builds of these parked owners.

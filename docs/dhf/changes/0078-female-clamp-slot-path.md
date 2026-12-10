# Change 0078 — Female clamp receiving-slot profile

Source review #133; follow-up to step0033 and Change 0074.

## Mechanical design

The receiving slot has a 5.8 mm mouth, two 0.5 mm lands, opposed 45-degree flanks and a 1.75 mm depth. The section includes the 0.2 mm entry extension and eight R0.15 corners. The slot is positioned from the rear dovetail datum and cut along the tube direction, leaving the 1 mm end stop. Construct this section in its own local frame and move the completed sketch entity to the datum. Do not shift every vertex in a list comprehension.

## Public API and scope

Read the mandatory Forge model-authoring skill and the pinned S128 Path2D, Polygon2D and move2d records, path_elements.py, parameter_path_radius example and contour transformation tests. Path2D supports relative lines, corner radii at theoretical vertices and closed contours; Shape2D.move inside an active sketch retains symbolic offsets. Use the existing relative segments and move once, no new API or helper. Use named physical dimensions and a short cross-section diagram. Keep the existing entry chamfer picks pending CBPF #752 and the common ring pending CBPF #791.

## Acceptance

The eight local theoretical vertices, all corner radii, plane, translation, extrusion, stop and feature order must remain identical. Keep both Free variants and all five two-panel frame cases in full qualification. Preserve all independent references, eight saved parameter edits, expected native geometry and assembly identities. No new parameter, design, pin, process or publication change. If the public move/rounded path combination cannot preserve these checks, retain the accepted original and document the limitation rather than weakening verification.

## Status

Implemented the eight local vertices with Start, relative lines, corner radii and Close. The flank run is 0.75 mm and the mouth land including extension is 0.7 mm. The single sketch entity move retains the original datum expression; the extrusion and entry chamfer remain unchanged. Accepted via PR #339; full exact-head run 48390860969 passed seven CAD cases and eight saved edits. CAD build and verification 101.14 s; total build pipeline 113.90 s. Merged DEV revision `5d20c88c3b7136f04d0c1d8e6057ad82f89643ce`; permanent CI 48391388909, qualification 48391418877 and cleanup 48391392253 passed. Parked owners remain excluded from automatic permanent CAD builds.

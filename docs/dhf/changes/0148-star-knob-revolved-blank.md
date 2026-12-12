# Change 0148 — Star Knob revolved blank

Step0046 / #437. First user-requested modeling checkpoint only, separate from MAIN promotion #436. Source: supplied drawing and XZ sketch screenshots, [tutorial](https://www.youtube.com/watch?v=4-Mcu9bwIks). Video playback unavailable; dimensions are interpreted from drawing. Provisional part name Star Knob.

## Design
Five independent inputs: height 35, head Ø54, stem Ø28, straight head rim height 16, crown radius 130 mm. Interpret 16 as measured from the underside shoulder to the outer crown edge, not the apex. Crown center on Z axis at Z=35-130. Rim at 32.165246825 mm, shoulder at 16.165246825 mm. Sharp external section only; bore, scallops, R2 shoulder fillet, bottom chamfer and presentation deferred. One closed XZ sketch and a 360° revolve around Axis.Z.

## Source and verification
CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Read pinned model-authoring guide and ArcTo, cadmath.sqrt, revolve, component API and path/revolve examples. Use a true three-point circular arc with radius-derived coordinates (dimensionless square-root ratios), not an approximated spline. No private API. Model owner remains process-disabled while incomplete.

Verify one closed solid, extent ±27 mm XY / Z=0..35, nominal volume 49855.355412594 mm³, exact stem and rim cylinder radii and intervals. Independently calculate volume as two cylinders plus spherical cap; verify saved edits of head diameter and crown radius using the same design equations, with 0.0001 mm and 0.05 mm³ absolute limits. Check one revolve command. No complete finished-part STEP or manufacturing acceptance claim. Keep on draft branch until review; no change to DEV or MAIN during ongoing promotion.

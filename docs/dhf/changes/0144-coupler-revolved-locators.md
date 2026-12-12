# Change 0144 — Revolved HUB75 stepped locators

Step0045, #415; follow-up to 0141 and 0143. Starting DEV `af455eff66a5764079c3e24f38448b88d0e3b92c`. CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0 unchanged.

## Objective and scope
Use one shared dimensioned radial XY section and direct additive revolve per locating pad and pin, replacing the two-cylinder tool composition and placement. Preserve R4.7 pad to Y=2.4, R1.05 pin to Y=4.4, zero Center overlap and 0.05 mm Edge/Corner overlap, all XZ stations, cut order and handedness. Existing screw seats and rear holes remain unchanged. No physical design, editable parameter, independent reference, tolerance, variant, runtime or publication policy change.

## Design review and evidence
Read the pinned authoring guide, revolve and Plane.move contracts and positioned revolve example, actual family source and independent verification specification. The shared `stepped_locator` expresses the manufactured section directly with one closed Path2D and Axis.Y through the positioned sketch origin. Center/Edge add two revolved features; each Corner adds one. Center retains its two bushing clearance cylinders. No private API or transformed revolve tool.

Diagnostic #425 exact `f69a94dde2a9c514afbc59cf4aac2e678507a4ed`, run 48890596522, passed all 25 full cases, 19 STEP comparisons and 42 edits. Same-host ABBA #427 run 48891541800 repeated all checks four times successfully. CAD mean 138.33 to 135.00 s (-2.4%); model creation worker sum 156.26 to 151.17 s and parameter-change worker sum 32.59 to 29.12 s. The small elapsed difference is within trial spread; this supports absence of a demonstrated material regression, not a guaranteed speedup. Adopt for source and feature-history simplicity.

## Checkpoints
1. Transfer only the four source and eight operation-count expectation blobs differing between C1 and C2, after verifying the C1 blobs match current DEV. Keep normal ten public couplers plus five frame cases, no diagnostic workflow or inventory additions.
2. Full exact-head 15-case PR CI: unchanged nominal geometry, references, parameter edits and consumer checks. Confirm exact intended operation count changes. No tolerance relaxation.
3. Repository /merge, permanent DEV ordinary build, independent impacted verification and exact generated scope; verify actual direct additive revolve history. No MAIN promotion. Record the final Step0045 review and close diagnostics once accepted.

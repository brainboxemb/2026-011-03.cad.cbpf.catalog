# Change 0067 — Coupler model imports and Corner contour

Step0040; #318, #133; related #11 and #12. Base DEV ab3d2577, CBPF S128.

Use the existing execution.import_paths (models/**/cbpf), unique reusable
module names, module-qualified dimensions and the public CBPF wildcard
import in authoring sources. Preserve independent geometry, public variant
IDs, parameters, materials and tolerances. Rename vague contour functions
by their physical role, document the actual contour and separate build
stages. Compare against Center's existing named construction.

First qualify the import and naming changes on the ten coupler and five
frame cases. Separately evaluate public Path2D radius syntax with the
existing radii. #12 documents negative tangent lengths in Small/Large:
a radius correction would change the design and needs independent approval.
Do not merge a failing radius experiment or replace independent references.
No new generic CAD API, runtime path configuration, activation or publication.

Implemented import and naming candidate using existing configured roots. Corner rounded profile uses descriptive dimensions; existing exact arcs retained for separate radius diagnostic. Full qualification pending.

## Separate diagnostic (not an acceptance candidate)

Exact 6d7f075 / 48347987724 failed both handed Corner variants at Medium → Small: the native Rounded Corner stock sketch would flip. Current candidate uses the historical #12 provisional 0.25 mm straight tangent margin after the neighboring outer radius. Expected inner radii 8.8734375 / 10 / 8.395 mm at Small/Medium/Large. No changed expectations or references. Reconcile with accepted short imports at 8085e671; measure whether legacy geometry still matches. Do not merge this diagnostic.

## Maintainer correction

The invalid tangent domain is a model defect. Correct it using associative cadmath bounds and public native Path2D radii; do not preserve reversed tangent segments for the sake of old Small/Large volume records. The existing Corner candidate now expresses the minimum arm span explicitly, retains the provisional 0.25 mm straight segment and the unchanged outer radius. The retained independent replay has an opt-in corrected-radius mode using its original numeric source expressions and operations; run into a separate output directory, compare corrected design and original Medium, and only then update affected edit expectations. Historical source, STEP and tolerances are unchanged. This replay mode is implemented but not yet executed. Center and Edge require their corresponding native contour/radius corrections in subsequent bounded changes (#12).

## Original OpenSCAD design and remaining models

Read 2026-006-01.cad.HUB75-display-frame at 4c1673680011f374993ca424d66b5b29c062a28e, v1.2/cad/project_components/_lib/coupler_profile.scad, coupler_plus_profile_2d. It defines separate ir/or limits but omits subtracting the neighboring convex radius from the available arm span, just like the retained SolidCraft expressions. The defect is inherited from modeling, not from CBPF. The shared minimum tangent margin is 0.25 mm (proposed in #12), not a public parameter. Center and Edge now use the same geometric principle and native Path2D radius elements, with their own physical span expressions. The Center guide uses the same corrected radius as the base; its genuine non-quarter-circle tangent tip geometry remains explicit. Edge reference replay point check still checks the explicit wedge and clearance arcs; native blank verification replaces its former manual-arc inventory check. No candidate volume is used as an oracle. Existing expected values remain unchanged until the independent corrected-source replay.

One-time focused design qualification: temporarily select the four standard size-edit variants and add model-owned verification hooks for independent original-source replays. Nominal expectations unchanged; no old Small/Large volume assertions are rewritten in this diagnostic. Compare native edits with corrected source measurements; log exact independent values. Restore the complete owner inventory and full verification and remove the temporary hooks before integration. No runtime, workflow or generic test infrastructure change.

Focused run 48352264623 at 2223392e independently replayed all twelve size states. Both Corner hands and Center passed all three geometry edits; Center's old native-command count correctly rejected the new 3 fillets. Edge half-profile with mirror still rejected Small despite a positive tangent span. Use the same complete declarative twelve-corner path as Corner for Edge, with symmetric symbolic coordinates and no mirror seam. No radius or shape change; native operation witnesses are deliberately updated for the construction change. Repeat focused validation before adopting independent measured values.

Focused plain run 48352627995 at 442f66f7 passed all four standard members and 12 native edits, with independent original-source replays for all twelve size states. Medium is unchanged. Before restoring the declared full selection, run the same one-time focused qualification on the four historical patterned standalone size contracts, reusing their retained mark/hole replay. This avoids leaving stale Small/Large expectations behind. No change to public variant inventory will be integrated.

Focused patterned run 48353256852 at a51f616a passed Edge and both Corner variants (nine edits); their independent revised volumes are recorded. Center's independent replay (not the model) initially failed the Small mark-profile count: its original rectangle corners 2 and 4 are solved by horizontal/vertical constraints, while the first replay incorrectly reused their Medium stored coordinates. Reconstruct those two corners from the actual opposite fixed corners and rerun Center alone. Medium independent patterned geometry already matched.

Focused Center patterned run 48353980793 at 1869633c passed 3 native edits; independent corrected Small = 6610.99371798616 mm³. Total one-time corrected-design evidence: four plain and four patterned size members, 24 independent native edits with separately replayed physical geometry. All Medium expectations match. Restored original ci.yml and full 15-case build selection, removed all temporary verification hooks, retained the independent replay as a standalone model-owned utility. Existing fixed numerical tolerances, nominal STEP blobs and publication policy unchanged. Exact final full CI pending.

## Finish the frame import graph

Reuse unique short module names and public CBPF wildcard imports for frame tube, Free clamps and display/mechanical frame. Full prior frame-import candidate 48349269924 passed 8 cases at 48802927. Reconciled with accepted radius correction #320 at 16faa15b; rerun exact combined consumer source. No geometry change.
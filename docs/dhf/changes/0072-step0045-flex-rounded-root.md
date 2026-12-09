# Change 0072 — Flex Bench Dog rounded root diagnostic

Step0045; #260, #133 A04. Base 1ef116cea31957ba16379d4f901fa5469c2bc979; CBPF S128.

## Objective

Investigate an upper root fillet on the already rounded cross cutting tool before subtracting it. Use a proposed fixed 0.5 mm roof radius (not yet a design-approved dimension), preserve the highest termination Z=-4, external dimensions, configuration and six inputs. Keep the tool longer than the stem by 1 mm to avoid a coincident lower face. The four concave sketch radii remain associative. Use the existing public shape modifier and Boolean, no private API or new model roots.

## Evidence and gate

- Independent CadQuery 2.8.0 full-body construction with the retained original collar, stem, head and regular logo. Reproduce the flat-roof volume and zero symmetric solid difference first; compute the changed geometry for Free, Installed and all five individual dimensional edits. Require one valid solid, unchanged bounds, no removed material relative to the accepted model, cutter top Z=-4.
- Explicitly diagnostic work branch: full existing independent STEP is intentionally different and is retained immutable. Focused native check for both actual owners with independently calculated changed volume expectations, existing configuration, reopen, logo and assembly fit/edit checks, unchanged numerical tolerances. Do not claim independent STEP parity for the changed design. Keep the assembly's historical reference and its unrelated checks.
- If the modified cutter cannot execute or regenerate, record the exact failure and investigate public alternatives, not a workaround in the accepted model. Do not merge this diagnostic without design acceptance and a separately qualified new independent reference.
- No changes to toolchain, activation, publication, production STEP or accepted DEV expected values. Geometry validity and added material do not establish strength or fatigue performance.

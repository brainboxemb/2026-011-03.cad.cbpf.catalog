# Change 0103 — Coupler guide profile ownership

Issue #133. Continue the owner-by-owner source review after Change 0085. The Center guide uses a module-level function returning a single Path2D list. Edge rounding similarly hides a profile in a function whose only call site is the guide-end sketch loop.

## Engineering intent and scope

The Center guide follows the rib/bay clearance and rounded outside cross; two internally tangent circular arcs form each arm tip. The Edge guide removes six matching tangent wedges without cutting the rear base. Keep the actual profile, mirrored copies and extrusion together in the owning methods. Retain the exact symbolic tangent calculations, arc order, local frame, reflection axes, extrusion direction and depth. Retain the genuinely shared two-section rib loft profile and necessary reusable tangent-tip mathematics. No new public API, CAD geometry, physical names, feature/parameter semantics, verification expectations or reference changes. Do not substitute approximated point contours or a guessed local transformation for the current exact symbolic expressions. Do not claim a speed improvement from a source-only refactor.

## Dependencies and review

Pinned CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0 / v0.3.13. Read the mandatory authoring skill, pinned model-authoring guide and public Path2D, ArcTo, Sketch, Sketch.mirror and Sketch.extrude records plus linked path_absolute, parameter_path_radius, sketch_pattern_mirror and extrude_xz examples. Read Center and Edge geometry, their current Verification Specification and the frame consumer's actual construction. All 33 owner ci.yml files checked; the two-panel display frame is the only declared dependent owner.

## Checkpoints

1. Move the Center guide contour and its dimensions into _build_guides; retain _tangent_tip as a necessary shared circle calculation. Keep one coherent diagram explaining the negative sketch quadrant.
2. Keep the Edge rounded-wedge geometry and path definition in _rounded_ends. Preserve exact tangent formulae and the three explicit local frames; compute identical arm-local points once before applying them in the three orientations. Keep the rib loft's two-section profile shared. No manual shape-transformation replacement without independent evidence.
3. Review the exact diff, confirm unchanged owner configuration, entrypoint, verification, and reference blobs. Run full ten coupler variants and all five direct frame variants, including both patterned qualification-only cases. Retain 21 declared parameter edits, nine independent STEP comparisons and all existing assembly observations. Report actual per-variant costs; no tolerance/selection changes.
4. Integrate with /merge after exact candidate passes, then confirm permanent qualification, CI and cleanup. No publication or activation.

## Status

Center now authors its guide wall, three reflections and extrusion in _build_guides; the two-circle mathematical helper remains. Edge now authors the wedge and reflected cuts in _rounded_ends, with the original exact points calculated once. Shared rib loft remains unchanged. PR #368 exact head eba62bd583b999c42d70e91372459bbd8b230865, run 48521465757 passed 15 full cases, 21 edits and nine independent STEP comparisons (CAD 125.34 s, pipeline 136.74 s). Integrated DEV c441a3f902c5552f5f7a09e52f4fb4683e066cd1; permanent CI 48522068374, independent qualification 48522087176 and cleanup 48522071697 passed.

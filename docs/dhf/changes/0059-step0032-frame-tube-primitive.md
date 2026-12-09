# Change 0059 — Frame tube public primitive review

Step0032, #299, #133 A07. Reserved on DEV e2e22238bfedd619803c812f200556a0eb9c2cc4; S128.

## Objective

Assess the public Tube helper for the purchased round HUB75 frame tube.
The existing two concentric circles extruded once are clear and efficient;
the alternative explicitly expresses a hollow round section, but uses
a native cylinder and shell.

## Acceptance

- Preserve nominal 360 mm length, centered X-axis, outer R5, inner R4,
  open bore, aluminium and exactly one editable length. Retain all
  independent geometry assertions, three native edits 300/500/360 and
  tolerances. Change command contract only for the intentional construction.
- First qualify actual standalone component and review operation cost.
  Adopt only if correct, maintainable and no material performance penalty.
  Different CI hosts are observational, not a controlled speed benchmark.
- If adopted, qualify the actual five display frame variants (including
  both internal patterned cases); retain assembly reference and edit
  contracts. If rejected, retain existing one-extrusion source and
  document the rationale. No pin, process flag or publication change.

## Checkpoints

Reserve; standalone candidate; review geometry and performance;
actual consumer qualification if accepted; integration and retrospective.

Candidate A: direct Tube with one editable length and fixed 10 × 1 mm stock. Replace only the intentional command-count assertion; retain all independent geometry and edit checks. Full standalone gate first.

Candidate A passed exact full 48329162206: one case, three edits, exact bore and material. CAD 2.56 s, pipeline 14.80 s, parameter changes 0.71 s. Prior accepted annular extrusion 48278998894: CAD 1.19 s, pipeline 15.11 s, parameter changes 0.04 s. Different EPYC CPUs (7763 versus 9V74) preclude causal benchmark claims. The current single extrusion is already simple and avoids shell recomputation; do not adopt Tube merely to shorten authoring. [CBPF #793](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/793) tracks efficient round Tube lowering or shell optimization and controlled qualification. Restore source and expected YAML byte-for-byte, repeat narrow full owner gate on current branch to confirm final state and gather current annular timing. No consumer expansion because no model change.

Final restored annular run 48329617996 passed all three edits: CAD 1.25 s, pipeline 14.87 s, edits 0.04 s, EPYC 9V74. Accepted retention via #300, permanent gates green. See [final review](../history/reviews/step0032-frame-tube-primitive.md).

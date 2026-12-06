# Independent geometry reference

`production-reference.step` is the unchanged production CAD build's
`build:dev/models/sheet-metal-bracket/model.step` Git blob
`c6323c6ebe53cfcdc5f5af10e0578235ab646326`. It predates the S106 port.
The original supplied SolidCraft JSON and SC are retained in ../reference.
The fixed edge picks, sheet rule and feature sequence are copied from that
source, not reverse-engineered from the new candidate.

This candidate remains process-disabled until native history, independent
STEP parity, saved parameters and the complete consumer pin regression pass.

Transferred from the historical diagnostic PR brainboxemb/2026-011-02.cad.solidcraft#497 at d05b06c2117a5ab3949d1f23ddc40b308e4357a4. Current S107 CBPF pin is retained. The source change is namespace-only; independent reference and parked status remain unchanged.

## Current S107 evidence

Reconciled branch e048702c, focused full run 47660380857: all ten native
input parameters, three edit/restore pairs, closed baseline and unchanged
original STEP passed. Maximum STEP surface deviation 3.0316726906676195e-10
mm, volume delta 1.4588295016437769e-9 mm³. Native 5.77 s, host pipeline
28.16 s. Long flange height 30→35 increases max X by 5·cot(60°) and max Z
by 5 mm; restoration returns the original envelope and volume. The formula
is a candidate corner-intersection contract, not evidence that the source
model was independently edited. Additional hem edit and native command
inventory checks are requested; keep process:false until reviewed.

Run 47660692398 at 99ed5e9a passed all eight edit/restore states and the
native sheet feature inventory (one rule, three sheet.flange, one sheet.hem).
The 8→10 mm hem extension adds exactly 240 mm³, consistent with the full
60 mm hem width and 2 mm thickness, with the original outer envelope unchanged.
Native 5.47 s, pipeline 19.15 s. Tighten this analytic volume check and probe
the separate end flange and shared sheet-rule thickness. Keep default STEP
and tolerances unchanged. No activation before these tests are evaluated.

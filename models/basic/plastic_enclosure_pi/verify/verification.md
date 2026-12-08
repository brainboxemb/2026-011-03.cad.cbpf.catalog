# Plastic Enclosure Pi — design verification

## Design intent and independent basis

Use the restored reference, not the earlier incomplete shell or regressed SCPF geometry. Independent source replay established the complete shell, five floor vents, mounting posts, ports, rim and engraving; see the retained restoration record for corrections and provenance. The complex-solid edit volumes are independent retained source-derived values, not an analytic claim about arbitrary dimensions. Current checks use the nominal STEP plus edited envelope, volume and presentation.
See [restored geometry provenance](restoration.md).

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| PI-01 | One closed restored enclosure; nominal bounds (−47.5,−33,0) to (47.5,33,24), error ≤0.0001 mm; edited XY spans board size plus 10 mm. | YAML and six edited states. |
| PI-02 | Nominal volume 23844.172022030103 mm³, error ≤0.05 mm³; edited-state volumes match the independent source-replay table in Python. | Nominal and edit volume. |
| PI-03 | Restored independent STEP blob f4da31253e08aed2ce2bd698beef67992d97cc4b, ≤0.05 mm surface and ≤0.05 mm³ volume deviation, sample spacing 0.25 mm. | Full nominal reference comparison. |
| PI-04 | Five native mm inputs; PETG 1.27 g/cm³, #2A8696. Existing nominal command inventory includes the applied mounting-post pattern and vent sketch pattern, not plastic.boss. | YAML and presentation after every edit. |

## Edit coverage and limitations

Cumulative changes: board width 87, board depth 58, height 26, wall 2.2, corner radius 6 mm; then one atomic restore to 85, 56, 24, 2, 5 mm. The six volume targets in the executable test correspond to these states in order. This does not independently compare the full STEP at every edited state or assert edited-state save/reopen. The older qualification did; do not conflate it with current coverage.

[Nominal executable contract](model.expected.yml) and [behavioral tests](model.verify.py) define the exact current numeric expectations. Baseline checks nominal conditions; focused/full run the behavioral suite. Numeric tolerances are inherited verification limits, not manufacturing tolerances. The native probe opens the saved nominal state for each independent sequence and retains cumulative edits in memory; no edited persistence check is claimed unless explicitly implemented.

## Historical evidence

[Original qualification note](../../../../docs/dhf/history/design/models/basic/plastic_enclosure_pi/verification.md) (unchanged); its original relative paths and historical claims refer to [the pre-i002 revision](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/plastic_enclosure_pi/verify/verification.md). Current runner semantics: [verification guide](../../../../docs/verification.md).

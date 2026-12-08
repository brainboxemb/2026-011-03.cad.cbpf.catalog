# HUB75 Frame Coupler — design verification

## Design intent and independent basis

Center, Edge, Corner Left/Right and their tube rail/receiver interfaces share a panel mounting datum. Current public entries use plain geometry. Independent source replay uses original sketch points, loft and native features; plain Center volumes restore the removed marking volume from the patterned source oracle. Reference source provenance and historic Small/Large controls are retained below.

## Requirements and proof

| Family | Nominal volume (mm³) | Current edited coverage | Reference |
| --- | ---: | --- | --- |
| [Center plain](center/variants/plain.expected.yml) | 17837.386443570107 | Small/Large/Medium restore | Analytic/source replay volume and bounds; no STEP field in plain contract |
| [Edge](edge/model.expected.yml) | 11788.368618484608 | Small/Large/Medium restore | Pinned STEP |
| [Corner left](corner/left.expected.yml) / [right](corner/right.expected.yml) | 12743.41449385784 / 12743.41449385785 | Small/Large/Medium restore each | Pinned STEP |
| [Edge rail](edge/tube.expected.yml) | 14890.093727429927 | Nominal only | Pinned STEP |
| [Corner left rail](corner/left_tube.expected.yml) / [right rail](corner/right_tube.expected.yml) | 11288.770235304111 / 11288.770235304137 | Nominal only | Pinned STEP |
| [Edge receiver](edge/tube_receiver.expected.yml) | 14502.135374091771 | Fit changes and restore | Pinned STEP |
| [Corner left receiver](corner/left_tube_receiver.expected.yml) / [right receiver](corner/right_tube_receiver.expected.yml) | 11150.298530399888 / 11150.298530399898 | Fit changes and restore each | Pinned STEP |

## Coverage and limitations

CO-01: every declared active variant is one closed body with exact variant YAML bounds (coordinate error ≤0.0001 mm) and volume (≤0.05 mm³). CO-02: nominal user parameters and red #B80D0A must match each contract. CO-03: for base variants, independent atomic size/wall/base/guide states 60/2/2/4, 100/6/4/10, 80/4/3/6; receiver fit 0.1/0.3/0.2. Exact edited bounds and volumes live in YAML. CO-04: where declared, compare the pinned independent nominal STEP at 0.05 mm and 0.05 mm³, spacing 0.25 mm. CO-05: existing STL chord 0.04 mm is an export setting; historical mesh qualification is not a recurring full physical print/fit test.

Ten public variants are selected by [ci.yml](../ci.yml); the ten additional patterned contracts are retained but not standalone active public entries. Patterned consumers have their own active contracts. Small/Large physical fit, configuration behavior and elastic preload are not established by these discrete volume/bounds edits. No new pattern or geometry is authorized.

Exact current numeric expectations are in the variant YAML; inherited tolerances are verification limits, not manufacturing tolerances. See the [verification guide](../../../../docs/verification.md).

## Historical evidence

[qualification.md](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/qualification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/hub75_frame_coupler/verify/qualification.md))

[center/verification.md](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/center/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/hub75_frame_coupler/verify/center/verification.md))

[center/stl-verification.md](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/center/stl-verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/hub75_frame_coupler/verify/center/stl-verification.md))

[edge/verification.md](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/edge/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/hub75_frame_coupler/verify/edge/verification.md))

[corner/verification.md](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/corner/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/hub75_frame_coupler/verify/corner/verification.md))

Historical source and evidence remain unchanged; old paths refer to their pinned original context.

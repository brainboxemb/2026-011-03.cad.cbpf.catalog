# CAD build verification report

Recorded: 2026-12-12T10:17:38+00:00
Source: `main` / `2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16`
CBPF: `242fa0f5c08fbdad76bca3350ce2688b62c3aefe` (step0139)
SolidCraft: 0.61.0
Build result: **passed**
Total build pipeline: 129.77 s
CAD build and verification: 116.76 s

GitHub Actions run 48962054997, attempt 1.

This report covers only the selected variants in this attempt. A previous run or an unselected model is not current qualification. Phase and RPC durations are inclusive and can overlap.

## Results by model variant

| Variant | Profile | Build | Verification | Coverage | Recorded parameter-change calls | Seconds |
|---|---|---|---|---|---:|---:|
| bolted-flange | baseline | passed | passed | deferred | 0 | 2.29 |
| bracket | baseline | passed | passed | deferred | 0 | 0.71 |
| csg-cube | baseline | passed | passed | deferred | 0 | 2.54 |
| hinge | baseline | passed | passed | deferred | 0 | 1.36 |
| plastic-enclosure | baseline | passed | passed | deferred | 0 | 1.10 |
| plastic-enclosure-pi | baseline | passed | passed | deferred | 0 | 2.39 |
| plate | baseline | passed | passed | deferred | 0 | 0.73 |
| sample-plate | baseline | passed | passed | deferred | 0 | 1.00 |
| sheet-metal-bracket | baseline | passed | passed | deferred | 0 | 1.54 |
| vent-plate | baseline | passed | passed | deferred | 0 | 0.72 |
| wall-hook | baseline | passed | passed | deferred | 0 | 5.98 |
| corner-bracket | baseline | passed | passed | deferred | 0 | 3.21 |
| corner-bracket-chamfer | baseline | passed | passed | deferred | 0 | 2.53 |
| corner-bracket-sharp | baseline | passed | passed | deferred | 0 | 2.62 |
| flex-bench-dog | baseline | passed | passed | deferred | 0 | 2.35 |
| guide-rail | baseline | passed | passed | deferred | 0 | 1.28 |
| guide-rail-makita | baseline | passed | passed | deferred | 0 | 2.09 |
| hub75-frame-coupler-center | baseline | passed | passed | deferred | 0 | 3.57 |
| hub75-frame-coupler-corner-left | baseline | passed | passed | deferred | 0 | 2.48 |
| hub75-frame-coupler-corner-left-tube | baseline | passed | passed | deferred | 0 | 2.68 |
| hub75-frame-coupler-corner-left-tube-receiver | baseline | passed | passed | deferred | 0 | 3.14 |
| hub75-frame-coupler-corner-right | baseline | passed | passed | deferred | 0 | 1.97 |
| hub75-frame-coupler-corner-right-tube | baseline | passed | passed | deferred | 0 | 3.65 |
| hub75-frame-coupler-corner-right-tube-receiver | baseline | passed | passed | deferred | 0 | 3.16 |
| hub75-frame-coupler-edge | baseline | passed | passed | deferred | 0 | 3.28 |
| hub75-frame-coupler-edge-tube | baseline | passed | passed | deferred | 0 | 6.87 |
| hub75-frame-coupler-edge-tube-receiver | baseline | passed | passed | deferred | 0 | 7.34 |
| hub75-frame-tube-10mm | baseline | passed | passed | deferred | 0 | 0.56 |
| hub75-panel | baseline | passed | passed | deferred | 0 | 11.44 |
| hub75-panel-basic | baseline | passed | passed | deferred | 0 | 0.46 |
| hub75-tube-clamp | baseline | passed | passed | deferred | 0 | 3.50 |
| hub75-tube-clamp-male | baseline | passed | passed | deferred | 0 | 2.28 |
| latch | baseline | passed | passed | deferred | 0 | 10.64 |
| latch-hook | baseline | passed | passed | deferred | 0 | 0.91 |
| mft-rail-corner-insert | baseline | passed | passed | deferred | 0 | 1.57 |
| mounting-rail-m8 | baseline | passed | passed | deferred | 0 | 2.50 |
| mounting-rail-m8-short-length-driven-qualification | baseline | passed | passed | deferred | 0 | 2.18 |
| mft-rail-corner-bracket | baseline | passed | passed | deferred | 0 | 1.73 |
| simple-mft | baseline | passed | passed | deferred | 0 | 4.81 |
| benchdog-clamp | baseline | passed | passed | deferred | 0 | 2.63 |
| hub75-display-frame-2panel | baseline | passed | passed | deferred | 0 | 16.65 |
| hub75-display-frame-2panel-tube | baseline | passed | passed | deferred | 0 | 24.66 |
| hub75-display-frame-2panel-tube-dovetail | baseline | passed | passed | deferred | 0 | 23.67 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | baseline | passed | passed | deferred | 0 | 33.45 |
| hub75-display-frame-2panel-tube-qualification-patterned | baseline | passed | passed | deferred | 0 | 36.37 |
| hub75-screen | baseline | passed | passed | deferred | 0 | 9.91 |
| hub75-screen-2panel | baseline | passed | passed | deferred | 0 | 12.35 |
| mft-rail-corner-assembly | baseline | passed | passed | deferred | 0 | 5.30 |
| simple-mft-assembly | baseline | passed | passed | deferred | 0 | 22.53 |
| wood-leddisplay-v1 | baseline | passed | passed | deferred | 0 | 4.68 |
| wood-leddisplay-v1-detailed | baseline | passed | passed | deferred | 0 | 12.18 |
| wood-leddisplay-v2 | baseline | passed | passed | deferred | 0 | 6.34 |
| wood-leddisplay-v2-detailed | baseline | passed | passed | deferred | 0 | 11.66 |
| simple-box | baseline | passed | passed | deferred | 0 | 0.64 |

### bolted-flange

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/bolted_flange/verify/verification.md): `models/basic/bolted_flange/verify/verification.md`.

Independent expectations: [`models/basic/bolted_flange/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/bolted_flange/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 87289.151880 | 87289.151880 |
| Bounds (mm) | (-50, -50, 0) to (50, 50, 26) | (-50, -50, -2.05814788e-16) to (50, 50, 26) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/bolted-flange/measurements.json) | passed |
| [Parameter verification](models/bolted-flange/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 0.49 |
| measure_save | 1 | 0 | 0.35 |
| snapshot | 1 | 0 | 0.19 |
| load_model | 1 | 0 | 0.16 |
| baseline_parameter_verification | 1 | 0 | 0.04 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.03 | 0.03 |
| view.pick | 1 | 0.01 | 0.01 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |

### bracket

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/bracket/verify/verification.md): `models/basic/bracket/verify/verification.md`.

Independent expectations: [`models/basic/bracket/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/bracket/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 22385.309770 | 22385.309770 |
| Bounds (mm) | (0, -30, -30) to (40, 30, 0) | (0, -30, -30) to (40, 30, 0) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/bracket/measurements.json) | passed |
| [Parameter verification](models/bracket/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 1 | 0 | 0.26 |
| measure_save | 1 | 0 | 0.21 |
| execute_model | 1 | 0 | 0.14 |
| load_model | 1 | 0 | 0.05 |
| baseline_parameter_verification | 1 | 0 | 0.02 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.02 | 0.02 |
| view.pick | 1 | 0.00 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |

### csg-cube

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/csg_cube/verify/verification.md): `models/basic/csg_cube/verify/verification.md`.

Independent expectations: [`models/basic/csg_cube/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/csg_cube/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 36621.835452 | 36621.835452 |
| Bounds (mm) | (-25, -25, -25) to (25, 25, 25) | (-25, -25, -25) to (25, 25, 25) |

Individual body limits: 0.0001 mm; 1 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/csg-cube/measurements.json) | passed |
| [Parameter verification](models/csg-cube/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 0.62 |
| measure_save | 1 | 0 | 0.46 |
| snapshot | 1 | 0 | 0.30 |
| load_model | 1 | 0 | 0.11 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.00 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| parameters.list | 3 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| document.inspect | 1 | 0.00 | 0.00 |

### hinge

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/hinge/verify/verification.md): `models/basic/hinge/verify/verification.md`.

Independent expectations: [`models/basic/hinge/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/hinge/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 2 | 2 |
| Closed bodies | 2 | 2 |
| Volume (mm³) | 11152.813532 | 11152.813532 |
| Bounds (mm) | (-40, 0, -26.5788383) to (40, 48.6339746, 8) | (-40, 0, -26.5788383) to (40, 48.6339746, 8) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hinge/measurements.json) | passed |
| [Parameter verification](models/hinge/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| [Joint verification](models/hinge/joint-baseline.json) | recorded |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 2 | 0 | 0.32 |
| measure_save | 1 | 0 | 0.16 |
| load_model | 1 | 0 | 0.11 |
| execute_model | 1 | 0 | 0.07 |
| build_document_reset | 1 | 0 | 0.01 |
| joint_baseline | 1 | 0 | 0.00 |
| baseline_parameter_verification | 1 | 0 | 0.00 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| component.list | 2 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |
| joint.inspect | 1 | 0.00 | 0.00 |

### plastic-enclosure

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/plastic_enclosure/verify/verification.md): `models/basic/plastic_enclosure/verify/verification.md`.

Independent expectations: [`models/basic/plastic_enclosure/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/plastic_enclosure/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 24697.818516 | 24697.818516 |
| Bounds (mm) | (-40, -25, 0) to (40, 25, 32) | (-40, -25, 0) to (40, 25, 32) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/plastic-enclosure/measurements.json) | passed |
| [Parameter verification](models/plastic-enclosure/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 1 | 0 | 0.37 |
| measure_save | 1 | 0 | 0.33 |
| execute_model | 1 | 0 | 0.30 |
| load_model | 1 | 0 | 0.06 |
| baseline_parameter_verification | 1 | 0 | 0.02 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.02 | 0.02 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |

### plastic-enclosure-pi

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/plastic_enclosure_pi/verify/verification.md): `models/basic/plastic_enclosure_pi/verify/verification.md`.

Independent expectations: [`models/basic/plastic_enclosure_pi/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/plastic_enclosure_pi/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 23844.172022 | 23844.172022 |
| Bounds (mm) | (-47.5, -33, 0) to (47.5, 33, 24) | (-47.5, -33, 0) to (47.5, 33, 24) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/plastic-enclosure-pi/measurements.json) | passed |
| [Parameter verification](models/plastic-enclosure-pi/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 1.58 |
| measure_save | 1 | 0 | 0.42 |
| snapshot | 1 | 0 | 0.27 |
| load_model | 1 | 0 | 0.08 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| build_document_reset | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 1 | 0.01 | 0.01 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| assembly.mass_properties | 1 | 0.00 | 0.00 |

### plate

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/plate/verify/verification.md): `models/basic/plate/verify/verification.md`.

Independent expectations: [`models/basic/plate/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/plate/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 57955.044408 | 57955.044408 |
| Bounds (mm) | (-50, -30, 0) to (50, 30, 10) | (-50, -30, 0) to (50, 30, 10) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/plate/measurements.json) | passed |
| [Parameter verification](models/plate/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| measure_save | 1 | 0 | 0.23 |
| snapshot | 1 | 0 | 0.23 |
| execute_model | 1 | 0 | 0.18 |
| load_model | 1 | 0 | 0.05 |
| baseline_parameter_verification | 1 | 0 | 0.03 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.02 | 0.02 |
| view.pick | 1 | 0.00 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |

### sample-plate

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/sample_plate/verify/verification.md): `models/basic/sample_plate/verify/verification.md`.

Independent expectations: [`models/basic/sample_plate/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/sample_plate/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 34793.840373 | 34793.840373 |
| Bounds (mm) | (-40, -25, 0) to (40, 25, 22) | (-40, -25, -5.38251163e-33) to (40, 25, 22) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/sample-plate/measurements.json) | passed |
| [Parameter verification](models/sample-plate/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| [Drawing exports](models/sample-plate/drawing-artifacts.json) | recorded |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 1 | 0 | 0.27 |
| measure_save | 1 | 0 | 0.24 |
| drawing_artifacts | 1 | 0 | 0.20 |
| execute_model | 1 | 0 | 0.16 |
| load_model | 1 | 0 | 0.05 |
| baseline_parameter_verification | 1 | 0 | 0.04 |
| build_document_reset | 1 | 0 | 0.02 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.03 | 0.03 |
| view.pick | 1 | 0.01 | 0.01 |
| file.new | 1 | 0.01 | 0.01 |
| document.revision | 2 | 0.01 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |

### sheet-metal-bracket

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/sheet_metal_bracket/verify/verification.md): `models/basic/sheet_metal_bracket/verify/verification.md`.

Independent expectations: [`models/basic/sheet_metal_bracket/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/sheet_metal_bracket/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 30855.259739 | 30855.259739 |
| Bounds (mm) | (-2.005, 0, -2.01) to (133.378114, 60, 30) | (-2.005, -1.99840144e-15, -2.01) to (133.378114, 60, 30) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/sheet-metal-bracket/measurements.json) | passed |
| [Parameter verification](models/sheet-metal-bracket/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 3 | 0 | 0.83 |
| measure_save | 1 | 0 | 0.36 |
| execute_model | 1 | 0 | 0.26 |
| load_model | 1 | 0 | 0.07 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.00 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| parameters.list | 3 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| document.inspect | 1 | 0.00 | 0.00 |

### vent-plate

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/vent_plate/verify/verification.md): `models/basic/vent_plate/verify/verification.md`.

Independent expectations: [`models/basic/vent_plate/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/vent_plate/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 32132.247719 | 32132.247719 |
| Bounds (mm) | (-60, -40, 0) to (60, 40, 4) | (-60, -40, 0) to (60, 40, 4) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/vent-plate/measurements.json) | passed |
| [Parameter verification](models/vent-plate/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 0.23 |
| snapshot | 1 | 0 | 0.20 |
| measure_save | 1 | 0 | 0.18 |
| load_model | 1 | 0 | 0.05 |
| baseline_parameter_verification | 1 | 0 | 0.02 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.02 | 0.02 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |

### wall-hook

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/wall_hook/verify/verification.md): `models/basic/wall_hook/verify/verification.md`.

Independent expectations: [`models/basic/wall_hook/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/basic/wall_hook/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 10142.262489 | 10142.262489 |
| Bounds (mm) | (0, -7.5, 0) to (32, 7.5, 57) | (-2.87351842e-15, -7.5, -4.4408921e-16) to (32, 7.5, 57) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/wall-hook/measurements.json) | passed |
| [Parameter verification](models/wall-hook/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| [Drawing exports](models/wall-hook/drawing-artifacts.json) | recorded |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 2.63 |
| drawing_artifacts | 1 | 0 | 1.25 |
| export_stl | 1 | 0 | 0.83 |
| snapshot | 3 | 0 | 0.79 |
| measure_save | 1 | 0 | 0.25 |
| baseline_parameter_verification | 1 | 0 | 0.15 |
| load_model | 1 | 0 | 0.04 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.84 | 0.42 |
| model.faces | 1 | 0.10 | 0.10 |
| view.pick | 1 | 0.04 | 0.04 |
| parameters.list | 3 | 0.01 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |

### corner-bracket

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/corner_bracket/verify/verification.md): `models/components/corner_bracket/verify/verification.md`.

Independent expectations: [`models/components/corner_bracket/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/corner_bracket/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 35136.384483 | 35136.384483 |
| Bounds (mm) | (-12, -12, -60) to (60, 12, 12) | (-12, -12, -60) to (60, 12, 12) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/corner-bracket/measurements.json) | passed |
| [Parameter verification](models/corner-bracket/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 1.31 |
| snapshot | 3 | 0 | 1.17 |
| measure_save | 1 | 0 | 0.47 |
| baseline_parameter_verification | 1 | 0 | 0.14 |
| load_model | 1 | 0 | 0.07 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.11 | 0.11 |
| view.pick | 1 | 0.02 | 0.02 |
| file.new | 1 | 0.01 | 0.01 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |

### corner-bracket-chamfer

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/corner_bracket/verify/verification.md): `models/components/corner_bracket/verify/verification.md`.

Independent expectations: [`models/components/corner_bracket/verify/variants/chamfer.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/corner_bracket/verify/variants/chamfer.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 35246.196661 | 35246.196661 |
| Bounds (mm) | (-12, -12, -60) to (60, 12, 12) | (-12, -12, -60) to (60, 12, 12) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/corner-bracket-chamfer/measurements.json) | passed |
| [Parameter verification](models/corner-bracket-chamfer/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 3 | 0 | 1.04 |
| execute_model | 1 | 0 | 0.93 |
| measure_save | 1 | 0 | 0.35 |
| baseline_parameter_verification | 1 | 0 | 0.10 |
| load_model | 1 | 0 | 0.08 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.07 | 0.07 |
| view.pick | 1 | 0.02 | 0.02 |
| file.export | 1 | 0.00 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |

### corner-bracket-sharp

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/corner_bracket/verify/verification.md): `models/components/corner_bracket/verify/verification.md`.

Independent expectations: [`models/components/corner_bracket/verify/variants/sharp.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/corner_bracket/verify/variants/sharp.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 35053.328422 | 35053.328422 |
| Bounds (mm) | (-12, -12, -60) to (60, 12, 12) | (-12, -12, -60) to (60, 12, 12) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/corner-bracket-sharp/measurements.json) | passed |
| [Parameter verification](models/corner-bracket-sharp/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 3 | 0 | 0.98 |
| execute_model | 1 | 0 | 0.95 |
| measure_save | 1 | 0 | 0.40 |
| baseline_parameter_verification | 1 | 0 | 0.16 |
| load_model | 1 | 0 | 0.08 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.13 | 0.13 |
| view.pick | 1 | 0.02 | 0.02 |
| file.new | 1 | 0.00 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |

### flex-bench-dog

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/flex_bench_dog/verify/verification.md): `models/components/flex_bench_dog/verify/verification.md`.

Independent expectations: [`models/components/flex_bench_dog/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/flex_bench_dog/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 11711.406811 | 11711.406811 |
| Bounds (mm) | (-11, -11, -20) to (11, 11, 20) | (-11, -11, -20) to (11, 11, 20) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/flex-bench-dog/measurements.json) | passed |
| [Parameter verification](models/flex-bench-dog/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 0.75 |
| snapshot | 2 | 0 | 0.70 |
| export_stl | 1 | 0 | 0.48 |
| measure_save | 1 | 0 | 0.30 |
| load_model | 1 | 0 | 0.08 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |
| baseline_parameter_verification | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.48 | 0.24 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| component.list | 1 | 0.00 | 0.00 |

### guide-rail

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/guide_rail/verify/verification.md): `models/components/guide_rail/verify/verification.md`.

Independent expectations: [`models/components/guide_rail/verify/festool.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/guide_rail/verify/festool.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 268064.220000 | 268064.220000 |
| Bounds (mm) | (0, -300, 0) to (184.2, 300, 10.5) | (0, -300, 0) to (184.2, 300, 10.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/guide-rail/measurements.json) | passed |
| [Parameter verification](models/guide-rail/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 1 | 0 | 0.58 |
| measure_save | 1 | 0 | 0.48 |
| execute_model | 1 | 0 | 0.13 |
| load_model | 1 | 0 | 0.07 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.00 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| parameters.list | 3 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| assembly.mass_properties | 1 | 0.00 | 0.00 |

### guide-rail-makita

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/guide_rail/verify/verification.md): `models/components/guide_rail/verify/verification.md`.

Independent expectations: [`models/components/guide_rail/verify/makita.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/guide_rail/verify/makita.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 276769.077300 | 276769.077300 |
| Bounds (mm) | (0, -300, 0) to (182.5, 300, 10.28) | (0, -300, 0) to (182.5, 300, 10.28) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/guide-rail-makita/measurements.json) | passed |
| [Parameter verification](models/guide-rail-makita/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| measure_save | 1 | 0 | 0.99 |
| snapshot | 1 | 0 | 0.74 |
| execute_model | 1 | 0 | 0.26 |
| load_model | 1 | 0 | 0.07 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 1 | 0.01 | 0.01 |
| file.new | 1 | 0.00 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| assembly.mass_properties | 1 | 0.00 | 0.00 |

### hub75-frame-coupler-center

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/center/variants/plain.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/center/variants/plain.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 17837.386444 | 17837.386444 |
| Bounds (mm) | (-40, -3, -40) to (40, 6, 40) | (-40, -3, -40) to (40, 6, 40) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-center/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-center/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 1.48 |
| snapshot | 4 | 0 | 1.02 |
| measure_save | 1 | 0 | 0.53 |
| export_stl | 1 | 0 | 0.37 |
| load_model | 1 | 0 | 0.13 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.37 | 0.19 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| appearance.list | 1 | 0.00 | 0.00 |

### hub75-frame-coupler-corner-left

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/corner/left.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/corner/left.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 12743.414494 | 12743.414494 |
| Bounds (mm) | (-19.5, -3, -40) to (40, 6, 19.5) | (-19.5, -3, -40) to (40, 6, 19.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-corner-left/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-corner-left/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 4 | 0 | 1.06 |
| execute_model | 1 | 0 | 0.81 |
| measure_save | 1 | 0 | 0.33 |
| export_stl | 1 | 0 | 0.15 |
| load_model | 1 | 0 | 0.09 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.16 | 0.08 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| appearance.list | 1 | 0.00 | 0.00 |

### hub75-frame-coupler-corner-left-tube

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/corner/left_tube.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/corner/left_tube.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 11288.770235 | 11288.770235 |
| Bounds (mm) | (-19.5, -3, -40) to (40, 6, 19.5) | (-19.5, -3, -40) to (40, 6, 19.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-corner-left-tube/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-corner-left-tube/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 1.22 |
| snapshot | 4 | 0 | 0.80 |
| measure_save | 1 | 0 | 0.35 |
| export_stl | 1 | 0 | 0.18 |
| load_model | 1 | 0 | 0.09 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.19 | 0.09 |
| file.new | 1 | 0.01 | 0.01 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| appearance.list | 1 | 0.00 | 0.00 |

### hub75-frame-coupler-corner-left-tube-receiver

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/corner/left_tube_receiver.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/corner/left_tube_receiver.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 11150.298530 | 11150.298530 |
| Bounds (mm) | (-19.5, -3, -40) to (40, 6, 19.5) | (-19.5, -3, -40) to (40, 6, 19.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-corner-left-tube-receiver/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-corner-left-tube-receiver/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 1.17 |
| snapshot | 4 | 0 | 0.97 |
| measure_save | 1 | 0 | 0.48 |
| export_stl | 1 | 0 | 0.32 |
| load_model | 1 | 0 | 0.09 |
| baseline_parameter_verification | 1 | 0 | 0.02 |
| export_step | 1 | 0 | 0.02 |
| build_document_reset | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.34 | 0.17 |
| parameters.list | 3 | 0.02 | 0.01 |
| appearance.list | 1 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |

### hub75-frame-coupler-corner-right

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/corner/right.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/corner/right.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 12743.414494 | 12743.414494 |
| Bounds (mm) | (-40, -3, -40) to (19.5, 6, 19.5) | (-40, -3, -40) to (19.5, 6, 19.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-corner-right/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-corner-right/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 4 | 0 | 0.81 |
| execute_model | 1 | 0 | 0.57 |
| measure_save | 1 | 0 | 0.33 |
| export_stl | 1 | 0 | 0.14 |
| load_model | 1 | 0 | 0.08 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.15 | 0.07 |
| parameters.list | 3 | 0.01 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| appearance.list | 1 | 0.00 | 0.00 |

### hub75-frame-coupler-corner-right-tube

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/corner/right_tube.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/corner/right_tube.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 11288.770235 | 11288.770235 |
| Bounds (mm) | (-40, -3, -40) to (19.5, 6, 19.5) | (-40, -3, -40) to (19.5, 6, 19.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-corner-right-tube/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-corner-right-tube/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 2.17 |
| snapshot | 4 | 0 | 0.78 |
| measure_save | 1 | 0 | 0.36 |
| export_stl | 1 | 0 | 0.19 |
| load_model | 1 | 0 | 0.11 |
| build_document_reset | 1 | 0 | 0.02 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.19 | 0.10 |
| file.new | 1 | 0.01 | 0.01 |
| document.revision | 2 | 0.01 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |
| appearance.list | 1 | 0.00 | 0.00 |

### hub75-frame-coupler-corner-right-tube-receiver

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/corner/right_tube_receiver.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/corner/right_tube_receiver.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 11150.298530 | 11150.298530 |
| Bounds (mm) | (-40, -3, -40) to (19.5, 6, 19.5) | (-40, -3, -40) to (19.5, 6, 19.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-corner-right-tube-receiver/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-corner-right-tube-receiver/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 1.50 |
| snapshot | 4 | 0 | 0.87 |
| measure_save | 1 | 0 | 0.40 |
| export_stl | 1 | 0 | 0.24 |
| load_model | 1 | 0 | 0.11 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.24 | 0.12 |
| file.new | 1 | 0.00 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| appearance.list | 1 | 0.00 | 0.00 |

### hub75-frame-coupler-edge

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/edge/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/edge/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 11788.368618 | 11788.368618 |
| Bounds (mm) | (-40, -3, -40) to (40, 6, 3.855) | (-40, -3, -40) to (40, 6, 3.855) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-edge/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-edge/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 1.62 |
| snapshot | 4 | 0 | 0.66 |
| measure_save | 1 | 0 | 0.48 |
| export_stl | 1 | 0 | 0.25 |
| load_model | 1 | 0 | 0.22 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.26 | 0.13 |
| file.new | 1 | 0.01 | 0.01 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| appearance.list | 1 | 0.00 | 0.00 |

### hub75-frame-coupler-edge-tube

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/edge/tube.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/edge/tube.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 14890.093727 | 14890.093727 |
| Bounds (mm) | (-40, -3, -40) to (40, 6, 18) | (-40, -3, -40) to (40, 6, 18) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-edge-tube/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-edge-tube/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 3.82 |
| snapshot | 4 | 0 | 1.48 |
| measure_save | 1 | 0 | 0.66 |
| export_stl | 1 | 0 | 0.53 |
| load_model | 1 | 0 | 0.29 |
| build_document_reset | 1 | 0 | 0.03 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.54 | 0.27 |
| file.new | 1 | 0.02 | 0.02 |
| parameters.list | 3 | 0.01 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| document.inspect | 1 | 0.00 | 0.00 |

### hub75-frame-coupler-edge-tube-receiver

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/verification.md): `models/components/hub75_frame_coupler/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_coupler/verify/edge/tube_receiver.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_coupler/verify/edge/tube_receiver.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 14502.135374 | 14502.135374 |
| Bounds (mm) | (-40, -3, -40) to (40, 6, 18) | (-40, -3, -40) to (40, 6, 18) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-coupler-edge-tube-receiver/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-coupler-edge-tube-receiver/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 4.06 |
| snapshot | 4 | 0 | 1.08 |
| measure_save | 1 | 0 | 0.96 |
| export_stl | 1 | 0 | 0.92 |
| load_model | 1 | 0 | 0.26 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.93 | 0.46 |
| file.new | 1 | 0.01 | 0.01 |
| parameters.list | 3 | 0.01 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| appearance.list | 1 | 0.00 | 0.00 |

### hub75-frame-tube-10mm

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_tube/verify/verification.md): `models/components/hub75_frame_tube/verify/verification.md`.

Independent expectations: [`models/components/hub75_frame_tube/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_frame_tube/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 10178.760198 | 10178.760198 |
| Bounds (mm) | (-180, -5, -5) to (180, 5, 5) | (-180, -5, -5) to (180, 5, 5) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-frame-tube-10mm/measurements.json) | passed |
| [Parameter verification](models/hub75-frame-tube-10mm/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 3 | 0 | 0.33 |
| measure_save | 1 | 0 | 0.10 |
| load_model | 1 | 0 | 0.06 |
| execute_model | 1 | 0 | 0.03 |
| baseline_parameter_verification | 1 | 0 | 0.02 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.01 | 0.01 |
| file.new | 1 | 0.01 | 0.01 |
| view.pick | 1 | 0.00 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |

### hub75-panel

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_panel/verify/verification.md): `models/components/hub75_panel/verify/verification.md`.

Independent expectations: [`models/components/hub75_panel/verify/detailed.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_panel/verify/detailed.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 8 | 8 |
| Closed bodies | 8 | 8 |
| Volume (mm³) | 329208.565466 | 329208.565466 |
| Bounds (mm) | (-79.85, -159.855, 0) to (79.85, 159.855, 17.5) | (-79.85, -159.855, 0) to (79.85, 159.855, 17.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-panel/measurements.json) | passed |
| [Parameter verification](models/hub75-panel/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/hub75-panel/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 9.46 |
| measure_save | 1 | 0 | 0.85 |
| snapshot | 1 | 0 | 0.33 |
| load_model | 1 | 0 | 0.27 |
| build_document_reset | 1 | 0 | 0.04 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 0.20 | 0.20 |
| model.faces | 1 | 0.16 | 0.16 |
| view.pick | 1 | 0.04 | 0.04 |
| file.new | 1 | 0.03 | 0.03 |
| file.export | 1 | 0.01 | 0.01 |

### hub75-panel-basic

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_panel/verify/verification.md): `models/components/hub75_panel/verify/verification.md`.

Independent expectations: [`models/components/hub75_panel/verify/basic.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_panel/verify/basic.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 740336.461500 | 740336.461500 |
| Bounds (mm) | (-79.85, -7.25, 0) to (79.85, 7.25, 319.71) | (-79.85, -7.25, 0) to (79.85, 7.25, 319.71) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-panel-basic/measurements.json) | passed |
| [Parameter verification](models/hub75-panel-basic/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/hub75-panel-basic/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 1 | 0 | 0.23 |
| measure_save | 1 | 0 | 0.10 |
| load_model | 1 | 0 | 0.06 |
| build_document_reset | 1 | 0 | 0.04 |
| execute_model | 1 | 0 | 0.02 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.new | 1 | 0.03 | 0.03 |
| document.revision | 2 | 0.00 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |
| component.list | 2 | 0.00 | 0.00 |
| model.faces | 1 | 0.00 | 0.00 |

### hub75-tube-clamp

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_tube_clamp/verify/verification.md): `models/components/hub75_tube_clamp/verify/verification.md`.

Independent expectations: [`models/components/hub75_tube_clamp/verify/female.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_tube_clamp/verify/female.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 1064.314863 | 1064.314863 |
| Bounds (mm) | (-8.85, -8, -6) to (5.10121933, 8, 6) | (-8.85, -8, -6) to (5.10121933, 8, 6) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-tube-clamp/measurements.json) | passed |
| [Parameter verification](models/hub75-tube-clamp/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 4 | 0 | 1.23 |
| execute_model | 1 | 0 | 0.94 |
| export_stl | 1 | 0 | 0.73 |
| measure_save | 1 | 0 | 0.42 |
| baseline_parameter_verification | 1 | 0 | 0.08 |
| load_model | 1 | 0 | 0.06 |
| build_document_reset | 1 | 0 | 0.03 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.73 | 0.37 |
| model.faces | 1 | 0.07 | 0.07 |
| file.new | 1 | 0.02 | 0.02 |
| view.pick | 1 | 0.01 | 0.01 |
| document.revision | 2 | 0.00 | 0.00 |

### hub75-tube-clamp-male

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_tube_clamp/verify/verification.md): `models/components/hub75_tube_clamp/verify/verification.md`.

Independent expectations: [`models/components/hub75_tube_clamp/verify/male.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/hub75_tube_clamp/verify/male.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 1217.331135 | 1217.331135 |
| Bounds (mm) | (-8.85, -8, -6) to (5.10121933, 8, 6) | (-8.85, -8, -6) to (5.10121933, 8, 6) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-tube-clamp-male/measurements.json) | passed |
| [Parameter verification](models/hub75-tube-clamp-male/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 4 | 0 | 1.14 |
| export_stl | 1 | 0 | 0.42 |
| execute_model | 1 | 0 | 0.32 |
| measure_save | 1 | 0 | 0.27 |
| load_model | 1 | 0 | 0.07 |
| baseline_parameter_verification | 1 | 0 | 0.03 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.43 | 0.21 |
| model.faces | 1 | 0.02 | 0.02 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| view.pick | 1 | 0.00 | 0.00 |

### latch

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/latch/verify/verification.md): `models/components/latch/verify/verification.md`.

Independent expectations: [`models/components/latch/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/latch/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 8 | 8 |
| Closed bodies | 8 | 8 |
| Volume (mm³) | 6194.544855 | 6194.544855 |
| Bounds (mm) | (-36.5, -11.75, 0) to (36.5, 11.75, 18) | (-36.5, -11.75, 0) to (36.5, 11.75, 18) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/latch/measurements.json) | passed |
| [Parameter verification](models/latch/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| [Assembly verification](models/latch/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 8.61 |
| measure_save | 1 | 0 | 0.98 |
| snapshot | 3 | 0 | 0.65 |
| load_model | 1 | 0 | 0.07 |
| export_step | 1 | 0 | 0.01 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 0.24 | 0.24 |
| file.export | 1 | 0.01 | 0.01 |
| appearance.list | 8 | 0.01 | 0.00 |
| sheet.flat_pattern | 4 | 0.01 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |

### latch-hook

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/latch_hook/verify/verification.md): `models/components/latch_hook/verify/verification.md`.

Independent expectations: [`models/components/latch_hook/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/latch_hook/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 966.423265 | 966.423265 |
| Bounds (mm) | (0, -12, 0) to (20, 12, 10.5) | (-4.43134994e-16, -12, 0) to (20, 12, 10.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/latch-hook/measurements.json) | passed |
| [Parameter verification](models/latch-hook/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 3 | 0 | 0.43 |
| measure_save | 1 | 0 | 0.25 |
| execute_model | 1 | 0 | 0.14 |
| baseline_parameter_verification | 1 | 0 | 0.04 |
| load_model | 1 | 0 | 0.03 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.04 | 0.04 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |

### mft-rail-corner-insert

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/mft_rail_corner_insert/verify/verification.md): `models/components/mft_rail_corner_insert/verify/verification.md`.

Independent expectations: [`models/components/mft_rail_corner_insert/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/mft_rail_corner_insert/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 6544.030830 | 6544.030830 |
| Bounds (mm) | (-18.25, -18.25, 0) to (5.5, 5.5, 26.6) | (-18.25, -18.25, 0) to (5.5, 5.5, 26.6) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/mft-rail-corner-insert/measurements.json) | passed |
| [Parameter verification](models/mft-rail-corner-insert/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 3 | 0 | 0.50 |
| execute_model | 1 | 0 | 0.41 |
| export_stl | 1 | 0 | 0.35 |
| measure_save | 1 | 0 | 0.20 |
| load_model | 1 | 0 | 0.04 |
| build_document_reset | 1 | 0 | 0.02 |
| baseline_parameter_verification | 1 | 0 | 0.02 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.35 | 0.18 |
| file.new | 1 | 0.02 | 0.02 |
| model.faces | 1 | 0.02 | 0.02 |
| parameters.list | 3 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |

### mounting-rail-m8

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/mounting_rail_m8/verify/verification.md): `models/components/mounting_rail_m8/verify/verification.md`.

Independent expectations: [`models/components/mounting_rail_m8/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/mounting_rail_m8/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 19617.882103 | 19617.882103 |
| Bounds (mm) | (-13.5, 0, 0) to (13.5, 250, 18) | (-13.5, 0, 0) to (13.5, 250, 18) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/mounting-rail-m8/measurements.json) | passed |
| [Parameter verification](models/mounting-rail-m8/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 4 | 0 | 1.08 |
| execute_model | 1 | 0 | 0.73 |
| measure_save | 1 | 0 | 0.63 |
| load_model | 1 | 0 | 0.04 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| parameters.list | 3 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| assembly.mass_properties | 1 | 0.00 | 0.00 |

### mounting-rail-m8-short-length-driven-qualification

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/mounting_rail_m8/verify/verification.md): `models/components/mounting_rail_m8/verify/verification.md`.

Independent expectations: [`models/components/mounting_rail_m8/verify/variants/short.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/mounting_rail_m8/verify/variants/short.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 3951.400313 | 3951.400313 |
| Bounds (mm) | (-13.5, 0, 0) to (13.5, 50, 18) | (-13.5, 0, 0) to (13.5, 50, 18) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/mounting-rail-m8-short-length-driven-qualification/measurements.json) | passed |
| [Parameter verification](models/mounting-rail-m8-short-length-driven-qualification/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 0.92 |
| measure_save | 1 | 0 | 0.64 |
| snapshot | 4 | 0 | 0.56 |
| load_model | 1 | 0 | 0.04 |
| build_document_reset | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| parameters.list | 3 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |
| file.export | 1 | 0.00 | 0.00 |
| document.revision | 2 | 0.00 | 0.00 |
| assembly.mass_properties | 1 | 0.00 | 0.00 |

### mft-rail-corner-bracket

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/mft_rail_corner_bracket/verify/verification.md): `models/components/mft_rail_corner_bracket/verify/verification.md`.

Independent expectations: [`models/components/mft_rail_corner_bracket/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/mft_rail_corner_bracket/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 49683.073426 | 49683.073426 |
| Bounds (mm) | (-18, -18, 0) to (75, 75, 33) | (-18, -18, 0) to (75, 75, 33) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/mft-rail-corner-bracket/measurements.json) | passed |
| [Parameter verification](models/mft-rail-corner-bracket/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 0.65 |
| snapshot | 2 | 0 | 0.49 |
| measure_save | 1 | 0 | 0.25 |
| export_stl | 1 | 0 | 0.18 |
| load_model | 1 | 0 | 0.07 |
| baseline_parameter_verification | 1 | 0 | 0.05 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.export | 2 | 0.19 | 0.09 |
| model.faces | 1 | 0.03 | 0.03 |
| view.pick | 1 | 0.01 | 0.01 |
| file.new | 1 | 0.00 | 0.00 |
| parameters.list | 3 | 0.00 | 0.00 |

### simple-mft

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/simple_mft/verify/verification.md): `models/components/simple_mft/verify/verification.md`.

Independent expectations: [`models/components/simple_mft/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/components/simple_mft/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 7425434.758477 | 7425434.758477 |
| Bounds (mm) | (-402.5, -277.5, 0) to (402.5, 277.5, 18) | (-402.5, -277.5, 0) to (402.5, 277.5, 18) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/simple-mft/measurements.json) | passed |
| [Parameter verification](models/simple-mft/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 2.53 |
| measure_save | 1 | 0 | 1.14 |
| baseline_parameter_verification | 1 | 0 | 0.55 |
| snapshot | 1 | 0 | 0.33 |
| load_model | 1 | 0 | 0.07 |
| build_document_reset | 1 | 0 | 0.01 |
| export_step | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| model.faces | 1 | 0.36 | 0.36 |
| view.pick | 1 | 0.17 | 0.17 |
| file.export | 1 | 0.01 | 0.01 |
| parameters.list | 3 | 0.00 | 0.00 |
| file.new | 1 | 0.00 | 0.00 |

### benchdog-clamp

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/benchdog_clamp/verify/verification.md): `models/subassemblies/benchdog_clamp/verify/verification.md`.

Independent expectations: [`models/subassemblies/benchdog_clamp/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/benchdog_clamp/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 6 | 6 |
| Closed bodies | 6 | 6 |
| Volume (mm³) | 16290.011040 | 16290.011040 |
| Bounds (mm) | (-26.575, -20, 0) to (39.5, 29.5, 27.5) | (-26.575, -20, 0) to (39.5, 29.5, 27.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/benchdog-clamp/measurements.json) | passed |
| [Parameter verification](models/benchdog-clamp/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| [Assembly verification](models/benchdog-clamp/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 3 | 0 | 0.89 |
| execute_model | 1 | 0 | 0.74 |
| measure_save | 1 | 0 | 0.24 |
| load_model | 1 | 0 | 0.07 |
| export_step | 1 | 0 | 0.02 |
| baseline_parameter_verification | 1 | 0 | 0.02 |
| build_document_reset | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 0.58 | 0.58 |
| file.export | 1 | 0.02 | 0.02 |
| parameters.list | 3 | 0.02 | 0.01 |
| file.new | 1 | 0.01 | 0.01 |
| document.revision | 2 | 0.00 | 0.00 |

### hub75-display-frame-2panel

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/verification.md): `models/subassemblies/hub75_display_frame_2panel/verify/verification.md`.

Independent expectations: [`models/subassemblies/hub75_display_frame_2panel/verify/standard.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/standard.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 23 | 23 |
| Closed bodies | 23 | 23 |
| Volume (mm³) | 750804.912588 | 750804.912588 |
| Bounds (mm) | (-179.5, -17.5, -19.5) to (179.5, 0, 339.5) | (-179.5, -17.5, -19.5) to (179.5, 0, 339.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-display-frame-2panel/measurements.json) | passed |
| [Parameter verification](models/hub75-display-frame-2panel/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/hub75-display-frame-2panel/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 11.74 |
| snapshot | 4 | 0 | 1.72 |
| measure_save | 1 | 0 | 1.48 |
| load_model | 1 | 0 | 0.14 |
| export_step | 1 | 0 | 0.03 |
| baseline_parameter_verification | 1 | 0 | 0.01 |
| build_document_reset | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 1.38 | 1.38 |
| file.export | 1 | 0.03 | 0.03 |
| appearance.list | 17 | 0.02 | 0.00 |
| parameters.list | 3 | 0.01 | 0.00 |
| assembly.mass_properties | 1 | 0.00 | 0.00 |

### hub75-display-frame-2panel-tube

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/verification.md): `models/subassemblies/hub75_display_frame_2panel/verify/verification.md`.

Independent expectations: [`models/subassemblies/hub75_display_frame_2panel/verify/rail.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/rail.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 33 | 33 |
| Closed bodies | 33 | 33 |
| Volume (mm³) | 780061.825067 | 780061.825067 |
| Bounds (mm) | (-180, -17.5, -19.5) to (180, 0, 339.5) | (-180, -17.5, -19.5) to (180, 0, 339.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-display-frame-2panel-tube/measurements.json) | passed |
| [Parameter verification](models/hub75-display-frame-2panel-tube/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/hub75-display-frame-2panel-tube/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 17.89 |
| measure_save | 1 | 0 | 2.06 |
| snapshot | 4 | 0 | 1.82 |
| load_model | 1 | 0 | 0.12 |
| export_step | 1 | 0 | 0.04 |
| baseline_parameter_verification | 1 | 0 | 0.02 |
| build_document_reset | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 2.53 | 2.53 |
| file.export | 1 | 0.04 | 0.04 |
| appearance.list | 19 | 0.02 | 0.00 |
| parameters.list | 3 | 0.01 | 0.00 |
| file.new | 1 | 0.01 | 0.01 |

### hub75-display-frame-2panel-tube-dovetail

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/verification.md): `models/subassemblies/hub75_display_frame_2panel/verify/verification.md`.

Independent expectations: [`models/subassemblies/hub75_display_frame_2panel/verify/receiver.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/receiver.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 33 | 33 |
| Closed bodies | 33 | 33 |
| Volume (mm³) | 779956.151720 | 779956.151720 |
| Bounds (mm) | (-180, -17.5, -19.5) to (180, 0, 339.5) | (-180, -17.5, -19.5) to (180, 0, 339.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-display-frame-2panel-tube-dovetail/measurements.json) | passed |
| [Parameter verification](models/hub75-display-frame-2panel-tube-dovetail/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/hub75-display-frame-2panel-tube-dovetail/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 17.17 |
| measure_save | 1 | 0 | 2.00 |
| snapshot | 4 | 0 | 1.72 |
| load_model | 1 | 0 | 0.19 |
| build_document_reset | 1 | 0 | 0.11 |
| export_step | 1 | 0 | 0.02 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 2.30 | 2.30 |
| file.new | 1 | 0.10 | 0.10 |
| file.export | 1 | 0.02 | 0.02 |
| appearance.list | 19 | 0.02 | 0.00 |
| parameters.list | 3 | 0.01 | 0.00 |

### hub75-display-frame-2panel-tube-dovetail-qualification-patterned

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/verification.md): `models/subassemblies/hub75_display_frame_2panel/verify/verification.md`.

Independent expectations: [`models/subassemblies/hub75_display_frame_2panel/verify/receiver_patterned.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/receiver_patterned.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 33 | 33 |
| Closed bodies | 33 | 33 |
| Volume (mm³) | 779159.376519 | 779159.376519 |
| Bounds (mm) | (-180, -17.5, -19.5) to (180, 0, 339.5) | (-180, -17.5, -19.5) to (180, 0, 339.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-display-frame-2panel-tube-dovetail-qualification-patterned/measurements.json) | passed |
| [Parameter verification](models/hub75-display-frame-2panel-tube-dovetail-qualification-patterned/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/hub75-display-frame-2panel-tube-dovetail-qualification-patterned/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 25.82 |
| measure_save | 1 | 0 | 2.93 |
| snapshot | 4 | 0 | 1.72 |
| load_model | 1 | 0 | 0.23 |
| export_step | 1 | 0 | 0.04 |
| baseline_parameter_verification | 1 | 0 | 0.02 |
| build_document_reset | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 2.49 | 2.49 |
| file.export | 1 | 0.04 | 0.04 |
| appearance.list | 19 | 0.02 | 0.00 |
| parameters.list | 3 | 0.01 | 0.00 |
| assembly.mass_properties | 1 | 0.01 | 0.01 |

### hub75-display-frame-2panel-tube-qualification-patterned

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/verification.md): `models/subassemblies/hub75_display_frame_2panel/verify/verification.md`.

Independent expectations: [`models/subassemblies/hub75_display_frame_2panel/verify/rail_patterned.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_display_frame_2panel/verify/rail_patterned.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 33 | 33 |
| Closed bodies | 33 | 33 |
| Volume (mm³) | 779265.049866 | 779265.049866 |
| Bounds (mm) | (-180, -17.5, -19.5) to (180, 0, 339.5) | (-180, -17.5, -19.5) to (180, 0, 339.5) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-display-frame-2panel-tube-qualification-patterned/measurements.json) | passed |
| [Parameter verification](models/hub75-display-frame-2panel-tube-qualification-patterned/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/hub75-display-frame-2panel-tube-qualification-patterned/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 28.08 |
| measure_save | 1 | 0 | 3.07 |
| snapshot | 4 | 0 | 1.79 |
| load_model | 1 | 0 | 0.22 |
| build_document_reset | 1 | 0 | 0.11 |
| export_step | 1 | 0 | 0.07 |
| baseline_parameter_verification | 1 | 0 | 0.02 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 2.84 | 2.84 |
| file.new | 1 | 0.10 | 0.10 |
| file.export | 1 | 0.07 | 0.07 |
| appearance.list | 19 | 0.04 | 0.00 |
| parameters.list | 3 | 0.01 | 0.00 |

### hub75-screen

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_screen/verify/verification.md): `models/subassemblies/hub75_screen/verify/verification.md`.

Independent expectations: [`models/subassemblies/hub75_screen/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_screen/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 40 | 40 |
| Closed bodies | 40 | 40 |
| Volume (mm³) | 1646042.827329 | 1646042.827329 |
| Bounds (mm) | (-399.85, -17.5, 0.145) to (399.85, 0, 319.855) | (-399.85, -17.5, 0.145) to (399.85, 0, 319.855) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-screen/measurements.json) | passed |
| [Parameter verification](models/hub75-screen/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/hub75-screen/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 7.45 |
| measure_save | 1 | 0 | 0.89 |
| snapshot | 1 | 0 | 0.36 |
| build_document_reset | 1 | 0 | 0.15 |
| load_model | 1 | 0 | 0.07 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 0.86 | 0.86 |
| file.new | 1 | 0.14 | 0.14 |
| appearance.list | 25 | 0.03 | 0.00 |
| file.export | 1 | 0.01 | 0.01 |
| document.revision | 2 | 0.01 | 0.00 |

### hub75-screen-2panel

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_screen_2panel/verify/verification.md): `models/subassemblies/hub75_screen_2panel/verify/verification.md`.

Independent expectations: [`models/subassemblies/hub75_screen_2panel/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/hub75_screen_2panel/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 16 | 16 |
| Closed bodies | 16 | 16 |
| Volume (mm³) | 658417.130932 | 658417.130932 |
| Bounds (mm) | (-159.85, -17.5, 0.145) to (159.85, 0, 319.855) | (-159.85, -17.5, 0.145) to (159.85, 0, 319.855) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/hub75-screen-2panel/measurements.json) | passed |
| [Parameter verification](models/hub75-screen-2panel/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/hub75-screen-2panel/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 9.02 |
| measure_save | 1 | 0 | 1.19 |
| snapshot | 2 | 0 | 1.09 |
| build_document_reset | 1 | 0 | 0.18 |
| load_model | 1 | 0 | 0.06 |
| export_step | 1 | 0 | 0.03 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 0.67 | 0.67 |
| file.new | 1 | 0.17 | 0.17 |
| file.export | 1 | 0.03 | 0.03 |
| appearance.list | 10 | 0.02 | 0.00 |
| document.revision | 2 | 0.01 | 0.00 |

### mft-rail-corner-assembly

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/mft_rail_corner_assembly/verify/verification.md): `models/subassemblies/mft_rail_corner_assembly/verify/verification.md`.

Independent expectations: [`models/subassemblies/mft_rail_corner_assembly/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/subassemblies/mft_rail_corner_assembly/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 4 | 4 |
| Closed bodies | 4 | 4 |
| Volume (mm³) | 79796.386672 | 79796.386672 |
| Bounds (mm) | (-18.25, -18.25, -33) to (150, 150, 0) | (-18.25, -18.25, -33) to (150, 150, 1.77635684e-15) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/mft-rail-corner-assembly/measurements.json) | passed |
| [Parameter verification](models/mft-rail-corner-assembly/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/mft-rail-corner-assembly/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 2.23 |
| snapshot | 3 | 0 | 1.35 |
| measure_save | 1 | 0 | 0.97 |
| load_model | 1 | 0 | 0.08 |
| build_document_reset | 1 | 0 | 0.03 |
| export_step | 1 | 0 | 0.00 |
| baseline_parameter_verification | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 0.55 | 0.55 |
| file.new | 1 | 0.02 | 0.02 |
| document.revision | 2 | 0.01 | 0.00 |
| assembly.mass_properties | 1 | 0.01 | 0.01 |
| file.export | 1 | 0.00 | 0.00 |

### simple-mft-assembly

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/simple_mft_assembly/verify/verification.md): `models/assemblies/simple_mft_assembly/verify/verification.md`.

Independent expectations: [`models/assemblies/simple_mft_assembly/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/simple_mft_assembly/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 11 | 11 |
| Closed bodies | 11 | 11 |
| Volume (mm³) | 10052276.038909 | 10052276.038910 |
| Bounds (mm) | (-402.75, -400, -33) to (615.5, 400, 38) | (-402.75, -400, -33) to (615.5, 400, 38) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/simple-mft-assembly/measurements.json) | passed |
| [Parameter verification](models/simple-mft-assembly/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/simple-mft-assembly/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 15.28 |
| snapshot | 5 | 0 | 3.45 |
| measure_save | 1 | 0 | 1.80 |
| load_model | 1 | 0 | 0.25 |
| build_document_reset | 1 | 0 | 0.06 |
| export_step | 1 | 0 | 0.02 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 1.58 | 1.58 |
| file.new | 1 | 0.03 | 0.03 |
| file.export | 1 | 0.02 | 0.02 |
| document.revision | 2 | 0.01 | 0.01 |
| appearance.list | 10 | 0.01 | 0.00 |

### wood-leddisplay-v1

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/wood_leddisplay_v1/verify/verification.md): `models/assemblies/wood_leddisplay_v1/verify/verification.md`.

Independent expectations: [`models/assemblies/wood_leddisplay_v1/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/wood_leddisplay_v1/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 23 | 23 |
| Closed bodies | 23 | 23 |
| Volume (mm³) | 11613286.586438 | 11613286.586438 |
| Bounds (mm) | (-446, -10, -12) to (446, 110, 398) | (-446, -10, -12) to (446, 110, 398) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/wood-leddisplay-v1/measurements.json) | passed |
| [Parameter verification](models/wood-leddisplay-v1/parameter-baseline.json) | passed |
| Model-specific checks | not applicable |
| Independent STEP comparison | not requested |
| [Assembly verification](models/wood-leddisplay-v1/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 1.52 |
| snapshot | 3 | 0 | 1.07 |
| measure_save | 1 | 0 | 0.63 |
| load_model | 1 | 0 | 0.08 |
| build_document_reset | 1 | 0 | 0.04 |
| export_step | 1 | 0 | 0.00 |
| baseline_parameter_verification | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 0.90 | 0.90 |
| model.faces | 8 | 0.15 | 0.02 |
| file.new | 1 | 0.03 | 0.03 |
| appearance.list | 15 | 0.01 | 0.00 |
| document.revision | 2 | 0.01 | 0.00 |

### wood-leddisplay-v1-detailed

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/wood_leddisplay_v1/verify/verification.md): `models/assemblies/wood_leddisplay_v1/verify/verification.md`.

Independent expectations: [`models/assemblies/wood_leddisplay_v1/verify/detailed.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/wood_leddisplay_v1/verify/detailed.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 58 | 58 |
| Closed bodies | 58 | 58 |
| Volume (mm³) | 9557647.106268 | 9557647.106268 |
| Bounds (mm) | (-446, -10, -12) to (446, 110, 398) | (-446, -10, -12) to (446, 110, 398) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/wood-leddisplay-v1-detailed/measurements.json) | passed |
| [Parameter verification](models/wood-leddisplay-v1-detailed/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/wood-leddisplay-v1-detailed/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 7.76 |
| snapshot | 3 | 0 | 1.29 |
| measure_save | 1 | 0 | 0.99 |
| build_document_reset | 1 | 0 | 0.20 |
| load_model | 1 | 0 | 0.11 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 1.46 | 1.46 |
| file.new | 1 | 0.18 | 0.18 |
| model.faces | 8 | 0.16 | 0.02 |
| appearance.list | 35 | 0.03 | 0.00 |
| file.export | 1 | 0.01 | 0.01 |

### wood-leddisplay-v2

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/wood_leddisplay_v2/verify/verification.md): `models/assemblies/wood_leddisplay_v2/verify/verification.md`.

Independent expectations: [`models/assemblies/wood_leddisplay_v2/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/wood_leddisplay_v2/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 26 | 26 |
| Closed bodies | 26 | 26 |
| Volume (mm³) | 13244471.367534 | 13244471.367534 |
| Bounds (mm) | (-446, -10, -12) to (446, 121, 480) | (-446, -10, -12) to (446, 121, 480) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/wood-leddisplay-v2/measurements.json) | passed |
| [Parameter verification](models/wood-leddisplay-v2/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not requested |
| [Assembly verification](models/wood-leddisplay-v2/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 2.82 |
| snapshot | 3 | 0 | 1.41 |
| measure_save | 1 | 0 | 0.63 |
| load_model | 1 | 0 | 0.08 |
| build_document_reset | 1 | 0 | 0.07 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 0.75 | 0.75 |
| model.faces | 11 | 0.21 | 0.02 |
| file.new | 1 | 0.06 | 0.06 |
| appearance.list | 18 | 0.02 | 0.00 |
| file.export | 1 | 0.01 | 0.01 |

### wood-leddisplay-v2-detailed

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/wood_leddisplay_v2/verify/verification.md): `models/assemblies/wood_leddisplay_v2/verify/verification.md`.

Independent expectations: [`models/assemblies/wood_leddisplay_v2/verify/detailed.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/assemblies/wood_leddisplay_v2/verify/detailed.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 61 | 61 |
| Closed bodies | 61 | 61 |
| Volume (mm³) | 11188831.887363 | 11188831.887363 |
| Bounds (mm) | (-446, -10, -12) to (446, 121, 480) | (-446, -10, -12) to (446, 121, 480) |

Individual body limits: 0.0001 mm; 0.05 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/wood-leddisplay-v2-detailed/measurements.json) | passed |
| [Parameter verification](models/wood-leddisplay-v2-detailed/parameter-baseline.json) | passed |
| Model-specific checks | not requested |
| Independent STEP comparison | not applicable |
| [Assembly verification](models/wood-leddisplay-v2-detailed/assembly-verification.json) | recorded |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| execute_model | 1 | 0 | 7.54 |
| measure_save | 1 | 0 | 1.41 |
| snapshot | 3 | 0 | 0.90 |
| load_model | 1 | 0 | 0.14 |
| build_document_reset | 1 | 0 | 0.02 |
| export_step | 1 | 0 | 0.01 |
| baseline_parameter_verification | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| inspect.interference | 1 | 1.22 | 1.22 |
| model.faces | 11 | 0.16 | 0.01 |
| appearance.list | 38 | 0.04 | 0.00 |
| file.new | 1 | 0.01 | 0.01 |
| file.export | 1 | 0.01 | 0.01 |

### simple-box

Build: **passed**. Verification: **passed**. Profile: **baseline**. Coverage: **deferred**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/simple_box/verify/verification.md): `models/simple_box/verify/verification.md`.

Independent expectations: [`models/simple_box/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2ec6d9c4262c5a90bd51182139b7a8a6b2bb3c16/models/simple_box/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 12000.000000 | 12000.000000 |
| Bounds (mm) | (-20, -15, 0) to (20, 15, 10) | (-20, -15, 0) to (20, 15, 10) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/simple-box/measurements.json) | passed |
| Parameter verification | not applicable |
| Model-specific checks | not applicable |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 0 passed / 0 selected; 0 recorded.

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| snapshot | 2 | 0 | 0.33 |
| measure_save | 1 | 0 | 0.16 |
| load_model | 1 | 0 | 0.07 |
| build_document_reset | 1 | 0 | 0.06 |
| execute_model | 1 | 0 | 0.02 |
| export_stl | 1 | 0 | 0.00 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| file.new | 1 | 0.05 | 0.05 |
| document.revision | 2 | 0.01 | 0.00 |
| file.export | 2 | 0.00 | 0.00 |
| component.list | 1 | 0.00 | 0.00 |
| document.inspect | 1 | 0.00 | 0.00 |


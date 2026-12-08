# Bolted Flange — Verification Specification

## 1. Model description

The Bolted Flange is a circular mounting plate with a raised cylindrical
hub. The plate and hub form one solid. A central bore passes through both
parts. Six equally spaced mounting holes pass through the plate.

The flange is centred on the Z axis. Its bottom is at Z=0, and the hub
starts at the top of the plate. The first mounting hole lies on +X.

This specification checks the shape, dimensions, hole positions and response
to changes in the eight user parameters. All dimensions are in millimetres.

| Parameter | Symbol | Nominal | Changed |
| --- | --- | ---: | ---: |
| `flange_diameter_mm` — flange diameter | D | 100 | 110 |
| `flange_thickness_mm` — plate thickness | t | 10 | 12 |
| `hub_diameter_mm` — hub diameter | H | 44 | 48 |
| `hub_height_mm` — hub height | h | 16 | 20 |
| `bore_diameter_mm` — central bore diameter | B | 24 | 26 |
| `bolt_diameter_mm` — mounting hole diameter | d | 9 | 10 |
| `bolt_circle_mm` — pitch circle diameter | P | 70 | 76 |
| `bolt_count` — number of mounting holes | n | 6 | 8 |

| Expected result | Nominal | All parameters changed |
| --- | --- | --- |
| Overall X × Y × Z | 100 × 100 × 26 mm | 110 × 110 × 32 mm |
| Bounding coordinates (min / max) | (−50, −50, 0) / (50, 50, 26) | (−55, −55, 0) / (55, 55, 32) |
| Central through bore | Ø24 | Ø26 |
| Mounting through holes | 6 × Ø9 on Ø70 | 8 × Ø10 on Ø76 |
| Material volume | 87,289.15 mm³ | 125,701.41 mm³ |

The design requirements and independently calculated values in this
specification define the acceptance target. The model source
([model.py](../cbpf/model.py)) implements the design; [model.yml](../model.yml)
describes it for presentation. The executable expectations must agree with
this specification. A discrepancy must be resolved from the design, not by
changing the expected result to match a measured model.

## 2. Test environment

| Component | Role |
| --- | --- |
| SolidCraft | CAD system. Builds the solid, measures geometry and changes user parameters. |
| CBPF Forge | Loads the Python model, executes it in SolidCraft and provides the measurement interface. |
| [Root ci.yml](../../../../ci.yml) | Exact CBPF snapshot and SolidCraft version used for a test. |
| [Model ci.yml](../ci.yml) | Lists the full model tests and the regression subset. |
| [model.expected.yml](model.expected.yml) | Independent nominal geometry, parameter values and operation counts. |
| [model.verify.py](model.verify.py) | Python tests for parameter changes. Calculates expected geometry from the requested values. |
| [CI runner](../../../../modules/ci/src/cad_model_ci/__main__.py) | Selects the model and verification mode for the build. |
| [Build verification runner](../../../../modules/build/src/cad_model_build/snapshot.py) | Builds and saves the SolidCraft document, runs the checks and writes evidence. |

The tests use geometry measured directly in SolidCraft. The shared Python
verification functions compare those measurements with the expected values.
No image or independent STEP comparison is required by this model.

The [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
explains the choice of inspection method; the
[verification guide](../../../../docs/verification.md) describes the shared
test infrastructure.

## 3. Checks and acceptance criteria

BF stands for Bolted Flange. BF-01 to BF-06 describe the design and its
editable parameters. BF-07 is a separate implementation check.

| ID | Requirement and expected result | Verification method and pass criterion |
| --- | --- | --- |
| BF-01 | Flange centred on Z, radius D/2, from Z=0 to t. | Inspect the outer cylindrical wall. Check its radius, XY centre, axis, area and axial centre using the wall limits below. |
| BF-02 | Hub centred on Z, radius H/2, from Z=t to t+h. | Inspect the hub wall using the same wall limits. |
| BF-03 | Central bore, radius B/2, from Z=0 to t+h. | Check the cylindrical wall and a clear ray along the bore axis from each end. |
| BF-04 | Exactly n distinct mounting-hole centres on the pitch circle, starting at +X, with equal angular spacing. Each hole has radius d/2 and extends from Z=0 to t. | Compare the calculated XY centres, wall geometry and clear axial rays. Centre coordinates and radius: ±0.0001 mm. Hole count must match exactly. |
| BF-05 | One closed solid. Bounds (−D/2, −D/2, 0) to (D/2, D/2, t+h). Material volume as calculated in Appendix A. | Measure body count, closure, each bounding coordinate (±0.0001 mm) and volume (±0.01 mm³). |
| BF-06 | Exactly the eight named user parameters, with the specified values and units. After a change, requested values are applied and unchanged values are retained. | Read the user parameter table; names and units must match exactly, values within 1e-8 in the parameter's unit. Reject parameter errors or cycles; each requested edit must report successful recomputation or restoration. |
| BF-07 | The nominal build uses two cylinder, two hole and one circular-pattern operation. | Count the observed native commands: `solid.cylinder` = 2, `solid.hole` = 2, `solid.pattern.circular` = 1. This checks implementation, not product geometry. |

### Cylindrical wall and bore checks (BF-01–04)

For a full cylindrical wall with radius r between Z=low and Z=high,
the expected area is 2πr(high − low). Its axial centre is (low + high)/2.
The verifier adds the areas of matching cylinder faces and uses their
area-weighted centre height. Split cylinder faces are therefore supported.

| Measurement | Acceptance limit |
| --- | --- |
| Radius and each XY centre coordinate | ±0.0001 mm |
| Absolute axis-vector components compared with (0, 0, 1) | ±0.0001 per component |
| Axial centre height | ±0.0001 mm |
| Total cylindrical wall area | ±0.01 mm² or 0.00001% of area, whichever is larger |
| Through-bore axis | No hit from either end; ray response valid and without warnings |

These limits are numerical CAD comparison limits, not manufacturing
tolerances. A radius error of 0.0001 mm corresponds to a diameter error
of 0.0002 mm.

### Functions used to perform the checks

These are the actual functions in the test implementation. The shared
functions are part of the catalog's Python build module, not modeling APIs.

| Check | Nominal check (YAML field and shared function) | Check after a parameter change |
| --- | --- | --- |
| BF-01–03 | `cylindrical_walls`; `_verify_state_geometry()` calls the shared cylinder verifier. | `_check_flange()` calls `Body.require_cylindrical_walls()`. |
| BF-04 | `holes` and `cylindrical_walls`; `verify_hole_centers()` and the shared cylinder verifier. | `_check_flange()` calculates the hole centres, then calls `Body.require_cylindrical_walls(walls, holes=...)`. |
| BF-05 | `bodies`; `verify_measurements()`. | `single_body()` checks count and closure; `_check_flange()` compares `body.minimum`, `body.maximum` and `body.volume` using Python's `math.isclose()`. |
| BF-06 | `parameters`; `verify_table()`. | `NativeModelProbe.edit()` or `edit_sequence()` checks edit status and calls `verify_table()` before and after the changes. |
| BF-07 | `native_commands`; command counts in `execute_model()`. | Not repeated for changed states. |

Implementation and underlying CAD operations:

| Shared function / interface | What it uses |
| --- | --- |
| [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) and [`single_body()`](../../../../modules/build/src/cad_model_build/model_probe.py) | Body data returned by CBPF `engine.measure()`: closure, count, bounds and volume. |
| [`verify_hole_centers()`](../../../../modules/build/src/cad_model_build/parameter_verification.py) | Cylinder radii and centres returned by SolidCraft `model.faces`. |
| [`verify_cylindrical_walls()` and `_verify_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/cylindrical_verification.py) | Face geometry from `model.faces`; for through bores, sends the axial rays in one SolidCraft `view.pick` request. |
| [`Body.require_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/model_probe.py) | Calls the same cylinder verifier and, when hole centres are supplied, `verify_hole_centers()`. |
| [`NativeModelProbe.edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py) | Opens the saved nominal document with `doc.open`, sends `parameters.change`, reads `parameters.list`, checks edit status and measures the changed solid. `edit()` performs one such change. |
| [`verify_current_parameters()` / `verify_saved_parameters()` / `verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py) | Read and compare parameters and nominal face geometry. The saved-document check reopens the nominal file in a separate verification session. |
| [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) | Runs the build, saves the model, invokes verification functions and counts the observed native modeling commands. |

## 4. Test cases

### Test overview

| Case | Purpose | Executable check | Checks | Parameter changes |
| --- | --- | --- | --- | ---: |
| TC-01 | Nominal geometry and model definition | `model.expected.yml` | BF-01–07 | 0 |
| TC-02 | Cumulative changes | `test_parameter_sequence` | BF-01–06 | 8 |
| TC-03 | Individual changes | Seven named functions in the table below | BF-01–06 | 7 |
| TC-04 | Combined change | `test_combined_parameters` | BF-01–06 | 1 |

TC-02.01 changes only the flange thickness from the nominal state. It
also covers that individual change, so TC-03 does not repeat it.

### TC-01 — Nominal geometry

**Starting condition:** a fresh SolidCraft document with the model source
available.

**Procedure:** build the model with the nominal inputs in Section 1.
Measure the solid, save the nominal SolidCraft document and perform
BF-01–07 against `model.expected.yml`. In full and regression mode,
reopen the saved document and repeat BF-01–06 at nominal values.

**Pass condition:** all seven nominal checks pass. The saved document
has the nominal dimensions, eight parameters and specified holes.

**Final condition:** the saved nominal document is available for the
parameter-change tests.

### Shared procedure for TC-02, TC-03 and TC-04

Start each Python test by opening the saved nominal document. The test
runner applies the specified change, checks the parameter readback and
measures the resulting body. Calculate the expected geometry from the
requested input values (Appendix A), then apply BF-01–06. Each specified
state must pass. Earlier changes are retained only within TC-02.

The edited states are checked in memory. They are not saved or reopened.
The saved nominal file remains unchanged for the next test.

### TC-02 — Cumulative parameter changes

Apply the following changes in order in the same open document.
After every row, check BF-01–06 using all changes made so far.

| Case | Change | Height mm | PCD mm / holes | Expected volume mm³ |
| --- | --- | ---: | ---: | ---: |
| TC-02.01 | t → 12 (also the individual thickness test) | 28 | 70 / 6 | 101,328.93 |
| TC-02.02 | h → 20 | 32 | 70 / 6 | 105,601.50 |
| TC-02.03 | P → 76 | 32 | 76 / 6 | 105,601.50 |
| TC-02.04 | n → 8 | 32 | 76 / 8 | 104,074.68 |
| TC-02.05 | d → 10 | 32 | 76 / 8 | 102,642.12 |
| TC-02.06 | B → 26 | 32 | 76 / 8 | 100,128.84 |
| TC-02.07 | H → 48 | 32 | 76 / 8 | 105,909.37 |
| TC-02.08 | D → 110 | 32 | 76 / 8 | 125,701.41 |

**Pass condition:** all eight states pass BF-01–06. The final state
matches the fully changed model in Section 1.

### TC-03 — Individual parameter changes

Reopen the nominal document before each row. Change only the specified
input and leave the other seven at their nominal values.

| Case | Python function | Change | Height mm | PCD mm / holes | Expected volume mm³ |
| --- | --- | --- | ---: | ---: | ---: |
| TC-03.01 | `test_hub_height` | h → 20 | 30 | 70 / 6 | 91,561.72 |
| TC-03.02 | `test_bolt_circle` | P → 76 | 26 | 76 / 6 | 87,289.15 |
| TC-03.03 | `test_bolt_count` | n → 8 | 26 | 70 / 8 | 86,016.81 |
| TC-03.04 | `test_bolt_diameter` | d → 10 | 26 | 70 / 6 | 86,393.80 |
| TC-03.05 | `test_bore_diameter` | B → 26 | 26 | 70 / 6 | 85,247.12 |
| TC-03.06 | `test_hub_diameter` | H → 48 | 26 | 70 / 6 | 91,913.58 |
| TC-03.07 | `test_flange_diameter` | D → 110 | 26 | 70 / 6 | 103,782.51 |

**Pass condition:** each of the seven independent changes passes BF-01–06.
The individual thickness check is TC-02.01.

### TC-04 — Combined parameter change

Change all eight inputs together to the Changed column in Section 1,
using one `parameters.change` request.

**Pass condition:** BF-01–06 pass for the fully changed geometry:
110 × 110 × 32 mm overall, Ø26 central bore, eight Ø10 mounting holes
on Ø76 PCD and 125,701.41 mm³ volume (use unrounded values, ±0.01 mm³).
BF-07 is checked only in TC-01.

## 5. Execution and results

### Test selection

| Build mode | Test cases | Parameter changes | Independent nominal save/reopen check |
| --- | --- | ---: | --- |
| `baseline` — normal build | TC-01 | 0 | No |
| `focused` — model development | TC-01 to TC-04 | 16 | No |
| `full` — full model qualification | TC-01 to TC-04 | 16 | Yes |
| `regression` — shorter repeat test | TC-01 and TC-04 | 1 | Yes |

The model's `ci.yml` lists the nine Python functions in
`verification.model` and `test_combined_parameters` in
`verification.regression`. The shared build runner uses
[`select_model_tests()`](../../../../modules/build/src/cad_model_build/model_probe.py)
to select that list. Nominal checks always run. Full mode includes the
regression case; the combined change alone does not establish independent
editability of all eight parameters.

See [CI — Model tests and regression](../../../../docs/ci.md#model-tests-and-regression)
for the repository-wide rules on when to select these modes.

### Run locally

From a clean repository checkout, with Python 3.12, PyYAML and Docker
available, run:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model bolted-flange --verification full
```

Use `--verification regression` for TC-01 and TC-04. This command builds
locally; it does not publish to GitHub Pages.

### Result files

The local output directory is `build/dev/models/bolted-flange/`. The
CI run retains generated verification files as artifacts. The following
JSON files contain the evidence:

| File | Contents |
| --- | --- |
| `measurements.json` | Measured nominal body inventory, closure, bounds and volume. |
| `parameter-baseline.json` | Nominal parameter and face checks in baseline or focused mode. |
| `parameter-verification.json` | Nominal geometry and parameters after reopen in full or regression mode. |
| `model-checks.json` | Selected Python tests, status, parameter readback, changed geometry and bore observations for each edit. |
| `solidcraft.json` | Observed native modeling commands for BF-07. |
| `verification-scope.json` | Verification mode and whether the model tests were executed. |
| `../../build-plan.json` | Resolved build selection and test groups. |

The test passes only when every required check in the selected mode passes.
Test results and qualification history are kept separately from this
specification.

## 6. Verification limitations

- An axial ray checks the bore centreline, not the whole open cross-section.
  An off-axis obstruction may escape the ray; wall area, centre and volume
  checks provide additional but not complete coverage.
- Matching overall volume, bounds and cylinder measurements does not prove
  the absence of every possible extra cut or addition. The numerical
  tolerance and boundary review is tracked separately in
  [issue #174](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/174).
- Only the specified parameter states are tested. Arbitrary input ranges
  and invalid combinations are not qualified.
- Full and regression mode check reopening the nominal document, but
  do not test saving and reopening the edited states. There is no independent
  STEP or image-based geometry check.

## Appendix A — Independent geometry calculations

### A.1 Dimensions and mounting-hole positions

The overall height is t+h. The flange is centred on X=Y=0; the flange
top is at Z=t and the hub top at Z=t+h.

For hole index i=0…n−1:

- Radius of pitch circle: P/2.
- Angle: 360° × i/n, starting at +X.
- X = (P/2) cos(angle), Y = (P/2) sin(angle).

| Hole | Nominal centre (X, Y), mm | Changed centre (X, Y), mm |
| --- | --- | --- |
| 1 | (35, 0) | (38, 0) |
| 2 | (17.5, 30.31089) | (26.87006, 26.87006) |
| 3 | (−17.5, 30.31089) | (0, 38) |
| 4 | (−35, 0) | (−26.87006, 26.87006) |
| 5 | (−17.5, −30.31089) | (−38, 0) |
| 6 | (17.5, −30.31089) | (−26.87006, −26.87006) |
| 7 | — | (0, −38) |
| 8 | — | (26.87006, −26.87006) |

### A.2 Material volume

Add the flange and hub cylinders, then subtract the central bore and
mounting holes:

`V = π/4 × [(D² − B² − n × d²) × t + (H² − B²) × h]`

| Component | Nominal calculation | Nominal mm³ | Changed calculation | Changed mm³ |
| --- | --- | ---: | --- | ---: |
| Flange | π × 50² × 10 | 78,539.82 | π × 55² × 12 | 114,039.81 |
| Hub | π × 22² × 16 | 24,328.49 | π × 24² × 20 | 36,191.15 |
| Central bore | −π × 12² × 26 | −11,762.12 | −π × 13² × 32 | −16,989.73 |
| Mounting holes | −6 × π × 4.5² × 10 | −3,817.04 | −8 × π × 5² × 12 | −7,539.82 |
| Total | 27785 × π | 87,289.15 | 40012 × π | 125,701.41 |

All calculations use the requested design dimensions, not measured CAD
output. Values in the tables are rounded for reading; the tests compare
unrounded expected values.

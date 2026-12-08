# Model verification

This is the authoring and maintenance contract for catalog design verification.
Catalog checks prove the actual product, not the generic CBPF API. Never create
a diagnostic CAD model solely to exercise a feature of the CAD engine.

## Directory structure

```text
my-model/
  ci.yml                  # build identity and actual product variants
  model.yml               # presentation
  cbpf/
    model.py              # actual product
  verify/
    model.expected.yml    # independent nominal expectations
    model.verify.py       # optional behavioral design checks
    verification.md       # current design requirements and methods
  reference/              # immutable independent design references
```

Nested variants use matching paths: `cbpf/variants/short.py` maps to
`verify/variants/short.expected.yml` and optionally `short.verify.py`.
Only actual model sources belong in `cbpf/`. Test helpers belong in `verify/`.
Use one current model verification contract, `verify/verification.md`, separating
requirements and independent derivations from historical qualification notes.
During i002 reconcile existing `requirements.md` and `qualification.md` by
owner; preserve original historical evidence in DHF history and link to it.
Do not treat historical test counts as current coverage. Follow the shared
[Python coding style](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/python-coding-style.md): primary tests before implementation helpers, meaningful docstrings,
explicit types where available and useful failure diagnostics. See the
[Bolted Flange pilot](../models/basic/bolted_flange/verify/verification.md).
Machine-generated JSON is evidence under `build/`, never a human-authored test
contract. Do not copy observed candidate output to make a test pass.

## SMART requirements and verification scope

Write the product requirement before selecting a verification method.
A useful requirement identifies the relevant configuration or parameter
state, an observable quantity or behavior, the independently established
expected result, units, acceptance tolerance or explicit pass condition,
and when it must pass. Cover relevant boundary states and failure risks.
Use descriptive assertion names and retain the independent origin of the
expectations. "Geometry correct" or "anchor works" is not a requirement.

For example, for a plate designed with four through holes:

| Requirement | Acceptance | Evidence and gate |
| --- | --- | --- |
| Plate envelope | 100 × 60 × 10 mm, ±0.0001 mm in each dimension | Native measurement at nominal build |
| Hole locations | Four Ø8 mm bores at X ±35 mm and Y ±15 mm; diameter and center tolerances explicitly justified | Independent analytic wall and open-bore checks at qualification; repeat when affected |
| Thickness edit | Changing 10 to 12 mm retains all four through bores and their centers | Native changed-state geometry at initial qualification and applicable requalification |
| Persistence | Save and reopen the changed state with the same parameter and required geometry | Independent native reopen at the applicable checkpoint |

These are illustrative design requirements, not a new schema or a
manufacturing tolerance recommendation. Use the actual owner's approved
requirements and tolerances.

| Activity | Scope |
| --- | --- |
| Development / new model | Explore actual design behavior, investigate failures, verify boundary conditions, and establish an independent oracle. Temporary investigative evidence is separate from the maintained suite. |
| Initial qualification / substantial design change | Demonstrate all applicable accepted design requirements, real variants, relevant parameter limits, fit, persistence and reference parity where required. |
| Routine requalification / toolchain change | Re-demonstrate the applicable accepted requirements at the exact changed source and pin, considering affected owners and failure risks. Do not automatically replay exploratory research or generic upstream API qualification. |
| Regression | Check the relevant previously accepted behavior and affected consumers; use the least expensive sufficient observation. |

Requalification is not permission to reduce an accepted product requirement.
A different test method may prove the same requirement. A changed requirement
or tolerance needs a documented design rationale and independent expectation,
not a performance target or a failing run. Existing baseline/focused/full
execution and promotion gates remain in force; any narrower recurring
qualification selection must first be designed and demonstrated to provide
sufficient evidence, including affected-consumer coverage.

A better test framework is welcome if it measurably improves readability,
maintenance, capability or execution cost while preserving the applicable
requirements. Prefer improvements to the existing runner where appropriate,
but replacement is not prohibited. Compare alternatives on real tests; avoid
parallel permanent frameworks without a reason, speculative abstractions and
workarounds for CAD defects.

## Small complete example

A nominal 40 × 30 × 10 mm block, centered in X/Y and resting at Z=0:

```yaml
# Independent envelope and volume of the design.
tolerance_mm: 0.0001
tolerance_mm3: 0.01

bodies:
  - closed: true
    minimum: [-20, -15, 0]
    maximum: [20, 15, 10]
    volume_mm3: 12000
```

These values come from the design, not from the measured build output. YAML
supports comments and compact coordinate arrays. Use plain mappings and lists;
duplicate keys, unknown top-level fields, nonfinite tolerances, missing required
fields and invalid booleans are errors. No custom YAML tags or executable
expressions. Units are millimeters, cubic millimeters, degrees and g/cm³.

## Field reference

| Field | Meaning and execution |
| --- | --- |
| `tolerance_mm`, `tolerance_mm3` | Required absolute geometry and volume tolerances; justify using the independent design accuracy. |
| `bodies` | List of physical bodies: `closed`, world-coordinate `minimum` / `maximum` XYZ, `volume_mm3`. Required except for a complete assembly with `unordered_bodies: true` (see below). |
| `unordered_bodies` | When true, use unique geometric matching instead of native enumeration order. |
| `parameters` | Native user parameters by name, each with `value` and `unit`; an empty map explicitly means a fixed model. |
| `forbidden_parameters` | Named derived parameters that must not be published as native user inputs. |
| `holes` | Single-body circular holes: `radius_mm` and XY `centers`. |
| `planar_faces` | Single-body internal plane locations: cardinal `axis`, `interval_mm`, `coordinates_mm` including multiplicity. |
| `cylindrical_walls` | Cylindrical geometry: `center_mm`, `radius_mm`, `z_interval_mm` or `axial_interval_mm`, optional cardinal `axis` (default z), `through` for a clear axis, or `blind_from: high` / `low` for an accessible flat bore floor. Top-level for a single body, or on an independently matched assembly body. |
| `conical_faces` | Independent conical face geometry; see implementation and its negative tests for the supported fields. |
| `appearance`, `presentation` | Native color and, for presentation, material name and density. |
| `assembly` | Named placements, definition ownership, frames, physical body geometry/material and allowed contacts. |
| `joint_motion` | Actual design-required native joint travel, limits, poses and reopen/restore checks. |
| `reference_step` | Independent STEP file, pinned Git blob, body count, comparison tolerances and spacing; optional documented source correction or complete profile proof. Full only. |
| `model_checks` | Boolean requiring the matching Python test file. |
| `edit` / `edits` | Existing native user-parameter edit states; one change or atomic `changes` map and independent expected geometry. Full only. Prefer concise Python design checks for new behavior rather than duplicated large literal edit tables. |
| `edited_reopen` | Existing explicit selection of changed parameter states that must be saved and reopened. |
| `native_commands` | Historical native operation-count witnesses. Do not add these for ordinary product geometry unless a real design requirement justifies them. |

Geometry, parameter and assembly contracts are implemented in
`modules/build/src/cad_model_build/{measurements,parameter_verification,assembly_verification}.py`.
Reference and joint contracts are implemented in `reference_verification.py`
and `joint_verification.py`. Their tests are in `modules/build/tests/`.
The YAML loader is in `verification_paths.py`.

### Single-source assembly body expectations

When every physical placement supplies complete body geometry (`closed`,
`minimum`, `maximum`, `volume_mm3`), an assembly with
`unordered_bodies: true` may omit the duplicate top-level `bodies` list.
Single-body placements supply these fields directly; multi-body placements
supply them on every member of their existing nested `bodies` list.
The existing loader projects those same independent values in placement
order. It rejects ambiguous body declarations, duplicate authored labels,
incomplete or invalid geometry, and ordered matching in this compact form.

Both the global body inventory and the per-placement native assembly
checks still execute. An explicit edited `assembly` can also omit its
identical `bodies` list when the nominal contract is unordered and every
edited placement supplies complete body geometry; the same projection
validates the edited state. Compact parameter edits use the same projection but
continue to require unique labelled single-body placements; omitted changes
retain the nominal independent expectations. Explicit `bodies` remains
supported unchanged for partial placement contracts or ordered matching.
This is a single authored source of expected data, not reuse of measured CAD output.

### Cylindrical geometry of an assembly body

A placement's body expectation (including a nested body in a multi-body
placement) can declare the same `cylindrical_walls` list as a single-body
contract. All coordinates in this field are world coordinates. The existing
assembly matcher selects the unique physical body by its expected ownership,
pose, bounds and volume; the same native verifier checks cylinder radius,
axis, area and axial centroid. When `blind_from: high` or `low` is declared,
a ray from outside the accessible entry must hit the opposite interval
endpoint at the bore center. This verifies the actual floor, not merely
a cylindrical surface. It cannot be combined with `through: true`.
Multiple accessible bores share one ray batch. No body name convention or
additional native parameter change is required. The check runs on nominal,
edited and selected reopened states wherever their body contract declares it.
YAML anchors may reuse independent unchanged wall requirements in edit rows.

### Fixed sheet-metal product

For a fixed product such as Latch, use the actual assembly once. Its placement
contracts identify the bodies and check the native flat development where the
design requires it. A body can declare `flat_pattern` with `rule`, `thickness`,
`k_factor`, `bend_count`, `roll_count`, `cutout_count`, `pocket_count`,
`flat_size_mm`, `uniform_bends` (radius and absolute_angle_deg), exact
`cutout_shapes` / `pockets`, or a `rolls` table (angle_deg, radius, length).
Do not invent adjustable parameters to test a fixed product.

The Latch reference provenance is in
[reference/README.md](../models/components/latch/reference/README.md).
Its nominal expectations are in
[model.expected.yml](../models/components/latch/verify/model.expected.yml).
Retained historical reports explain where independent values originate.

## Behavioral tests

Use named `test_*(model)` functions in the existing model-owned Python test
runner. Each currently exercises at least one real native parameter edit.
`model.edit(name, value)` returns a measured body or assembly state; use
`edit_sequence` for explicitly coupled sequential design changes. The measured
body exposes minimum, maximum, size, volume and supported physical checks.
For an assembly, use `state.part(label)` to check a labelled placement.

Example: test the actual thickness input of a 40 × 30 mm plate:

```python
from math import isclose

def test_thickness(model):
    body = model.edit("thickness_mm", 12)
    assert isclose(body.size[2], 12, abs_tol=0.0001, rel_tol=0)
    assert isclose(body.volume, 40 * 30 * 12, abs_tol=0.01, rel_tol=0)
```

The example requires that thickness_mm really is a public input. The Python
runner is the existing `model_probe.py`; no second CAD runner or new CAD
session per assertion. Reuse an already verified state where supported.
Shared assembly edit tests reuse raw face observations for the same physical
body and exact edit, but evaluate their own independent bore expectations.
A different body, subsequent native edit or reopened document requires a
fresh observation. Missing observations use the ordinary native query.
For static assemblies with explicitly linked single-body definitions, an
optional `assembly.linked_bore_definitions` list names existing `definition_key`
values. All listed occurrences must have the same independent local bore
contract, one verified native definition and rigid cardinal physical frames.
Baseline and reopened states independently observe every physical body's
cylinder lines and cross-check the transformed definition proof. A bounded
in-memory edit may reuse the observed definition's lines only after the full
physical placement/body/contact checks; each occurrence's independent
expected bore axes are still verified. Do not use for flexible or displayed
exploded states. Evidence distinguishes direct and derived observations.
For the fixed Latch the YAML nominal contract is sufficient; no Python edit
test is needed.

## Running and reviewing tests

Use the repository's existing project runner with a matching `build.yml`.
A focused development branch can select a single owner and the required
modules. For a local full native check (Python 3.12, pinned runtime and Docker):

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model latch --verification full
```

Use a clean checkout and do not publish from a local verification command.
For host unit tests without CAD:

```bash
PYTHONPATH=modules/build/src python -m unittest discover -s modules/build/tests
PYTHONPATH=modules/ci/src python -m unittest discover -s modules/ci/tests
```

| Mode | Purpose |
| --- | --- |
| baseline | Build once, check nominal geometry, native parameters and declared baseline assembly/joint evidence. |
| focused | Baseline plus model-owned Python edit checks; no full STEP or legacy edit table. |
| full | Baseline, declared native edit/reopen and behavioral checks, independent STEP comparison. |

The full result contains separate measurement, parameter, assembly, model-check
and reference evidence as applicable. A build passing is not the same as
passing full qualification. Review the failing assertion and its model file,
not a dump of internal native IDs. Correct the product or the independently
justified expectation; never relax a tolerance simply to pass CI.

## Choosing the cheapest sufficient verification

Start from the independent design requirement, not the available native
command. The CBPF S123 investigation
([Change 0297, comparative verification benchmark](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2d4c1da4fd1e26320db7e8cc33b7306a8caf6033/docs/dhf/changes/0297-native-exploded-views.md))
compared geometric verification boundaries. Separate local CadQuery/OCCT
measurements from the controlled SolidCraft 0.57.0 native diagnostic below.

| Design requirement | Preferred evidence | Limitation |
| --- | --- | --- |
| Size, volume, closed body | Existing nominal measurement | Does not locate equal-volume cuts |
| Hole position, depth, simple profile | Independent analytic face/edge or complete profile check | Must cover every relevant boundary and depth |
| Assembly placement or joint motion | Named native occurrence poses and measured physical states | Presentation pose is not the physical pose |
| Visible outline or openings | Calibrated directional silhouette, if needed | Projection can hide internal/depth errors; pixel tolerance is not exact 3D tolerance |
| Unresolved independent 3D reference parity | Pinned STEP and the existing geometric comparator | Import and comparison are separate costs |
| STEP exchange fidelity | Explicit export/import verification | Self-export is not an independent design oracle |

The S123 local benchmark detected a shifted hole with unchanged volume
and bounds using analytic topology or a top mask; the top mask missed
a thickness change. The 100-hole plate took 2.89 ms for cylinder/plane
observations, 276.93 ms for warm mesh projection, 29.33 ms for STEP export,
86.65 ms for STEP import and 250.97 ms for common-volume Boolean
comparison (median of five warm repetitions, local OCCT). These are not
SolidCraft inspect.compare times. In particular, do not introduce a
rendering dependency or substitute a raster mask for the existing
0.05 mm reference tolerance. The diagnostic uses the same SolidCraft
version as the current catalog but does not change its accepted CBPF pin.

S123 subsequently measured SolidCraft 0.57.0 directly, five paired warm
repetitions after warm-up, one persistent session per model:

| Native operation (median ms) | 12 holes | 100 holes |
| --- | ---: | ---: |
| inspect.measure | 0.905 | 1.018 |
| model.faces | 28.334 | 222.521 |
| inspect.silhouette (600 rows) | 16.319 | 15.211 |
| screenshot (700 × 600) | 69.385 | 133.879 |
| STEP export | 2.026 | 7.162 |
| STEP import | 72.742 | 604.921 |
| inspect.compare | 3770.773 | 7544.050 |

Compare spacing was 0.25 mm, tolerance 0.05 mm; the reference was a
self-export, not independent design evidence. The sampled calibrated top
mask detected a shifted hole and changed width but missed thickness.
Cylinder centres missed both width and thickness; combine with nominal
dimensions. Use native silhouette only for an explicitly visible occupancy
requirement, not as a substitute for complete 3D parity. Its RPC is faster
than screenshot generation, but neither result establishes catalog-wide
speedup. See the [native plate diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47922042964/job/146987372170).
Publication-only model previews are not design assertions; the independent
DEV qualification omits redundant previews as described in [CI](ci.md).

Catalog #10 tracks performance work. Use the existing native phase
and direct-RPC report to separate reference import, analytic profile
verification, sampled comparison, edit/reopen and document reset costs.
Use a real owner, the same source/pin/runner, independent positive and
negative witnesses and the same tolerances when proposing an equivalent
replacement. Do not remove a STEP comparison until the alternative proves
its required geometry; retain the immutable STEP and its provenance.
Avoid adding native tests or CI jobs merely to benchmark a method.

## Maintenance rules

- Every active entry needs an independently authored expectation.
- One physical product and its real variants; do not make test-only modeling
  wrappers, duplicate product geometry or synthetic parameters.
- Store independent references separately; never regenerate an oracle from the
  candidate under test.
- Prefer short named assertions and formulas to repeated measurement dumps.
  Existing large literal assembly/edit tables need a design-by-design cleanup;
  a file-format conversion does not by itself remove duplication.
- Keep actual test evidence and qualification history separate from authoring.
  Do not add generic CAD operation tests to this catalog or upstream merely
  to justify retiring old catalog diagnostics.

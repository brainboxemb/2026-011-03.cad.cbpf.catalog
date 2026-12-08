# Catalog verification strategy

**Review draft — i003 / Change 0019.** General method selection and its
engineering rationale; no new execution gate or acceptance policy.
The [authoring manual](../../verification.md) describes the existing runner.
A model-local specification defines the actual requirements and expected
values. This document explains which type of evidence to use and why.

## 1. Objective and independence

Demonstrate that the generated part meets an independently defined design,
including the relevant parameter states, physical placements and real variants.
Do not test the entire CAD engine again for every model. An expected number,
profile, image or STEP reference must originate from the intended design or an
independent approved source. The candidate must not define its own expected
geometry. A self-export may test exchange fidelity, not independent design
correctness.

Separate the verification target from the verification representation:
the live native solid, a rendered projection, or an exported exchange file.
They are not interchangeable. Select the least costly method that can
reject the relevant wrong result at the required accuracy, not the fastest
method irrespective of coverage. More than one method can be needed.

## 2. Available strategies

| Method | Use when the requirement is | Strength | Limitation / decision |
| --- | --- | --- | --- |
| Native body measurement | Body count, closure, envelope, volume | Direct numerical observation; very low cost; no export or raster conversion | Cannot distinguish equal-volume, equal-envelope geometries. Use as the first check, not a universal proof. |
| Native face/edge inspection | Explicit dimensions, hole locations, depths, analytic profiles | Direct geometry; numerical measurements of radii, axes and planes | Inspect only relevant boundaries; radius and axis alone do not prove axial extent or an open bore. Add targeted access or boundary checks where needed. |
| Native silhouette | Visible occupancy, outline or opening in a specified direction | Calibrated directional geometry; cheaper than rendering in the measured cases | Projection hides depth and occluded features; resolution must match the requirement. Not a complete 3D oracle. |
| Image (render/screenshot) | Appearance, visible assembly state or visual presentation | Natural evidence for visual requirements; an existing preview may be reusable | Camera, scale, lighting, rasterization, occlusion and comparison algorithm matter. A picture that looks correct does not prove a dimension or through hole. |
| Inspect exported STEP | Dimensions, topology or geometry of the actual exchange artifact, or independent-kernel observation | Same numeric design oracle can be applied to a neutral exported solid, optionally with an independent reader/kernel | Export/read introduces cost and conversion differences; unlike a native check it observes the delivered artifact. Not the same operation as dense STEP comparison. |
| Independent STEP comparison | Required equivalence to a retained independently sourced 3D design, particularly where a simpler analytic oracle is incomplete | Broad 3D geometric coverage under declared comparator resolution and tolerances | Requires reference provenance, correct body mapping, import and comparison. Sampled comparison is not mathematical identity; expensive on measured plates. |
| STEP exchange verification | Correct output file, export/import fidelity or required exported geometry | Tests the artifact actually delivered | Self-export and reimport may prove exchange fidelity only; cannot establish independent design correctness. |
| Native parameter/occurrence inspection | Editability, native ownership, physical placement, joint motion and persistence | Tests the relevant document behavior directly | Neither STEP nor image demonstrates that parameters or joints remain editable. Reopen only when required. |

The default for a simple analytically defined part is native body measurement
plus the smallest set of geometric observations needed to distinguish the
relevant incorrect shapes. This is a decision based on coverage and
measured cost, not a rule forbidding STEP or image verification.

An existing preview can provide visual review without another capture.
Manual visual inspection may be appropriate for an explicitly visual design
requirement with a recorded view, criterion and outcome. It is not a
replacement for an automated numerical gate.
Automated visual verification still needs an independent expected image or
occupancy specification, fixed camera/projection/scale, image-processing
method, pass limits and negative controls. Screenshot generation alone is
not such a verification. A 120 mm part filling 600 pixels has a scale of
0.2 mm per pixel; that image alone cannot establish a 0.01 mm dimension.
Do not confuse screen-space acceptance with a 3D tolerance.

STEP can be inspected without comparing it to another STEP: apply the same
independently authored dimensions, volume and boundary expectations to the
exported solid. A different reader/kernel may add independence from native
measurement. It cannot replace native parameter, joint or editability tests.
The earlier measurements do not provide a complete controlled SolidCraft
versus independent STEP-reader timing for this method; do not assign it
the much larger sampled-comparison cost. The supplementary Bolted Flange
review below measures direct STEP reading/inspection in a separate local
environment, not a native-versus-STEP performance comparison. Select it when the exchange file is the
verification target or an independent reader provides needed assurance.

An existing independent STEP remains a valuable design reference. If
its complete relevant boundary can be independently specified, the same
analytic profile checks may be applied to both the generated and reference
solid. Retain the STEP and its provenance; replace sampled comparison only
after equivalent coverage is established, including deliberately incorrect
geometry. This is already implemented for selected profiles, not a global
proposal to remove reference checks.

## 3. Actual interface in the current catalog

The runner uses the accepted CBPF/SolidCraft native session. In the pinned
CBPF S121 backend, `engine.measure()` is a Python wrapper, not a new
verification engine. Its SolidCraft execution context calls the session
`measure` operation with `summary: true`, parses native body measurements
and validates the returned inventory. See
[backend](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84e953381052c73319491a52aea43ddcc3c7234a/src/cbpf/backend/solidcraft/backend.py)
and [execution context](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84e953381052c73319491a52aea43ddcc3c7234a/src/cbpf/backend/solidcraft/executors/context.py).
The S123 direct-RPC benchmark below uses `inspect.measure`; its timing
must not be claimed as the exact Python wrapper or full model-check time.

| Existing observation | Used for |
| --- | --- |
| `engine.measure()` | Native closed flag, body inventory, bounds, volume |
| `model.faces` | Actual analytic surface properties, including cylinder radius/axis/origin and planar normal |
| `model.edges` | Boundary observations including endpoints, midpoint and length |
| `view.pick` | Targeted accessibility/intersection tests |
| `inspect.silhouette` / screenshot | Directional occupancy / visual evidence (research; not a new mandatory gate) |
| `file.insert_step` / `inspect.compare` | Import pinned independent reference and compare geometry |
| `parameters.list` / `parameters.change` | Native input values and changed-state behavior |

Reuse observations within the same physical body and model state. After
a geometry change or reopening, obtain new observations. Verify the intended
physical or presentation state explicitly: native displayed geometry and
assembled occurrence transforms can differ.

## 4. Evidence for the decision — prior measurements

The S123 investigation
([CBPF Change 0297, comparative verification benchmark](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2d4c1da4fd1e26320db7e8cc33b7306a8caf6033/docs/dhf/changes/0297-native-exploded-views.md))
compared the alternatives before this i003 correction. No new comparative benchmark
has been executed here.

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
DEV qualification omits redundant previews as described in [CI](../../ci.md).

The native benchmark includes RPC and response decoding, not building the
part, executing assertions or local mask sampling. The prior deliberate
12-hole deviations were:

| Incorrect result | Bounds/volume | Cylinder centres | Sampled top silhouette | STEP comparison |
| --- | --- | --- | --- | --- |
| Shift one hole 3 mm | Miss | Detect | Detect | Detect |
| Width +1 mm | Detect | Miss | Detect | Detect |
| Thickness +1 mm | Detect | Miss | Miss | Detect |

Thus native measurement plus targeted analytic topology detected all three
tested errors; no single cheap observation did. The native PNG screenshot
was timed but not compared against an independent expected image in this
experiment. The sampled silhouette is not a full-raster dimensional
comparison. Native STEP comparison, not STEP serialization, dominated
the tested exchange cost. None of these observations proves the same
coverage or performance for arbitrary geometry.

The catalog has already used this principle in
[Change 0001](../changes/0001-independent-profile-verification.md).
For the Wood LED Display mitred profiles, both the generated body and the
imported independent reference were checked against one independent analytic
profile. Ten physical pairs passed; direct sampled comparisons fell from
21 to 15 and the native profile phase was 0.0991 s total. The summed remaining
compare time changed from 246.37 to 166.73 s across different runs; this is
not a controlled end-to-end speedup. Immutable references and other
obligations remained unchanged.

### Supplementary i003 direct STEP witness (Bolted Flange)

The published native STEP candidate was read by CadQuery/OCCT and
compared with the independent design dimensions, not with a second
STEP or a candidate-derived expectation. One closed solid, bounds,
volume, expected cylindrical geometry and open bore axes passed.
Median import plus direct inspection was 23.951 ms over seven warm
local repetitions (import 11.000 ms, inspection 11.125 ms measured
separately). The inspection included validity, geometry and line/face
intersections. Export/build time and SolidCraft RPC overhead were
excluded; these numbers are not a controlled comparison with the
native benchmark.

The example also exposed a coverage gap: a broad volume band consistent
with the proposed dimensional tolerance can admit an unintended
small pocket. Expected holes alone do not rule out additional features.
Any such relaxed volume criterion requires sufficient independent
geometry coverage, not simply fewer or less strict numeric assertions.
The existing complete verifier remains unchanged.

See [Change 0019](../changes/0019-i003-independent-verification-pilot.md)
for exact STEP provenance, actual results and local reproduction scripts.
No CadQuery dependency or new recurring verification gate is introduced.

## 5. Choosing and justifying the method per model

1. Specify the design, independent expected values, relevant failure modes
   and acceptance criteria before implementation.
2. Select the representation and observation that can reject those failures.
   Explain what a cheaper alternative misses and why any more expensive
   comparison is or is not needed. Where useful, combine complementary
   observations of the same state.
3. Distinguish initial design qualification, routine regression,
   independent migration-reference parity, and delivered-artifact fidelity.
   Do not automatically replay exploratory engine tests in every model gate.
4. Justify tolerances from the design and the actual observation method.
   Distinguish dimensional limits, derived checks, numerical precision,
   raster/sampling resolution and manufacturing tolerance. Audit hidden
   tighter limits in helper functions (for example fixed face area epsilon
   used to infer axial dimensions). Do not apply a global linear tolerance
   to unrelated units or treat a matching expected identifier as a measured
   result. The Bolted Flange example documents this distinction.
5. Demonstrate the selected method on correct and representative incorrect
   results before replacing accepted checks. For an equivalent replacement,
   compare real owner, source, pin, runner, tolerances, phase cost and coverage.
   Record actual measurements, not assumed time savings. Do not remove
   independent reference obligations or loosen acceptance to improve runtime.
6. Record expected, observed, acceptance limit and outcome with the actual
   evidence. Model specifications link to this strategy and state the
   chosen method and any exceptions; they do not repeat the research.

Existing baseline/focused/full gates remain unchanged. See
[CI](../../ci.md) and the [authoring manual](../../verification.md).
Catalog #10 remains the performance workstream. Preserve the existing
reference-import, comparison, profile, edit/reopen and document reset
phase evidence. No new runner, benchmark job or recurring CI requirement
is introduced by this document.

# Bolted Flange — design and verification specification

**Review draft — i003.** The design below describes an example CAD part, not
a pressure-rated or production-qualified flange.

## Design

A round flange with a concentric raised hub, a central through bore and
a circular pattern of mounting holes. The hub and flange form one solid.

### Dimensions

All lengths are in millimetres. Each row is an independently adjustable
design input.

| Input | Nominal |
| --- | ---: |
| Flange diameter | 100 |
| Flange thickness | 10 |
| Hub diameter | 44 |
| Hub height | 16 |
| Central bore diameter | 24 |
| Mounting hole diameter | 9 |
| Bolt circle diameter | 70 |
| Number of mounting holes | 6 |

### Requirements

| ID | Requirement |
| --- | --- |
| BF-01 | A circular flange has the specified diameter and thickness. Its centre is at the model origin and its bottom is at Z=0. |
| BF-02 | The circular hub is concentric with the flange, sits on its top, and has the specified diameter and height. |
| BF-03 | A concentric bore of the specified diameter passes through the entire part. |
| BF-04 | The specified number of equally spaced mounting holes of the specified diameter lie on the bolt circle and pass through the flange. |
| BF-05 | The part is one closed solid. |
| BF-06 | The geometry follows changes to the eight design inputs while retaining BF-01–05. |

Overall height is flange thickness plus hub height. The mounting holes must
fit inside the flange, outside the hub, without overlapping each other.
The central bore must fit inside the hub. These conditions describe the
intended geometry; enforcement or qualification of all invalid or boundary
input combinations is not assumed.

The angular orientation of the bolt circle is not a functional requirement
for this rotationally symmetric example. The existing model starts on +X;
whether to keep that as a model-coordinate convention is a review decision.

## Verification proposal

Measure the resulting solid against the design above. Do not prescribe
CAD commands, internal surface properties or a particular verification
framework.

| Requirement | Method | Proposed acceptance |
| --- | --- | --- |
| BF-01, BF-02 | Measure outer diameters, heights, axial alignment and bottom datum. | Within 0.01 mm of the specified or calculated dimensions and positions. |
| BF-03 | Measure the bore diameter and centre; establish that it is open through the full part. | Diameter and position within 0.01 mm; through opening present. |
| BF-04 | Count and measure the mounting holes; compare their centres with equally spaced points on the specified circle; establish that each is open through the flange. | Exact count; diameter and centre positions within 0.01 mm; all through openings present. |
| BF-05 | Inspect solid count and validity. | One valid closed solid. |
| BF-06 | Change design inputs and repeat the applicable measurements. | Same acceptance criteria for changed geometry. |

The proposed 0.01 mm is a digital comparison tolerance for this example,
not a manufacturing tolerance. It is intentionally not an inherited
engine-level precision limit and requires approval. The through-opening
and solid checks are pass/fail, not numerical tolerances. Volume is not a
product requirement; an optional independent volume calculation may be
used if it adds useful coverage or replaces a more complex check.

### Parameter coverage

For initial qualification, a nominal case and one clearly different valid
case are proposed as the first positive evidence:

| Input | Nominal | Proposed alternate |
| --- | ---: | ---: |
| Flange diameter | 100 | 120 |
| Flange thickness | 10 | 12 |
| Hub diameter | 44 | 50 |
| Hub height | 16 | 20 |
| Central bore diameter | 24 | 28 |
| Mounting hole diameter | 9 | 10 |
| Bolt circle diameter | 70 | 84 |
| Number of mounting holes | 6 | 8 |

The alternate case changes every input and has an overall height of 32 mm.
It demonstrates the combined geometry at a second valid design point, not
independent parameter behavior over a continuous range. If a distinct
parameter-independence risk needs proof, add a targeted isolated edit for
that risk rather than repeating every measurement for every possible state.
The recurring suite should cover the accepted design risks; agree its
extent before changing the existing tests.

For the verification method itself, demonstrate rejection of representative
incorrect geometry (for example a wrong hub height, shifted mounting hole,
missing or blind hole). The exact negative fixtures and recurring coverage
are implementation decisions after specification approval.

## Review and provenance

Nominal design intent and dimensions are documented in the published
[model description](../model.yml). The coordinate convention is consistent
with the existing example design. No numerical verification expectation was
derived from measured CAD output or copied from the old test assertions.

The proposed tolerance, bolt-pattern angular convention and sampled
parameter coverage are not yet approved. Existing executable verification
remains unchanged pending review. [Previous i002 specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c70506a1c4d87b0efca32adec714230805e8cd3b/models/basic/bolted_flange/verify/verification.md)
and [historical evidence](../../../../docs/dhf/history/design/bolted-flange-pre-i002.md)
are retained separately.

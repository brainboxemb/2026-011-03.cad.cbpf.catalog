# Migration report — SamplePlate native drawing

Completed 2026-12-06 on dev. Geometry was already accepted on S100;
this report covers the remaining Drawing consumer migration only.

## Delivered

One native ISO A4 drawing with four standard views; the original minimal
example has no dimensions. PDF, PNG and actual sheet inspection are
published under build/dev/models/sample-plate/drawings/SamplePlate.*.
Four existing saved geometry edit/restore states and original independent
production STEP pass. No changes to solid geometry or tolerances.

## Model-specific execution

| Run | Model native s | Edit states |
| --- | ---: | ---: |
| 47662960761 | 6.64 | 4 |
| 47663140810 | 6.58 | 4 |
| 47664659237 | 6.16 | 4 |
| 47665512055 | 1.07 | 0 (baseline) |
| 47665521464 | 11.56 | 4 |

The first standalone drawing phase was approximately 0.28 s including
creation and export. The generic plumbing, rather than authoring one
drawing declaration, dominated the migration work.

## Shared execution evidence

S108 pin b1e856facff3b642095a4cd9da4a655726977ae4; integration PR #65,
merge 9427ebc4f0bc6546654365eefdb98654f8d74914. The same generic
drawing artifact pipeline serves both models, including native PDF, PNG
and inspection. No private API, duplicate export script or fabricated
replay handle.

| Run | Scope | Native wall s | Host pipeline s | Result |
| --- | --- | ---: | ---: | --- |
| 47662867995 | build tests | — | — | Failed: legacy mock lacked explicit drawing intent |
| 47662960761 | SamplePlate | 6.66 | 24.88 | Passed |
| 47663140810 | Both models | 21.04 | 45.54 | Passed |
| 47664659237 | Both models + Pages tests | 21.30 | 42.84 | Passed |
| 47665512055 | Permanent 43-variant baseline | 133.11 | 146.31 | Passed, durable artifacts |
| 47665521464 | Permanent 43-variant full gate | 448.52 | 462.10 | Passed |

All successful focused runs retain the existing independent STEP contracts.
Pages PR verification 47664659297 passed; actual published HTML and
native artifact manifests were independently fetched from gh-pages and build.
The first observed test start was 14:46:44 UTC and permanent qualification
completed at 15:20:46 UTC on December 6. This 34-minute calendar window
includes unrelated work, CI and a gap before integration; active labor
was not measured. Shared run wall times must not be added across models.

## Process review

The initial mock error and late discovery of the Pages verifier's
SCPF-specific replay handle requirement were avoidable. Inspect the
existing publication schema and test doubles before implementing a new
artifact producer. The generic build-module change conservatively triggered
the complete catalog gate; this was required by the existing impact policy,
not by the two individual model geometries. Do not repeat full catalog
qualification for every drawing consumer. Reuse the now-integrated pipeline
and declare only the model's actual drawing intent. Retain the original
source and independent STEP; do not introduce new drawing requirements
during parity migration. No claim of independent visual PDF equivalence
or qualification of unrequested dimensioning.

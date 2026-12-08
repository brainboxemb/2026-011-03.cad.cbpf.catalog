# CSG Cube — design verification

## Design intent and independent basis

The original production construction uses a centered cube, a sphere of radius size/1.5 and three orthogonal centered bores of radius size/3. The independent 50 mm volume comes from octant/permutation symmetry: integrate 48 times over x≥y≥z≥0, y²+z²≥(50/3)², with x between y and min(25, √((50/1.5)²−y²−z²)), within the cube. All lengths scale proportionally; volume scales as (size/50)³. This is a mathematical volume oracle, not a local STEP comparison or direct bore-topology assertion.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| CSG-01 | One closed body centered at the origin; bounds on every axis ±size/2, error ≤0.0001 mm. | YAML and both scale edits. |
| CSG-02 | Nominal volume 36621.8354519 mm³ at size 50 mm; scale cubically with size, absolute error ≤1 mm³. | Independent numerical integral and volume check. |
| CSG-03 | Exactly one native user input size_mm=50 mm at nominal; sphere_radius_mm and bore_radius_mm must not be independent parameters. | Nominal and native edit parameter tables. |

## Edit coverage and limitations

Two independent edits from the saved nominal state: size 60 mm and 40 mm. Bounds and scaled volume are checked after each. No edited-state save/reopen is asserted by the Python file.

[Nominal executable contract](model.expected.yml) and [behavioral tests](model.verify.py) define the exact current numeric expectations. Baseline checks nominal conditions; focused/full run the behavioral suite. Numeric tolerances are inherited verification limits, not manufacturing tolerances. The native probe opens the saved nominal state for each independent sequence and retains cumulative edits in memory; no edited persistence check is claimed unless explicitly implemented.

## Historical evidence

[Original qualification note](../../../../docs/dhf/history/design/models/basic/csg_cube/verification.md) (unchanged); its original relative paths and historical claims refer to [the pre-i002 revision](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/basic/csg_cube/verify/verification.md). Current runner semantics: [verification guide](../../../../docs/verification.md).

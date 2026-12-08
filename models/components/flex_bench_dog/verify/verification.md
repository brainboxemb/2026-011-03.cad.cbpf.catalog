# Flex Bench Dog — design verification

## Design intent and independent basis

Independent CadQuery 2.8.0/OCCT reconstruction of the retained source including the approved regular hexagonal logo and cross slot. The regular-logo STEP is independent; the older production STEP remains historical. Free and Installed are geometric fit representations, not elastic or manufacturing simulations.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| FB-01 | One closed solid, nominal bounds ±11 mm in X/Y and ±20 mm Z, volume 11711.40681062187 mm³; errors ≤0.0001 mm and ≤0.05 mm³. | Nominal and dimensional edits. |
| FB-02 | Five dimensional inputs (20,0.2,22,1.5,0.5 mm) and native Installed input 0; changing the five dimensions preserves expected rim bounds and the independent source-derived edit volumes. | Native table and Python. |
| FB-03 | Installed switch yields 11654.439532946024 mm³, retains the bounds, and restores Free; one native Normal row and Installed rule; save/reopen Installed. | Actual native configuration drive, geometry and persistence. |
| FB-04 | Logo island centers at Z=20, center/spokes/outer ring at Z=19.4, outside artwork at Z=20, three distinct island faces and one recessed face, within 0.0001 mm. | Eleven native ray picks in each checked configuration. |
| FB-05 | Pinned regular-logo STEP blob 0b334add2ff25a4fab778487885b8f5c8bbaecf1; ≤0.05 mm and ≤0.05 mm³, spacing 0.25 mm. | Full nominal comparison. |

## Coverage and limitations

Ten dimensional transactions: hole diameter 19.9/20, interference 0.3/0.2, rim 22.2/22, slot 1.6/1.5, radius 0.6/0.5. Independent edit volume table remains in Python. Configuration test drives Installed and restores Free, with an actual edited reopen. See [reference provenance](../reference/README.md).

Exact current expectations reside in the adjacent expected YAML and behavioral Python files. Baseline verifies nominal geometry; focused/full run behavioral checks; full includes declared references. Numeric tolerances are verification limits, not manufacturing tolerances. See [verification guide](../../../../docs/verification.md).

## Historical evidence

[Original note](../../../../docs/dhf/history/design/models/components/flex_bench_dog/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/flex_bench_dog/verify/verification.md)), retained unchanged.

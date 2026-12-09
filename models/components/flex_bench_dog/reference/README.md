# Reference files

| File | Purpose and provenance | Git blob |
| --- | --- | --- |
| [production-reference.step](production-reference.step) | Historical Free geometry before the regular-logo update; original published STEP. | `cc7f2b938d999d4d460faeb823d158f07a5512b9` |
| [regular-logo-reference.step](regular-logo-reference.step) | Current independent Free geometry, generated with CadQuery 2.8.0 on 2026-12-06. | `0b334add2ff25a4fab778487885b8f5c8bbaecf1` |
| [reference_calculation.py](reference_calculation.py) | Independent CadQuery reconstruction for Free, Installed and dimensional edits; source provenance below. | `6f8d629f1a42beb5359c5eced60afd25f3fbe623` |

## Historical STEP provenance

| Field | Verified provenance |
| --- | --- |
| Local file | `production-reference.step` |
| Git blob | `cc7f2b938d999d4d460faeb823d158f07a5512b9` |
| Located publication | 2026-11-28 10:13:07 UTC |
| Original artifact | [main/models/flex-bench-dog/model.step](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/flex-bench-dog/model.step) |
| Build revision | `e510a554cd7effb2f944bcf232b37a90fce4c2e0` |
| Source | [models/components/flex_bench_dog/scpf/model.py](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/f11194fff7f49c36d2eeecdca1a41e2384bd6cbe/models/components/flex_bench_dog/scpf/model.py) at `f11194fff7f49c36d2eeecdca1a41e2384bd6cbe` |
| Forge | v0.26.0 / `cfb8979495adf4c98ae41aacda2ba2ddb3d154dd` |
| SolidCraft | 0.50.0 |
| Runtime | `ghcr.io/brainboxemb/cad-solidcraft:v0.3.8` |
| Runtime digest | `sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7` |
| Evidence | [CI 46133468672](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/46133468672), [build plan](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/build-plan.json), [SolidCraft commands](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/flex-bench-dog/solidcraft.json) |
| Parameters | Original entrypoint defaults; evaluated SolidCraft inputs in the pinned command JSON. |
| Export timestamp | Not established; publication time is verified. |

### Retrieval and regeneration

In a separate historical repository checkout (Bash, Python 3.12 and Docker):

```bash
git show e510a554cd7effb2f944bcf232b37a90fce4c2e0:main/models/flex-bench-dog/model.step > /tmp/flex-bench-dog-archived.step
git hash-object /tmp/flex-bench-dog-archived.step
git checkout --detach f11194fff7f49c36d2eeecdca1a41e2384bd6cbe
python -m pip install PyYAML==6.0.2
# In this disposable checkout only, set dependencies.solidcraft.image:
# ghcr.io/brainboxemb/cad-solidcraft:v0.3.8@sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7
PYTHONPATH=modules/build/src python -m cad_model_build --repo . --namespace main --model flex-bench-dog --forge-ref cfb8979495adf4c98ae41aacda2ba2ddb3d154dd
```

Generated result: `build/main/models/flex-bench-dog/model.step`. Verify against the
unchanged retained asset; do not overwrite or publish it. The archived bytes
match the recorded blob. Fresh historical SolidCraft replay is not yet demonstrated.

### Optional independent Free / Installed numerical oracle

CadQuery is a development-only reference calculation; it is not a CBPF
model dependency, catalog build dependency or production CAD backend.
The retained production STEP is the historical Free geometry reference. The current comparison uses the separate regular-logo STEP.
The Installed state is an assembly-fit approximation, not a physical simulation.

To reproduce the numerical expectations in a separate Python 3.13 environment,
from the repository root:

```bash
python -m pip install cadquery==2.8.0 cadquery-ocp==7.9.3.1.1
python models/components/flex_bench_dog/reference/reference_calculation.py
```

Local cross-check of the two default-state calculations from source revision
`a0b5d8d1479839372671e2620a1480eb842fdffb` (2026-12-06):
Python 3.13.5, CadQuery 2.8.0, cadquery-ocp 7.9.3.1.1.

| State | Valid single solid | Volume (mm³) |
| --- | --- | ---: |
| Free (0) | Yes | 11711.202666879943 |
| Installed (1) | Yes | 11654.235389204101 |

Both bounds are nominally 22 × 22 × 40 mm. The independent results agree
with the constants in the historical `cbpf/model.verify.py` at that revision
(now `verify/model.verify.py`). This local
check reproduces the default-state numerical oracle only; it is not a
SolidCraft checkbox, persistence, SolidCraft CAD or CI qualification result.

### Accepted regular cube logo (issue #74)

The historical STEP and historical oracle defaults above are unchanged.
The revised artwork is a point-up regular hexagon with three radial strokes,
0.6 mm wide and deep, centreline radius 4 mm. This is a deliberate artwork
change, not reproduction of the historical STEP. To create a separate
independent reference in the same pinned CadQuery environment:

```bash
python models/components/flex_bench_dog/reference/reference_calculation.py --regular-logo --export /tmp/regular-logo-reference.step
```
The independent method models a hexagonal ring and clipped rectangular bars,
not the CBPF sketch of three diamond islands. Do not overwrite the historical
production-reference.step. The new reference is recorded independently:

| Field | Value |
| --- | --- |
| File | `regular-logo-reference.step` |
| Git blob | `0b334add2ff25a4fab778487885b8f5c8bbaecf1` |
| Independent source | `reference_calculation.py` at commit `d4d611dc19a55b61b7339644c98df02f7c7f90cf` |
| Source blob | `6f8d629f1a42beb5359c5eced60afd25f3fbe623` |
| Generation | 2026-12-06T20:04:45 UTC, local execution |
| Python | 3.13.5 |
| CadQuery / cadquery-ocp | 2.8.0 / 7.9.3.1.1 |
| Defaults | Free; radius 4 mm; width/depth 0.6 mm; original mechanical parameters |
| Calculated Free volume | 11711.40681062187 mm³ |
| Calculated Installed volume | 11654.439532946024 mm³ |

The exact source blob was checked before local execution. Both historical and
regular-logo numerical modes were rerun; historical results are unchanged.
The new STEP is a separate geometric reference, not a byte-for-byte replay
of the historical file. Re-export timestamps may change. The original
historical STEP blob remains `cc7f2b938d999d4d460faeb823d158f07a5512b9`.
Neither independent reference is a production model input.

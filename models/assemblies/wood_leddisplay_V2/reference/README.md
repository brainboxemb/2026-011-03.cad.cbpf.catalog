# Wood LED Display V2 — independent reference assets

## Original production STEP

| Field | Verified provenance |
| --- | --- |
| Local file | `production-reference.step` |
| Git blob | `065d5cdc5837b798c5f762ad589c09982b2a584c` |
| Original repository | [Historical SCPF catalog](https://github.com/brainboxemb/2026-011-02.cad.solidcraft) |
| Earliest located publication with identical bytes | 2026-11-28 10:13:07 UTC |
| Artifact revision | [e510a554cd7effb2f944bcf232b37a90fce4c2e0](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/commit/e510a554cd7effb2f944bcf232b37a90fce4c2e0) |
| Artifact | [Original STEP](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/hub75-display2/model.step) |
| Source revision and entrypoint | [f11194fff7f49c36d2eeecdca1a41e2384bd6cbe / scpf/model.py](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/f11194fff7f49c36d2eeecdca1a41e2384bd6cbe/models/assemblies/hub75-display2/scpf/model.py) |
| Forge | [v0.26.0 / cfb8979495adf4c98ae41aacda2ba2ddb3d154dd](https://github.com/brainboxemb/lib.py.solidcraft.forge/tree/cfb8979495adf4c98ae41aacda2ba2ddb3d154dd) |
| SolidCraft | 0.50.0 |
| Runtime | `ghcr.io/brainboxemb/cad-solidcraft:v0.3.8`; [Docker source f17443bd](https://github.com/brainboxemb/docker.cad.solidcraft/tree/f17443bd0e38745ec4f0b5106439270749b00469) |
| Runtime image digest | `sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7` ([original CI 46133468672](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/46133468672)) |
| Build plan | [Pinned main plan](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/build-plan.json) |
| Native commands | [Pinned command JSON](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/hub75-display2/solidcraft.json) |
| Parameters | Unmodified source defaults at the pinned entrypoint; the archived command JSON retains evaluated native inputs. |
| Exact export timestamp | Not established; the SolidCraft STEP header has an empty timestamp. The publication timestamp is verified from Git. |

The later build revision `4d683ae580e43623ed31f24b8d25856a9ae1ea2e`
retains the same STEP blob but records Forge v0.27.0 and source
`02cda9b13966053e248c0cd2316a713736918cd5`. Do not mistake later
publication metadata for the first located content revision.

### Retrieve the exact archived bytes

Run in a separate historical repository checkout (Bash, never overwrite the
catalog reference):

```bash
git show e510a554cd7effb2f944bcf232b37a90fce4c2e0:main/models/hub75-display2/model.step > /tmp/wood-display-v2-archived.step
git hash-object /tmp/wood-display-v2-archived.step
# Expected: 065d5cdc5837b798c5f762ad589c09982b2a584c
```

### Regenerate from the original source

Use a separate detached checkout of the historical repository, Python 3.12
and Docker. The historical runner accepts an exact Forge commit with
`--forge-ref`. In the detached checkout only, pin the existing runtime tag
by appending the recorded digest; the runner pulls the configured image.
Do not commit the checkout change.

```bash
git checkout --detach f11194fff7f49c36d2eeecdca1a41e2384bd6cbe
python -m pip install PyYAML==6.0.2
# In this disposable checkout only, replace dependencies.solidcraft.image:
# ghcr.io/brainboxemb/cad-solidcraft:v0.3.8@sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace main --model hub75-display2 \
  --forge-ref cfb8979495adf4c98ae41aacda2ba2ddb3d154dd
git hash-object build/main/models/hub75-display2/model.step
```

Do not publish this local replay. Compare generated geometry against the
unchanged reference using the existing independent CBPF reference contract
in `../cbpf/model.expected.json` (0.05 mm deviation and 0.05 mm³ absolute
volume tolerance per matched body, 0.25 mm spacing). A fresh STEP export
can differ in bytes despite equivalent geometry. Historical byte retrieval
has been confirmed by matching Git blob identities; a new historical
native replay has not yet been executed as part of this cleanup.

## Separate rear-board source correction

The original V2 STEP is deliberately retained; it disagrees with the
source's two rounded recesses in the rear board. The native contract
separately verifies the 25 matching historical bodies and the independently
reconstructed correction, without relaxing the original tolerances.

| Field | Verified provenance |
| --- | --- |
| Local file | `rear-board-source-correction.step` |
| Git blob | `1ed9ff932287b1ec4dd885362351bff08e37a3ef` |
| STEP header timestamp | 2026-12-05 22:01:31 (timezone not specified) |
| Located source-correction commit | [4e559d8af1cebf1e105b02b205b6a888fe106c71](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/commit/4e559d8af1cebf1e105b02b205b6a888fe106c71), 2026-12-05 22:07:21 UTC |
| Original source | [rear_board.py at 02cda9b1](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/02cda9b13966053e248c0cd2316a713736918cd5/models/assemblies/hub75-display2/scpf/parts/rear_board.py), blob `f71fa5277cebc368e5d85b71545f97caaa08a936` |
| Generator | `hand_opening_oracle.py`, CadQuery 2.8.0 / Open CASCADE 7.9 (STEP header) |
| Parameters | 844 × 9 × 374 mm; 70 mm compartment; world translation (0, 111, 82) mm |
| Independent evidence | Historical run 47575064430; 18 faces, valid solid, 2662194.2664470766 mm³; zero symmetric difference against a freshly built oracle reported in the migration record. |

Reproduce the supplemental file independently (from this directory, in an
isolated Python environment):

```bash
python -m pip install cadquery==2.8.0
python hand_opening_oracle.py --export-rear-reference /tmp/wood-display-v2-rear.step
```

The script verifies the source-derived volume, axes, validity and export
reimport. Keep the archived correction immutable. Prior independent comparison is recorded in `../cbpf/verification.md`.

### Reproduction check — 2026-12-06

Executed exact oracle Git blob `b710eac278979f8b1fe8f96127b6329db00c1882`
with CadQuery 2.8.0 / cadquery-ocp 7.9.3.1.1. All nine states and STEP
export/reimport passed. Fresh output 22232 bytes, one valid solid, 18 faces,
volume 2662194.2664470766 mm³; bounds [-422,111,82]..[422,120,456].
Fresh blob `b2911ca51af0982db066c2c60986ac299a78d28c`.
Replacing only its fresh header timestamp with original
`2026-12-05T22:01:31` in a temporary byte buffer yields the exact archived
blob `1ed9ff932287b1ec4dd885362351bff08e37a3ef`. Byte reproduction apart
from the generated timestamp is demonstrated. No reference overwritten.

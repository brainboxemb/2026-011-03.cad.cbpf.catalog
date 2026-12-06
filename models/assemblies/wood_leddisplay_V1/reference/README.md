# Wood LED Display V1 — independent reference assets

## Original production STEP

| Field | Verified provenance |
| --- | --- |
| Local file | `production-reference.step` |
| Git blob | `4149ea741e9d54a158ee406d935551c3661f643b` |
| Original repository | [Historical SCPF catalog](https://github.com/brainboxemb/2026-011-02.cad.solidcraft) |
| Earliest located publication with identical bytes | 2026-11-28 10:13:07 UTC |
| Artifact revision | [e510a554cd7effb2f944bcf232b37a90fce4c2e0](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/commit/e510a554cd7effb2f944bcf232b37a90fce4c2e0) |
| Artifact | [Original STEP](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/hub75-wood-frame/model.step) |
| Source revision and entrypoint | [f11194fff7f49c36d2eeecdca1a41e2384bd6cbe / scpf/model.py](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/f11194fff7f49c36d2eeecdca1a41e2384bd6cbe/models/assemblies/hub75_wood_frame/scpf/model.py) |
| Forge | [v0.26.0 / cfb8979495adf4c98ae41aacda2ba2ddb3d154dd](https://github.com/brainboxemb/lib.py.solidcraft.forge/tree/cfb8979495adf4c98ae41aacda2ba2ddb3d154dd) |
| SolidCraft | 0.50.0 |
| Runtime | `ghcr.io/brainboxemb/cad-solidcraft:v0.3.8`; [Docker source f17443bd](https://github.com/brainboxemb/docker.cad.solidcraft/tree/f17443bd0e38745ec4f0b5106439270749b00469) |
| Runtime image digest | `sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7` ([original CI 46133468672](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/46133468672)) |
| Build plan | [Pinned main plan](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/build-plan.json) |
| Native commands | [Pinned command JSON](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/hub75-wood-frame/solidcraft.json) |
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
git show e510a554cd7effb2f944bcf232b37a90fce4c2e0:main/models/hub75-wood-frame/model.step > /tmp/wood-display-v1-archived.step
git hash-object /tmp/wood-display-v1-archived.step
# Expected: 4149ea741e9d54a158ee406d935551c3661f643b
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
  --repo . --namespace main --model hub75-wood-frame \
  --forge-ref cfb8979495adf4c98ae41aacda2ba2ddb3d154dd
git hash-object build/main/models/hub75-wood-frame/model.step
```

Do not publish this local replay. Compare generated geometry against the
unchanged reference using the existing independent CBPF reference contract
in `../cbpf/model.expected.json` (0.05 mm deviation and 0.05 mm³ absolute
volume tolerance per matched body, 0.25 mm spacing). A fresh STEP export
can differ in bytes despite equivalent geometry. Historical byte retrieval
has been confirmed by matching Git blob identities; a new historical
native replay has not yet been executed as part of this cleanup.

The independent `bracket_oracle.py` reconstructs source bracket geometry
in CadQuery 2.8.0, without Forge. It is not the generator of the full
production STEP. Run it with Python and `cadquery==2.8.0` for the
source-derived bracket assertions.

### Reproduction check — 2026-12-06

The exact retained bracket oracle blob `5547e8fcfe3cf3f3b4b3205d1382c897be685edf`
was executed locally with CadQuery 2.8.0 and cadquery-ocp 7.9.3.1.1.
All four independent states passed. Volumes: 35136.384483490474,
35136.384483490445, 35182.89299351899 and 38256.53174226175 mm³.
This verifies the bracket oracle, not full historical SolidCraft replay.

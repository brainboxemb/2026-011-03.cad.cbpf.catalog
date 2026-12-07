# Mounting Rail M8 — independent production assets

| Field | Verified provenance |
| --- | --- |
| STEP | `production-reference.step`, blob `8c382d51da3b1c5527d904ff881b5def628e8a7b` |
| Native commands | `production-commands.json`, blob `f521ae3c6fb116d11a8fea61a2571b8c6b1f4e01` |
| Earliest located publication | 2026-11-28 10:13:07 UTC |
| Artifact revision | [e510a554](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/mounting-rail-m8) |
| Source revision and path | [f11194ff / scpf/model.py](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/f11194fff7f49c36d2eeecdca1a41e2384bd6cbe/models/components/mounting_rail_m8/scpf/model.py) |
| Forge | v0.26.0 / `cfb8979495adf4c98ae41aacda2ba2ddb3d154dd` |
| SolidCraft | 0.50.0 |
| Runtime | `ghcr.io/brainboxemb/cad-solidcraft:v0.3.8@sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7` |
| Evidence | [original CI 46133468672](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/46133468672) |
| Parameters | 250 mm, two repeats, 100 mm pitch; native command JSON retains the exact source cuts and folds. |
| Export timestamp | Not established; publication time is verified. |

Both STEP and command blobs also match the later build revision
`4d683ae580e43623ed31f24b8d25856a9ae1ea2e` with source
`02cda9b13966053e248c0cd2316a713736918cd5` and Forge v0.27.0.
The earlier historical publication is used for replay.

Retrieve exact bytes from the historical checkout:
```bash
git show e510a554cd7effb2f944bcf232b37a90fce4c2e0:main/models/mounting-rail-m8/model.step > /tmp/rail-archived.step
git hash-object /tmp/rail-archived.step
git checkout --detach f11194fff7f49c36d2eeecdca1a41e2384bd6cbe
python -m pip install PyYAML==6.0.2
# Set the exact runtime image above in this disposable checkout only.
PYTHONPATH=modules/build/src python -m cad_model_build --repo . --namespace main --model mounting-rail-m8 --forge-ref cfb8979495adf4c98ae41aacda2ba2ddb3d154dd
```
Compare with the immutable retained reference; do not overwrite or publish.
Fresh historical native replay has not been executed.

# Latch — retained independent source and production references

The original SolidCraft source and independent production export are retained.

| File | Git blob | Bytes |
| --- | --- | ---: |
| [latch.sc](latch.sc) | `2abc16a624e0ff51e95b38e3bbdcc349524df5c1` | 498569 |
| [latch.json](latch.json) | `623acb728e90b3632f91bf32dfd9b046832afc1a` | 23162 |
| [production-commands.json](production-commands.json) | `134279c5482e8dc42c4e045e82d3847db144a5dd` | 48949 |
| [production-reference.step](production-reference.step) | `e0e1f05b2071a966fbcdfdae24a2d72f7726f58f` | 473249 |

The historical draft issue #30 predates this committed source.

The production STEP and command export are from [historical build e510a554](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/latch),
published 2026-11-28 10:13:07 UTC. Source
`f11194fff7f49c36d2eeecdca1a41e2384bd6cbe`, model
`models/components/latch/scpf/model.py`. Forge v0.26.0
`cfb8979495adf4c98ae41aacda2ba2ddb3d154dd`, SolidCraft 0.50.0,
runtime `ghcr.io/brainboxemb/cad-solidcraft:v0.3.8@sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7`.
[Historical CI](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/46133468672).
Export timestamp not established. Original parameter defaults and exact
occurrence placements retained in command JSON.

The STEP contains eight separate physical solids: mounting foot, handle,
pull bail, left/right bail rivets, hinge pin, locking spring and its rivet.
Do not fuse them or replace this assembly reference with partial output.

Retrieve exact bytes with `git show e510a554cd7effb2f944bcf232b37a90fce4c2e0:main/models/latch/model.step`
in the historical repository; check Git blob with `git hash-object`.
To regenerate, use a detached checkout of the source above, Python 3.12,
PyYAML 6.0.2 and Docker. Set the exact runtime image above in its local
ci.yml, then run:
```bash
PYTHONPATH=modules/build/src python -m cad_model_build --repo . --namespace main --model latch --forge-ref cfb8979495adf4c98ae41aacda2ba2ddb3d154dd
```
Never publish or overwrite the retained fixture. Fresh historical replay
not yet executed.

Current verification: [specification](../verify/verification.md). The historical source has not been freshly regenerated in this review.

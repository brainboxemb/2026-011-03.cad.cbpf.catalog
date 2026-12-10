# Latch Hook — retained references

| File | Git blob | Bytes |
| --- | --- | ---: |
| [hook.sc](hook.sc) | `49eee7cec2e6bf1b4c4640cd001a906dfbad72f0` | 33426 |
| [hook.json](hook.json) | `c4e282f9bc94b0922564f1d54129b391c3c22e33` | 6692 |
| [production-commands.json](production-commands.json) | `fa880ce8d8ebc7c9d2897f532bb061a7f674eaaf` | 4255 |
| [production-reference.step](production-reference.step) | `ddba3a5ee6ced117a103a03bdf0045e853c694e3` | 46634 |

Source features are the flat outline, sheet base and one fold.
The source sketch contains the mounting circles; the original sheet-base
loop selects the outer contour. The production reconstruction makes the
two mounting holes physical before folding.

The production STEP and command export are from [historical build e510a554](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/latch-hook),
published 2026-11-28 10:13:07 UTC. Source
`f11194fff7f49c36d2eeecdca1a41e2384bd6cbe`, model
`models/components/latch_hook/scpf/model.py`. Forge v0.26.0
`cfb8979495adf4c98ae41aacda2ba2ddb3d154dd`, SolidCraft 0.50.0,
runtime `ghcr.io/brainboxemb/cad-solidcraft:v0.3.8@sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7`.
[Historical CI](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/46133468672).
Export timestamp not established. Fixed source geometry and fold angle.

Retrieve exact bytes with `git show e510a554cd7effb2f944bcf232b37a90fce4c2e0:main/models/latch-hook/model.step`
in the historical repository; check Git blob with `git hash-object`.
To regenerate, use a detached checkout of the source above, Python 3.12,
PyYAML 6.0.2 and Docker. Set the exact runtime image above in its local
ci.yml, then run:
```bash
PYTHONPATH=modules/build/src python -m cad_model_build --repo . --namespace main --model latch-hook --forge-ref cfb8979495adf4c98ae41aacda2ba2ddb3d154dd
```
Never publish or overwrite the retained fixture. Fresh historical replay
not yet executed.

Current [verification specification](../verify/verification.md).

# HUB75 Panel reference

The [corrected v2 SolidCraft JSON](hub75_improved_v2.json) is the independent
Detailed source supplied by the project owner on 2026-11-25. The correction
scope and original container metadata are recorded in [SOURCE.md](SOURCE.md).

| File | Retained evidence |
| --- | --- |
| [hub75_improved_v2.json](hub75_improved_v2.json) | Git blob `0f6421023ee2089e9c4b44746376222f28b275fd`; 85623 bytes; SHA-256 `6ca80ad1c6c0e790ab7607097f5a6e9f2450c5b4f90406d94c76a66664ab3ce0`. |
| [SOURCE.md](SOURCE.md) | Original provenance and three mirror corrections. |
| hub75_improved_v2.sc | Original SolidCraft container is described in SOURCE.md but is not retained here. |

The Basic expected geometry is calculated from the rectangular envelope.
The Detailed geometry and edited expectations use retained-source replay.
See the [historical Detailed qualification](../../../../docs/dhf/history/design/models/components/hub75_panel/detailed/verification.md)
and the [current specification](../verify/verification.md). The historical
replay scripts are in [verify/detailed](../verify/detailed/). No independent STEP
asset is retained here; candidate-generated STEP output is not a substitute.

The retained independent numeric replay helpers are
[reference-replay.py](../verify/detailed/reference-replay.py) and
[detail-reference-replay.py](../verify/detailed/detail-reference-replay.py).
They use the coupler's independent numeric evaluator, not active CBPF
modeling code. Relocation does not imply fresh historical regeneration.

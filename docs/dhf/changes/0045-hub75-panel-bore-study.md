# Change 0045 — HUB75 Panel mounting-bore investigation

Diagnostic only — [issue #254](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/254), related #10 and step0018. Do not merge this branch.

## Problem and hypothesis

S128 full panel qualification 48280875977 took 39.37 s CAD build and
verification; ten parameter changes took 21.92 s and four edited
reopens 5.79 s. The model still uses 24 individual hole operations.
Replace only the final six equal mounting bores by one associative
six-circle sketch and one depth-limited subtraction. The mounting
positions, entry level and flat floors must remain unchanged.
The earlier alternative blob is 646fcf54399d992c86e3357b86cf9c3d1f1c01f0,
and the current original blob is d1fce26a5c947bc369a7b8c7f539e1035e0fcbeb.

## Checkpoints

1. Reuse that exact diagnostic source on current DEV/S128/i004; full
   qualification of owner hub75-panel (both variants). Preserve all
   eleven nominal inputs, ten edit/restore states, four reopens and
   six bore axes/radii/floors in each relevant state. All eight body
   geometry, ownership, interference and appearance checks remain.
2. If passed, full qualification of all five direct consumer owners:
   hub75-screen, hub75-screen-2panel, hub75-display-frame-2panel (five
   variants including internal qualifications), wood-leddisplay-v1,
   wood-leddisplay-v2. Keep consumer source and contracts unchanged.
3. Record exact head, timings, edit and reopen counts, operation inventory
   where available and runner CPU. Compare with current control; cross-run
   timing is indicative only. Historical S121 same-host isolated results
   were 28.60 → 23.11 s mean CAD and 12.57 → 8.98 s edit time, while the
   wider nine-variant crossover was inconclusive. A repeatable current
   same-host comparison is needed before a new catalog-wide speed claim.
4. No production integration without explicit construction approval.
   No geometry tolerances, references, process flags, shared modules,
   pin, publication or activation changes.

## Status

Reserved. Current control 48280875977 passed both panel variants.

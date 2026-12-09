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

Isolated grouped full [48282011791](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48282011791) passed at 4a629b48eea7675d14079280a605a2e1dd4533d8: both variants, ten edits, four edited reopens, 16 face/ray batches and 96 bore-center rays for Detailed. CAD 44.70 s, pipeline 56.01 s, CI job 67 s, EPYC 9V74. Parameter changes 22.74 s, save/reopen 6.87 s, model creation 5.47 s. Current original control measured 39.37/21.92/5.79/4.85 s respectively on Xeon 6975P-C. Different runner classes; no speedup or slowdown attribution. Preserve the isolated result and select all five direct consumer owners, nine variants total, for full diagnostic qualification. Do not merge.

## Separate same-host timing diagnostic — never merge

The current isolated runs used different CPU models. Run B/A/A/B in one
job with the same current plan, worker count, wheel and immutable Docker
image. B is the grouped source; A overlays the exact original blob read-only.
Use separate output paths; final B uses the normal output. The temporary
host hook and diagnostic script exist only on this sibling branch; no
production build module or workflow change is proposed. Require all four
full qualifications to pass the same two-variant inventory, ten edits,
four reopens, six bore floors per observed state, and matching inspection
scope. Record model creation, parameter-change time and recomputation
counters per trial, plus environment and source blobs. This is an isolated
panel benchmark, not a catalog-wide speed claim or consumer qualification.

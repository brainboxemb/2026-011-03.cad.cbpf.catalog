# Step0028 — MFT corner subassembly quality

Accepted on DEV on 2026-12-09; #288, Change 0055, PR #289.

## Result

| Review aspect | Outcome |
| --- | --- |
| Geometry | Original four closed bodies, two linked rail occurrences, fixed bracket and insert poses and original materials. |
| CBPF construction | Shared rail section width and named installation datums; one compact build, no unnecessary methods. |
| Source quality | Explicit bracket foot thickness, derived rail/bracket/insert origins and clear docstrings. |
| Verification | All four frames and envelopes and complete interference at each of the same three edits and the selected 85 mm saved reopen. Native switch identity and existing bore/volume checks retained. Independent opening stations reused from the rail profile verifier. |

The approved historical bracket difference is now explicitly observed at
(20,20), Z=-27..-22: a new R7 cylinder with wall area 70π mm² and
two adjacent cap area losses of 49π mm² each. The immutable reference
does not have that cylinder. This strengthens the original nonidentity
and volume-delta checks; the complete remaining boundary is not proved
by these observations alone, so the existing sampled comparisons remain.
Both rails' original/reference profile proof and insert comparison remain.

## Acceptance

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| Full | 8feef49b / [48317793778](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48317793778) | Three edits and selected edited reopen passed | 13.62 | 27.06 |
| DEV primary | 48318089024 | Passed | — | — |
| DEV qualification | 48318104716 | Passed | — | — |
| Cleanup | 48318093575 | Passed | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact qualified head 8feef49b8f0a7e09d110f4f846d11ac765fd02a7 and merged
DEV 6bad628b147be9e38d925ea92d3fc88fff580e64 have identical tree bacb1cf38d7fd08e5582b54640e8591fb8e23b94.
The process-disabled owner is excluded from automatic permanent CAD builds.

## Performance and limits

Two sampled comparisons 5.47 s; three parameter changes 1.54 s; six
interference observations 0.83 s; 15 face RPCs 0.26 s; one reference
STEP import 0.58 s. EPYC 9V45, four CPU affinity, one model worker.
Comparisons dominate the short corner's observed RPC time. The
localized proof does not yet justify dropping the sampled comparison.
No causal speedup claim; #10 records the measured costs.

Issue opened 13:54:01 UTC, candidate PR 13:55:43, full run completed
13:56:26, merged 13:57:20. Single full run, no failed qualification.
Active labor not independently measured. No changed geometry, independent
YAML, reference, tolerance, publication or activation.
Next review: Guide Rail Festool/Makita source ownership and independent
cross-section verification.

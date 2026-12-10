# Change 0090 — Individual parameter-change latency

Issues #10 and #348. Existing build verification reporting follow-up.
No change to verification requirements or CAD construction.

## Problem and objective

Full Simple MFT assembly run 48503277951 spent 32.04 s in four
parameter-change calls, but the aggregate does not identify which edit
is expensive. Its guide-length edits report 95 recomputed features
each, while thickness edits report zero despite changed geometry.
Expose actual individual command latency and reported counters, without
interpreting the counters as proof of physical recomputation.

## Design

Add one measured elapsed value to each returned parameter-change
transaction in the existing declared sequence and model-specific
probe evidence. Use the same command call, no extra query, edit, save,
reopen or timing gate. Render the values in the existing per-build
Markdown report; identify the test/sequence and actual requested values,
avoid double-counting shared edit records, and show unavailable historical
timing as unknown. Report zero recorded parameter-change calls as zero
when the timing profile exists, not as missing. Configuration transitions
are not parameter-change calls. Do not infer failed or unexecuted checks
from the absence of a duration. Keep the existing aggregate timing.

## Acceptance

- Tests cover declared and model-specific edits, multi-parameter requests,
  shared evidence, configuration transitions, zero counts, and old
  evidence without individual timing. Preserve original failures.
- Existing build tests and one actual full Simple MFT assembly case.
  Inspect individual durations and reported counters against aggregate
  timing; same four edits, six interference observations, original
  profile/reference evidence and acceptance criteria.
- Report actual costs, not a performance improvement unless supported by
  a controlled measurement. No publication or promotion change.

## Status

Implemented elapsed time for each returned command in both existing edit paths, one additional value in the original evidence. The report lists each returned parameter-change command once, including requested values and engine-reported feature counts. Unknown historical latency remains unknown; configuration transitions and shared duplicate evidence are excluded. Existing aggregate diagnostics remain. Two report fixtures and extensions to existing edit tests cover the change. Full qualification passed (PR #355, run 48504518023, 296 build tests and full Simple MFT assembly). Four returned command times: 5.70, 5.18, 6.69 and 6.20 s, matching 23.77 s aggregate. Worktop edits reported zero counters despite verified geometry changes (CBPF #494). Permanent DEV CI 48505068888, qualification 48505084761 and cleanup 48505073463 passed. No controlled speedup proven.

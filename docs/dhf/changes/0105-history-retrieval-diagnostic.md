# Change 0105 — Bounded history retrieval diagnostic

Issue #348. Research only; do not merge the diagnostic workflow.

## Objective and boundary

Change 0100 measured a 39.5-second authenticated scan of 30 workflow records.
Investigate whether independent workflow records can be retrieved concurrently
without changing which artifacts, attempts, or evidence checks are used.
Keep each run's attempts sequential and its downloads in private temporary
directories. Use at most four workers and return results in original input
order. No CAD builds, permanent CI, publication or durable-history design changes.

## Checkpoints and acceptance

1. Extract the existing per-run retrieval without changing identity checks,
   artifact selection, validation or unavailable-evidence notes.
2. Test sequential and four-worker retrieval on the same fixtures, including
   missing and failed downloads. Require identical ordered records and notes.
3. On a read-only research job, freeze one list of 30 completed workflow
   records; measure sequential / parallel / parallel / sequential retrieval
   on that same runner, using the same evidence and no added cache. Require
   identical records and notes for all four scans. Record run IDs, attempt
   numbers, timings and result digest, including failures.
4. Close the diagnostic without merging. Consider a separate acceptance
   change only if measured improvement and equivalent evidence are demonstrated.

## Status

Completed diagnostic; draft PR #370 closed without merging. Exact head 672d6ff3048a3ce15ab1f57ed670b922f9126ce7, run 48523896573, research job 149073465470 passed.

| Workers | Retrieval time (s) | Recovered variant records | Notes |
|---:|---:|---:|---:|
| 1 | 42.619 | 48 | 13 |
| 4 | 11.450 | 48 | 13 |
| 4 | 11.206 | 48 | 13 |
| 1 | 42.148 | 48 | 13 |

Identical 30 completed workflow records on one runner, no added cache.
All four ordered record and note collections compare equal; digest
1e993293241f77db7d57047476cd03b349f33242e40413b40b1fd9aac3f91923.
Mean retrieval time 42.384 to 11.328 seconds (73.3% lower).
This is history retrieval latency, not CAD build or CI speed.
[Artifact 16391758705](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48523896573/artifacts/16391758705)
retains the fixed run/attempt list, results and measurements.
The 13 unavailable-evidence notes remain visible; no missing evidence was
converted into a passing result.

The ordinary CI job 149073465684 failed before unit tests because the test-only
build.yml incorrectly included verification: full. Correct the selection in
the separate acceptance branch and execute the complete CI module test suite.
Do not rerun the four successful diagnostic scans merely to correct this
unrelated configuration error. Change 0106 adopts the measured retrieval code
without the temporary diagnostic workflow.

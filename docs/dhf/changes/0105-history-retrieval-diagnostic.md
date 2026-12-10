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

Reserved; experiment not yet implemented.

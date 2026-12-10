# Change 0087 — Catalog verification history

Issues #348 and #10. Follow-up to the accepted per-build report (Change 0086,
PR #350). Permanent DEV CI 48494319087, qualification 48494340371 and branch
cleanup 48494322448 passed.

## Objective

Produce a read-only catalog overview from retained Actions artifacts. Every
configured variant, including parked and qualification-only variants, must
appear. Distinguish the latest recorded attempt, latest successful full run
and latest independent full qualification. A work-branch success is not a
permanent qualification.

## Design

Reuse the existing GitHub history reader, artifact retrieval and build-plan
completion validation. Read a bounded explicitly reported window of completed
CI runs, including failures, for the chosen permanent target lane. Include
same-repository PR attempts only when their base lane is independently
identifiable. Identify exact run/attempt, source revision, variant and profile.
Do not infer a rerun's identity from an old artifact with an ambiguous name.
Keep candidates visibly separate from independently qualified permanent
sources. Compare the recorded source to the current source, conservatively
mark changed relevant owner/dependency/shared inputs as stale and unavailable
Git history as unknown. Do not treat unrelated docs as geometric evidence.

The first delivery is an explicit read-only report command. It does not
publish, write a generated branch, change promotion rules, or add network
scanning to every ordinary build. Automatic persistence and a complete
historical backfill remain separate follow-up work. Report the actual search
window and missing/expired/ambiguous evidence; do not claim exhaustive history.

## Acceptance

- Unit fixtures for full/failed/focused/repeated attempts, unselected variants,
  wrong source/plan, candidate vs independent full qualification, missing
  history, relevant dependency changes and unrelated changes.
- Use actual existing artifacts and CI identity where available. No CAD
  checks are added or removed. Full five-case HUB75 frame verification also
  provides individual timing evidence for the slow patterned variants (#10).
- Existing CI and merge gates remain authoritative. No new step, dependency,
  activation, tolerance, publication or geometry change.

## Status

Implemented the read-only history command, exact archive/plan binding, per-variant latest attempt/full/independent evidence selection and conservative source-currency labels. Nine unit fixtures cover the core distinctions. The existing per-build report and qualification policy remain unchanged. PR #352 accepted; permanent DEV CI 48496350096, qualification 48496377797 and cleanup 48496355846 passed. Authenticated end-to-end live history retrieval and automatic retention are not yet qualified.

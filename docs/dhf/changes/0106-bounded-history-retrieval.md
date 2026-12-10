# Change 0106 — Bounded history retrieval

Issue #348. Adopt the retrieval optimization demonstrated in Change 0105.
The on-demand history report spends time downloading separate workflow
artifacts. Use at most four concurrent workflow records; retain sequential
attempts within each run and private download folders. Collect records and
notes in the original order. Keep the existing identity checks, artifacts,
evidence validation, history window, report interface and promotion boundaries.

## Acceptance

1. Copy the exact measured retrieval and test sources from diagnostic
   672d6ff3048a3ce15ab1f57ed670b922f9126ce7 into a DEV-based acceptance branch.
2. Run the entire existing CI module test suite, including sequential versus
   concurrent retrieval with missing and failed artifacts and existing rerun
   recovery. No CAD build selected because model geometry and build policy
   are unchanged.
3. Check that the normal workflow files are byte-identical to DEV; no research
   job or script, no persistent history store, no automatic refresh, no
   publication and no change to the PR critical path.
4. Integrate with /merge after exact candidate passes, then check permanent
   CI, qualification and cleanup. Keep the bounded report's history limits
   and all missing-evidence notes. Do not equate retrieval speedup with CAD
   performance.

## Status

Copied the two exact measured research source blobs, with the correct test-only branch selection. Ordinary CI and permanent gates pending.

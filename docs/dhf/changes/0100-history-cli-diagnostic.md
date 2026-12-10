# Change 0100 — Authenticated history CLI diagnostic

Issue #348. Read-only research; draft PR #365 was closed without integration.

## Objective and boundary

Exercise the existing accepted history CLI on a full checkout of exact DEV revision 9aa995ae97f5f7e4a5004f8ec970227bf21e57d7, using GitHub Actions read permissions only. No CAD builds, model activation, permanent CI changes or publication.

## Evidence

- Initial diagnostic run 48515496844 failed the existing PR workflow boundary checks: a full-history checkout and pull-request read permissions did not belong in the PR verification job. Restored that job unchanged and isolated a temporary research job. No test or gate was weakened.
- Corrected draft head 4d0033ccba97b72b818284e6e85c66cc0bad61f0, run 48516013115: ordinary CI and diagnostic passed.
- The authenticated CLI scanned 30 recent workflow records, recovered 58 variant results, and displayed 52 variants. 29 had full evidence and 23 had none identifiable in this bounded window.
- CLI invocation to report inspection took approximately 39.5 seconds (09:35:15.856 to 09:35:55.311 UTC). Report artifact 16390585169, digest sha256:4937250a27aa63dbd6513af9c04ad0fcd9e0fd64dd4533533a1f674139a6d6ed.
- Bolted Flange full independent evidence: run 48515263218 attempt 1, exact DEV revision, 6.10 s. Candidate records retain non-ancestor currency as unknown. Thirteen explicit missing artifact or unresolved plan notes. Report does not display all recovered attempts, so the diagnostic does not establish that both rerun attempts were recovered individually; archive coexistence was demonstrated by Change 0099.

## Disposition

Close #365 without merging the temporary workflow. Authenticated on-demand retrieval is demonstrated. Do not put a 39.5-second history scan on the ordinary PR critical path. Automatic refresh, durable evidence retention and complete historical coverage remain open; the existing bounded overview is not an authoritative exhaustive archive. Keep exact source/provenance checks and distinguish candidate full checks from independent permanent qualification.

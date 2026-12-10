# Change 0111 — Restore qualified DEV catalog

Issue #178, maintainer approval 2026-12-10. Base DEV 061c9772bd917adeaae3c3182da97092beecaace. All 33 owners / 52 cases passed full candidate #377, exact run 48532442568. Permanent build 48533885362 and qualification 48533917972 checked out the actual merge SHA. Restore the complete qualified owner inventory and ordinary DEV build publication. Preserve 49 public variants and 3 qualification-only cases, current pins, all independent criteria, MAIN source, TEST authorization and historical generated scopes. No new CAD source change. The new Pages assembler executes only on MAIN; the old MAIN Pages workflow uses an obsolete CI import path and separate source checkouts. Do not dispatch it until compatibility is demonstrated or the stable workflow is explicitly promoted. Keep promotion and automatic Pages dispatch frozen in this change; #178 remains open for website completion. #378 is an independent dispatch correctness issue: the current permanent run is exact, but the ref-only MAIN dispatcher is not repaired. Existing permanent publisher checks the current remote source SHA and completed plan before writing.

## Checkpoints

1. Restore all 32 parked owners. Select every owner and every existing software module for exact full candidate checks. Preserve reference bytes and verification-only exclusions.
2. Enable only DEV permanent publication after successful build, retaining exact freshness and completed-plan checks. Test the changed workflow boundary. Keep PR/qualification read-only; no automatic TEST publication or Pages dispatch.
3. Governed merge after successful exact candidate. Inspect permanent actual source SHA, independent qualification, generated DEV inventory and plan provenance; verify MAIN and sibling scopes unchanged. Record the still-required stable Pages activation separately, not as a successful website publication.

## Status

Implemented candidate: restored 32 parked owner flags, all 33 owners and five software modules explicitly selected. Only permanent DEV build publication enabled, without Pages dispatch. Existing model geometry, verification expectations and toolchain pins unchanged. Candidate full qualification pending.

# Change 0014 — i001 catalog stabilization and development governance

Maintainer approved 2026-12-08; refs #165 and #10.

## Objective and scope

Freeze new feature and performance work, stabilize accepted DEV and promote to MAIN.
Align the catalog documentation and working discipline with CBPF's DHF layout.
Assign retrospective unique numbers 0001–0013 to the 13 existing unnumbered change records (deterministic alphabetical inventory, not a claim of historical chronology).
Retain original text and old URLs as compatibility links. Use 0014 onward prospectively.
Use independent catalog stepNNNN and infrastructure iNNN identifiers; upstream CBPF step pins retain their existing meaning. Do not introduce a step tag, step.txt or new CI gate for documentation or infrastructure work.
No change to geometry, public variant IDs, toolchain pins, verification tolerances, CI execution architecture or publication rules.

## Ordered acceptance checkpoints

1. Reconcile #163: full candidate run 48047752923 passed; actual squash aa06d796 verified. Verify permanent regression on its exact source.
2. Dispose of #124/#164/#148 diagnostics without merging; record evidence and decisions. Park unrelated #69/#128/#129/#134/#136 with explicit owner and restart condition.
3. Establish numbered canonical change records, a single live plan under docs/notes, development policy under docs/dhf/architecture and retrospective convention under docs/dhf/history/reviews; update AGENTS.md. Keep existing inbound links functional. Verify all 13 originals are retained byte-for-byte, all numbers unique, and no software or qualification input changes except branch-local request if required.
4. Qualify exact current head and merge via /merge; verify permanent DEV baseline and full catalog evidence (52 cases at current pin) before stable promotion. Reuse only according to existing promotion receipt rules.
5. Promote DEV to MAIN via /merge after full exact promotion CI; verify permanent MAIN and Pages. No experimental changes included. 
6. Write final i001 retrospective as separate Markdown-only follow-up after permanent acceptance. Record exact revisions, runs, scope, failures, elapsed and CI time if observed, unknown active time and unresolved work. No new step or snapshot for the report.

## Status

Planned; #163 is merged, permanent verification and i001 implementation/acceptance not yet confirmed. Prior multiline /merge comment did not match the workflow's exact command predicate; corrected with standalone /merge. Do not report completion early.

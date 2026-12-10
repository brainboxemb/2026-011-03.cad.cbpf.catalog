# Change 0096 — Direct RPC reporting scope

Issues #348 and #10. Exact run 48509613977 measured 38.81 s in generation of the patterned receiver, but the per-variant report calls the direct RPC table "Most expensive SolidCraft operations". The existing direct_rpc collector covers catalog-issued RPCs, not the commands issued inside engine.execute. The pinned CBPF trace has no per-command durations (upstream #818). A reader must not infer that the table identifies the expensive generation operations.

## Scope

Correct both report renderers to label direct RPC measurements accurately and state that model generation is measured only as the aggregate execute_model phase, not in the direct RPC table. Extend existing unit fixtures. No new instrumentation, metrics schema, CAD command, test selection policy, geometry, tolerance or publication change. Actual generation attribution and speedups remain open.

## Acceptance and checkpoints

1. Confirm actual collector and call boundaries in performance.py, snapshot_batch.py and snapshot.py at the accepted revision; retain all numeric evidence.
2. Update the two existing renderers and existing fixtures. Assert explicit exclusion of individual model-generation commands and unchanged timing rows. Test failure and partial report behavior through existing suite.
3. Full build module tests and full Bolted Flange run; inspect actual summary and per-variant report for corrected scope and preserved numbers. Review exact head CI; integrate via /merge; verify permanent CI, qualification and cleanup.
4. No claim of performance improvement from a label correction.

## Status

Both report renderers now explicitly distinguish recorded direct RPC timings from aggregate generation phase. Existing numeric rows unchanged; existing fixtures assert scope and retained results. PR #361 passed 296 build tests and full Bolted Flange (run 48511584633, CAD 6.50 s, pipeline 17.00 s). Integrated DEV ff1278d70b4a169d5d624ff0a964bf5c4681bec9; permanent CI 48511779119, qualification 48511798380 (296 tests and full Bolted Flange, CAD 6.26 s) and cleanup 48511782968 passed.

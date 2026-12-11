# Change 0133 — Qualify CBPF S139

Issue #411. DEV base `6a2fce2ec734004a17aaa72556beea69b4b5009f`. S138 promotion #410 merged at `9a2495516060240e19564870bb3bc119f6d7eefb`; permanent MAIN publication pending at reservation.

## Objective and limits

Qualify exact accepted S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, source `fe15634f097e096fe3dd83fd51c3e8608ae1b437`. Primary 48836088010 qualification and archive jobs passed; agent publication alone failed (Publication source moved). Extended 48837197693 passed. SolidCraft 0.61.0 and Docker v0.3.14 unchanged. No model, reference, tolerance, worker or scheduling changes. EXP and TEST stay unchanged. No S139 MAIN promotion authorized.

## Checkpoints and acceptance

1. Reserve change and verify archive and exact upstream evidence.
2. Change only CBPF pin fields and select all modules and 54 full cases in exact work-branch build.yml. Preserve independent reference and edit checks.
3. Require green exact candidate, expected image digest and complete scope. Review current DEV and S138 stable publication before /merge. Require ordinary and independent permanent DEV gates, record publication and measured timings.
4. Separately test MFT pattern construction under #286 and upstream #939 in a non-public diagnostic; trial bevel is not part of this dependency change. Preserve production geometry and historical references.

## Status

Pin implemented and full catalog qualification requested. Candidate and permanent qualification pending.
